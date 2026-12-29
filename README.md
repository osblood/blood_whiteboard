# blood_whiteboard

Whiteboards to work on together, written in the language Blood. It does what hero_whiteboard does, on a contract
of its own that is shorter and says more. It speaks binary RPC only.

```bash
make                  # shows all it can do
make check            # what must be good before a push
make run              # builds it, installs it as blood_whiteboard, and starts it under hero_proc
make build tools test-integration   # a real server, 16 people at once, and a kill -9
```

It needs Blood 0.0.25, and `blood_lib` and `blood_oschema` beside this repo. `make setup` installs what is missing.

| Folder | What it holds |
|---|---|
| `services/blood_whiteboard` | the contract: seven schemas |
| `server` | the program: `<domain>_live.blood` are the methods, `<domain>_rules.blood` what a row must obey |
| [integration_test](integration_test/README.md) | the server under hero_proc |
| [docs](docs/blood_whiteboard_manual/01_what_it_is.md) | the manual |

`server/gen/` and `lib/` are not in Git: `make gen` and `make libs` bring them.

**The window** is in [`desktop/`](desktop/README.md): `make app-run` opens it, `make app-test` tries it.

**Not here yet:** the intents of the methods.
