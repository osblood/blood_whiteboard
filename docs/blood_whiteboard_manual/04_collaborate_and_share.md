# Collaborating and Sharing

Blood Whiteboard is built for live multi-user sessions. Multiple windows connected to the same board see each other's cursors, selections, edits, comments, reactions, votes, and countdown timer in real time.

## Live Presence, Comments, Reactions, and Timer

- **Live cursors and selections**: teammates currently on the board appear as avatars in the top-right bar and colored name-tagged cursors on the canvas, with colored outlines around items they have selected.
- **Pinned comments**: click the **Comment** tool in the left toolbar, then click anywhere on the canvas or directly on an item to place an orange comment pin. Type your note in the **Comments** panel and press **Enter**. Click **Show where** (map-pin icon) to jump the camera straight to any comment, **Mark as done** (check icon) to resolve a thread, or the trash icon to remove it.
- **Emoji reactions**: select any item and click the heart icon in its floating bar to toggle a quick emoji reaction badge below the item.
- **Countdown timer**: click the **Timer** icon in the top-right bar and choose **1 min**, **3 min**, **5 min**, or **10 min**. Everyone on the board sees the same synchronized countdown, which turns red during the final 10 seconds.

<!-- mdbooklet:image width="100%" align="center" caption="The Comments panel with active and resolved threads, an orange comment pin anchored to a sticky note, and a live 5-minute countdown timer in the top-right bar." -->
![Comments panel and live timer](./img/07_collaboration_comments.png)

## Secret-Ballot Voting

Run quick prioritization sessions directly on the canvas without groupthink:

1. Click the **Vote** icon (thumbs-up) in the top-right bar and click **Start a vote**. Every participant receives 5 votes.
2. Select any item and click **Vote for this** in its floating bar.
3. While a vote is open, **each person sees only their own ballots** so early votes never bias the room.
4. Click **Vote** → **Close the vote and count** to reveal all vote badges on the canvas simultaneously. Starting a new vote automatically closes the previous one.

## Roles and Share Links

This Hero and its administrators can manage all workspaces, boards, members, and share links. Everyone else receives access through an explicit board role:

<!-- mdbooklet:avoid-break-start -->
| Role | View & Versions | Comment, React & Vote | Edit Canvas & Timer | Admin & Links |
|---|---|---|---|---|
| **Viewer** | Yes | No | No | No |
| **Commenter** | Yes | Yes | No | No |
| **Editor** | Yes | Yes | Yes | No |
| **Hero / Admin** | Yes | Yes | Yes | Yes |
<!-- mdbooklet:avoid-break-end -->

To invite collaborators from the window, click **Share** in the top-right bar and choose **Can view**, **Can comment**, or **Can edit**. The service generates a unique share token immediately.

<!-- mdbooklet:image width="100%" align="center" caption="The Share panel creates role-scoped invite tokens (Can view, Can comment, Can edit) and lets you revoke any link with one click." -->
![Share panel with role links](./img/08_share_panel.png)

### How Share Links Work

- Anyone with a valid identity who opens a link becomes a member of the board with that link's role.
- Opening a lower-privilege link never downgrades an existing member's role.
- Removing a link stops new people from joining, while existing members remain until you also remove them with `member_remove`.
- Anonymous callers without an identity cannot open share links, preventing multiple strangers from colliding as a single member.
- Via the RPC API (`share/link_make`), links can also require a **password** (stored only as an Argon2id hash and never returned by any method) and an **expiration timestamp**.
- For non-members, a board behaves as if it does not exist (returning *not found* rather than confirming its presence).

## Version History

Open **Versions** (clock-history icon in the top-right bar) at any time before major changes:

1. Click **Save a version** to capture a named snapshot of every item and connector on the board.
2. To roll back, click **Bring back** beside any saved version.
3. Restoring is always non-destructive: **the server automatically saves the current board state as a new version first**, so you can safely jump forward again if you change your mind.
