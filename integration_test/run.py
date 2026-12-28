"""One board by many people at once, its live events, and a server that is killed while it writes. See README.md."""
import contextlib, pathlib, shutil, sqlite3, subprocess, sys, threading, time

REPO = pathlib.Path(__file__).resolve().parent.parent
VAR = pathlib.Path.home() / "hero/var"
NAME = "test_blood_whiteboard"
DATA = VAR / NAME
FILE = DATA / "integration.sqlite"
SOCKET = VAR / "sockets/local" / NAME / "rpc_bin.sock"
SERVER = f"{REPO}/target/blood_whiteboard --server {NAME} {FILE}"


def proc(*args):
    subprocess.run(["hero_proc", "-q", *args], check=True, stdout=subprocess.DEVNULL)


def work(title, what, *more):
    print(title, flush=True)
    start = time.time()
    subprocess.run([REPO / "target/work", what, NAME, *more], check=True, timeout=120)
    print(f"   {round((time.time() - start) * 1000)} ms", flush=True)


def pid():
    return subprocess.run(["pgrep", "-xf", "--", SERVER], capture_output=True, text=True).stdout.strip()


def kill():
    time.sleep(1.5)
    subprocess.run(["pkill", "-9", "-xf", "--", SERVER], check=True)


def steps():
    proc("service", "add", NAME, "--description", "test of blood_whiteboard, taken out after it")
    proc("service", "add-job", NAME, "server", "--exec", f"exec {SERVER}", "--restart", "on-failure", "--restart-delay", "100")
    proc("service", "start", NAME)
    work("1. hero_proc starts the server", "wait")
    work("2. every kind of work, with its live events", "steps")
    work("   and every other method once", "rest")
    work("3. 16 people on one board", "many", "1600")
    work("   a board that has to stay", "stays")
    was = pid()
    proc("service", "restart", NAME)
    for _ in range(100):
        if pid() not in ("", was):
            break
        time.sleep(0.05)
    else:
        raise RuntimeError("the server was not started again")
    work("   the server is started again", "wait")
    work("   and the board is as it was", "stays")
    k = threading.Thread(target=kill)
    k.start()
    work("4. the server is killed while it writes, and hero_proc starts it again", "crash")
    k.join()
    work("5. all boards go for good", "purge")
    print("6. the file", flush=True)
    proc("service", "stop", NAME)
    for _ in range(100):
        if not SOCKET.exists():
            break
        time.sleep(0.05)
    if SOCKET.exists():
        raise RuntimeError("the server did not stop by itself: its socket is still there")
    with contextlib.closing(sqlite3.connect(FILE)) as db:
        said = db.execute("PRAGMA integrity_check").fetchone()[0]
    if said != "ok":
        raise RuntimeError(said)
    print("   the SQLite of C finds it whole")


def clean():
    if subprocess.run(["hero_proc", "service", "status", NAME], capture_output=True).returncode == 0:
        with contextlib.suppress(subprocess.CalledProcessError):
            proc("service", "stop", NAME)
        proc("service", "remove", NAME)
    if DATA.is_dir():
        shutil.rmtree(DATA)


clean()
DATA.mkdir()
try:
    steps()
    print("all good")
except (RuntimeError, OSError, subprocess.SubprocessError) as e:
    sys.exit(f"WRONG: {e}\n" + subprocess.run(["hero_proc", "service", "logs", NAME, "-n", "10"], capture_output=True, text=True).stdout)
finally:
    clean()
