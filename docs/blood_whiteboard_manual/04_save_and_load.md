# Save and load

`board_save` gives a whole board as a program in hflow, the language of hero_reflex. Whoever runs that program gets the
board again, as a new one, on this Hero or on another that has `blood_whiteboard`.

The program calls the methods of this contract and nothing else. hero_reflex checks every call before the first one
runs, and one can read and change the program by hand.

```bash
scripts/load_board.py ~/Downloads/plan-1767000000.hflow            # the name it was saved with
scripts/load_board.py ~/Downloads/plan-1767000000.hflow "Plan B"   # another name
```

In the window, *Save as a program* writes the file in Downloads. The program has two inputs: `name`, and
`workspace_sid`, which is empty for the first workspace. A name that is taken gets a number.

## What a program does

1. It makes the board, with its background.
2. It puts all items and connectors on it in one change, so nobody sees half of them.
3. It gives back what was said, with `talk_load`.
4. When a step fails, it takes the new board away again.

Up to 400 items, comments and other rows, each is a step of its own. Above that they stand in lists of 100.

## What goes along

| Goes along | Stays behind |
|---|---|
| items and connectors, with all their settings | who made an item, and when |
| frames, groups, locks and the order | members, links and stars |
| kanbans, mindmaps, calendars and documents | saved versions |
| comments, replies, reactions and their people | the timer, and who is there |
| closed votes with all ballots | of an open vote, the ballots of others |

A person is found again by their identity. On a Hero that does not know it, one is
made. Who has no such identity becomes the one who runs the program. Only this Hero and its admins may call
`talk_load`, as it writes in the name of others.

## Limits

A board of more than 10 000 items and connectors, or a program of more than 15 MB, is refused: hero_reflex takes no more. Images that are
inside the board count, so give large ones as a link. `board_export` and `board_import`
need no hero_reflex and use JSON, but leave out comments, reactions and votes.
