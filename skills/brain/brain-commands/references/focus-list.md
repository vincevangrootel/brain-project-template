# Focus list

Optional, Claude only. Read by the review command, Part 2.

A private artifact page per person, where they drag their actions into Focus, Next, Later. Its link and slug are in the owner file, Personal tools. Its order lives in the page's database, document `board/order`: `{focus: [ids], next: [ids], later: [ids], marks: {id: "done" | "drop"}}`.

- Read the order with `db_get`, slug from the owner file, path `board/order`. Missing: everything is Unsorted.
- Refresh it after the review: `python3 skills/brain/brain-commands/scripts/focus_snapshot.py --me <first name> > <working folder>/snapshot.json`, then `publish_files` on its slug, mode `patch`, `as` `snapshot.json`. Never write `board/order`: the order is the user's.
- Set one up: publish `skills/brain/brain-commands/assets/focus-list.html` as `index.html`, declare `{db: {rules: [{path: "", read: "view", write: "owner"}]}, user: {}}`, refresh it, and write the link and slug in the owner file.

