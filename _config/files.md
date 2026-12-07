# Files outside git

Text lives in the repo. Binaries live in the file store.

| Setting | Value |
|---|---|
| File store | {{FILE_STORE}} |
| Folder | `{{REPO_NAME}}-files` |
| Owned by | {{FILE_STORE_OWNER}} |
| Shared with | Every owner in `_config/owners/` |

## The mirror rule

- The folder mirrors the repo. A file sits at the same path as the markdown it belongs to. The signed contract for `operations/contracts.md` sits in `operations/` in the folder.
- The markdown names the file and links to it. A knowledge file uses its `resource` field.
- If it can be markdown, it is in the repo. The file store is never the source of truth for text.
- No links that differ per user, such as a path on one person's disk. Use a link that is the same for everyone, or the mirrored path.

## What goes where

| File | Home |
|---|---|
| Text, tables, notes, plans | The repo |
| A small binary a skill reads by exact path, such as a logo or a document template | `_assets/` |
| Signed documents, invoices, decks, PDFs, forms, photos, visuals | The file store |

Git keeps every version of a binary in every clone forever. Keep `_assets/` small.
