Read these three files in the repo root before doing anything:

1. `CLAUDE_CODE_BRIEF.md`: the task, the rules and the phases.
2. `TENNET_PLOT_SPEC.md`: what the plots and tables must look like.
3. `AUDIT.md`: the Phase 0 audit, already done. It lists what each script does, what does not match
   the spec (with file and line), the hard-coded values, the duplicated logic and the open questions.

Also read `CLAUDE.md` for how this repo works.

Phase 0 is finished. Do not redo the audit. Start at Phase 1 only after I have answered the
questions in `AUDIT.md` section 5. If they are not answered below, ask me first.

Main rule for this work: the toolbox must be ready for deployment. No project value may be left in
any script or config in `GCC_Toolbox/`. Every project field in the shipped `project_config.yaml` is
an ENTER placeholder that says what to enter, for example:

    pmax_mw: "ENTER plant size: rated active power at the CP [MW]"

Every script checks the config at start, lists all fields still on ENTER (or not a number where a
number is needed) and stops, without touching the model. Never fall back to a stored value. The
layout is in `AUDIT.md` section 6.

Other rules:

- Do not change the development scripts. Copy into `GCC_Toolbox/` and work on the copies.
- I run the scripts in PowerFactory 2025 SP6. You cannot: test with a fake `powerfactory` module and
  say plainly what was and was not verified. Never invent PowerFactory output.
- Keep scripts simple, settings at the top, `DRY_RUN = True` by default for anything that changes
  the model.
- No em dashes or en dashes anywhere (code comments included), and no " -- " or spaced hyphens used
  as dashes.
- Run the tests and pyflakes on every script you change. Small commits, one topic each.
- Push to branch `claude/peaceful-ptolemy-6ukrdb`.

My answers to the `AUDIT.md` section 5 questions:

1.
2.
3.
4.
5.
6.
7.
8.
9.
10.
11.
12.
13.
14.
15.
16.
