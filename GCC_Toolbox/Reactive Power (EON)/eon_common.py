"""
EON studies: shared helpers (config, requirements, case list, folders).

Self-contained: the EON scripts do not use Dynamic Studies\\gcc_common.py, so
the EON phase can be set up and run before anything for the dynamic studies.

Pure functions (no PowerFactory) for the requirements and the case list, so
they can be tested without PowerFactory.
"""

from __future__ import annotations

import fnmatch
import math
import os
import re
from contextlib import contextmanager
from datetime import datetime

CONFIG_NAME = "eon_config.yaml"
RUN_PREFIX = "EON"
_TAG_FMT = "%Y-%m-%d_%H-%M-%S"
RESULT_FOLDERS = {
    "raw":     "EON Reactive Power",   # eon_1: CSV + manifest per run
    "results": "EON Results",          # eon_2: workbook + diagrams per run
}


# ==============================================================================
# CONFIG
# ==============================================================================

def load_yaml(path: str) -> dict:
    """A YAML file, with a clear error if PyYAML is missing."""
    try:
        import yaml
    except ImportError as exc:
        raise ImportError('PyYAML is not installed. Run:  "<PF Python>\\python.exe" '
                          "-m pip install pyyaml  and restart PowerFactory.") from exc
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File not found:\n  {path}")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    if os.path.basename(path) == CONFIG_NAME:
        check_config(data, path)
    return data


# Start check of the project config (eon_config.yaml): every field still on
# ENTER, and every number that is not a number, is listed and the script stops.
PLACEHOLDER = "ENTER"
NUMBER_FIELDS = ("plant.poc_voltage_kv", "reactive_power.inverter_imax_pu",
                 "reactive_power.inverter_smax_pu")


def _placeholders(node, prefix=""):
    out = []
    if isinstance(node, dict):
        for k, v in node.items():
            out += _placeholders(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            out += _placeholders(v, f"{prefix}[{i}]")
    elif isinstance(node, str) and node.strip().upper().startswith(PLACEHOLDER):
        out.append((prefix, node.strip()))
    return out


def _value(cfg, dotted):
    node = cfg
    for part in dotted.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def _number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def config_problems(cfg: dict) -> list:
    """[(field, problem)] of eon_config.yaml; empty = filled in."""
    problems = _placeholders(cfg)
    seen = {f for f, _ in problems}
    for f in NUMBER_FIELDS:
        v = _value(cfg, f)
        if f not in seen and not _number(v):
            problems.append((f, f"number expected, got {v!r}"))
    f = "reactive_power.inverter_u_range_pu"
    v = _value(cfg, f)
    if f not in seen and not (isinstance(v, list) and len(v) == 2 and all(_number(x) for x in v)
                              and v[0] < v[1]):
        problems.append((f, f"two numbers [low, high] expected, got {v!r}"))
    return problems


def check_config(cfg: dict, path: str) -> None:
    """Raise RuntimeError listing every field of eon_config.yaml to fill in."""
    problems = config_problems(cfg)
    if problems:
        width = max(len(f) for f, _ in problems)
        raise RuntimeError("\n".join([f"Project config not filled in ({path}):"]
                                     + [f"  {f:{width}s} : {p}" for f, p in problems]
                                     + ["Fill in these fields and run again."]))


def config_path(script_file: str) -> str:
    """eon_config.yaml next to the script (EON folder)."""
    return os.path.join(os.path.dirname(os.path.abspath(script_file)), CONFIG_NAME)


def load_config(script_file: str) -> tuple[dict, dict, str]:
    """(project config, requirements, case table name)."""
    cpath = config_path(script_file)
    cfg = load_yaml(cpath)
    for sec in ("plant", "requirements", "elements", "paths", "reactive_power"):
        if sec not in cfg:
            raise RuntimeError(f"Section '{sec}:' missing in {cpath}.")
    rfile = cfg["requirements"]["file"]
    if not os.path.isabs(rfile):
        rfile = os.path.join(os.path.dirname(cpath), rfile)
    req = load_yaml(rfile)
    return cfg, req, case_table_name(cfg, req)


def case_table_name(cfg: dict, req: dict) -> str:
    """requirements.table, else from the module kind and the POC voltage."""
    name = cfg["requirements"].get("table")
    if not name:
        module = str(cfg["plant"].get("module", "ppm")).lower()
        kv = float(cfg["plant"]["poc_voltage_kv"])
        name = "oppm" if module == "oppm" else ("ppm_ge_300kV" if kv >= 300 else "ppm_lt_300kV")
    if name not in req.get("case_tables", {}):
        raise RuntimeError(f"Case table '{name}' not in the requirements file "
                           f"(available: {', '.join(req.get('case_tables', {}))}).")
    return name


# ==============================================================================
# ELECTRICITY STORAGE MODULE (ESM)
# ==============================================================================
CHARGING_SUFFIX = "-CH"          # case id of the charging copy, e.g. C07-CH
REFERENCE_ID = "C00"             # reference case 00 (U 1.0, P 100 %, Q 0): not an RfG case


def is_esm(cfg: dict) -> bool:
    return str(cfg["plant"].get("module", "ppm")).lower() == "esm"


def charging_on(cfg: dict) -> bool:
    """Cases also run charging: reactive_power.charging, else on for an ESM
    (ESMCVD 2.0 4.1: the requirements apply in generation and consumption mode)."""
    v = (cfg.get("reactive_power") or {}).get("charging")
    return is_esm(cfg) if v is None else bool(v)


def esm_type(pmax_mw: float) -> str:
    """ESM type from the maximum capacity only (ESMCVD 2.0 3.1, Figure 1.1;
    Netcode Art. 2.16): A 0.8 kW-1 MW, B 1-50 MW, C 50-60 MW, D >= 60 MW.
    The connection voltage plays no part (unlike a PGM, where a connection at
    110 kV or above makes it type D)."""
    p = float(pmax_mw)
    return "D" if p >= 60.0 else "C" if p >= 50.0 else "B" if p >= 1.0 else "A"


def case_label(cid: str) -> str:
    """Case number for text: 'C07' -> '7', 'C13A' -> '13A', 'C00' -> '00',
    'C07-CH' -> '7-CH', 'P1' -> 'P1'."""
    m = re.match(r"C(\d+)(.*)$", str(cid))
    if not m:
        return str(cid)
    n = int(m.group(1))
    return (str(n) if n else "00") + m.group(2)


def mode_of(case: dict) -> str:
    return case.get("mode") or ("charging" if str(case.get("id", "")).endswith(CHARGING_SUFFIX)
                                else "discharging")


def footnote_applies(req: dict, fn, kv) -> bool:
    """A footnote applies unless its p_reduction entry has applies_below_kv and
    the connection is at or above it (Art. 3.15 sub 9: below 110 kV only)."""
    lim = ((req.get("p_reduction") or {}).get(str(fn)) or {}).get("applies_below_kv")
    return lim is None or kv is None or float(kv) < float(lim)


# ==============================================================================
# REQUIREMENTS (pure)
# ==============================================================================

def interp(points: list, x: float) -> float:
    """Piecewise linear [[x, y], ...], clamped at the ends."""
    pts = sorted((float(a), float(b)) for a, b in points)
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def uq_key(table: str) -> str:
    return table


def pq_key(cfg_module: str) -> str:
    return "oppm" if cfg_module == "oppm" else "ppm"


def q_required(req: dict, table: str, module: str, u: float, p: float, direction: str) -> float:
    """
    Required |Q|/Pmax for maximum lagging ("supply") or leading ("absorb") at
    POC voltage u [pu] and active power p [pu]: the smaller of the U-Q/Pmax
    profile (Art. 3.19 sub 1, 2; applies at maximum capacity) and the
    P-Q/Pmax profile (sub 5, 6), capped at the module's maximum Q/Pmax.
    """
    uq = req.get("uq_profile", {}).get(uq_key(table))
    if uq is None:
        raise RuntimeError(f"No U-Q/Pmax profile for case table '{table}' in the "
                           "requirements file.")
    pq = req["pq_profile"][pq_key(module)]
    qmax = req["q_max"][pq_key(module)]["lagging" if direction == "supply" else "leading"]
    return min(interp(uq[direction], u), interp(pq[direction], p), abs(qmax))


def fmt_pmax(pmax: float, step: float | None = None) -> str:
    """Pmax as reported: one decimal when rounded down to 0.1 MW, else 3."""
    if step:
        dec = max(0, -int(math.floor(math.log10(float(step)) + 1e-9)))
        return f"{pmax:.{dec}f}"
    return f"{pmax:.3f}"


def pmax_str(man: dict) -> str:
    """Pmax of a run (manifest) as reported, e.g. "229.8"."""
    pm = man.get("pmax") or {}
    return fmt_pmax(float(man["plant"]["pmax_mw"]), pm.get("round_down_mw"))


def case_list(cfg: dict, req: dict, table: str) -> list[dict]:
    """
    Every load flow case of the study, in run order:
      group "rfg"   the case table of the grid code (13 cases for PPM < 300 kV),
                    with reactive_power.reference_case a reference case 00 (id C00)
                    (U 1.0, P 100 %, Q 0) first, and with split_case_13 the
                    "no requirement" case run twice: A with Q = 0, B with
                    maximum lagging Q (as in the DNV memos)
      group "six"   the six-point procedure (low / medium / high P, leading / lagging)
      group "sweep" capability sweeps for the diagrams (information only)
    Each case: id, name, group, u, p, q_mode, q_target [pu of Pmax, sign:
    + lagging], footnote, p_min (lowest P allowed by the footnote, None =
    no floor / no reduction allowed when no footnote).
    """
    module = str(cfg["plant"].get("module", "ppm")).lower()
    rp = cfg["reactive_power"]
    out = []

    def q_target(mode, u, p):
        if mode == "max_lagging":
            return q_required(req, table, module, u, p, "supply")
        if mode == "max_leading":
            return -q_required(req, table, module, u, p, "absorb")
        if mode == "min_0.2_lagging":
            return q_required(req, table, module, u, p, "supply")
        return 0.0                                   # zero, small, none

    rows = list(req["case_tables"][table])
    if rp.get("reference_case", True):
        rows = [{"case": 0, "u": 1.0, "p": 1.0, "q": "zero", "footnote": None,
                 "id": REFERENCE_ID}] + rows
    kv = cfg["plant"].get("poc_voltage_kv")
    for row in rows:
        u, p, mode, fn = float(row["u"]), float(row["p"]), row["q"], row.get("footnote")
        fn = str(fn) if fn is not None else None
        if fn is not None and not footnote_applies(req, fn, kv):
            fn = None                                # e.g. footnote 3 at 110 kV or above
        if (fn is not None and rp.get("footnote_095") is not None
                and abs(u - 0.95) < 1e-6):
            fn = str(rp["footnote_095"])             # e.g. "1": P down to 93 % at 0.95 pu
        red = req.get("p_reduction", {}).get(fn) if fn else None
        if mode == "min_0.2_lagging" and rp.get("case11_full_p", False):
            red = None                               # 100 % P, Q limited instead (eon_1);
                                                     # the footnote stays as a label
        variants = [("", mode, q_target(mode, u, p))]
        if mode == "none" and rp.get("split_case_13", True):
            variants = [("A", "none", 0.0),
                        ("B", "none_lagging", q_required(req, table, module, u, p, "supply"))]
        for suffix, m, qt in variants:
            cid = row.get("id") or f"C{int(row['case']):02d}{suffix}"
            out.append({"id": cid, "group": "rfg", "case": int(row["case"]),
                        "name": f"EON {cid} U{u:.3f} P{p * 100:.0f} {m}",
                        "u": u, "p": p, "q_mode": m, "q_target": qt,
                        "footnote": fn, "p_reduction_allowed": red is not None,
                        "p_min": (red or {}).get("min_p")})
    if not rp.get("six_point", False):
        rp_six = []
    else:
        rp_six = rp.get("six_point_p", [0.15, 0.40, 0.80])
    u6 = float(rp.get("six_point_u", 1.0))
    labels = ("low", "medium", "high")
    q6 = rp.get("six_point_q")          # e.g. 0.33: Q requested at the points (else the profile)
    for k, p in enumerate(rp_six):
        if p is None:
            continue                    # e.g. high P: covered by cases 1 and 2 (Points 5, 6)
        lo, hi = req["six_point_ranges"][labels[k]]
        if not lo - 1e-9 <= float(p) <= hi + 1e-9:
            raise RuntimeError(f"six_point_p {p} is outside the {labels[k]} range "
                               f"{lo}-{hi} pu of the six-point procedure.")
        for j, mode in enumerate(("max_leading", "max_lagging")):
            n = 2 * k + j + 1
            qt = (q_target(mode, u6, float(p)) if q6 is None
                  else (1.0 if mode == "max_lagging" else -1.0) * float(q6))
            out.append({"id": f"P{n}", "group": "six", "case": n,
                        "name": f"EON P{n} U{u6:.3f} P{float(p) * 100:.0f} {mode}",
                        "u": u6, "p": float(p), "q_mode": mode,
                        "q_target": qt, "footnote": None,
                        "p_reduction_allowed": False, "p_min": None})
    for c in out:
        c["mode"] = "discharging"
    if charging_on(cfg):
        # ESM: every case and point again in consumption mode (charging) at
        # P = -P, with the same U, the same Q requirement (taken at |P|) and the
        # same footnote; a footnote reduction lowers |P| (p_min negative)
        for c in [c for c in out if c["group"] in ("rfg", "six")]:
            ch = dict(c, id=c["id"] + CHARGING_SUFFIX, mode="charging", p=-c["p"] if c["p"] else 0.0,
                      name=(f"EON CH {c['id']} U{c['u']:.3f} "
                            f"P{-c['p'] * 100 if c['p'] else 0.0:.0f} {c['q_mode']}"),
                      p_min=None if c["p_min"] is None else -c["p_min"])
            out.append(ch)
    if rp.get("sweeps", False):
        qreq = float(rp.get("sweep_q_request", 0.45))
        for p in rp.get("sweep_pq_p", []):
            for sgn, d in ((-1, "lead"), (1, "lag")):
                out.append({"id": f"PQ{float(p) * 100:03.0f}{d}", "group": "sweep_pq",
                            "name": f"sweep PQ P{float(p) * 100:.0f} {d}", "u": 1.0,
                            "p": float(p), "q_mode": f"request_{d}", "q_target": sgn * qreq,
                            "footnote": None, "p_reduction_allowed": False, "p_min": None})
        for u in rp.get("sweep_uq_u", []):
            for sgn, d in ((-1, "lead"), (1, "lag")):
                out.append({"id": f"UQ{float(u) * 1000:04.0f}{d}", "group": "sweep_uq",
                            "name": f"sweep UQ U{float(u):.3f} {d}", "u": float(u),
                            "p": 1.0, "q_mode": f"request_{d}", "q_target": sgn * qreq,
                            "footnote": None, "p_reduction_allowed": False, "p_min": None})
    return out


# ==============================================================================
# FOLDERS AND RUNS
# ==============================================================================

def results_dir(cfg: dict, kind: str, run: str | None = None, create: bool = True) -> str:
    root = (cfg.get("paths") or {}).get("root")
    if not root:
        raise RuntimeError("No 'paths: root:' in eon_config.yaml.")
    path = os.path.join(root, RESULT_FOLDERS[kind], *([run] if run else []))
    if create:
        os.makedirs(path, exist_ok=True)
    return path


def make_run_tag() -> str:
    return f"{RUN_PREFIX}_{datetime.now().strftime(_TAG_FMT)}"


def latest_run_dir(parent: str) -> str | None:
    """Newest EON_<timestamp>* folder in parent (renamed folders with a suffix count)."""
    if not os.path.isdir(parent):
        return None
    best = None
    for name in os.listdir(parent):
        m = re.match(rf"{RUN_PREFIX}_(\d{{4}}-\d{{2}}-\d{{2}}_\d{{2}}-\d{{2}}-\d{{2}})", name)
        if m and os.path.isdir(os.path.join(parent, name)):
            ts = datetime.strptime(m.group(1), _TAG_FMT)
            if best is None or ts > best[0]:
                best = (ts, name)
    return os.path.join(parent, best[1]) if best else None


# ==============================================================================
# POWERFACTORY HELPERS
# ==============================================================================

def find_element(app, pf_class: str, loc_name: str, required: bool = True):
    """One element by class and loc_name (case-insensitive), searched in the network data."""
    netdat = app.GetProjectFolder("netdat")
    objs = netdat.GetContents(f"*.{pf_class}", 1) if netdat else []
    hit = next((o for o in objs if o.loc_name.upper() == str(loc_name).upper()), None)
    if hit is None:
        hit = next((o for o in app.GetCalcRelevantObjects(f"*.{pf_class}") or []
                    if o.loc_name.upper() == str(loc_name).upper()), None)
    if hit is None and required:
        raise RuntimeError(f"{pf_class} '{loc_name}' not found in the network model "
                           "(check eon_config.yaml, elements).")
    return hit


def all_generating_units(app) -> list:
    """Every in-service ElmGenstat / ElmPvsys / ElmSym."""
    return generating_units(app, None)


def generating_units(app, patterns=None) -> list:
    """In-service ElmGenstat / ElmPvsys / ElmSym, optionally filtered by loc_name
    patterns (a name or a list of names, * and ? allowed, case-insensitive)."""
    if isinstance(patterns, str):
        patterns = [patterns]
    units = []
    for cls in ("ElmGenstat", "ElmPvsys", "ElmSym"):
        for o in app.GetCalcRelevantObjects(f"*.{cls}") or []:
            if getattr(o, "outserv", 0):
                continue
            if patterns and not any(fnmatch.fnmatchcase(o.loc_name.lower(), str(p).lower())
                                    for p in patterns):
                continue
            units.append(o)
    return units


SCRATCH_CASES = ("EON Pmax search", "EON checks", "EON sweeps")


def eon_study_cases(app, cfg, want=None):
    """
    The study cases of one EON run, in case order: (run tag, case definitions
    from its manifest, [IntCase]). Folder Study Cases\\EON_<timestamp>: want
    (a folder name) or the newest. The scratch cases (Pmax search, checks,
    sweeps) are left out.
    """
    import json
    study = app.GetProjectFolder("study")
    folders = study.GetContents("EON_*.IntFolder") or []
    if want:
        folders = [f for f in folders if f.loc_name == want]
    if not folders:
        raise RuntimeError("No EON run folder in Study Cases" + (f" named '{want}'" if want else "")
                           + ". Run eon_1_reactive_power_cases.py first.")
    folder = max(folders, key=lambda f: f.loc_name)        # EON_<timestamp>: newest last
    tag = folder.loc_name
    cases = []
    man = os.path.join(results_dir(cfg, "raw", tag, create=False), "eon_manifest.json")
    if os.path.isfile(man):
        with open(man, "r", encoding="utf-8") as f:
            cases = json.load(f).get("cases", [])
    order = {c["name"]: i for i, c in enumerate(cases)}
    nat = lambda n: [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", n)]  # noqa: E731
    scs = [s for s in folder.GetContents("*.IntCase") or [] if s.loc_name not in SCRATCH_CASES]
    scs.sort(key=lambda s: (order.get(s.loc_name, 10 ** 6), nat(s.loc_name)))
    return tag, cases, scs


@contextmanager
def pf_session(app):
    """Output window cleared and the user interface unfrozen even on an error."""
    app.ClearOutputWindow()
    app.EchoOff()
    try:
        yield
    finally:
        app.EchoOn()
