#!/usr/bin/env python3
"""The main work in the window, on the real whiteboard service of this Hero, in windows that are not on the screen.

    window_test.py PROGRAM [FOLDER]     FOLDER: where pictures go. ONLY=draw or ONLY=plan: one half

Two windows work side by side, each on boards of its own whose names start with test_; both take them away again.
"""
import os, re, sys, threading, time, traceback

LIB = os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")
sys.path.insert(0, f"{LIB}/testing")
from blood_ui import Ui


class Window:
    def __init__(self, ui, name, pictures): self.ui, self.name, self.pictures, self.n = ui, name, pictures, 0

    def all(self): return self.ui("ui_elements")

    def find(self, label, role="button"):
        all, name = self.all(), re.escape(label)
        hits = re.findall(rf'^(\w+)\s+{role} "{name}"', all, re.M) or re.findall(rf'^(\w+)\s+{role} "{name}', all, re.M)
        assert hits, f"no {role} {label!r} in\n{self.all()}"
        return hits[0]

    def click(self, label, role="button"): self.ui("ui_click", on=self.find(label, role))
    def at(self, x, y, **more): self.ui("ui_click", x=x, y=y, **more)
    def drag(self, x, y, to_x, to_y): self.ui("ui_drag", x=x, y=y, to_x=to_x, to_y=to_y)
    def key(self, *keys): self.ui("ui_key", keys=list(keys))
    def type(self, text): self.ui("ui_type", text=text)

    def items(self): return [l.split('= "', 1)[1].split('" [')[0] for l in self.all().split("\n") if "[read_only]" in l and '= "' in l]

    def until(self, what, ok):
        """What others do and the service sends comes a moment later."""
        for _ in range(40):
            if ok(): return
            time.sleep(0.1)
        raise AssertionError(f"{what}: {self.items()}\n{self.all()}")

    def sees(self, text): self.until(f"{text!r} is not there", lambda: text in self.all())
    def lacks(self, text): self.until(f"{text!r} is still there", lambda: text not in self.all())
    def has(self, item): self.until(f"no {item!r}", lambda: item in self.items())

    def picture(self, name):
        self.n += 1
        if self.pictures: open(f"{self.pictures}/{self.name}_{self.n:02}_{name}.png", "wb").write(self.ui.picture("ui_screenshot"))

    def place(self, label):
        m = re.search(rf'button "{re.escape(label)}.*?  at (-?\d+),(-?\d+)', self.all())
        assert m, f"no {label!r} in\n{self.all()}"
        return int(m.group(1)), int(m.group(2))

    def scroll(self, dy, *mods): self.ui("ui_scroll", x=640, y=600, dy=dy, **({"mods": "+".join(mods)} if mods else {}))
    def zoom(self): return int(re.search(r'text "(\d+)%"', self.all()).group(1))

    def start(self, template, board):
        self.click(f"{template} ")
        old = re.search(r'button "(?!Share)([^"]+)"  at 56,17', self.all()).group(1)
        self.click(old)
        self.key("cmd+a")
        self.type(board)
        self.key("Enter")
        self.sees(f'button "{board}"')

    def clean(self, boards):
        """Takes the boards of this test away, wherever the window is."""
        for _ in range(3):
            if "All boards" in self.all(): self.click("All boards")
            elif "Stop presenting" in self.all(): self.click("Stop presenting")
        self.click("Recent")
        for b in boards:
            if f'"Trash {b}"' in self.all(): self.click(f"Trash {b}")
        self.click("Trash")
        for b in boards:
            if f'"Delete {b} for good"' in self.all():
                self.click(f"Delete {b} for good")
                self.click("Delete", "button")
                self.lacks(f'"Restore {b}"')


def draw(w, me):
    """Notes, shapes, lines, the pen, undo, comments, versions, votes."""
    w.start("Blank board", me)
    w.key("s"); w.at(400, 300); w.type("Hello board"); w.picture("typing"); w.key("Escape")
    w.has("sticky: Hello board")
    w.key("Enter"); w.key("cmd+a"); w.key("cmd+b"); w.picture("styles"); w.key("Escape")
    w.has("sticky: **Hello board**"); w.key("cmd+z"); w.has("sticky: Hello board")
    w.key("Escape"); w.key("r"); w.drag(700, 250, 900, 380); w.type("A box"); w.key("Escape")
    w.has("shape: A box")
    w.key("cmd+z"); w.has("shape: ")
    w.key("cmd+shift+z"); w.has("shape: A box")
    w.key("l"); w.drag(450, 300, 800, 300); w.picture("line")
    w.key("Escape"); w.key("p"); w.drag(400, 550, 700, 600); w.has("drawing: ")
    w.key("v"); w.at(550, 575); w.key("Backspace")
    w.until("the drawing stays", lambda: "drawing: " not in w.items())
    w.at(400, 300); w.key("cmd+d")
    w.until("no copy", lambda: w.items().count("sticky: Hello board") >= 2)
    w.key("cmd+a"); w.picture("selected"); w.key("Escape")
    w.click("Comments"); w.click("Say something", "text field"); w.type("Nice work, keep on"); time.sleep(0.8); w.key("Enter")
    w.sees('text "Nice work, keep on"'); w.picture("comment"); w.click("Mark as done"); w.sees('"Done"')
    w.click("Versions"); w.click("Save a version"); w.sees("Bring back"); w.picture("versions")
    w.key("Escape"); w.key("cmd+a"); w.key("Backspace")
    w.until("the board is not empty", lambda: not any(i.startswith("sticky") for i in w.items()))
    w.click("Versions"); w.click("Bring back"); w.has("sticky: Hello board")
    w.click("Share"); w.click("Can comment"); w.sees("Take the link away"); w.picture("share"); w.click("Take the link away"); w.lacks("Take the link away")
    w.click("Close the panel")
    w.click("Vote"); w.click("Start a vote"); w.at(800, 315); w.click("Vote for this"); w.picture("vote")
    w.click("Vote"); w.click("Close the vote")
    w.key("Escape"); w.click("Document"); w.at(1000, 560); w.sees("Preview: ")
    w.key("cmd+a"); w.type("# Plan for the week"); w.key("Enter", "Enter"); w.type("Some **bold**, *soft*, ~~old~~ and `code`, [a link](https://example.org)."); w.key("Enter", "Enter")
    w.type("- [x] made"); w.key("Enter"); w.type("to do"); w.key("Enter", "Enter", "Enter"); w.type("| Who | What |"); w.key("Enter"); w.type("|---|---|"); w.key("Enter"); w.type("| Ann | Draws |")
    w.sees("Preview: Plan for the week"); w.picture("large"); w.click("Done"); w.lacks("Preview: ")
    w.until("the list did not go on", lambda: "- [ ] to do" in w.all()); w.picture("document"); w.key("Escape", "Escape")
    w.click("Settings"); w.picture("settings"); w.key("Escape")
    w.click("Timer"); w.click("3 min"); w.sees('text "2:5'); w.click("Timer"); w.click("Stop the timer")


def plan(w, me):
    """Templates, kanban, mindmap, calendar, slides, star, copy, trash."""
    w.start("Kanban", me)
    w.at(268, 226); w.type("Write the docs"); w.key("Enter")
    w.has("kanban: Work; To do: Write the docs; Doing: ; Done: ")
    w.drag(350, 232, 640, 300)
    w.has("kanban: Work; To do: ; Doing: Write the docs; Done: "); w.picture("kanban")
    w.click("All boards"); w.sees(f'"Open {me}"')
    w.start("Mindmap", me + "_mind")
    w.at(742, 383); w.key("Tab"); w.type("A deeper thought"); w.key("Enter")
    w.until("no thought", lambda: any("A deeper thought" in i for i in w.items())); w.picture("mindmap")
    w.key("Enter"); w.type("A peer"); w.key("Enter")
    w.until("no peer", lambda: any("A deeper thought, A peer" in i for i in w.items())); w.picture("mind_keys")
    x, y = w.place("Daughter  ")
    w.scroll(60); assert w.place("Daughter  ") == (x, y - 60), "the board does not go with the scroll"
    w.scroll(-60); assert w.place("Daughter  ") == (x, y)
    z = w.zoom(); w.scroll(-20, "cmd"); assert w.zoom() > z, "up with the command key is not larger"
    w.scroll(20, "cmd"); assert w.zoom() == z
    w.key("Up"); w.type("Deep"); w.key("Enter"); w.until("not renamed", lambda: any("Deep, A peer" in i for i in w.items()))
    w.click("Daughter  "); w.type("By hand"); w.key("Tab"); w.type("Under it"); w.key("Enter")
    w.until("no daughters", lambda: any("By hand, Under it" in i for i in w.items()))
    w.key("shift+Tab"); w.key("Backspace"); w.until("still there", lambda: not any("Under it" in i for i in w.items()))
    w.click("All boards"); w.start("Brainstorm", me + "_ideas")
    w.click("Present"); w.sees("1 of 3"); w.key("Right"); w.sees("2 of 3"); w.picture("slide"); w.key("Escape"); w.lacks("of 3")
    w.click("All boards"); w.start("Blank board", me + "_dates")
    w.click("Calendar"); w.at(640, 400); w.until("no calendar", lambda: any(i.startswith("calendar") for i in w.items())); w.picture("calendar")
    w.key("Escape"); w.click("All boards")
    w.click(f"Star {me}"); w.click("Starred"); w.sees(f'"Open {me}"'); w.click("Recent")
    w.click("Find a board", "text field"); w.type(me + "_ideas"); w.sees(f'"Open {me}_ideas"'); w.lacks(f'"Open {me}_mind"')
    w.key("cmd+a"); w.key("Backspace"); w.sees(f'"Open {me}_mind"')
    w.click(f"Trash {me}_mind"); w.lacks(f'"Open {me}_mind"'); w.click("Trash"); w.click(f"Restore {me}_mind"); w.click("Recent"); w.sees(f'"Open {me}_mind"')
    w.click("Dark"); w.picture("dark"); w.click("Light")


def run(work, program, pictures, failed):
    me = f"test_{work.__name__}_{os.getpid()}"
    boards = [me, me + "_mind", me + "_ideas", me + "_dates"]
    began = time.time()
    with Ui() as ui:
        w = Window(ui, work.__name__, pictures)
        try:
            ui("ui_start", window=f"test_whiteboard_{work.__name__}", command=[os.path.abspath(program)])
            try: work(w, me)
            except Exception:
                w.picture("failed")
                raise
            finally: w.clean(boards)
            print(f"{work.__name__}: ok, {time.time() - began:.0f} s", flush=True)
        except Exception: failed.append(f"{work.__name__}: {traceback.format_exc()}")
        finally:
            try: ui("ui_stop", window=f"test_whiteboard_{work.__name__}")
            except Exception as e: failed.append(f"{work.__name__}: not stopped: {e}")


if __name__ == "__main__":
    failed = []
    both = [threading.Thread(target=run, args=(f, sys.argv[1], (sys.argv[2:] or [None])[0], failed)) for f in (draw, plan) if f.__name__ in (os.environ.get("ONLY") or "draw plan")]
    for t in both: t.start()
    for t in both: t.join()
    if failed: sys.exit("\n".join(failed))
    print("all good")
