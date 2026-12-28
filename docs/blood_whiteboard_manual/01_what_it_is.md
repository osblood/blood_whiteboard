# What it is

A board is an endless sheet. On it stand **items**, and **connectors** between them. People work on it at the same
time, talk about it, and go back to how it was.

| Domain | What it is about |
|---|---|
| `board` | workspaces and boards: make, copy, trash, export, import |
| `canvas` | items and connectors, and every change to them |
| `talk` | comments, reactions, votes |
| `session` | live events, who is there, the timer, versions |
| `share` | members of a board, and links |
| `users` | who the caller is |
| `system` | is it well, and what is called how often |

There are twelve kinds of item: sticky, text, shape, document, frame, drawing, image, emoji, kanban, mindmap, calendar
and webpage. All have the same place and look. Five have content of their own, each in a typed field with the name of
its kind.

# What is other than in hero_whiteboard

| There | Here | Why |
|---|---|---|
| `data` and `style` are free JSON | typed fields | a mistake is refused when it is made, not found when it is drawn |
| one call for each object | `canvas_change`: one step, whole or not at all | undo is one step back, and nobody sees half of a paste |
| delete is for good | a removed row can be restored | undo brings back the same item, with its comments |
| a socket passes on what windows say | the server says what was written | a window that missed something asks `canvas_since` |
| only the owner comes in | members with a role: viewer, commenter, editor | one can show a board without giving it away |
| a mindmap is a tree in a tree | a flat list, each node with its parent | a node can be changed by its id |

A file that hero_whiteboard exported can be imported. Kinds that are not known here are left out, and so is a
connector that misses an end. A group becomes the same word in `group` of its members.
