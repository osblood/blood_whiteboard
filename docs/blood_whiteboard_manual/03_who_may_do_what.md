# Who may do what

This Hero and its admins may do everything. Anyone else needs a role on a board:

| Role | May |
|---|---|
| viewer | see the board, its talk and its versions, and be seen |
| commenter | also comment, react and vote |
| editor | also change what is on it, save and restore versions, and use the timer |

Only this Hero and its admins make, move, trash and purge boards, and manage members and links. For who is no member,
a board does not exist: the answer is *not found*.

## Links

A link has a role, and may have a password and an end. Who opens it becomes a member, and stays one when the link is
removed; take the member out too. A link never takes a role down. A caller without an identity cannot open one, as
all such callers would be one member.

Of a password only the Argon2id hash is stored, and no method gives it.

## Raw rows

`oschema` also makes methods for each stored type, such as `item_set` and `item_list`. The ones that write are refused
for all, with the name of the method to use: they would go around the revision and the rules. Only admins may use the
ones that read, and nobody those of links.

# Votes

While a vote is open, each sees only their own. When it is closed, all see all. A new vote closes the one before.
