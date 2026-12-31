# Kanban, Mindmaps, Calendars, and Markdown

Beyond sticky notes and shapes, Blood Whiteboard includes four interactive structured tools that live right alongside your freeform drawings on the same infinite canvas.

## Kanban Boards

Press **`K`** (or start from the **Kanban** template) to place a multi-column task board directly on the canvas.

- **Add and move cards**: click **+ Add card** at the bottom of any column, type a title, and press **Enter**. Drag any card horizontally or vertically to reorder it or move it to another column.
- **Inspect card details**: click a card and press **`⌘I`** to open the **Properties** panel for **This card**. From there you can toggle **Done**, write a rich **Markdown description**, add comma-separated **tags**, pick a **deadline** (`Today`, `Tomorrow`, `In a week`, or any `YYYY-MM-DD` date), choose an accent **card color**, or move/duplicate/remove the card.
- **Configure columns and board layout**: click a column header to set its name, WIP card limit (`0` means unlimited), color, or column order. With the Kanban item itself selected, you can adjust global font size, toggle **compact** mode (titles only), or enable **Columns in their own color**.

<!-- mdbooklet:image width="100%" align="center" caption="A Kanban board with tagged, color-coded cards and the Properties panel open on the selected card." -->
![Kanban board and card properties](./img/05_kanban_board.png)

## Keyboard-First Mindmaps

Press **`M`** (or start from the **Mindmap** template) to map ideas at typing speed without lifting your hands from the keyboard.

- **Instant structure**: select any node and press **`Tab`** to create a daughter node, **`Enter`** to add a peer below, **`⇧Enter`** to add a peer above, or **`⇧Tab`** to promote a node one level outward.
- **Navigate and reorder**: use the **Arrow keys** to move between nodes, **`⌘↑`** / **`⌘↓`** to reorder among siblings, **`⌘.`** to fold or unfold a subtree, and **`Backspace`** to delete a branch.
- **Type to rename**: with any node selected, start typing any letter to replace its label immediately, or press **Space** to edit existing text.
- **Visual helpers**: selecting a node reveals clickable **`+`** handles for adding a daughter or peer, plus a bottom shortcut strip reminding you of the keystrokes. Open **Properties (`⌘I`)** to switch branch style (`Curved`, `Straight`, `Elbow`), change growth direction (`Right` or `Down`), adjust node width and spacing, or attach Markdown notes and a URL link to any node.

<!-- mdbooklet:image width="100%" align="center" caption="A Mindmap on the canvas showing colorful branches, fold handles, and direct node editing." -->
![Mindmap on the canvas](./img/06_mindmap_board.png)

## Markdown Documents and Split-Screen Editor

Every sticky note, text box, shape, and **Document** item renders Markdown natively — including headings, **bold**, *italic*, ~~strikethrough~~, `inline code`, bullet and numbered lists, task checkboxes (`- [x]` / `- [ ]`), blockquotes, tables, and clickable links.

For longer writing, click the **Document** tool in the left toolbar (or select any text-bearing item and press **`⌘⇧Enter`**) to open the **large split-screen editor**:

- Write Markdown on the left with the formatting toolbar or keyboard shortcuts (`⌘B`, `⌘I`, `⌘E`, `⌘⇧H`, `⌘⇧8`/`7`/`9`, `⌘K`).
- Watch the exact rendered typography, checkboxes, and tables update live on the right.
- Press **`⌘Enter`** or click **Done** to commit the text back to the canvas.

<!-- mdbooklet:image width="100%" align="center" caption="The split-screen Markdown editor (Cmd+Shift+Enter) with formatting toolbar, raw Markdown on the left, and live preview on the right." -->
![Split-screen Markdown editor](./img/09_markdown_editor.png)

## Calendars and Slide Presentations

### Calendars

Click **Calendar** in the left toolbar to drop an interactive schedule onto the canvas. Click the arrow buttons on the calendar header to step through dates, or open **Properties (`⌘I`)** to:

- Switch between **Month**, **Week**, and **Day** views.
- Choose Sunday or Monday as the first day of the week, hide weekends, or show ISO week numbers.
- Add, color-code, copy, or remove events with optional `HH:MM` times (leave blank for all-day events) and Markdown notes.

### Frames and Presenting as Slides

Press **`F`** to draw a **Frame** around related items. Items whose center lies inside a frame are automatically adopted and move together with the frame (deleting a frame leaves its contents intact).

Each frame has a slide number in **Properties (`⌘I`)**. Click the **Present** button (play icon in the top-right bar) to enter full-screen slide mode: the canvas dims around each frame in sequence, and you step through slides with **Right / Space / Enter** and **Left / Backspace**, or press **Escape** to exit.
