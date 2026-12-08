# Contribution Guidelines

Thank you for helping to keep this list useful.

## How the list is made

`README.md`, `WHOLE_LIST.md` and the pages in `whole-list/` are generated. Do not edit them by hand: the
next rebuild overwrites the change. Change the source instead:

- A repository's description, README, topics or `composer.json` on GitHub: the list reads them on the next rebuild.
- The categories, their summaries and the accounts in `scripts/config.json`.
- Which list a repository belongs to in `scripts/domains.json`. The file is shared with the [Exponential](https://github.com/se7enxweb/exponential-extensions-awesome-documentation) and [Exponential Platform](https://github.com/se7enxweb/exponential-platform-awesome-documentation) lists and must stay identical in both, so each repository appears in exactly one of them.
- The generator itself in `scripts/build.py`.

Rebuild locally with `python3 scripts/build.py` (needs `GITHUB_TOKEN` or a logged-in `gh`), or from the
saved data with `python3 scripts/build.py --from-cache`. A scheduled workflow rebuilds the list every week and
opens a pull request with the changes.

## Adding a project

- The project must be a public, non-archived repository on one of the accounts in `scripts/config.json`, or
  you can propose an account in an issue.
- Give the repository a clear description: one sentence that says what it does, starting with a capital letter.
- Status labels (`supported`, `approved`, `community`, `deprecated`) are given by 7x and the Exponential
  project only. Please do not add them yourself.

## Pull requests

- One change per pull request, with a short title that starts with `Added:`, `Updated:`, `Removed:` or `Renamed:`.
- Check spelling and grammar (American English) and run `npx awesome-lint` before you open it.

By contributing you agree that your contribution is licensed under the GNU Free Documentation License,
Version 1.3 or any later version, like the rest of this list.
