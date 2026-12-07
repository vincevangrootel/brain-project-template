# Assets

Small binary files a skill or stage reads by exact path: a document template, a logo. Rules live in `_config/`. Recipes live in `skills/`. This folder only holds files those point to.

## Structure

```
_assets/
├── README.md
└── <brand-or-client>/
    ├── README.md   what is in here, where it came from, when
    └── <file>
```

## Rules

- Only files a skill or stage reads by exact path. Assistants do not browse this folder.
- Keep it small. Git stores every version of a binary in every clone forever. A few MB is fine. Tens of MB is not.
- Anything a person browses (decks, PDFs, photos, catalogues) goes to the file store: `_config/files.md`.
- File names: lower case, hyphens, no dates. Replace a file when a new version arrives and note the date in the folder README.
- Only files the team may keep in this repository. No confidential client documents, no personal data.
