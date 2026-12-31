# Troubleshooting and FAQ

Most issues with Blood Whiteboard come down to the background service not running, trackpad vs. mouse scroll preferences, or permissions on a shared board.

## "The whiteboard does not answer"

When `hboard_ui` cannot reach the `blood_whiteboard` service socket, it displays an offline card with a **Try again** button.

1. Check whether the service is running:

   ```bash
   hboard --status
   ```

2. If it is stopped, start or restart it and click **Try again** in the window:

   ```bash
   hboard --restart
   hboard --health
   ```

3. If it still does not respond, inspect the most recent logs:

   ```bash
   hboard --logs -n 80
   ```

4. If you set `WHITEBOARD_SERVICE` in your shell environment, make sure a matching server is actually running under that name (or unset `WHITEBOARD_SERVICE` to use the default `blood_whiteboard`).

## Scrolling or Zooming Feels Backwards

Blood Whiteboard defaults to trackpad-friendly scrolling (two-finger scroll pans; pinch or `⌘` + scroll zooms). If you use a traditional scroll-wheel mouse:

1. Click the **Settings** gear icon (bottom-left on the Home screen, or bottom-right on any board).
2. Enable **Scrolling zooms** so the mouse wheel zooms directly (hold `⇧` to pan instead).
3. Toggle **Reverse the scroll direction** if panning moves opposite to your preference.

These preferences are saved per user on the server and never affect other people on the same board.

## "This board is no longer there" or Missing Items

- **Board disappeared while open**: either the board was moved to Trash by an admin or your membership was removed. On the Home screen, open **Trash** and click **Restore** to recover a trashed board (only **Delete for good** removes it permanently).
- **Accidental canvas deletion**: press **`⌘Z`** right away, or open **Versions** in the top-right bar and click **Bring back** on a previous snapshot. Because deletions are soft-deleted on the server, undo brings back the exact same item along with its attached connectors and comment threads.
- **Cannot open a shared board**: remember that for non-members the service returns *not found*. Ask the board owner for a share link token (`Share` panel) and ensure your session carries a valid user identity.

## Loading an `.hflow` Board Fails

`scripts/load_board.py` delegates validation and execution to `hero_reflex` via `hero_router`.

- Verify that `hero_reflex` and `hero_router` are running.
- Check the error message printed by `load_board.py`: `hero_reflex` reports the exact line number if a hand-edited `.hflow` file has a syntax or type mistake.
- If `board_save` refuses to export a huge board, check whether it exceeds the **10,000 items/connectors** or **15 MB** limit (replace embedded base64 data-URI images with image URLs, or use **Export to a file** JSON).

## Running an Isolated Sandbox Board

To experiment, run demos, or test scripts without touching your real boards, launch a temporary server against a separate SQLite file:

```bash
hboard --server sandbox_wb /tmp/sandbox_wb.sqlite &
WHITEBOARD_SERVICE=sandbox_wb hboard_ui
```

When done, stop the temporary `hboard` process and delete `/tmp/sandbox_wb.sqlite`.

## Current Known Window Notes

- **Images**: image items currently render as styled placeholders in the desktop window until image loading is wired into the native run loop.
- **Typefaces**: *Italic* renders in a lighter weight; `serif` and `hand` font settings currently display using the standard UI typeface.
- **File import in UI**: exporting to `.hflow` and `.json` is available in the window toolbar; importing an existing file uses `scripts/load_board.py` (for `.hflow`) or the `board/board_import` RPC method (for `.json`).
- **Simultaneous edits inside structured widgets**: the desktop window writes whole Kanban, Mindmap, or Calendar structures on edit, so simultaneous edits to the same widget resolve last-write-wins (API callers can avoid this using the fine-grained `card_put`, `column_put`, `node_put`, and `event_put` RPC methods).
