"""Minimal stand-in for the PowerFactory API used by blackstart.py.

Only what the code calls is modelled. The EMT "simulation" writes synthetic
50 Hz waveforms whose transient size depends on the closing instant, so peak
extraction, CSV writing and plotting can be checked end to end. A load flow
sets the MV terminal voltage from the transformer tap, so the tap logic can be
tested too.
"""

from __future__ import annotations

import fnmatch
import math


class Ref:
    """What PowerFactory really returns: a NEW Python wrapper each time an object is handed out,
    so `is` and id() never match between two reads of the same object."""
    __slots__ = ("_t",)

    def __init__(self, target):
        object.__setattr__(self, "_t", target)

    def __getattr__(self, name):
        return getattr(object.__getattribute__(self, "_t"), name)

    def __setattr__(self, name, value):
        setattr(object.__getattribute__(self, "_t"), name, value)

    def __repr__(self):
        return f"Ref({object.__getattribute__(self, '_t')!r})"


def wrap(v):
    return Ref(unwrap(v)) if isinstance(v, (FakeObj, Ref)) else v


def unwrap(v):
    return object.__getattribute__(v, "_t") if isinstance(v, Ref) else v


class FakeObj:
    def __init__(self, loc_name, cls, parent=None, **attrs):
        self.loc_name = loc_name
        self.cls = cls
        self._parent = parent
        self._attrs = {"outserv": 0, **attrs}
        self.children = []
        if parent is not None:
            parent.children.append(self)

    def GetAttribute(self, name):
        if name not in self._attrs:
            raise AttributeError(f"{self.cls} has no attribute {name}")
        return wrap(self._attrs[name])

    def SetAttribute(self, name, value):
        if name not in self._attrs and not name.startswith("m:"):
            raise AttributeError(f"{self.cls} has no attribute {name}")
        self._attrs[name] = unwrap(value)

    def GetParent(self):
        return wrap(self._parent)

    def GetClassName(self):
        return self.cls

    def GetFullName(self):
        parts, o = [], self
        while o is not None:
            parts.append(f"{o.loc_name}.{o.cls}")
            o = o._parent
        return "\\".join(reversed(parts))

    def GetContents(self, pattern="*", recursive=0):
        out = []
        for c in self.children:
            if fnmatch.fnmatchcase(f"{c.loc_name}.{c.cls}", pattern):
                out.append(wrap(c))
            if recursive:
                out.extend(c.GetContents(pattern, 1))
        return out

    def CreateObject(self, cls, name):
        defaults = {"EvtSwitch": dict(p_target=None, time=0.0, i_switch=0, i_allph=0)}
        return wrap(FakeObj(name, cls, self, **defaults.get(cls, {})))

    def Delete(self):
        self._parent.children.remove(self)
        return 0

    def __repr__(self):
        return f"<{self.loc_name}.{self.cls}>"


class FakeRes(FakeObj):
    def __init__(self, name, parent):
        super().__init__(name, "ElmRes", parent)
        self.vars = []
        self.time = []
        self.data = []

    def AddVariable(self, obj, var):
        self.vars.append((unwrap(obj), var))
        return 0

    def Load(self):
        return None

    def Release(self):
        pass

    def FindColumn(self, obj, var):
        for i, (o, v) in enumerate(self.vars):
            if o is unwrap(obj) and v == var and i < len(self.data):
                return i
        return -1

    def GetNumberOfRows(self):
        return len(self.time)

    def GetValue(self, row, col):
        if not 0 <= row < len(self.time):
            return [1, 0.0]
        return [0, self.time[row] if col == -1 else self.data[col][row]]

    def FindMaxInColumn(self, col):
        ys = self.data[col]
        i = max(range(len(ys)), key=ys.__getitem__)
        return [i, ys[i]]

    def FindMinInColumn(self, col):
        ys = self.data[col]
        i = min(range(len(ys)), key=ys.__getitem__)
        return [i, ys[i]]


def transient_amp(closing_ms):
    """Synthetic overshoot that depends on the closing instant (largest at 10 ms)."""
    return 0.7 * abs(math.sin(math.pi * closing_ms / 20.0))


def waveform(var, role, live_always, t, t_close, closing_ms, unom):
    parts = var.split(":")
    phase = parts[-1]
    shift = {"A": 0.0, "B": -2 * math.pi / 3, "C": 2 * math.pi / 3}[phase]
    w = 2 * math.pi * 50
    if parts[1] == "i":                              # transformer winding current, kA
        if t < t_close or role != "HV":              # nothing connected on MV
            return 0.0
        inrush = (0.5 + 2.0 * transient_amp(closing_ms)) * math.exp(-(t - t_close) / 0.05)
        return inrush * max(0.0, math.sin(w * t + shift)) + 0.01 * math.sin(w * t + shift)
    base = ":".join(parts[:2])
    if base in ("m:ul", "m:Ul"):
        shift += math.pi / 6
    if not (live_always or t >= t_close):
        pu = 0.0
    else:
        amp = 1.0
        if t >= t_close:
            far = role in ("LINE_B", "BUS_B", "MV")
            amp += transient_amp(closing_ms) * math.exp(-(t - t_close) / 0.02) * (1.2 if far else 1.0)
        pu = amp * math.sin(w * t + shift)
    if base == "m:U":
        return pu * unom * math.sqrt(2 / 3)
    if base == "m:Ul":
        return pu * unom * math.sqrt(2)
    return pu


def float32(x):
    import struct
    return struct.unpack("f", struct.pack("f", float(x)))[0]


class FakeTrf(FakeObj):
    """Residual flux as in PowerFactory: A and B stored in single precision, C calculated (-A-B)."""
    def GetAttribute(self, name):
        if name == "cPsiresC":
            return -(self._attrs["PsiresA"] + self._attrs["PsiresB"])
        return super().GetAttribute(name)

    def SetAttribute(self, name, value):
        if name == "cPsiresC":
            raise AttributeError("cPsiresC is calculated and cannot be set")
        if name in ("PsiresA", "PsiresB"):
            value = float32(value)
        super().SetAttribute(name, value)


class FakeCmd(FakeObj):
    def __init__(self, name, cls, parent, app, **attrs):
        super().__init__(name, cls, parent, **attrs)
        self.app = app


class FakeComInc(FakeCmd):
    def Execute(self):
        self.app.calls.append("ComInc")
        return self.app.fail_inc


class FakeComLdf(FakeCmd):
    def Execute(self):
        app = self.app
        app.calls.append("ComLdf")
        if app.fail_ldf:
            return 1
        if hasattr(app, "trf"):
            n = app.trf.GetAttribute("n3tap_h")
            ratio = 1 + (n - app.typ.GetAttribute("n3tp0_h")) * app.typ.GetAttribute("du3tp_h") / 100
            u = (ratio if app.invert_ldf else 1 / ratio) if app.cb.GetAttribute("on_off") else 0.0
            app.mv.SetAttribute("m:u", u)
        return 0


class FakeComSim(FakeCmd):
    def Execute(self):
        app = self.app
        app.calls.append("ComSim")
        inc = app.inc
        res = inc.GetAttribute("p_resvar")
        evts = [e for e in app.events.children if not e.GetAttribute("outserv")]
        assert len(evts) <= 1, f"more than one event in service: {evts}"
        if evts:
            t_close = evts[0].GetAttribute("time")
            closing_ms = int(evts[0].loc_name.rsplit("_T", 1)[1])
        else:
            t_close, closing_ms = float("inf"), 0
        dt, t0, t1 = inc.GetAttribute("dtemt"), inc.GetAttribute("tstart"), self.GetAttribute("tstop")
        n = int(round((t1 - t0) / dt)) + 1
        res.time = [t0 + i * dt for i in range(n)]
        res.data = []
        for obj, var in res.vars:
            if obj.cls == "ElmTerm":
                role, unom = app.role_of.get(obj.loc_name, "X"), obj.GetAttribute("uknom")
            else:
                role, unom = ("HV" if ":bushv:" in var else "MV"), 0.0
            live = role in app.live_always
            res.data.append([waveform(var, role, live, t, t_close, closing_ms, unom) for t in res.time])
        return app.fail_sim


class FakeCase(FakeObj):
    def __init__(self, name, parent, app):
        super().__init__(name, "IntCase", parent)
        self.app = app

    def Activate(self):
        self.app.case = self
        self.app.activations.append(self.loc_name)
        return 0


class FakeApp:
    """kind='line': BUSA_T --[CB_A]-- LINEA_T ==[Line 1]== LINEB_T --[CB_B]-- BUSB_T (+ open CB_X, load out)
    kind='trf':  SRC_T --[TR413_VS380]-- HV_T ==[LLS TR413 (ElmTr3)]== MV_T / LV_T (+ open CB_MV),
                 plus LLS TR412 with residual flux on (must be switched off)."""

    def __init__(self, kind="line", unom=380.0, extra_line=False, du=1.25):
        self.kind = kind
        self.messages, self.calls, self.activations = [], [], []
        self.fail_inc = self.fail_sim = self.fail_ldf = 0
        self.invert_ldf = False
        self.project = FakeObj("Magnum", "IntPrj")
        self.grid = FakeObj("Grid", "ElmNet", self.project)
        self.cases_folder = FakeObj("Study Cases", "IntPrjfolder", self.project)
        self.cases = {}
        for name in ("Base Case", "Line energisation case", "Transformer energisation case"):
            case = FakeCase(name, self.cases_folder, self)
            inc = FakeComInc("Initial Conditions", "ComInc", case, self,
                             iopt_sim="rms", iopt_net="sym", iopt_show=0, iopt_adapt=1,
                             dtemt=1e-4, tstart=0.0, iopt_sync=1, ciopt_sample=1,
                             p_resvar=None, p_event=None)
            FakeComSim("Simulation", "ComSim", case, self, tstop=1.0)
            FakeComLdf("Load Flow", "ComLdf", case, self, iopt_at=1)
            inc.SetAttribute("p_event", FakeObj("Simulation Events/Fault", "IntEvt", case))
            self.cases[name] = case
        self.case = self.cases[{"line": "Line energisation case", "trf": "Transformer energisation case",
                                "both": "Base Case"}[kind]]
        self._n = 0
        self.role_of, self.live_always = {}, set()

        def term(nm, kv=unom, usage=2):
            return FakeObj(nm, "ElmTerm", self.grid, uknom=kv, iUsage=usage)

        def connect(elm, attr, t):
            self._n += 1
            elm._attrs[attr] = FakeObj(f"Cub_{self._n}", "StaCubic", t, cterm=t, obj_id=elm)

        def branch(nm, cls, t1, t2, **attrs):
            elm = FakeObj(nm, cls, self.grid, **attrs)
            connect(elm, "bus1", t1)
            connect(elm, "bus2", t2)
            return elm

        self.connect, self.branch, self.term = connect, branch, term
        if kind in ("line", "both"):
            # substation bays as in the real model: busbars - selector disconnectors - node -
            # breaker - node - line disconnector - line end (junction node)
            bb1, bb2, bus_b = term("BB1_T", usage=0), term("BB2_T", usage=0), term("BUSB_T", usage=0)
            na1, na2, nb1, nb2, x = (term(n) for n in ("NA1_T", "NA2_T", "NB1_T", "NB2_T", "X_T"))
            line_a, line_b = term("LINEA_T", usage=1), term("LINEB_T", usage=1)
            self.role_of.update({"BB1_T": "BUS_A", "LINEB_T": "LINE_B"})
            self.live_always.add("BUS_A")
            self.sra = branch("A_SRA", "ElmCoup", bb1, na1, on_off=1)
            self.srb = branch("A_SRB", "ElmCoup", bb2, na1, on_off=0)
            self.cb_a = branch("CB_A", "ElmCoup", na1, na2, on_off=1)
            self.sl_a = branch("A_SL", "ElmCoup", na2, line_a, on_off=1)
            self.line = branch("Line 1", "ElmLne", line_a, line_b)
            self.sl_b = branch("B_SL", "ElmCoup", line_b, nb1, on_off=1)
            self.cb_b = branch("CB_B", "ElmCoup", nb1, nb2, on_off=0)
            self.sr_b = branch("B_SRA", "ElmCoup", nb2, bus_b, on_off=1)
            self.cb_x = branch("CB_X", "ElmCoup", bus_b, x, on_off=0)
            self.load = FakeObj("Load X", "ElmLod", self.grid, outserv=1)
            connect(self.load, "bus1", bus_b)
            if extra_line:
                other = FakeObj("Other", "ElmNet", self.project)
                FakeObj("Line 1", "ElmLne", other, bus1=None, bus2=None)
        if kind in ("trf", "both"):
            src, hv = term("SRC_T"), term("HV_T")
            self.mv, lv, x = term("MV_T", 150.0), term("LV_T", 20.0), term("X_T", 150.0)
            self.role_of.update({"SRC_T": "SRC", "HV_T": "HV", "MV_T": "MV", "LV_T": "LV"})
            self.typ = FakeObj("TR 380/150", "TypTr3", self.project,
                               n3tmn_h=1, n3tmx_h=21, n3tp0_h=11, du3tp_h=du,
                               n3tmn_m=0, n3tmx_m=0, n3tp0_m=0, du3tp_m=0.0,
                               n3tmn_l=0, n3tmx_l=0, n3tp0_l=0, du3tp_l=0.0)
            node = term("TRN_T")
            self.cb = branch("TR413_VS380", "ElmCoup", src, node, on_off=1)
            self.st = branch("TR413_ST", "ElmCoup", node, hv, on_off=1)    # disconnector in the bay
            self.trf = FakeTrf("LLS TR413", "ElmTr3", self.grid, typ_id=self.typ,
                               n3tap_h=11, n3tap_m=0, n3tap_l=0,
                               iResFlux=0, PsiresA=0.0, PsiresB=0.0,
                               iopt_hf=1, Cg_h=0.005, Cg_m=0.01, Cg_l=0.0, Cc1_hm=0.001,
                               Cc1_ml=0.0, Cc1_lh=0.0, Cc0_hm=0.0, Cc0_ml=0.0, Cc0_lh=0.0)
            connect(self.trf, "bushv", hv)
            connect(self.trf, "busmv", self.mv)
            connect(self.trf, "buslv", lv)
            mv_node, x220 = term("MVN_T", 150.0), term("BB220_T", 150.0, usage=0)
            self.st_mv = branch("TR413_ST220", "ElmCoup", self.mv, mv_node, on_off=1)   # 220 kV bay disconnector
            self.cb_mv = branch("CB_MV", "ElmCoup", mv_node, x220, on_off=0)
            self.other_trf = FakeObj("LLS TR412", "ElmTr3", self.grid, iResFlux=1,
                                     PsiresA=0.7, PsiresB=-0.35, cPsiresC=-0.35)
        self.network = [o for o in self._walk(self.project)
                        if o.cls in ("ElmLne", "ElmCoup", "ElmTerm", "ElmLod", "ElmTr3", "ElmTr2")]

    def _walk(self, o):
        yield o
        for c in o.children:
            yield from self._walk(c)

    def GetCalcRelevantObjects(self, pattern):
        return [wrap(o) for o in self.network if fnmatch.fnmatchcase(f"{o.loc_name}.{o.cls}", pattern)]

    def _cmd(self, cls):
        return next(c for c in self.case.children if c.cls == cls)

    @property
    def inc(self): return self._cmd("ComInc")

    @property
    def sim(self): return self._cmd("ComSim")

    @property
    def ldf(self): return self._cmd("ComLdf")

    @property
    def events(self): return unwrap(self.inc.GetAttribute("p_event"))

    def GetActiveStudyCase(self):
        return wrap(self.case)

    def GetProjectFolder(self, kind):
        return wrap(self.cases_folder) if kind == "study" else None

    def GetActiveProject(self):
        return self.project

    def GetFromStudyCase(self, name):
        cmds = {"ComInc": self.inc, "ComSim": self.sim, "ComLdf": self.ldf, "IntEvt": self.events}
        if name in cmds:
            return wrap(cmds[name])
        if name.endswith(".ElmRes"):
            loc = name[:-len(".ElmRes")]
            for c in self.case.children:
                if c.loc_name == loc and c.cls == "ElmRes":
                    return wrap(c)
            return wrap(FakeRes(loc, self.case))
        raise KeyError(name)

    def GetCurrentScript(self):
        raise RuntimeError("no script in tests")

    def PrintPlain(self, msg): self.messages.append(("info", msg))
    def PrintWarn(self, msg): self.messages.append(("warn", msg))
    def PrintError(self, msg): self.messages.append(("error", msg))
    def ClearOutputWindow(self): pass
