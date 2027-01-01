# Welcome to Blood Whiteboard

Blood Whiteboard is a native, GPU-accelerated collaborative canvas written in Blood. It pairs a persistent local service (`hboard`) with a fast desktop window (`hboard_ui`) so teams can brainstorm on sticky notes, map workflows with shapes and connectors, organize work on Kanban boards and mindmaps, write rich Markdown documents, and collaborate live with comments, votes, timers, and version history.

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hboard` is one of them.

<!-- mdbooklet:image width="100%" align="center" caption="The Blood Whiteboard home screen with starter templates, recent board previews, search, and Light/Dark theme switch." -->
![Blood Whiteboard home screen](./img/01_home_light.png)

## What You Can Build

Every board is an infinite canvas backed by SQLite transactions on `hboard`. The window stores no local state of its own: every edit is saved atomically to the service and streamed in real time to anyone else viewing the board.

```mindmap
# Blood Whiteboard
- Canvas Items
  - Sticky notes & text
  - 14 shapes & connectors
  - Freehand pen & highlighter
  - Frames & slide decks
- Structured Tools
  - Kanban boards
  - Keyboard-first mindmaps
  - Month / week / day calendars
  - Split-screen Markdown docs
- Collaboration
  - Live cursors & selections
  - Pinned comments & reactions
  - Secret-ballot voting & timer
  - Role-based share links
- Portability
  - Version snapshots & restore
  - Executable .hflow programs
  - Portable JSON export & import
```

## Twelve Item Types and Six Templates

You can place twelve kinds of items on any board and link them with smart connectors that stay attached as you move or resize objects.

| Item Type | Best Used For | Key Features |
|---|---|---|
| Sticky note | Brainstorming, clusters, checklists | 10 paper colors, Markdown text, auto-square sizing |
| Text | Headings, labels, callouts | Left/center/right alignment, Markdown formatting |
| Shape | Flowcharts, diagrams, architectures | 14 shapes (rectangle, rounded, ellipse, diamond, cylinder, cloud, star, and more) |
| Connector | Arrows, dependencies, decision paths | Straight, curved, or elbow routing; 5 end caps; labels |
| Pen & Highlighter | Freehand sketching and annotations | 10 ink colors, pressure-clean stroke thinning, eraser |
| Frame | Grouping sections and slide decks | Automatically adopts items dropped inside; presentable as slides |
| Kanban | Sprint boards and task tracking | Drag cards across columns, WIP limits, tags, deadlines, Markdown notes |
| Mindmap | Outlining ideas and hierarchies | Fast keyboard tree editing, folding branches, right or downward layout |
| Calendar | Schedules and milestones | Month, week, or day views; optional week numbers and weekend hiding |
| Document | Long-form specs and meeting notes | Full Markdown rendering with split-screen live preview editor |
| Emoji | Quick visual markers and status | Picker palette (`:`) and canvas placement |
| Image / Webpage | Reference links and media slots | URL references with position, size, and frame grouping |

When creating a new board from the home screen, choose from six built-in templates:

- **Blank board** — empty infinite canvas for anything.
- **Brainstorm** — three framed columns (*Ideas*, *Worth a try*, *Next steps*) pre-loaded with sticky notes.
- **Retrospective** — three framed columns (*Went well*, *Could be better*, *We will do*).
- **Kanban** — ready-to-use three-column board (*To do*, *Doing*, *Done*).
- **Mindmap** — starter central idea with two colorful branches.
- **Flowchart** — decision loop with ellipses, rectangles, a diamond, and labeled arrows.

## Light and Dark Themes

Each person chooses their own Light or Dark theme from the home sidebar or the board **Settings** menu without changing what teammates see. Board owners can also pick a shared canvas theme (`own`, `light`, `dark`, `ocean`, `warm`, or `minimal`) and toggle the background between dots, grid, lines, or plain.

<!-- mdbooklet:image width="100%" align="center" caption="A product launch board in Light mode with sticky notes, flowchart shapes, labeled connectors, and the bottom-right minimap." -->
![Product launch board in Light mode](./img/02_canvas_light.png)

<!-- mdbooklet:image width="100%" align="center" caption="The same board in Dark mode — crisp contrast on dark paper while preserving sticky note and shape colors." -->
![Product launch board in Dark mode](./img/03_canvas_dark.png)
