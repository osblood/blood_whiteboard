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
| 2 | every kind of work once | undo brings all back, votes count, a version and a file have all, refusals refuse, and each kind of live event comes |
| 3 | 16 people do 1600 steps on one board | each step has its own revision, none is missing, and `canvas_since` gives exactly what came after |
| 4 | `kill -9` while they work | every answered step is there, and none in part |
| 5 | all boards are purged | no item and no connector is left |
| 6 | the server is stopped | its socket is gone, and the SQLite of C finds the file whole |

It runs as `test_blood_whiteboard`, with its data in `~/hero/var/test_blood_whiteboard/`. Both are taken away at the
end, also after a mistake.

It does not call through hero_router as JSON: only a router that reads the schemas inside a program can do that for a
build that is not committed.
