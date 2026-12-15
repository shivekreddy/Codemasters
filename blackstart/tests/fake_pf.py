"""Minimal stand-in for the PowerFactory API used by line_energisation.py.

Only what the engine calls is modelled. The EMT "simulation" writes synthetic
50 Hz waveforms whose transient size depends on the closing instant, so peak
extraction, CSV writing and plotting can be checked end to end.
"""

from __future__ import annotations

import fnmatch
import math


class FakeObj:
    def __init__(self, loc_name, cls, parent=None, **attrs):
        self.loc_name = loc_name
        self.cls = cls
        self._parent = parent
        self._attrs = {"outserv": 0, **attrs}
        self.children = []
        if parent is not None:
            parent.children.append(self)

    # attribute access as in PowerFactory
    def GetAttribute(self, name):
        if name not in self._attrs:
            raise AttributeError(f"{self.cls} has no attribute {name}")
        return self._attrs[name]

    def SetAttribute(self, name, value):
        self._attrs[name] = value

    def GetParent(self):
        return self._parent

    def GetFullName(self):
        parts, o = [], self
        while o is not None:
            parts.append(f"{o.loc_name}.{o.cls}")
            o = o._parent
        return "\\".join(reversed(parts))

    def GetContents(self, pattern="*"):
        return [c for c in self.children if fnmatch.fnmatchcase(f"{c.loc_name}.{c.cls}", pattern)
                or (pattern == "*")]

    def CreateObject(self, cls, name):
        defaults = {"EvtSwitch": dict(p_target=None, time=0.0, i_switch=0, i_allph=0)}
        return FakeObj(name, cls, self, **defaults.get(cls, {}))

    def Delete(self):
        self._parent.children.remove(self)
        return 0

    def __repr__(self):
        return f"<{self.loc_name}.{self.cls}>"


class FakeRes(FakeObj):
    def __init__(self, name, parent):
        super().__init__(name, "ElmRes", parent)
        self.vars = []            # [(obj, varname)]
        self.time = []
        self.data = []            # per column list
        self.loaded = False

    def AddVariable(self, obj, var):
        self.vars.append((obj, var))
        return 0

    def Load(self):
        self.loaded = True
        return None

    def Release(self):
        self.loaded = False

    def FindColumn(self, obj, var):
        for i, (o, v) in enumerate(self.vars):
            if o is obj and v == var and i < len(self.data):
                return i
        return -1

    def GetNumberOfRows(self):
        return len(self.time)

    def GetValue(self, row, col):
        if not 0 <= row < len(self.time):
            return [1, 0.0]
        if col == -1:
            return [0, self.time[row]]
        return [0, self.data[col][row]]

    def FindMaxInColumn(self, col):
        ys = self.data[col]
        i = max(range(len(ys)), key=ys.__getitem__)
        return [i, ys[i]]

    def FindMinInColumn(self, col):
        ys = self.data[col]
        i = min(range(len(ys)), key=ys.__getitem__)
        return [i, ys[i]]


def transient_amp(closing_ms):
    """Synthetic overshoot that depends on the closing instant (peaks near 10 ms)."""
    return 0.7 * abs(math.sin(math.pi * closing_ms / 20.0))


def waveform(var, role, t, t_close, closing_ms, unom):
    """Instantaneous value for one variable at time t."""
    base, phase = var.rsplit(":", 1)
    shift = {"A": 0.0, "B": -2 * math.pi / 3, "C": 2 * math.pi / 3}[phase]
    ll = base in ("m:ul", "m:Ul")
    if ll:
        shift += math.pi / 6
    energised = role != "RBUS" or t >= t_close
    if not energised:
        pu = 0.0
    else:
        amp = 1.0
        if t >= t_close:
            amp += transient_amp(closing_ms) * math.exp(-(t - t_close) / 0.02) * (1.2 if role == "RECV" else 1.0)
        pu = amp * math.sin(2 * math.pi * 50 * t + shift)
    if base == "m:U":
        return pu * unom * math.sqrt(2 / 3)
    if base == "m:Ul":
        return pu * unom * math.sqrt(2)
    return pu


class FakeComInc(FakeObj):
    def __init__(self, parent, app):
        super().__init__("Initial Conditions", "ComInc", parent,
                         iopt_sim="rms", tstart=0.0, dtemt=1e-4, p_resvar=None, p_event=None)
        self.app = app

    def Execute(self):
        self.app.calls.append("ComInc")
        return self.app.fail_inc


class FakeComSim(FakeObj):
    def __init__(self, parent, app):
        super().__init__("Simulation", "ComSim", parent, tstop=1.0)
        self.app = app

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
        dt = inc.GetAttribute("dtemt")
        t0 = inc.GetAttribute("tstart")
        t1 = self.GetAttribute("tstop")
        n = int(round((t1 - t0) / dt)) + 1
        res.time = [t0 + i * dt for i in range(n)]
        res.data = []
        for obj, var in res.vars:
            role = app.role_of[obj.loc_name]
            unom = obj.GetAttribute("uknom")
            res.data.append([waveform(var, role, t, t_close, closing_ms, unom) for t in res.time])
        return app.fail_sim


class FakeApp:
    """Network: SEND_T --[line]-- RECV_T --[CB_R]-- RBUS_T ; SRC_T --[CB_S]-- SEND_T."""

    def __init__(self, unom=380.0, extra_line=False):
        self.messages = []
        self.calls = []
        self.fail_inc = 0
        self.fail_sim = 0
        self.project = FakeObj("Magnum", "IntPrj")
        self.grid = FakeObj("Grid", "ElmNet", self.project)
        cases = FakeObj("Study Cases", "IntPrjfolder", self.project)
        self.case = FakeObj("Line energisation case", "IntCase", cases)
        self.inc = FakeComInc(self.case, self)
        self.sim = FakeComSim(self.case, self)
        self.events = FakeObj("Simulation Events/Fault", "IntEvt", self.case)
        self.inc.SetAttribute("p_event", self.events)

        def term(name):
            return FakeObj(name, "ElmTerm", self.grid, uknom=unom)

        def cub(name, t):
            return FakeObj(name, "StaCubic", t, cterm=t)

        src, send, recv, rbus = term("SRC_T"), term("SEND_T"), term("RECV_T"), term("RBUS_T")
        self.role_of = {"SEND_T": "SEND", "RECV_T": "RECV", "RBUS_T": "RBUS", "SRC_T": "SRC"}
        self.line = FakeObj("Line 1", "ElmLne", self.grid,
                            bus1=cub("c1", send), bus2=cub("c2", recv))
        self.cb_s = FakeObj("CB_S", "ElmCoup", self.grid, on_off=0,
                            bus1=cub("c3", src), bus2=cub("c4", send))
        self.cb_r = FakeObj("CB_R", "ElmCoup", self.grid, on_off=1,
                            bus1=cub("c5", recv), bus2=cub("c6", rbus))
        if extra_line:
            other = FakeObj("Other", "ElmNet", self.project)
            FakeObj("Line 1", "ElmLne", other, bus1=None, bus2=None)
        self.network = [o for o in self._walk(self.project)
                        if o.cls in ("ElmLne", "ElmCoup", "ElmTerm")]

    def _walk(self, o):
        yield o
        for c in o.children:
            yield from self._walk(c)

    # ---- PowerFactory API -------------------------------------------------
    def GetCalcRelevantObjects(self, pattern):
        return [o for o in self.network if fnmatch.fnmatchcase(f"{o.loc_name}.{o.cls}", pattern)]

    def GetActiveStudyCase(self):
        return self.case

    def GetActiveProject(self):
        return self.project

    def GetFromStudyCase(self, name):
        if name == "ComInc":
            return self.inc
        if name == "ComSim":
            return self.sim
        if name == "IntEvt":
            return self.events
        if name.endswith(".ElmRes"):
            loc = name[:-len(".ElmRes")]
            for c in self.case.children:
                if c.loc_name == loc and c.cls == "ElmRes":
                    return c
            return FakeRes(loc, self.case)
        raise KeyError(name)

    def GetCurrentScript(self):
        raise RuntimeError("no script in tests")

    def PrintPlain(self, msg): self.messages.append(("info", msg))
    def PrintWarn(self, msg): self.messages.append(("warn", msg))
    def PrintError(self, msg): self.messages.append(("error", msg))
    def ClearOutputWindow(self): pass
