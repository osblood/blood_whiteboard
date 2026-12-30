#!/usr/bin/env python3
"""Makes a whiteboard from the program it was saved as.

    load_board.py FILE.hflow [NAME] [WORKSPACE_SID]

hero_reflex checks the program and runs it. The new board gets NAME, or the name it was saved with, and a number when
that is taken. Nothing stays in hero_reflex: the flow and its run are removed. It prints the sid of the new board.
"""
import http.client, json, pathlib, socket, sys, time

# hero_reflex speaks binary only: hero_router translates.
SOCKET = pathlib.Path.home() / "hero/var/sockets/local/hero_router/rpc.sock"
ENDED = ("succeeded", "failed", "cancelled", "unknown")


class Reflex(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.settimeout(60)
        self.sock.connect(str(SOCKET))


def ask(domain, method, params):
    c = Reflex("local")
    c.request("POST", f"/local/hero_reflex/api/{domain}/rpc", json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}))
    said = json.loads(c.getresponse().read())
    if "error" in said:
        raise RuntimeError(f"{method}: {said['error']}")
    return said["result"]


def check(program):
    r = ask("check", "check_document", {"req": {"format": "hflow", "content": program, "save": False, "store": False}})
    wrong = [d for d in r["diagnostics"] if d["severity"] == "error"]
    if wrong or not r["valid"]:
        raise RuntimeError("hero_reflex refuses it:\n" + "\n".join(f"  line {d['line']}: {d['code']} {d['message'][:300]}" for d in wrong[:8]))


def run(program, inputs):
    """Runs it, and gives the sid of the board it made."""
    flow = ask("define", "flow_import", {"req": {"format": "hflow", "content": program, "overwrite": True, "note": "a whiteboard"}})["flow_sid"]
    try:
        started = ask("run", "run_flow", {"req": {"flow_sid": flow, "inputs": json.dumps(inputs), "label": "make a whiteboard"}})
        if not started["started"]:
            raise RuntimeError(f"not started: {started['errors']}")
        end = time.time() + 50
        while (r := ask("run", "run_get", {"sid": started["run_sid"]}))["status"] not in ENDED and time.time() < end:
            time.sleep(0.2)
        ask("run", "run_remove", {"run_sid": started["run_sid"]})
        if r["status"] != "succeeded":
            raise RuntimeError(f"the run {r['status']} at {r.get('failed_step')}: {r.get('error')}")
        made = json.loads(r["outputs"]["preview"] or "{}").get("board_sid")
        if not made:
            raise RuntimeError("it ran, but made no board: is this a program of board_save?")
        return made
    finally:
        ask("define", "flow_remove", {"flow_sid": flow})


if __name__ == "__main__":
    if not 2 <= len(sys.argv) <= 4 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    inputs = {k: v for k, v in zip(("name", "workspace_sid"), sys.argv[2:]) if v}
    try:
        program = pathlib.Path(sys.argv[1]).read_text()
        check(program)
        print(run(program, inputs))
    except (RuntimeError, OSError) as e:
        sys.exit(str(e))
