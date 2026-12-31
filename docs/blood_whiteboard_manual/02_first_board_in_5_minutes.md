# Your First Board in 5 Minutes

Follow this walkthrough to start Blood Whiteboard, create a board, draw sticky notes, shapes, and connectors, style them in the Properties panel, and save a portable backup.

## Step 1: Start the Service and Open the Window

Blood Whiteboard runs as two binaries installed in `~/hero/bin`: `hboard` (the background service) and `hboard_ui` (the native desktop window).

```bash
hboard --start     # start the background service under hero_proc
hboard --status    # confirm: "hboard: running, in hero_proc"
hboard_ui          # open the native whiteboard window
```

If you are building from source inside the repository, run `make run` to build and start `hboard`, then `make ui-run` to launch the window.

## Step 2: Create and Name a Board

1. On the **Boards** home screen, click **Blank board** (or any template card such as **Flowchart** or **Brainstorm**).
2. Click the board title in the top-left bar (next to the back arrow), type a name such as `Product Launch Q1`, and press **Enter**.
3. Click the **Star** icon beside the title if you want the board pinned under **Starred** on the home screen.

## Step 3: Add Sticky Notes and Format Text

1. Press **`S`** (or click the **Sticky note** icon in the left toolbar). A 10-color paper swatch bar appears beside the toolbar — click a color if you want something other than classic yellow.
2. Click anywhere on the canvas to place a note and start typing immediately.
3. Sticky notes, shapes, text boxes, and documents all understand **Markdown**:
   - Type `## Launch Goals` for a heading.
   - Type `- Final QA pass` and press **Enter** — the next bullet continues automatically.
   - Type `- [x] Benchmarks` for a task checkbox, or select text and press **`⌘B`** (bold), **`⌘I`** (italic), or **`⌘E`** (inline code).
4. Press **Escape** or **`⌘Enter`** when finished editing.

## Step 4: Draw Shapes and Attach Connectors

1. Press **`R`** for a rectangle or **`O`** for an ellipse — or click **Shapes** in the left toolbar to pick from all 14 shapes (diamond, rounded rectangle, cylinder, cloud, callout, hexagon, star, arrow, and more).
2. Click to place a default-sized shape, or **click and drag** to draw it to exact dimensions. Double-click any shape to add text inside it.
3. To connect two items, choose either method:
   - Press **`L`** (Connector tool) and drag from the first item to the second.
   - Select any item with **`V`**, then drag directly from one of the four **blue anchor dots** around its edges onto another item.
4. Double-click a connector line to add a label (such as `yes` or `no`). Connectors stay attached automatically when you move or resize either item.

## Step 5: Style, Align, and Inspect Properties

Click any item or connector to reveal two styling controls:

- **Floating context bar**: appears right above or below your selection for quick fill color, line color/thickness/dash, text size, bold, alignment, routing (`straight`, `curved`, `elbow`), duplicate, reactions, and delete. When multiple items are selected, alignment and horizontal distribution buttons appear automatically.
- **Properties panel (`⌘I`)**: opens on the right for full control over font size, typeface (`Plain`, `Typewriter`, `Bold`), horizontal and vertical alignment, exact hex colors, opacity, and pixel coordinates.

<!-- mdbooklet:image width="100%" align="center" caption="Selecting an item opens the floating toolbar and the Properties panel (Cmd+I) for typography, fill colors, opacity, and exact placement." -->
![Selected sticky note with Properties panel](./img/04_properties_panel.png)

## Step 6: Navigate, Undo, and Save a Backup

- **Pan**: scroll with a trackpad, hold **Space** and drag, or switch to the Hand tool (**`H`**).
- **Zoom**: pinch on a trackpad, hold **`⌘`** while scrolling, or press **`+`**, **`-`**, **`0`** (100%), **`1`** (fit whole board), or **`2`** (fit selection). Click the **Small map** button in the bottom-right bar to toggle the minimap and jump anywhere on a large board with one click.
- **Undo / Redo**: every action — including multi-item drags, deletes, and connector removals — is a single atomic step. Press **`⌘Z`** to undo and **`⇧⌘Z`** to redo.
- **Save a snapshot or export**: open **Versions** in the top-right bar and click **Save a version** to checkpoint your work, or click **Save as a program** (floppy-disk icon) to write a portable `.hflow` file into `~/Downloads`.
