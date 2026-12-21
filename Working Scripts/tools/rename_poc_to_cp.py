# ==============================================================================
# Rename POC to CP in the plots (as per the CVD)
# ==============================================================================
# Replaces the word "POC" with "CP" in the plot text of every study case:
#
#   * curve legend labels (PltDataseries curveTableLabel), e.g.
#     "POC Total Active Power (MW)" becomes "CP Total Active Power (MW)";
#   * any other text on the plots that holds the word (titles, axis and
#     legend text, user defined cursor labels), found by reading the text
#     attributes of the Plt* and VisXvalue objects;
#   * optionally the page names ("POC" tab becomes "CP"), RENAME_PAGES.
#
# Only the whole word "POC" is replaced (capitals as written), so element
# names, variables and the results are not touched. Calculated Results
# (IntCalcres, made by frt_7) keep their names, so frt_7 still finds them;
# their legend label is changed like every other curve.
#
# To undo: FIND = "CP", REPLACE = "POC".
#
# Note: frt_1 writes the legend names from plot_labels in the project config
# (poc_busbar, poc_breaker). Set those to "CP" there so new runs say CP too.
# Note: frt_4, frt_7 and frt_plots_zoom look for a page called "POC"; with
# RENAME_PAGES = True those scripts will not find it any more.
#
# Usage: point a ComPython object at this script and run it from PowerFactory.
# Run with DRY_RUN = True first: it lists every change it would make.
# ==============================================================================

import re

import powerfactory


# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
DRY_RUN = True          # True = list the changes only, change nothing

FIND    = "POC"         # whole word, capitals as written
REPLACE = "CP"

RENAME_PAGES = False    # True = also rename the page tabs ("POC" to "CP")

# Study case folder under Study Cases, e.g. "FRT_2026-11-16_12-23-03".
# None = every study case in the project.
RUN_FOLDER = None

# Study case names, wildcards not needed: None = all, or e.g. ["FRT 3PH 0.05 Q0"]
CASES = None

# Classes whose text attributes are searched (besides the legend labels)
TEXT_CLASSES = ("PltLinebarplot", "PltTitle", "PltAxis", "PltLegend", "VisXvalue")
# ==============================================================================

WORD = re.compile(r"\b" + re.escape(FIND) + r"\b")


def swap(text):
    return WORD.sub(REPLACE, text)


def text_attrs(obj):
    """[(attribute, value)] of the str / list-of-str attributes holding FIND."""
    out = []
    try:
        names = [n for n in dir(obj) if not n.startswith("_")]
    except Exception:
        return out
    for n in names:
        if n == "loc_name":
            continue
        try:
            if not obj.HasAttribute(n):
                continue
            v = obj.GetAttribute(n)
        except Exception:
            continue
        if isinstance(v, str) and WORD.search(v):
            out.append((n, v))
        elif isinstance(v, (list, tuple)) and v and all(isinstance(x, str) for x in v) \
                and any(WORD.search(x) for x in v):
            out.append((n, list(v)))
    return out


def set_text(obj, attr, value, log, where):
    new = [swap(x) for x in value] if isinstance(value, list) else swap(value)
    log(f"    {where}: {attr}: {value!r} -> {new!r}")
    if DRY_RUN:
        return 1
    try:
        obj.SetAttribute(attr, new)
        if obj.GetAttribute(attr) == new or list(obj.GetAttribute(attr) or []) == new:
            return 1
    except Exception as exc:
        log(f"      NOT changed: {exc}")
        return 0
    log("      NOT changed (value did not stick)")
    return 0


def page_changes(page, log):
    """Change one page. Returns the number of changes."""
    n = 0
    for ds in page.GetContents("*.PltDataseries", 1) or []:
        try:
            labels = list(ds.GetAttribute("curveTableLabel") or [])
        except Exception:
            labels = []
        if any(isinstance(x, str) and WORD.search(x) for x in labels):
            n += set_text(ds, "curveTableLabel", [str(x) for x in labels], log,
                          ds.GetParent().loc_name)
    for cls in TEXT_CLASSES:
        for obj in page.GetContents(f"*.{cls}", 1) or []:
            for attr, value in text_attrs(obj):
                n += set_text(obj, attr, value, log, f"{obj.loc_name} ({cls})")
    if RENAME_PAGES and WORD.search(page.loc_name):
        new = swap(page.loc_name)
        log(f"    page name: {page.loc_name!r} -> {new!r}")
        if not DRY_RUN:
            page.loc_name = new
        n += 1
    return n


def main():
    app = powerfactory.GetApplication()
    log = app.PrintPlain
    study = app.GetProjectFolder("study")
    if study is None:
        raise RuntimeError("No active project.")
    root = study
    if RUN_FOLDER:
        found = [f for f in study.GetContents("*.IntFolder", 1) if f.loc_name == RUN_FOLDER]
        if not found:
            raise RuntimeError(f"Study case folder '{RUN_FOLDER}' not found under Study Cases.")
        root = found[0]
    cases = root.GetContents("*.IntCase", 1) or []
    if CASES:
        wanted = {c.strip().lower() for c in ([CASES] if isinstance(CASES, str) else CASES)}
        cases = [c for c in cases if c.loc_name.strip().lower() in wanted]
    log(f"Rename '{FIND}' to '{REPLACE}' in the plots{' (DRY RUN, nothing changed)' if DRY_RUN else ''}: "
        f"{len(cases)} study case(s) in '{root.loc_name}', page names "
        f"{'too' if RENAME_PAGES else 'left as they are'}")
    total = 0
    for case in sorted(cases, key=lambda c: c.loc_name):
        for desk in case.GetContents("*.SetDesktop", 1) or []:
            for page in desk.GetContents("*.GrpPage", 1) or []:
                lines = []
                name = page.loc_name
                n = page_changes(page, lines.append)
                if lines:
                    log(f"  {case.loc_name} / {name}:")
                    for s in lines:
                        log(s)
                total += n
    log(f"Done: {total} change(s){' would be made' if DRY_RUN else ' made'}.")


main()
