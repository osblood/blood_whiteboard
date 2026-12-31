# Saving, Exporting, and Loading Boards

Blood Whiteboard gives you two ways to back up, archive, or move a board to another Hero: an executable **hflow program** (recommended for full fidelity) and a lightweight **JSON document**.

## Comparing the Two Formats

<!-- mdbooklet:avoid-break-start -->
| Format | Window Action | RPC Method | Includes Comments, Reactions & Votes? | Needs `hero_reflex` to Load? |
|---|---|---|---|---|
| **hflow program** (`.hflow`) | **Save as a program** (floppy-disk icon) | `board/board_save` | Yes | Yes |
| **JSON snapshot** (`.json`) | **Export to a file** (download icon) | `board/board_export` / `board_import` | No (canvas & background only) | No |
<!-- mdbooklet:avoid-break-end -->

Both actions in `hboard_ui` write a timestamped file directly into `~/Downloads/` (for example `~/Downloads/Product_Launch_Q1-1767000000.hflow`) and display a confirmation toast with the exact path.

## Saving and Loading as an `.hflow` Program

`board_save` exports an entire board as a readable, human-editable `hero_reflex` program. Running that program recreates the board as a brand-new board on this Hero or any other Hero running `blood_whiteboard`.

Use `scripts/load_board.py` to verify and run a saved `.hflow` file:

```bash
# Restore with the original board name (adds a number suffix if already taken)
scripts/load_board.py ~/Downloads/plan-1767000000.hflow

# Restore under a new name
scripts/load_board.py ~/Downloads/plan-1767000000.hflow "Plan B"

# Restore into a specific workspace by sid
scripts/load_board.py ~/Downloads/plan-1767000000.hflow "Plan B" "0002"
```

### How the Generated Program Runs

The generated program calls only methods of the `blood_whiteboard` contract. Before the first step executes, `hero_reflex` validates every call and argument type:

1. Creates the new board with its saved background color, pattern, image, and theme.
2. Inserts all items and connectors in one atomic `canvas_change` call (so no viewer sees a half-loaded board).
3. Restores comments, replies, reactions, and closed votes via `talk/talk_load`.
4. If any step fails, automatically cleans up and removes the partially created board.

Boards with up to 400 rows emit one readable step per row; larger boards batch rows in groups of 100 to keep execution fast.

### What Travels Along vs. What Stays Behind

<!-- mdbooklet:avoid-break-start -->
| Included in `.hflow` Program | Stays Behind |
|---|---|
| All items, connectors, labels, and look settings | Original item creator and creation timestamps |
| Frames, groups, locks, and z-order | Board members, share links, and stars |
| Kanbans, mindmaps, calendars, and Markdown docs | Saved version snapshots |
| Comments, threaded replies, reactions, and authors | Active countdown timer and live presence |
| Closed votes with full ballot counts | Other people's ballots in an open vote |
<!-- mdbooklet:avoid-break-end -->

Authors are matched by their cryptographic identity on the destination Hero; unknown identities are created as lightweight user records automatically. Because `talk/talk_load` writes comments in the name of original authors, only this Hero and its administrators may run it.

## JSON Export and Legacy Board Imports

Click **Export to a file** (or call `board/board_export`) to obtain a portable JSON snapshot of the board's background, items, and connectors. You can import that JSON — as well as legacy exports from `hero_whiteboard` — using `board/board_import`:

- Unknown item kinds from older exports are skipped cleanly instead of failing the import.
- Connectors referencing a missing endpoint are omitted automatically.
- Legacy groups are mapped onto the shared `group` field of their member items.

## Size Limits

To stay within `hero_reflex` execution limits, `board_save` refuses boards larger than **10,000 items and connectors** or generated `.hflow` programs larger than **15 MB**. Embedded data-URI images count toward that limit, so reference large images by URL instead of embedding raw bytes. For very large canvas-only backups, use `board_export` JSON.
