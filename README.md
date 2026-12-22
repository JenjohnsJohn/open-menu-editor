# open-menu-editor

**Developer preview · MIT**

## Purpose

Edit a priced menu and preview visible items.

## Run

Requires Python 3.12 or later. Run `python app.py` from a fresh working directory, enter one command per line, and type `quit` when finished.

```text\nitem tea 120\nitem pie 240\nhide pie\nmenu\nshow\nbackup\nquit\n```

The application saves state atomically in `open-menu-editor.json`. `backup` replaces the previous snapshot, and `restore` replaces the current state from that trusted local snapshot.

## Commands

`item NAME PRICE`, `hide NAME`, and `menu`.

## Test

Run `python -m unittest -v`. The test completes a user journey, reopens saved state, damages a temporary state file, restores its backup, and verifies that a rejected command does not change recovered data.

## Limitations

One menu in integer minor units. Hiding preserves the last price. This preview supports one local writer. State and backup files are plaintext. Keep personal data and credentials out of both files.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

