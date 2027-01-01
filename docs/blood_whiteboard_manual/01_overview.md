# Welcome to Blood Whiteboard

**Blood Whiteboard is a wall for your ideas, without edges, on which several people work at the same time.** You put notes, drawings and whole tools on it, such as a task board or a calendar. Each step can be undone.

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hboard` is one of them.

## Why we made it

You plan a party, a product or a house with three others. One has the ideas on paper, one has a task list, one keeps the dates. A photo of the paper goes around, and next week nobody knows what still counts.

On one wall you see it all together. But when several people move things at the same time, two problems come: one writes over the other, or somebody sees half of a change. We had a whiteboard already, in which each thing was sent and saved by itself. This one is made so that a step is there as a whole, or not at all.

## What it does

- **Twelve kinds of things**, and lines that connect them: notes, text, shapes, drawings, frames, documents and more.
- **Whole tools as one thing:** a task board where you drag cards, a mind map that you make with the keys, a calendar with your dates.
- **Together:** you see the pointers of the others. There are comments, reactions, votes and a timer.
- **Show it:** each frame is a slide.
- **Go back:** undo for each step, and versions of the whole board.
- **Take it along:** save a board as a file, and load it on another Hero.

You start with an empty board, or with one of six templates. All kinds and templates are in [Your First Board](02_first_board_in_5_minutes.md).

<!-- mdbooklet:image width="100%" align="center" caption="The Blood Whiteboard home screen with starter templates, recent board previews, search, and Light/Dark theme switch." -->
![Blood Whiteboard home screen](./img/01_home_light.png)

<!-- mdbooklet:image width="100%" align="center" caption="A product launch board in Light mode with sticky notes, flowchart shapes, labeled connectors, and the bottom-right minimap." -->
![Product launch board in Light mode](./img/02_canvas_light.png)

<!-- mdbooklet:image width="100%" align="center" caption="The same board in Dark mode — crisp contrast on dark paper while preserving sticky note and shape colors." -->
![Product launch board in Dark mode](./img/03_canvas_dark.png)

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="Each step goes to one service, which keeps it and tells the other windows" -->
![The windows, the service hboard, the router, and where a board is kept](svg/parts.svg)

1. The window `hboard_ui` draws the board. It keeps nothing itself. Each step goes to `hboard`, the service on your Hero.
2. `hboard` asks the router of your Hero who is calling, and looks at the role of that person on this board.
3. It writes the whole step, or nothing. Then the board gets its next number.
4. The other windows hear that there is something new, and ask for what came after the number that they had.
5. All is in one SQLite file on your Hero: boards, comments, roles and versions.

## What makes it different

- **One step is one step.** Paste forty things, and undo takes back the forty. Nobody sees half of it.
- **Two people can move two cards** in the same task board. Nobody writes over the other, because each card is changed by itself.
- **A lost connection repairs itself.** The window knows the last number that it had, such as 214. It asks what came after, and has it all again.
- **A board is a program too.** You can save it as text that anybody can read. When `hero_reflex` runs that text, the board is there again, with its comments. `hero_reflex` is the part of a Hero that runs such lists of steps.
- **Agents use the same calls as the window.** A script can make a board with notes and lines in one call.

Others do other things better. A whiteboard in a web browser opens with one link, on any computer, with nothing to install. This one needs its window.

## How far it is

- **It works,** and it was tested hard: 16 clients did 1600 steps at once on one board, and no step was missing. Then the server was killed while they worked. Each step that had been answered was still there, and none in part. This was on one machine.
- **Pictures do not show yet.** The board keeps the address of an image, and the window shows an empty frame in its place.
- **Share links are half there.** The window makes them, with a role and a way to take them back. It has no field to open one: today that is a call to the service.
- **You cannot load a board file in the window.** A script or a call does it.
- **Not among the tests:** people on different machines on one board.

## Where to go

| You want to | Read |
|---|---|
| make a board now | [Your First Board in 5 Minutes](02_first_board_in_5_minutes.md) |
| use the task board, mind map, calendar and documents | [Kanban, Mindmaps, Calendars, and Markdown](03_structured_tools.md) |
| work with others, and say who may do what | [Collaborating and Sharing](04_collaborate_and_share.md) |
| save a board, or move it to another Hero | [Saving, Exporting, and Loading Boards](05_save_export_and_import.md) |
| find a key or a command | [Shortcuts and CLI](06_shortcuts_and_cli.md) |
| solve a problem | [Troubleshooting](07_troubleshooting.md) |
| know how it stays right, or write a program for it | [Architecture, Atomic Edits, and Live Sync](08_architecture_and_sync.md) |
