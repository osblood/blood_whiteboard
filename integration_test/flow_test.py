#!/usr/bin/env python3
"""A board saved as a program in hflow, and made again by hero_reflex: both boards then save as the same program.

It works on the real blood_whiteboard and the real hero_reflex. The boards, the flow and the runs it makes go at the end.
CHECK_ONLY=1: hero_reflex only checks the programs. First: make build tools run
"""
import os, pathlib, re, subprocess, sys, time

REPO = pathlib.Path(__file__).resolve().parent.parent
SERVICE = "blood_whiteboard"
sys.path.insert(0, str(REPO / "scripts"))
from load_board import check, run


def work(what, more=""):
    done = subprocess.run([REPO / "target/work", what, SERVICE, more], capture_output=True, text=True, timeout=60)
    if done.returncode:
        raise RuntimeError(f"{what}: {done.stderr}")
    return done.stdout


def there_and_back(title, what, more=""):
    print(title, flush=True)
    boards = [work(what, more).strip()]
    try:
        first = work("save", boards[0])
        print(f"   {len(first) // 1000} kB, {first.count(chr(10))} lines", flush=True)
        if keep := os.environ.get("PROGRAMS"):
            pathlib.Path(keep, f"{what}.hflow").write_text(first)
        start = time.time()
        check(first)
        print(f"   checked in {time.time() - start:.1f} s", flush=True)
        if os.environ.get("CHECK_ONLY"):
            return
        start = time.time()
        # The name of the first is taken, so the second gets a number.
        boards.append(run(first, {}))
        print(f"   run in {time.time() - start:.1f} s", flush=True)
        second = work("save", boards[1])
        plain = lambda text: re.sub(r"(test_ (?:full: it.{1,2}s .all. .{1,2} of it|large)) 2|(whiteboard_test_\w+?)_2\b", lambda m: m.group(1) or m.group(2), text)
        if plain(second) != plain(first):
            for a, b in zip(plain(first).split("\n"), plain(second).split("\n")):
                if a != b:
                    raise RuntimeError(f"another board came back:\n  {a[:600]}\n  {b[:600]}")
            raise RuntimeError("another board came back: it has more or fewer lines")
        print("   the same board came back", flush=True)
    finally:
        for sid in boards:
            work("gone", sid)


try:
    there_and_back("1. a board with every kind of thing on it", "full")
    there_and_back("2. a board with 900 notes", "large", "900")
    print("all good")
except (RuntimeError, OSError, subprocess.SubprocessError) as e:
    sys.exit(f"WRONG: {e}")
