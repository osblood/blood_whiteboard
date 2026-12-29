# Change a board

Everything goes through one method. It restores, adds, edits and removes, in this order, in one step.

```json
{"board_sid": "0001", "client": "window-1",
 "add_items": [
   {"kind": "sticky", "text": "Ship it", "place": {"x": 0, "y": 0, "width": 200, "height": 200, "rotation": 0}},
   {"kind": "sticky", "text": "Test it", "place": {"x": 300, "y": 0, "width": 200, "height": 200, "rotation": 0}}],
 "add_connectors": [{"from": {"item_sid": "new:1"}, "to": {"item_sid": "new:0", "cap": "arrow"}}]}
```

Fields that must be there and say nothing here, such as `look` and `z`, are left out of this example.
`new:1` is the second item of this same step. The answer has the rows as they are now, with their sids.

An edit names only what changes. A content, such as `kanban`, is replaced whole; to change one card, use `card_put`,
so two people can each move their own card.

## How it looks

`look` is the same for all kinds. In a kanban, mindmap, calendar, frame and webpage `font_size` makes all words larger
or smaller; 16 is normal. The rest is in the content itself:

| Content | Fields |
|---|---|
| `kanban` | `compact`, `tinted`, `card_height`; a column has `color` and `limit`, a card `color`, `tags`, `deadline`, `notes` |
| `mindmap` | `direction`, `branches`, `node_width`, `spacing`; a node has `color`, `notes`, `link` |
| `calendar` | `view`, `sunday_first`, `weekends_hidden`, `week_numbers`; an event has `color`, `time`, `notes` |
| connector | `route`, `bends`, `dash`, `stroke`, `stroke_width`, `font_size`, `text_color` |

`node_width`, `spacing`, `card_height` and the `font_size` of a connector are 0 for the normal size.

`kanban_edit`, `mindmap_edit` and `calendar_edit` change these settings and leave the cards, nodes and events alone. Use
them, and `card_put`, `column_put`, `node_put` and `event_put`, when others may work in the same item: an `edit_items`
with a whole `kanban` in it replaces what they did.

The ground of the board is in `board_edit`: `background` has a color, a pattern, an image and a theme for everyone.

## Begin with something on it

`templates` lists what a new board can begin with; `board_make` takes the name as `template`.

## While presenting

`presence_say` tells where one looks and, with `slide`, which frame one presents. `burst` lets an emoji fly over the board
of all who watch; it comes as the event `burst` and is not kept.

## A sid is of its kind

An item and a connector can have the same sid. So each list is for one of the two: `remove_items` and
`remove_connectors`, `restore_items` and `restore_connectors`.

## What goes along

- An item that is removed takes its connectors along. They are in `removed_connectors` of the answer.
- A frame that is removed leaves what is in it.
- To undo a removal, give `removed_items` and `removed_connectors` back as `restore_items` and `restore_connectors`.

# Stay up to date

Each step gives the board its next `revision`, and each row it touches gets the same number.

1. `canvas_open` gives all, and the revision.
2. Follow `board_watch`. The event `canvas` says the new revision, and which `client` did it.
3. When it is not your own, ask `canvas_since` with the last revision you know. A row with `removed_at` is gone.

After a broken connection, step 3 is all there is to do.

| Event | What it carries |
|---|---|
| `canvas` | `{revision, client}` |
| `talk`, `board` | nothing: ask again |
| `presence` | all who are there |
| `timer` | the timer |

A window that says nothing for 15 seconds is gone, so call `presence_say` more often than that.
