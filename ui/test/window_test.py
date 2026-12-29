#!/usr/bin/env python3
"""The main work in the window, on the real whiteboard service of this Hero, in windows that are not on the screen.

    window_test.py PROGRAM [FOLDER]     FOLDER: where pictures go. ONLY="draw parts": some of it

Six windows work side by side, each on boards of its own whose names start with test_; all of them take them away again.
"""
import glob, os, re, sys, threading, time, traceback

LIB = os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")
sys.path.insert(0, f"{LIB}/testing")
from blood_ui import Refused, Ui

TOMORROW = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 86400))


class Window:
    def __init__(self, ui, name, pictures): self.ui, self.name, self.pictures, self.n = ui, name, pictures, 0

    def all(self): return self.ui("ui_elements")

    def find(self, label, role="button"):
        all, name = self.all(), re.escape(label)
        hits = re.findall(rf'^(\w+)\s+{role} "{name}"', all, re.M) or re.findall(rf'^(\w+)\s+{role} "{name}', all, re.M)
        assert hits, f"no {role} {label!r} in\n{self.all()}"
        return hits[0]

    def click(self, label, role="button"):
        """What stands lower in the panel is scrolled to first."""
        for turn in range(8):
            try: return self.ui("ui_click", on=self.find(label, role))
            except Refused as e:
                if "out of view" not in str(e) or turn == 7: raise
                self.ui("ui_scroll", x=1100, y=420, dy=-4000 if turn == 0 else 330)
    def at(self, x, y, **more): self.ui("ui_click", x=x, y=y, **more)
    def drag(self, x, y, to_x, to_y): self.ui("ui_drag", x=x, y=y, to_x=to_x, to_y=to_y)
    def key(self, *keys): self.ui("ui_key", keys=list(keys))
    def type(self, text): self.ui("ui_type", text=text)

    def fill(self, label, text):
        """Types in a field of the panel, in place of what is there."""
        self.click(label, "text field"); self.key("cmd+a"); self.type(text); self.key("Enter")
    def reads(self, label, text): self.until(f"{label} is not {text!r}", lambda: re.search(rf'text field "{re.escape(label)}[^\n]*?= "{re.escape(text)}"', self.all()) or (text == "" and not re.search(rf'text field "{re.escape(label)}[^\n]*?= "[^"]', self.all())))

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
        for _ in range(4):
            if "Close dialog" in self.all(): self.click("Close dialog")
            elif "All boards" in self.all(): self.click("All boards")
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
    w.click("Settings"); w.picture("settings"); w.key("Escape")
    w.click("Timer"); w.click("3 min"); w.sees('text "2:5'); w.click("Timer"); w.click("Stop the timer")
    w.click("Save as a program"); made = lambda: glob.glob(os.path.expanduser(f"~/Downloads/{me}-*.hflow"))
    w.until("no program in Downloads", lambda: made() and os.path.getsize(made()[0]))
    program = open(made()[0]).read(); [os.remove(f) for f in made()]
    assert program.startswith("# The whiteboard") and "canvas_change" in program and "Hello board" in program, program[:600]


def write(w, me):
    """A document in Markdown in the large editor, and how it looks; a connector and a note, set in the properties."""
    w.start("Blank board", me)
    w.click("Document"); w.at(1000, 560); w.sees("Preview: ")
    w.key("cmd+a"); w.type("# Plan for the week"); w.key("Enter", "Enter"); w.type("Some **bold**, *soft*, ~~old~~ and `code`, [a link](https://example.org)."); w.key("Enter", "Enter")
    w.type("- [x] made"); w.key("Enter"); w.type("to do"); w.key("Enter", "Enter", "Enter"); w.type("| Who | What |"); w.key("Enter"); w.type("|---|---|"); w.key("Enter"); w.type("| Ann | Draws |")
    w.sees("Preview: Plan for the week"); w.picture("large"); w.click("Done"); w.lacks("Preview: ")
    w.until("the list did not go on", lambda: "- [ ] to do" in w.all()); w.picture("document"); w.key("Escape", "Escape")
    w.at(1000, 560); w.click("Properties  ")
    w.fill("Font size", "22"); w.click("Font: Typewriter"); w.click("Side: Middle"); w.click("Background #bcd9ff"); w.picture("document_set")
    w.reads("Font size", "22"); w.reads("Background, as #1a2b3c", "#bcd9ff")
    w.key("cmd+z"); w.reads("Background, as #1a2b3c", "")
    w.click("Close the panel"); w.key("Escape"); w.key("s"); w.at(300, 250); w.type("One"); w.key("Escape", "Escape"); w.key("s"); w.at(300, 560); w.type("Two"); w.key("Escape", "Escape")
    w.key("l"); w.drag(300, 250, 300, 560); w.key("cmd+i")
    w.click("Way: Straight"); w.click("Line: Dashed"); w.click("End: Diamond"); w.fill("Label", "leads to"); w.fill("Font size of the label", "24"); w.fill("Line color, as #1a2b3c", "#ef4444"); w.picture("line_set")
    w.reads("Label", "leads to"); w.reads("Font size of the label", "24"); w.reads("Line color, as #1a2b3c", "#ef4444")
    w.fill("Line color, as #1a2b3c", "red"); w.reads("Line color, as #1a2b3c", "#ef4444")


def parts(w, me):
    """What one can set of a kanban, its columns and its cards."""
    w.start("Kanban", me)
    w.at(268, 226); w.type("Write the docs"); w.key("Enter")
    w.has("kanban: Work; To do: Write the docs; Doing: ; Done: ")
    w.key("cmd+i"); w.sees('text "This card"')
    w.click("Write"); w.sees("Preview: "); w.type("All of **it**, with"); w.key("Enter"); w.type("- pictures"); w.key("cmd+Enter"); w.sees("Notes: All of it, with")
    w.fill("Tags, with a comma between them", "docs, soon, docs"); w.reads("Tags, with a comma between them", "docs, soon")
    w.click("Tomorrow"); w.click("Card color #f97316"); w.picture("card_set")
    w.fill("Deadline, as 2026-12-31", "someday"); w.reads("Deadline, as 2026-12-31", TOMORROW); w.click("To Doing"); w.has("kanban: Work; To do: ; Doing: Write the docs; Done: ")
    w.click("Copy the card"); w.has("kanban: Work; To do: ; Doing: Write the docs, Write the docs; Done: ")
    w.click("Remove the card"); w.has("kanban: Work; To do: ; Doing: Write the docs; Done: "); w.sees("Title of the kanban")
    w.fill("Font size", "22"); w.click("Columns in their own color", "switch"); w.click("Add a column"); w.sees('text "This column"')
    w.fill("Name of the column", "Later"); w.fill("Most cards, 0 is any", "3"); w.click("Column color #ec4899"); w.click("Move the column back")
    w.has("kanban: Work; To do: ; Doing: Write the docs; Later: ; Done: "); w.picture("kanban_set")
    w.click("Remove the column"); w.has("kanban: Work; To do: ; Doing: Write the docs; Done: ")
    w.fill("Title of the kanban", "My work"); w.has("kanban: My work; To do: ; Doing: Write the docs; Done: ")
    w.key("cmd+z"); w.has("kanban: Work; To do: ; Doing: Write the docs; Done: ")


def looks(w, me):
    """What one can set of a mindmap and its nodes."""
    w.start("Mindmap", me)
    w.at(742, 383); w.key("cmd+i"); w.sees('text "This node"')
    w.fill("The thought", "Changed here"); w.until("not renamed", lambda: any("Changed here" in i for i in w.items()))
    w.click("Node color #ec4899"); w.click("Write"); w.type("Why it *matters*"); w.key("cmd+Enter"); w.sees("Notes: Why it matters")
    w.fill("Link of the node", "https://example.org"); w.reads("Link of the node", "https://example.org")
    w.click("Branches: Elbow"); w.click("Width of a node: more"); w.reads("Width of a node", "160"); w.fill("Room between, in %", "150"); w.fill("Font size", "24"); w.picture("mindmap_set")
    w.click("Grows: Down"); w.picture("mindmap_down")


def dates(w, me):
    """What one can set of a calendar and its events."""
    w.start("Blank board", me)
    w.click("Calendar"); w.at(500, 400); w.until("no calendar", lambda: any(i.startswith("calendar") for i in w.items()))
    w.key("cmd+i"); w.click("Event"); w.sees('text "This event"'); w.fill("What happens", "Party"); w.fill("Time, as 09:30; empty is all day", "20:30"); w.click("Event color #22c55e")
    w.until("no party", lambda: any("; Party" in i for i in w.items()))
    w.fill("Time, as 09:30; empty is all day", "late"); w.reads("Time, as 09:30; empty is all day", "20:30")
    w.click("Copy the event"); w.until("no copy", lambda: any("; Party, Party" in i for i in w.items())); w.click("Remove the event"); w.until("still two", lambda: not any("Party, Party" in i for i in w.items()))
    w.click("Without weekends", "switch"); w.click("Numbers of the weeks", "switch"); w.fill("Font size", "18"); w.click("Background #d8f5a2"); w.picture("calendar_set")
    w.click("Shows: Week"); w.picture("calendar_week"); w.click("Shows: Day"); w.click("Today")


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
    both = [threading.Thread(target=run, args=(f, sys.argv[1], (sys.argv[2:] or [None])[0], failed)) for f in (draw, write, parts, looks, dates, plan) if f.__name__ in (os.environ.get("ONLY") or "draw write parts looks dates plan").split()]
    for t in both: t.start()
    for t in both: t.join()
    if failed: sys.exit("\n".join(failed))
    print("all good")
