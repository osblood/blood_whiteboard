# Keyboard Shortcuts and CLI Reference

Press **`?`** anywhere on a board to toggle the built-in shortcut cheat sheet inside `hboard_ui`. On Linux and Windows, substitute **`Ctrl`** wherever **`⌘`** is listed below.

## Canvas Tools and Navigation

<!-- mdbooklet:avoid-break-start -->
| Shortcut | Action |
|---|---|
| `V` / `H` | Select tool / Hand (pan) tool |
| `S` or `N` | Sticky note tool |
| `T` | Text tool (or double-click empty canvas) |
| `R` / `O` | Rectangle / Ellipse shape tool |
| `L` or `C` | Connector tool |
| `P` or `D` / `E` | Pen tool / Eraser tool |
| `F` / `M` / `K` / `:` | Frame / Mindmap / Kanban / Emoji picker |
| `Space` (hold) | Temporarily pan the board by dragging |
| Pinch or `⌘` + scroll | Zoom in/out centered on the pointer |
| `+` / `-` / `0` | Zoom in / Zoom out / Reset to 100% |
| `1` / `2` | Fit entire board / Fit current selection |
| `?` | Toggle the in-app Keys panel |
| `Esc` | Close popup/panel, cancel tool, or clear selection |
<!-- mdbooklet:avoid-break-end -->

## Editing, Selection, and Arrangement

<!-- mdbooklet:avoid-break-start -->
| Shortcut | Action |
|---|---|
| `Enter` or `F2` | Edit text of selected item or connector label |
| `⌘I` | Toggle **Properties** panel for selection |
| `⌘Z` / `⇧⌘Z` or `⌘Y` | Undo / Redo |
| `⌘A` | Select all unlocked visible items and connectors |
| `⌘C` / `⌘X` / `⌘V` / `⌘D` | Copy / Cut / Paste / Duplicate selection |
| `⌘G` / `⇧⌘G` | Group / Ungroup selected items |
| `⌘L` | Lock or unlock selected items |
| `⌘]` / `⌘[` | Bring to front / Send to back |
| `←` `↑` `→` `↓` | Nudge selection by 1 px (hold `⇧` for 10 px; pans when nothing is selected) |
| `⌘` while dragging | Temporarily disable smart snapping guides |
| `Backspace` / `Delete` | Delete selected items, connectors, cards, or nodes |
<!-- mdbooklet:avoid-break-end -->

## Mindmap Editing

When a mindmap node is selected, keys switch to fast outline mode:

<!-- mdbooklet:avoid-break-start -->
| Shortcut | Action |
|---|---|
| `Tab` | Add a daughter (child) node |
| `Enter` / `⇧Enter` | Add a peer node below / above |
| `⇧Tab` | Promote node one level outward |
| `←` `↑` `→` `↓` | Jump to nearest node in that direction |
| `⌘↑` / `⌘↓` (or `⌘←` / `⌘→`) | Reorder node before / after its sibling |
| `⌘.` | Fold or unfold child branches |
| Any letter / `Space` | Replace node label / edit existing label |
| `Backspace` | Delete node and its descendants |
<!-- mdbooklet:avoid-break-end -->

## Markdown Text Formatting and Presentation

While editing text in a sticky note, shape, text box, or Document:

<!-- mdbooklet:avoid-break-start -->
| Shortcut | Action |
|---|---|
| `⌘B` / `⌘I` / `⌘⇧X` / `⌘E` | Bold / Italic / Strikethrough / Inline code |
| `⌘⇧H` | Cycle heading level (`#`, `##`, `###`, plain) |
| `⌘⇧8` / `⌘⇧7` / `⌘⇧9` | Bullet list / Numbered list / Task checkboxes |
| `⌘⇧.` / `⌘K` | Blockquote / Insert link |
| `⌘⇧Enter` | Toggle large split-screen editor with live preview |
| `⌘Enter` or `Esc` | Commit changes and exit text editing |
<!-- mdbooklet:avoid-break-end -->

During **Slide Presentation** mode (`Present` button):

- **`→`**, **`↓`**, **`Space`**, **`Enter`**, or **`PageDown`** — next slide.
- **`←`**, **`↑`**, **`Backspace`**, or **`PageUp`** — previous slide.
- **`Esc`** — exit presentation mode.

## CLI Reference for Service and Window

### `hboard` — Service & Lifecycle Commands

```bash
hboard --start             # start the service under hero_proc
hboard --stop              # stop the running service
hboard --restart           # stop and start cleanly
hboard --status            # check running status (exit 0 = running, 3 = stopped)
hboard --health            # query live health metrics from the running service
hboard --logs -n 100 -f    # inspect or tail recent service logs
hboard --info              # print service identity and version (--json supported)
hboard --meta              # dump embedded OSchema & metadata as JSON
hboard --server            # run the server in the foreground (default SQLite DB)
hboard --server NAME FILE  # run an isolated server under custom service name & DB file
```

The default SQLite database lives at `${PATH_VAR:-$HOME/hero/var}/blood_whiteboard/blood_whiteboard.sqlite`, and the service listens on the binary RPC socket at `${PATH_VAR:-$HOME/hero/var}/sockets/local/blood_whiteboard/rpc_bin.sock`.

### `hboard_ui` — Desktop Window Commands

```bash
hboard_ui                          # open window connected to blood_whiteboard
WHITEBOARD_SERVICE=my_wb hboard_ui # connect to a named custom/test hboard server
hboard_ui --debug                  # run headless/debug window controllable via blood_ui MCP
hboard_ui --debug --visible        # run visible window with debug inspection enabled
```
