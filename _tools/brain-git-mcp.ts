// brain-git-mcp: an optional local MCP server that lets a Claude chat push this brain.
//
// Why it exists: some assistant apps run git in a sandbox that may fetch from GitHub but may not push.
// This server runs on the user's own computer, outside that sandbox, and runs _tools/agent-git.sh
// with the owner's own token from _local/credentials. See _config/assistants/claude.md, The brain-git helper server.
//
// It only runs three wrapper commands: list, save and finish. It takes no free-form shell input.
// The worktree name is checked against a strict pattern and must exist under _wt/.
//
// Protocol: MCP over stdio, newline-delimited JSON-RPC 2.0. One file, no packages, no install step.
// Run:  bun _tools/brain-git-mcp.ts "/path/to/the/brain"   (the Claude desktop app starts it)
// Optional and Claude-only. Setup: _config/assistants/claude.md.

import { spawn } from "node:child_process";
import { existsSync, statSync } from "node:fs";
import { join, resolve } from "node:path";
import { createInterface } from "node:readline";

const SERVER = { name: "brain-git", version: "1.0.0" };
const RUN_TIMEOUT_MS = 170_000;
const MAX_OUTPUT = 12_000;
const SLUG = /^[a-z0-9][a-z0-9-]{0,63}$/;
// biome-ignore lint/suspicious/noControlCharactersInRegex: matching the ESC byte of ANSI colour codes is the point.
const ANSI = /\x1b\[[0-9;]*[A-Za-z]/g;
const WINDOWS = process.platform === "win32";

const repoArg = process.argv[2] ?? process.env.BRAIN_REPO;
if (!repoArg) fatal("pass the brain folder as the first argument or set BRAIN_REPO");
const repo = resolve(repoArg);
const wrapper = join(repo, "_tools", "agent-git.sh");
if (!existsSync(wrapper)) fatal(`no _tools/agent-git.sh in ${repo}`);

type ToolResult = { content: { type: "text"; text: string }[]; isError?: boolean };

const worktreeSchema = {
  type: "object",
  properties: {
    worktree: {
      type: "string",
      description: "The topic slug of the worktree, the folder name under _wt/. Example: spring-offsite-brief",
    },
  },
  required: ["worktree"],
  additionalProperties: false,
};

const tools = [
  {
    name: "list",
    description:
      "List the brain's worktrees and branches waiting to land (agent-git.sh list). " +
      "Read only. Use it to find the worktree name before save or finish.",
    inputSchema: { type: "object", properties: {}, additionalProperties: false },
  },
  {
    name: "save",
    description:
      "Push a worktree branch of the brain to GitHub (agent-git.sh save), from the user's computer. " +
      "Commit in the worktree first. Use after each finished change. Does not touch main.",
    inputSchema: worktreeSchema,
  },
  {
    name: "finish",
    description:
      "Land a worktree branch of the brain on main, push main, and delete the branch and worktree " +
      "(agent-git.sh finish). Only when the user typed the push command (/<prefix>:push). A CONFLICT block in the output " +
      "must be shown to the user in the same chat.",
    inputSchema: worktreeSchema,
  },
];

const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", async (line) => {
  if (!line.trim()) return;
  let req: any;
  try {
    req = JSON.parse(line);
  } catch {
    log("bad message, not JSON");
    return;
  }
  if (req.id === undefined || req.id === null) return; // notification, never answered
  try {
    send({ jsonrpc: "2.0", id: req.id, result: await handle(req.method, req.params ?? {}) });
  } catch (e: any) {
    send({ jsonrpc: "2.0", id: req.id, error: { code: e.code ?? -32603, message: String(e.message ?? e) } });
  }
});

async function handle(method: string, params: any): Promise<unknown> {
  switch (method) {
    case "initialize":
      return {
        protocolVersion: params.protocolVersion ?? "2025-06-18",
        capabilities: { tools: {} },
        serverInfo: SERVER,
        instructions:
          "Pushes the brain repo from the user's computer. Commit in the worktree with the sandbox shell, " +
          "then call save. Call finish only when the user typed the push command.",
      };
    case "ping":
      return {};
    case "tools/list":
      return { tools };
    case "tools/call":
      return callTool(params.name, params.arguments ?? {});
    default:
      throw Object.assign(new Error(`method not found: ${method}`), { code: -32601 });
  }
}

async function callTool(name: string, args: Record<string, unknown>): Promise<ToolResult> {
  if (name === "list") return run(repo, "list");
  if (name !== "save" && name !== "finish") return failure(`unknown tool: ${name}`);
  const slug = String(args.worktree ?? "");
  if (!SLUG.test(slug))
    return failure(`worktree must be a topic slug: lower case letters, digits and hyphens. Got: ${slug}`);
  const dir = join(repo, "_wt", slug);
  if (!existsSync(dir) || !statSync(dir).isDirectory())
    return failure(`no worktree _wt/${slug}. Call list to see the open ones.`);
  return run(dir, name);
}

function run(cwd: string, command: string): Promise<ToolResult> {
  const bash = WINDOWS ? (process.env.BRAIN_BASH ?? "C:\\Program Files\\Git\\bin\\bash.exe") : "/bin/bash";
  const env = { ...process.env, GIT_TERMINAL_PROMPT: "0" };
  if (!WINDOWS) env.PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin";

  return new Promise((done) => {
    const child = spawn(bash, [wrapper.replaceAll("\\", "/"), command], { cwd, env });
    let out = "";
    child.stdout.on("data", (d) => (out += d));
    child.stderr.on("data", (d) => (out += d));
    const timer = setTimeout(() => child.kill(), RUN_TIMEOUT_MS);
    child.on("error", (e) => {
      clearTimeout(timer);
      done(failure(`could not start ${bash}: ${e.message}`));
    });
    child.on("close", (code, signal) => {
      clearTimeout(timer);
      let text = out.replace(ANSI, "");
      if (text.length > MAX_OUTPUT) text = "[earlier output cut]\n" + text.slice(-MAX_OUTPUT);
      if (signal) return done(failure(`${text}\n\nStopped after the time limit.`));
      if (code !== 0) return done(failure(`${text}\n\nexit code ${code}`));
      done({ content: [{ type: "text", text }] });
    });
  });
}

function failure(text: string): ToolResult {
  return { content: [{ type: "text", text }], isError: true };
}

function send(message: unknown) {
  process.stdout.write(JSON.stringify(message) + "\n");
}

function log(message: string) {
  process.stderr.write(`${SERVER.name}: ${message}\n`);
}

function fatal(message: string): never {
  log(message);
  process.exit(1);
}
