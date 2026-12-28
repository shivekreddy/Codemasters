# ==============================================================================
# Inspect plot, export and manual-case settings (read only)
# ==============================================================================
# Writes one text file with the PowerFactory attribute names and values that
# the toolbox needs and that are not in the scripting reference:
#   1. every object on the plot pages of the cases named below: graphs, axes
#      (ticks, titles), legend, title, constant lines (x and y), data series
#      (curveTableAxis = left or right axis), Calculated Results
#   2. the values of VisXvalue "show" in use, and the long description
#   3. measurement files (ElmFile) and the composite models that use them:
#      frame, slots, slot contents, the settings of the file and the first
#      5 lines of the text file it reads
#   4. the events of each case (how the dip of Additional 1 is made)
#   5. transformer tap and shunt step variables (for the CP tables)
#   6. the Save File command (ComWr): iopt_rd and the other settings
#   7. optional (EXPORT_TEST = True): export one page in several formats, to
#      see which formats PowerFactory writes and whether the page name shows
#      in the picture
#
# Changes nothing in the model. It activates each named study case to read
# it and activates the case that was active before at the end. Only with
# EXPORT_TEST = True does it show one page and write picture files; the
# settings of the Save File command are put back afterwards.
#
# Usage:
#   1. Enter the study case names below (None = skip that one).
#   2. Run it from a ComPython object.
#   3. Send back the text file named at the end of the output window.
# Run it once per model (for example the current project and the project
# behind DNV report 25-1670), with the case names of that model.
# ==============================================================================

import os
import datetime

import powerfactory

# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
# Study case names (loc_name) to inspect. None = skip. Each case is found
# anywhere under Study Cases; when a name is used more than once, the first
# match is taken and the others are listed.
CASES = {
    "Base case":            None,   # e.g. the base case that frt_1 / freq_1 copy
    "FRT case":             None,   # a finished FRT case with its plot pages
    "Frequency step case":  None,   # a finished frequency step case
    "Frequency ramp case":  None,   # a finished frequency ramp case (ramp connected)
    "Additional 1 case":    None,   # finished Additional 1 (5000 ms dip)
    "Additional 2 case":    None,   # finished Additional 2 (slow voltage ramp)
}

# Plot pages to inspect per case. None = all pages of the case.
PAGES = None

# Output text file. None = "inspect_plot_settings_<project>_<time>.txt"
# next to this script.
OUTPUT_FILE = None

# Optional export test: show the first page of EXPORT_CASE and write it in
# each format below, to see which formats work and whether the page name
# appears in the picture. Writes picture files next to the output file.
EXPORT_TEST = False
EXPORT_CASE = "FRT case"          # a key of CASES
EXPORT_FORMATS = ("emf", "wmf", "svg", "pdf", "png")

# Longest value printed per attribute (characters)
MAX_VALUE_CHARS = 300

# How deep to go below a plot page (page > graph > axis / data series > calc)
MAX_DEPTH = 5
# ==============================================================================


class Report:
    """Collects the text output: the full file, plus a short window summary."""

    def __init__(self, app):
        self.app = app
        self.lines = []
        self.described = set()      # classes whose descriptions were printed

    def add(self, text=""):
        self.lines.append(str(text))

    def head(self, text):
        self.add("")
        self.add("=" * 78)
        self.add(text)
        self.add("=" * 78)

    def window(self, text):
        self.app.PrintPlain(str(text))


def short(value):
    """Value as text, objects as '<class> full name', cut to MAX_VALUE_CHARS."""
    if hasattr(value, "GetFullName"):
        try:
            text = f"<{value.GetClassName()}> {value.GetFullName()}"
        except Exception:
            text = "<object>"
    elif isinstance(value, (list, tuple)):
        text = "[" + ", ".join(short(v) for v in value) + "]"
    else:
        text = repr(value)
    return text if len(text) <= MAX_VALUE_CHARS else text[:MAX_VALUE_CHARS] + " ..."


def attr_names(app, cls, namespace="e"):
    """Attribute names of a class in one namespace ('' = all)."""
    try:
        names = app.GetAvailableAttributes(cls, "", 1, namespace)
    except Exception:
        return []
    if isinstance(names, str):
        names = names.splitlines()
    return [str(n).strip() for n in names if str(n).strip()]


def get(obj, name, default=None):
    try:
        return obj.GetAttribute(name)
    except Exception:
        return default


def dump(rep, obj, indent=""):
    """All input attributes of obj, with the short description the first time
    a class is seen."""
    app = rep.app
    try:
        cls = obj.GetClassName()
        full = obj.GetFullName()
    except Exception as exc:
        rep.add(f"{indent}<not readable: {exc}>")
        return
    rep.add(f"{indent}--- {obj.loc_name}   [{cls}]   {full}")
    first = cls not in rep.described
    rep.described.add(cls)
    for name in attr_names(app, cls, "e"):
        try:
            val = short(obj.GetAttribute(name))
        except Exception as exc:
            val = f"<not readable: {exc}>"
        line = f"{indent}  {name:28s} = {val}"
        if first:
            try:
                desc = obj.GetAttributeDescription(name, 1)
            except Exception:
                desc = None
            if desc:
                line += f"   ({desc})"
        rep.add(line)


def walk(rep, obj, depth, found, indent=""):
    """dump obj and its children down to MAX_DEPTH; found collects
    {class: [objects]} for the summaries."""
    dump(rep, obj, indent)
    found.setdefault(obj.GetClassName(), []).append(obj)
    if depth >= MAX_DEPTH:
        return
    try:
        children = obj.GetContents() or []
    except Exception:
        children = []
    for child in children:
        walk(rep, child, depth + 1, found, indent + "    ")


def find_case(app, name, rep):
    study = app.GetProjectFolder("study")
    if study is None:
        rep.add("No Study Cases folder in the active project.")
        return None
    hits = [c for c in (study.GetContents("*.IntCase", 1) or []) if c.loc_name == name]
    if not hits:
        rep.add(f"Study case '{name}' not found.")
        return None
    if len(hits) > 1:
        rep.add(f"Study case '{name}' found {len(hits)} times; using the first:")
        for c in hits:
            rep.add(f"    {c.GetFullName()}")
    return hits[0]


# ------------------------------------------------------------------------------
# Sections
# ------------------------------------------------------------------------------

def inspect_pages(rep, app, found):
    board = app.GetGraphicsBoard()
    if board is None:
        rep.add("No graphics board in this case.")
        return
    pages = board.GetContents("*.GrpPage") or []
    rep.add(f"{len(pages)} plot page(s): " + ", ".join(p.loc_name for p in pages))
    for page in pages:
        if PAGES is not None and page.loc_name not in PAGES:
            continue
        rep.add("")
        rep.add(f"##### Page '{page.loc_name}'")
        walk(rep, page, 0, found)


def inspect_events(rep, case):
    events = [o for o in (case.GetContents("*", 1) or [])
              if o.GetClassName().startswith("Evt")]
    rep.add(f"{len(events)} event(s) in the case")
    for ev in events:
        dump(rep, ev, "  ")


def file_lines(path, n=5):
    """First n lines of a text file, as repr so tabs and decimal signs show."""
    try:
        with open(path, "r", errors="replace") as fh:
            return [repr(fh.readline()) for _ in range(n)]
    except Exception as exc:
        return [f"<cannot read: {exc}>"]


def inspect_files_and_composites(rep, app):
    project = app.GetActiveProject()
    files = project.GetContents("*.ElmFile", 1) or []
    rep.add(f"{len(files)} measurement file(s) (ElmFile) in the project")
    for f in files:
        rep.add("")
        rep.add(f"  outserv = {get(f, 'outserv')}  (0 = in service)")
        dump(rep, f, "  ")
        for name in attr_names(app, "ElmFile", "e"):
            val = get(f, name)
            if isinstance(val, str) and val and os.path.isfile(val):
                rep.add(f"  First 5 lines of {name} = {val}:")
                for line in file_lines(val):
                    rep.add(f"      {line}")

    comps = project.GetContents("*.ElmComp", 1) or []
    file_set = set(id(f) for f in files)
    shown = 0
    for comp in comps:
        slots = get(comp, "pelm") or []
        classes = [s.GetClassName() for s in slots if hasattr(s, "GetClassName")]
        uses_file = any(id(s) in file_set for s in slots) or "ElmFile" in classes
        drives_source = any(c in ("ElmVac", "ElmXnet") for c in classes)
        if not (uses_file or drives_source):
            continue
        shown += 1
        rep.add("")
        rep.add("  Composite model with a measurement file or a voltage source in a slot:")
        rep.add(f"  outserv = {get(comp, 'outserv')}  (0 = in service)")
        dump(rep, comp, "  ")
        rep.add("  Slot contents (pelm):")
        for i, s in enumerate(slots):
            rep.add(f"      slot {i}: {short(s)}")
        frame = get(comp, "typ_id")
        if frame is not None:
            rep.add("  Frame:")
            dump(rep, frame, "    ")
            for child in frame.GetContents() or []:
                dump(rep, child, "      ")
    rep.add("")
    rep.add(f"{len(comps)} composite model(s) in the project; {shown} shown above "
            f"(those with a measurement file or a voltage source in a slot)")


def inspect_taps(rep, app):
    for cls, words in (("ElmTr2", ("tap",)), ("ElmTr3", ("tap",)),
                       ("ElmShnt", ("step", "ncapa", "nshnt"))):
        objs = app.GetCalcRelevantObjects(f"*.{cls}") or []
        rep.add(f"{cls}: {len(objs)} in the active grids")
        if not objs:
            continue
        names = [n for n in attr_names(app, cls, "")
                 if any(w in n.lower() for w in words)]
        rep.add(f"  attributes containing {words}:")
        for n in names:
            try:
                desc = app.GetAttributeDescription(cls, n, 1)
            except Exception:
                desc = None
            rep.add(f"    {n:28s} {desc or ''}")
        for o in objs[:10]:
            vals = ", ".join(f"{n} = {short(get(o, n))}" for n in names
                             if ":" not in n)
            rep.add(f"  {o.loc_name}: {vals}")


def inspect_comwr(rep, app, case):
    cmds = case.GetContents("*.ComWr") or []
    if not cmds:
        rep.add("No Save File command (ComWr) in this case yet; descriptions only:")
        for n in ("iopt_rd", "iopt_savas", "f"):
            try:
                rep.add(f"  {n}: {app.GetAttributeDescription('ComWr', n, 0)}")
            except Exception as exc:
                rep.add(f"  {n}: <{exc}>")
        return
    for c in cmds:
        dump(rep, c, "  ")
        try:
            rep.add(f"  iopt_rd long description: {c.GetAttributeDescription('iopt_rd', 0)}")
        except Exception:
            pass


def export_test(rep, app, case, out_dir):
    board = app.GetGraphicsBoard()
    pages = board.GetContents("*.GrpPage") if board else []
    if not pages:
        rep.add("No page to export.")
        return
    page = pages[0]
    cmds = case.GetContents("*.ComWr") or []
    if not cmds:
        rep.add("No ComWr in the case: export test skipped, so that nothing is "
                "created. Export one page by hand once, then run this again.")
        return
    cw = cmds[0]
    saved = {n: get(cw, n) for n in ("iopt_rd", "iopt_savas", "f")}
    board.Show(page)
    try:
        for fmt in EXPORT_FORMATS:
            path = os.path.join(out_dir, f"export_test_{page.loc_name}.{fmt}")
            if os.path.isfile(path):
                os.remove(path)
            try:
                cw.iopt_rd = fmt
                cw.iopt_savas = 0
                cw.f = path
                err = cw.Execute()
                ok = os.path.isfile(path)
                rep.add(f"  {fmt:4s}: Execute() = {err}, file written = {ok}"
                        + (f", {os.path.getsize(path)} bytes" if ok else ""))
            except Exception as exc:
                rep.add(f"  {fmt:4s}: failed: {exc}")
    finally:
        for n, v in saved.items():
            try:
                setattr(cw, n, v)
            except Exception:
                pass
    rep.add(f"  Page '{page.loc_name}' written to {out_dir}. Please look at the files: "
            f"does the page name '{page.loc_name}' show in the picture?")


def summaries(rep, app, found):
    rep.head("SUMMARY: classes found below the plot pages")
    for cls in sorted(found):
        rep.add(f"  {cls:20s} {len(found[cls])}")

    rep.head("SUMMARY: constant lines (classes starting with 'Vis')")
    for cls in sorted(c for c in found if c.startswith("Vis")):
        for o in found[cls]:
            vals = ", ".join(f"{n} = {short(get(o, n))}" for n in
                             ("value", "cConst", "show", "style", "color", "width")
                             if get(o, n) is not None)
            rep.add(f"  [{cls}] {o.GetParent().loc_name} / {o.loc_name}: {vals}")
    try:
        rep.add("")
        rep.add("  VisXvalue 'show' long description: "
                f"{app.GetAttributeDescription('VisXvalue', 'show', 0)}")
    except Exception as exc:
        rep.add(f"  VisXvalue 'show' description: <{exc}>")
    shows = {}
    for o in found.get("VisXvalue", []):
        shows.setdefault(get(o, "show"), 0)
        shows[get(o, "show")] += 1
    rep.add(f"  'show' values in use: {shows}  (please write next to each value what "
            f"the marker shows in PowerFactory)")

    rep.head("SUMMARY: y-axis assignment of the curves (curveTableAxis)")
    for o in found.get("PltDataseries", []):
        rep.add(f"  {o.GetParent().loc_name}: curveTableAxis = {short(get(o, 'curveTableAxis'))}")

    rep.head("SUMMARY: axis attributes about ticks, titles and labels")
    words = ("tick", "dist", "step", "title", "label", "grid", "div", "major", "minor")
    for o in found.get("PltAxis", [])[:1]:
        for n in attr_names(app, "PltAxis", "e"):
            if any(w in n.lower() for w in words):
                rep.add(f"  {n:28s} = {short(get(o, n))}   "
                        f"({o.GetAttributeDescription(n, 1) or ''})")
    rep.add("  (all axes are listed in full in the page sections above)")


def main():
    app = powerfactory.GetApplication()
    app.ClearOutputWindow()
    rep = Report(app)
    project = app.GetActiveProject()
    if project is None:
        app.PrintError("No active project.")
        return
    names = {k: v for k, v in CASES.items() if v}
    if not names:
        app.PrintError("Enter at least one study case name in CASES at the top of the script.")
        return

    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    out = OUTPUT_FILE or os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        f"inspect_plot_settings_{project.loc_name}_{stamp}.txt")
    out_dir = os.path.dirname(out)

    rep.add("Inspection of plot, export and manual-case settings (read only)")
    rep.add(f"Project : {project.GetFullName()}")
    rep.add(f"Time    : {stamp}")
    try:
        rep.add(f"Version : {app.GetVersion()}")
    except Exception:
        pass
    rep.add(f"Cases   : {names}")

    previous = app.GetActiveStudyCase()
    found = {}
    taps_done = False
    try:
        for label, name in names.items():
            rep.head(f"{label}: '{name}'")
            case = find_case(app, name, rep)
            if case is None:
                continue
            case.Activate()
            rep.add(f"Activated {case.GetFullName()}")

            rep.head(f"{label}: plot pages")
            inspect_pages(rep, app, found)
            rep.head(f"{label}: events")
            inspect_events(rep, case)
            rep.head(f"{label}: measurement files and composite models")
            inspect_files_and_composites(rep, app)
            rep.head(f"{label}: Save File command (ComWr)")
            inspect_comwr(rep, app, case)
            if not taps_done:
                rep.head("Transformer tap and shunt step variables")
                inspect_taps(rep, app)
                taps_done = True
            if EXPORT_TEST and label == EXPORT_CASE:
                rep.head(f"{label}: export test")
                export_test(rep, app, case, out_dir)
        summaries(rep, app, found)
    finally:
        try:
            if previous is not None:
                previous.Activate()
            else:
                active = app.GetActiveStudyCase()
                if active is not None:
                    active.Deactivate()
        except Exception:
            pass

    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(rep.lines) + "\n")
    rep.window(f"Inspection written to:\n  {out}\n({len(rep.lines)} lines). "
               f"Please send this file back.")


main()
