# The whiteboard window

`whiteboard_app` is the native window on `blood_whiteboard`, written in Blood with BloodHeroUI. It keeps nothing itself: all it shows comes from the service, and all one does goes there.

```sh
make run         # the service, in hero_proc
make app-run     # build the window and open it
make app-test    # the main work, in windows off the screen, on the real service
```

`WHITEBOARD_SERVICE` names another service than `blood_whiteboard`.

## What one can do

- **Boards**: recent, starred, by workspace, search, six templates, copy, trash, restore.
- **On a board**: notes, text, 14 shapes, connectors that stay attached, pen, highlighter, eraser, frames, emoji, mindmap, kanban, calendar, document. Move, resize, turn, align, spread, group, lock, snap, undo, redo.
- **Save**: the board as a program in hflow, or as JSON, in the folder Downloads. `scripts/load_board.py FILE.hflow` makes a board from the program.
- **Moving around**: scroll to move, pinch or ⌘ with scroll to zoom where the pointer is. The settings turn the direction around, or let scrolling zoom.
- **Text is Markdown**, on notes, shapes, texts and documents: titles, lists, tasks, quotes, code, tables, links. A bar and keys for all of it; ⌘⇧↵ opens it large with the preview beside it.
- **A mindmap by keys**: ⇥ a daughter, ↵ a peer, ⇧↵ one above, ⇧⇥ a level out, ⌘↑ ⌘↓ to move, arrows to go around, letters to rename. The selected node shows a plus for each and the keys at the bottom.
- **Properties** (⌘I): how what is selected looks, and all that is in it. Press a card, column, node or event to set that one.

  | Of | What one can set |
  |---|---|
  | every item with words | font size, plain, typewriter or bold, text color; its side and height where it has them |
  | every item | background, line color and width, opacity, place and size, as far as its kind has them |
  | kanban | title, only titles on cards, columns in their own color |
  | column | name, most cards, color, place |
  | card | title, description in Markdown, tags, deadline, color, done, column, place |
  | mindmap | direction, curved, straight or elbow branches, width of a node, room between, fold all |
  | node | text, color, notes in Markdown, link |
  | calendar | title, month, week or day, first day, weekends, numbers of the weeks |
  | event | title, day, time, color, notes in Markdown |
  | connector | way, line, both ends, label with its size and color |
  | frame, web page | title, slide order; name and address |
- **Together**: the pointers and selections of others, comments, reactions, votes, a timer, links to share.
- **Versions**, a small map, slides (each frame is one), export to `~/Downloads`, light and dark.

The `?` at the bottom right lists the keys.

## The files

| File | What is in it |
|---|---|
| `main.blood` | Starts the window, the session with the service, the export |
| `model.blood` | The state and every message |
| `update.blood` | What a message does, and the talk with the service |
| `hand.blood` | Pointer and keys on the board |
| `edit.blood` | One change and its opposite, for undo |
| `geometry.blood`, `parts.blood` | Places, lines, snapping; what is inside a kanban, mindmap or calendar |
| `paint.blood`, `board.blood`, `home.blood`, `look.blood` | What one sees |
| `markdown.blood`, `write.blood` | Markdown read, placed and painted; the fields one types in, settings, help at a mindmap |
| `format.blood`, `change.blood` | the panel of properties: how it looks, and what it does |
| `templates.blood` | What a new board begins with |

## Not there yet

- An image shows as a placeholder: the run loop gives a program no way to load pictures.
- *Italic* shows as a lighter letter; serif and hand show in the normal font.
- There is no import from a file in the window. The service can do it.
- A kanban, mindmap or calendar is written whole: when two people change the same one at the same moment, the last wins.
