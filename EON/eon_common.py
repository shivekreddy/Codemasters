"""
EON studies: shared helpers (config, requirements, case list, folders).

Self-contained: the EON scripts do not use Working Scripts\\gcc_common.py, so
the EON phase can be set up and run before anything for the dynamic studies.

Pure functions (no PowerFactory) for the requirements and the case list, so
they are tested in EON\\tests.
"""

from __future__ import annotations

import fnmatch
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
        return yaml.safe_load(f) or {}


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


def cp_kv(cfg_or_man: dict) -> float:
    """Nominal connection point voltage [kV]: plant.cp_voltage_kv (runs and
    configs of earlier versions: plant.poc_voltage_kv)."""
    pl = (cfg_or_man or {}).get("plant") or {}
    v = pl.get("cp_voltage_kv", pl.get("poc_voltage_kv"))
    if v in (None, ""):
        raise RuntimeError("plant.cp_voltage_kv missing in eon_config.yaml.")
    return float(v)


def footnote_applies(req: dict, fn: str | None, kv: float) -> bool:
    """A footnote of the case table applies at this connection point voltage:
    p_reduction.<fn>.applies_below_kv (e.g. Art. 3.13 lid 9, below 110 kV only)."""
    if not fn:
        return False
    red = (req.get("p_reduction") or {}).get(str(fn)) or {}
    lim = red.get("applies_below_kv")
    return lim is None or kv < float(lim) - 1e-9


def case_table_name(cfg: dict, req: dict) -> str:
    """requirements.table, else from the module kind and the CP voltage."""
    name = cfg["requirements"].get("table")
    if not name:
        module = str(cfg["plant"].get("module", "ppm")).lower()
        kv = cp_kv(cfg)
        name = "oppm" if module == "oppm" else ("ppm_ge_300kV" if kv >= 300 else "ppm_lt_300kV")
    if name not in req.get("case_tables", {}):
        raise RuntimeError(f"Case table '{name}' not in the requirements file "
                           f"(available: {', '.join(req.get('case_tables', {}))}).")
    return name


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
    """Profile of the module: an ESM uses the PPM profiles (as the Calypso report)."""
    return "oppm" if cfg_module == "oppm" else "ppm"


def q_required(req: dict, table: str, module: str, u: float, p: float, direction: str) -> float:
    """
    Required |Q|/Pmax for maximum lagging ("supply") or leading ("absorb") at
    CP voltage u [pu] and active power p [pu] (|p| for charging): the smaller
    of the U-Q/Pmax profile (Art. 3.17 lid 1, 2; applies at maximum capacity)
    and the P-Q/Pmax profile (lid 5, 6), capped at the module's maximum Q/Pmax.
    """
    p = abs(p)
    uq = req.get("uq_profile", {}).get(uq_key(table))
    if uq is None:
        raise RuntimeError(f"No U-Q/Pmax profile for case table '{table}' in the "
                           "requirements file.")
    pq = req["pq_profile"][pq_key(module)]
    qmax = req["q_max"][pq_key(module)]["lagging" if direction == "supply" else "leading"]
    return min(interp(uq[direction], u), interp(pq[direction], p), abs(qmax))


# ------------------------------------------------------------------------------
# Case ids, modes and article labels (also for runs made by older versions)
# ------------------------------------------------------------------------------
CHARGING_SUFFIX = "-CH"
_ARTICLES = {"requirement": "Art. 3.17", "uq_profile": "Art. 3.17 lid 1, 2",
             "pq_profile": "Art. 3.17 lid 5, 6", "reduced_p": "Art. 3.17 lid 7",
             "low_voltage": "Art. 3.17 lid 3", "under_0_90": "Art. 3.13 lid 9"}


def article(req: dict, key: str) -> str:
    """Article label from the requirements file (articles:), e.g. 'Art. 3.17 lid 7'."""
    return str(((req or {}).get("articles") or {}).get(key) or _ARTICLES[key])


def is_reference(c: dict) -> bool:
    """The reference case (U 1.0, P 100 %, Q 0): id 'C00' (older runs: 'N')."""
    return str(c.get("id", "")).split(CHARGING_SUFFIX)[0] in ("C00", "N")


def mode_of(c: dict) -> str:
    """'discharging' or 'charging' (rows of older runs: discharging)."""
    m = c.get("mode")
    if m in ("discharging", "charging"):
        return m
    return "charging" if str(c.get("id", "")).endswith(CHARGING_SUFFIX) else "discharging"


def is_esm(cfg: dict) -> bool:
    return str((cfg.get("plant") or {}).get("module", "ppm")).lower() == "esm"


def charging_on(cfg: dict) -> bool:
    """reactive_power.charging: true / false; null = on for an ESM (plant.module: esm)."""
    v = (cfg.get("reactive_power") or {}).get("charging")
    return is_esm(cfg) if v is None else bool(v)


def points_covered(cfg: dict) -> dict:
    """Points of the P-Q profile not run because a case covers them:
    six_point_p of the high point null -> {'P5': 'C01', 'P6': 'C02'}."""
    rp = cfg.get("reactive_power") or {}
    if not rp.get("six_point", False):
        return {}
    pp = list(rp.get("six_point_p", [0.15, 0.40, 0.80]))
    out = {}
    for k, p in enumerate(pp):
        if p is None:
            out[f"P{2 * k + 1}"], out[f"P{2 * k + 2}"] = "C01", "C02"
    return out


def case_list(cfg: dict, req: dict, table: str) -> list[dict]:
    """
    Every load flow case of the study, in run order:
      group "rfg"   the case table of the grid code (13 cases for PPM < 300 kV),
                    with reactive_power.reference_case the reference case
                    "C00" (U 1.0, P 100 %, Q 0) first; case 13 (no Q
                    requirement) is one case at Q = 0, or with split_case_13
                    two: A with Q = 0, B with maximum lagging Q
      group "six"   Points 1-6 of the P-Q profile (NBNL PGMCVD 2.0 page 72):
                    low / medium / high P, maximum leading / lagging; a point
                    whose P is null in six_point_p is covered by cases 1 and 2
                    and not run (see points_covered)
      group "sweep" capability sweeps for the diagrams (information only)
    With charging (reactive_power.charging, or plant.module esm), the rfg and
    six cases are repeated in charging mode after the discharging ones: P
    negative, id + "-CH", the same Q requirement and footnotes (|P| reduced).
    Each case: id, name, group, mode, u, p, q_mode, q_target [pu of Pmax,
    sign: + lagging], footnote, p_min (lowest |P| allowed by the footnote,
    None = no floor / no reduction allowed when no footnote).
    reactive_power.footnote_095 "1" puts footnote 1 (0.93 Pmax floor) on the
    cases at 0.95 pu instead of the table's footnote 2 (as the Calypso report).
    A footnote with applies_below_kv is dropped at or above that CP voltage
    (footnote 3: case 13 then keeps |P| = 1.00 Pmax). reactive_power.six_point_q
    sets a fixed |Q|/Pmax for Points 1-6 (e.g. 0.33 as the NBNL test table)
    instead of the P-Q profile at their P.
    """
    module = str(cfg["plant"].get("module", "ppm")).lower()
    rp = cfg["reactive_power"]
    out = []

    def q_target(mode, u, p):
        p = abs(p)                                   # charging: same requirement as |P|
        if mode == "max_lagging":
            return q_required(req, table, module, u, p, "supply")
        if mode == "max_leading":
            return -q_required(req, table, module, u, p, "absorb")
        if mode == "min_0.2_lagging":
            return q_required(req, table, module, u, p, "supply")
        return 0.0                                   # zero, small, none

    fn095 = rp.get("footnote_095")
    kv = cp_kv(cfg)
    q6 = rp.get("six_point_q")               # fixed |Q|/Pmax of Points 1-6, null = profile
    rows = list(req["case_tables"][table])
    if rp.get("reference_case", True):
        rows = [{"case": 0, "u": 1.0, "p": 1.0, "q": "zero", "footnote": None}] + rows
    for row in rows:
        u, p, mode, fn = float(row["u"]), float(row["p"]), row["q"], row.get("footnote")
        fn = str(fn) if fn is not None else None
        if fn095 and fn and abs(u - 0.95) < 1e-9:
            fn = str(fn095)
        if fn and not footnote_applies(req, fn, kv):
            fn = None                                # e.g. footnote 3 at 110 kV and above
        red = req.get("p_reduction", {}).get(fn) if fn else None
        variants = [("", mode, q_target(mode, u, p))]
        if mode == "none" and rp.get("split_case_13", False):
            variants = [("A", "none", 0.0),
                        ("B", "none_lagging", q_required(req, table, module, u, p, "supply"))]
        for suffix, m, qt in variants:
            cid = f"C{int(row['case']):02d}{suffix}"
            out.append({"id": cid, "group": "rfg", "mode": "discharging", "case": int(row["case"]),
                        "name": f"EON {cid} U{u:.3f} P{p * 100:.0f} {m}",
                        "u": u, "p": p, "q_mode": m, "q_target": qt,
                        "footnote": fn, "p_reduction_allowed": red is not None,
                        "p_min": (red or {}).get("min_p")})
    rp_six = list(rp.get("six_point_p", [0.15, 0.40, 0.80])) if rp.get("six_point", False) else []
    u6 = float(rp.get("six_point_u", 1.0))
    labels = ("low", "medium", "high")
    for k, p in enumerate(rp_six):
        if p is None:
            continue                                 # covered by cases 1 and 2
        lo, hi = req["six_point_ranges"][labels[k]]
        if not lo - 1e-9 <= float(p) <= hi + 1e-9:
            raise RuntimeError(f"six_point_p {p} is outside the {labels[k]} range "
                               f"{lo}-{hi} pu of Points 1-6 (NBNL PGMCVD 2.0 page 72).")
        for j, mode in enumerate(("max_leading", "max_lagging")):
            n = 2 * k + j + 1
            out.append({"id": f"P{n}", "group": "six", "mode": "discharging", "case": n,
                        "name": f"EON P{n} U{u6:.3f} P{float(p) * 100:.0f} {mode}",
                        "u": u6, "p": float(p), "q_mode": mode,
                        "q_target": (q_target(mode, u6, float(p)) if q6 is None else
                                     (-1.0 if mode == "max_leading" else 1.0) * abs(float(q6))),
                        "footnote": None,
                        "p_reduction_allowed": False, "p_min": None})
    if charging_on(cfg):
        out += [dict(c, id=c["id"] + CHARGING_SUFFIX, mode="charging", p=-c["p"] if c["p"] else 0.0,
                     name=c["name"].replace("EON ", "EON CH ", 1)) for c in list(out)]
    if rp.get("sweeps", False):
        qreq = float(rp.get("sweep_q_request", 0.45))
        for p in rp.get("sweep_pq_p", []):
            for sgn, d in ((-1, "lead"), (1, "lag")):
                out.append({"id": f"PQ{float(p) * 100:03.0f}{d}", "group": "sweep_pq",
                            "mode": "discharging",
                            "name": f"sweep PQ P{float(p) * 100:.0f} {d}", "u": 1.0,
                            "p": float(p), "q_mode": f"request_{d}", "q_target": sgn * qreq,
                            "footnote": None, "p_reduction_allowed": False, "p_min": None})
        for u in rp.get("sweep_uq_u", []):
            for sgn, d in ((-1, "lead"), (1, "lag")):
                out.append({"id": f"UQ{float(u) * 1000:04.0f}{d}", "group": "sweep_uq",
                            "mode": "discharging",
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
