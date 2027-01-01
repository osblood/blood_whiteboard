# Architecture, Atomic Edits, and Live Sync

Blood Whiteboard exposes **62 binary RPC methods** and **12 stored root objects** organized across **7 OSchema domains** (`board`, `canvas`, `talk`, `session`, `share`, `users`, and `system`). Every mutating call executes inside a single SQLite write transaction so observers never see half-applied edits.

```chart
type  = "bar"
title = "Blood Whiteboard RPC Surface by OSchema Domain"
x     = ["board", "canvas", "session", "talk", "share", "users", "system"]

[[series]]
name = "RPC Methods"
data = [17, 11, 10, 9, 7, 5, 3]

[[series]]
name = "Root Objects"
data = [2, 2, 1, 3, 2, 2, 0]
```

## Seven Contract Domains

| Domain | Scope |
|---|---|
| `board` | Workspaces and boards: create, templates, edit background, star, copy, trash, restore, purge, export, import, save as `.hflow` |
| `canvas` | Items and connectors, atomic `canvas_change`, incremental `canvas_since`, and fine-grained Kanban/Mindmap/Calendar mutations |
| `talk` | Threaded comments, reactions, secret-ballot votes, and `talk_load` for `.hflow` restores |
| `session` | Live event stream (`board_watch`), cursor presence, emoji bursts, shared timer, and version snapshots |
| `share` | Board membership roles (`viewer`, `commenter`, `editor`) and password/expiring share links |
| `users` | Caller profile (`me`, `me_edit`), per-user window preferences, and user lookup |
| `system` | Liveness (`ping`), live service stats (`health`), and per-method call/latency counters (`metrics`) |

<!-- mdbooklet:page-break -->

## Atomic Board Mutations

Every canvas edit goes through `canvas/canvas_change`, which executes **restore → add → edit → remove** in one transaction:

<!-- mdbooklet:avoid-break-start -->
```json
{
  "board_sid": "0001",
  "client": "window-1",
  "add_items": [
    {"kind": "sticky", "text": "Ship it", "place": {"x": 0, "y": 0, "width": 200, "height": 200, "rotation": 0}},
    {"kind": "sticky", "text": "Test it", "place": {"x": 300, "y": 0, "width": 200, "height": 200, "rotation": 0}}
  ],
  "add_connectors": [
    {"from": {"item_sid": "new:1"}, "to": {"item_sid": "new:0", "cap": "arrow"}}
  ]
}
```
<!-- mdbooklet:avoid-break-end -->

- **Same-step references**: `new:0`, `new:1`, … refer to newly added items within the same `canvas_change` call so connectors and frame memberships bind atomically.
- **Typed per-kind sids**: an item and a connector can share a numeric sid, so removals and restores use separate lists (`remove_items` / `remove_connectors`, `restore_items` / `restore_connectors`).
- **Cascade and safe undo**: removing an item automatically removes its attached connectors and returns them in `removed_connectors`; passing `removed_items` and `removed_connectors` back as `restore_items` and `restore_connectors` restores the exact rows with their comments intact. Removing a frame leaves the items inside it untouched.
- **Fine-grained widget updates**: while `edit_items` replaces a `kanban`, `mindmap`, or `calendar` payload whole, `kanban_edit`, `mindmap_edit`, `calendar_edit`, `card_put`, `column_put`, `node_put`, `event_put`, and `part_remove` modify a single sub-element concurrently without clobbering teammates' work.

### Styling Fields by Widget

All items share the same `look` struct (`fill`, `stroke`, `stroke_width`, `dash`, `opacity`, `text_color`, `font_size`, `font`, `bold`, `align`, `valign`). For structured items (`kanban`, `mindmap`, `calendar`, `frame`, `webpage`), `font_size` scales all typography uniformly (`16` is default), while specialized visual properties live directly on the typed content:

| Content | Dedicated Styling Fields |
|---|---|
| `kanban` | `compact`, `tinted`, `card_height`; column `color` and `limit`; card `color`, `tags`, `deadline`, `notes` |
| `mindmap` | `direction`, `branches`, `node_width`, `spacing`; node `color`, `notes`, `link` |
| `calendar` | `view`, `sunday_first`, `weekends_hidden`, `week_numbers`; event `color`, `time`, `notes` |
| `connector` | `route`, `bends`, `dash`, `stroke`, `stroke_width`, `font_size`, `text_color` |

Zero (`0`) in `node_width`, `spacing`, `card_height`, or a connector's `font_size` selects the default size.

## Revisions and Real-Time Sync

Each committed mutation increments the board's monotonic `revision` and stamps every touched row with that revision:

1. Call `canvas/canvas_open` to fetch the full board state and starting `revision`.
2. Subscribe to `session/board_watch` for live board events.
3. Whenever a `canvas` event arrives from another `client`, call `canvas/canvas_since` with your last known `revision` to receive only the changed or soft-removed (`removed_at`) rows. After any network drop, calling `canvas_since` catches up completely without reloading the entire board.

<!-- mdbooklet:avoid-break-start -->
| Stream Event | Payload | Client Action |
|---|---|---|
| `canvas` | `{revision, client}` | Fetch delta with `canvas_since` when `client` is not self |
| `talk`, `board` | Empty notification | Re-fetch talk or board metadata |
| `presence` | Active windows list | Render teammate cursors and selections. The list also says who presents; the window does not follow that person yet |
| `timer` | Timer state | Sync countdown clock |
| `burst` | Ephemeral emoji burst | Animate flying emoji (not stored) |
<!-- mdbooklet:avoid-break-end -->

Presence entries expire automatically after **15 seconds** of silence, so active windows call `session/presence_say` more frequently than every 15 seconds.

## Raw OSIS Row Protection

OSchema generates standard row methods (such as `item_set` and `item_list`) for every `[rootobject]`. Write methods on raw rows are refused for all callers with the name of the proper domain method to use instead, ensuring nothing bypasses revision counters or business rules. Raw read methods are restricted to admins, and raw link rows are blocked for everyone so password hashes are never exposed.

## Comparison with Legacy Hero Whiteboard

| `hero_whiteboard` | `blood_whiteboard` | Benefit |
|---|---|---|
| Untyped JSON `data` and `style` blobs | Strongly typed OSchema structs and enums | Invalid fields are rejected at write time, not at paint time |
| Separate RPC call per object | Single atomic `canvas_change` transaction | One-step undo and no half-visible pastes |
| Hard deletes | Soft-delete with full restore | Undo restores the same item sid and its comment threads |
| Relay-style client broadcasts | Server-authoritative revision log + `canvas_since` | Reliable catch-up after reconnects |
| Owner-only access | Role-based members (`viewer`, `commenter`, `editor`) + share links | Safe sharing without handing over ownership |
| Nested recursive mindmap tree | Flat node list with explicit `parent` IDs | Direct O(1) node updates by ID |

The next chapter renders the complete OSchema contract for all seven domains directly from `services/blood_whiteboard/oschemas/`.
