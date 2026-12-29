# PowerFactory 2025 Technical Reference: AC/DC Connector (ElmConnectacdc)

Source: `TechRef_ACDCConnector.pdf`, DIgSILENT PowerFactory 2025, 4 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)

---
<!-- p.4 -->

## 1 General Description

The AC/DC Connector element in PowerFactory is used for connecting an AC node to a DC
node. It is a purely EMT single-phase model.

It is possible to define a resistance and an inductance, in which case the AC/DC connector is
equivalent to a series reactor connected between an AC and a DC node.

The equations describing the model are:

                                                               diAC
                                   uAC − uDC = R · iAC + L ·                              (1)
                                                                dt
                                          iAC = −iDC                                      (2)

where the currents iAC and iDC are both defined positive if entering the AC or DC node.
