# Integration test

`target/blood_whiteboard` as a real service under hero_proc. `target/work`, a client in Blood, asks hero_router for a
session and then calls the socket of the service.

```bash
make build tools         # in the root of the repo
integration_test/run.sh  # about 15 seconds
```

| | Step | What must be true |
|---|---|---|
| 1 | hero_proc starts the server | it answers |
| 2 | every kind of work, then every other method | undo brings all back, votes count, a version and a file have all, refusals refuse, and each kind of live event comes; a step with a mistake leaves nothing |
| 3 | 16 people do 1600 steps on one board | each step has its own revision, none is missing, and `canvas_since` gives exactly what came after |
| | the server is started again | another process has the same board, and goes on with the next revision |
| 4 | `kill -9` while they work | every answered step is there, and none in part |
| 5 | all boards are purged | no item and no connector is left |
| 6 | the server is stopped | its socket is gone, and the SQLite of C finds the file whole |

It runs as `test_blood_whiteboard`, with its data in `~/hero/var/test_blood_whiteboard/`. Both are taken away at the
end, also after a mistake.

It does not call through hero_router as JSON: that needs a router that reads the schemas inside a
program, or a build that the build farm knows.

# Save and load

`integration_test/flow_test.py`, about 10 seconds, needs hero_reflex as well. It makes a board with every kind of thing
on it, and one with 900 notes. Each is saved as a program, which hero_reflex checks and runs. The board that comes out
is saved too, and both programs must be the same.

# Unit tests

`make test` runs them, in memory. `server/roles_tests.blood` calls every method as each role. A new method that is not
in its list fails the test. `server/import_tests.blood` has a board as the editor of hero_whiteboard writes it.
