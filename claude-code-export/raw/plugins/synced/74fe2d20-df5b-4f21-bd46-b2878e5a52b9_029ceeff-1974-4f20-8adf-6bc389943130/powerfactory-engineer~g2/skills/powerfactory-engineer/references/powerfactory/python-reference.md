POWER SYSTEM SOLUTIONS
MADE IN GERMANY
# PowerFactory 2025
# F2025
## Python Function Reference

---

Publisher:
DIgSILENT GmbH
Heinrich-Hertz-Straße 9
72810 Gomaringen / Germany
Tel.: +49 (0) 7072-9168-0
Fax: +49 (0) 7072-9168-88
info@digsilent.de
Please visit our homepage at:
https://www.digsilent.de
Copyright DIgSILENT GmbH
All rights reserved. No part of this
publication may be reproduced or
distributed in any form without written
permission of DIgSILENT GmbH.
September 30, 2025
r125728

---

CONTENTS CONTENTS
# Contents
1 General Description 1
2 PowerFactory Module 2
3 Application Methods 4
3.1 File System . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
3.2 Date/Time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
3.3 Dialogue Boxes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
3.4 Environment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 50
3.5 Mathematics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54
3.6 Output Window . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
4 Output Window 62
5 Object Methods 64
5.1 General Methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 64
5.2 Network Elements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93
5.2.1 ElmArea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93
5.2.2 ElmAsm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96
5.2.3 ElmAsmsc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 99
5.2.4 ElmBbone . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 101
5.2.5 ElmBmu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 103
5.2.6 ElmBoundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 104
5.2.7 ElmBranch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
5.2.8 ElmCabsys . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
5.2.9 ElmComp . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107
5.2.10 ElmCoup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108
5.2.11 ElmDcu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
5.2.12 ElmDsl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
5.2.13 ElmFeeder . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
5.2.14 ElmFile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114
5.2.15 ElmFilter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114
2

---

CONTENTS CONTENTS
5.2.16 ElmGenstat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115
5.2.17 ElmGndswt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
5.2.18 ElmLne . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120
5.2.19 ElmLnesec . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
5.2.20 ElmMdl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
5.2.21 ElmNec . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127
5.2.22 ElmNet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128
5.2.23 ElmPvsys . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130
5.2.24 ElmRecmono . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
5.2.25 ElmRelay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
5.2.26 ElmRes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 139
5.2.27 ElmShnt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
5.2.28 ElmStactrl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
5.2.29 ElmSubstat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 156
5.2.30 ElmSvs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 160
5.2.31 ElmSym . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 161
5.2.32 ElmTerm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 164
5.2.33 ElmTow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 172
5.2.34 ElmTr2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 173
5.2.35 ElmTr3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 176
5.2.36 ElmTr4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 181
5.2.37 ElmTrain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 185
5.2.38 ElmTrb . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 185
5.2.39 ElmTrfstat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 186
5.2.40 ElmTrmult . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 189
5.2.41 ElmVac . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 192
5.2.42 ElmVoltreg . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 193
5.2.43 ElmVscmono . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 194
5.2.44 ElmXnet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 195
5.2.45 ElmZone . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 197
5.3 Station Elements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 200
5.3.1 StaCt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 200
5.3.2 StaCubic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 200
5.3.3 StaExtbrkmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 204
5.3.4 StaExtcmdmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 209
5.3.5 StaExtdatmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 214
5.3.6 StaExtfmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 219
5.3.7 StaExtfuelmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 224
5.3.8 StaExtimea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 229
5.3.9 StaExtpfmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 234
3

---

CONTENTS CONTENTS
5.3.10 StaExtpmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 239
5.3.11 StaExtqmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 245
5.3.12 StaExtsmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 250
5.3.13 StaExttapmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 255
5.3.14 StaExtv3mea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 260
5.3.15 StaExtvmea . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 266
5.3.16 StaSwitch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 271
5.4 Commands . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 272
5.4.1 ComAddlabel . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 273
5.4.2 ComAddon . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 273
5.4.3 ComAmpacity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 285
5.4.4 ComArcreport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 285
5.4.5 ComAuditlog . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 287
5.4.6 ComBoundary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 287
5.4.7 ComCapo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 288
5.4.8 ComCimdbexp . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 289
5.4.9 ComCimdbimp . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 290
5.4.10 ComCimtogrid . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 292
5.4.11 ComCimvalidate . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 295
5.4.12 ComConreq . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 300
5.4.13 ComContingency . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 301
5.4.14 ComCoordreport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 307
5.4.15 ComCosim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 324
5.4.16 ComDllmanager . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 324
5.4.17 ComDpl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 325
5.4.18 ComFlickermeter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 331
5.4.19 ComGenrelinc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 331
5.4.20 ComGridtocim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 332
5.4.21 ComHostcap . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 337
5.4.22 ComImport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 338
5.4.23 ComInc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 338
5.4.24 ComLdf . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 340
5.4.25 ComLink . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 342
5.4.26 ComMerge . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 344
5.4.27 ComMot . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 350
5.4.28 ComNmink . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 351
5.4.29 ComOmr . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 352
5.4.30 ComOpc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 353
5.4.31 ComOutage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 354
5.4.32 ComPfdimport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 356
4

---

CONTENTS CONTENTS
5.4.33 ComPrjconnector . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 356
5.4.34 ComProtgraphic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 357
5.4.35 ComPvcurves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 357
5.4.36 ComPython . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 358
5.4.37 ComRed . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 361
5.4.38 ComRel3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 362
5.4.39 ComRelpost . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 364
5.4.40 ComRelreport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 365
5.4.41 ComReltabreport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 365
5.4.42 ComReport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 366
5.4.43 ComRes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 367
5.4.44 ComShc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 368
5.4.45 ComShctrace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 370
5.4.46 ComSim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 373
5.4.47 ComSimoutage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 375
5.4.48 ComStationware . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
5.4.49 ComSvgexport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 381
5.4.50 ComSvgimport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 382
5.4.51 ComTablereport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 382
5.4.52 ComTasks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 383
5.4.53 ComTececo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 391
5.4.54 ComTececocmp . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 391
5.4.55 ComTransfer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 393
5.4.56 ComUcte . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 394
5.4.57 ComUcteexp . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 395
5.4.58 ComWr . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 398
5.5 Settings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 399
5.5.1 SetCluster . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 399
5.5.2 SetColscheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 400
5.5.3 SetDatabase . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 407
5.5.4 SetDataext . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 407
5.5.5 SetDeskpage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 409
5.5.6 SetDesktop . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 410
5.5.7 SetDistrstate . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 419
5.5.8 SetFilt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 420
5.5.9 SetLevelvis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 420
5.5.10 SetLvscale . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 423
5.5.11 SetParalman . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 423
5.5.12 SetPath . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 424
5.5.13 SetPrj . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 427
5

---

CONTENTS CONTENTS
5.5.14 SetScenario . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 428
5.5.15 SetSelect . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 429
5.5.16 SetTabgroup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 432
5.5.17 SetTboxconfig . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 438
5.5.18 SetTime . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 439
5.5.19 SetUser . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 441
5.5.20 SetVipage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 441
5.6 Others . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 445
5.6.1 BlkDef . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 445
5.6.2 BlkSig . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 448
5.6.3 ChaVecfile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 448
5.6.4 CimArchive . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 449
5.6.5 CimModel . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 450
5.6.6 CimObject . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 457
5.6.7 GrpPage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 466
5.6.8 IntAddonvars . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 471
5.6.9 IntCase . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 477
5.6.10 IntComtrade . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 479
5.6.11 IntComtradeset . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 486
5.6.12 IntDataset . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 492
5.6.13 IntDocument . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 493
5.6.14 IntDplmap . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 494
5.6.15 IntDplvec . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 497
5.6.16 IntEvt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 499
5.6.17 IntExtaccess . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 500
5.6.18 IntGate . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 501
5.6.19 IntGrf . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 501
5.6.20 IntGrfgroup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 502
5.6.21 IntGrflayer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 503
5.6.22 IntGrfnet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 512
5.6.23 IntIcon . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 514
5.6.24 IntLibrary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 515
5.6.25 IntMat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 515
5.6.26 IntMon . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 522
5.6.27 IntNndata . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 524
5.6.28 IntNnet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 524
5.6.29 IntOutage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 525
5.6.30 IntPlannedout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 527
5.6.31 IntPrj . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 528
5.6.32 IntPrjfolder . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 540
6

---

CONTENTS CONTENTS
5.6.33 IntQlim . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 542
5.6.34 IntRas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 543
5.6.35 IntReport . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 544
5.6.36 IntRunarrange . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 556
5.6.37 IntScenario . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 556
5.6.38 IntScensched . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 560
5.6.39 IntScheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 562
5.6.40 IntSscheduler . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 564
5.6.41 IntSstage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 565
5.6.42 IntSubset . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 568
5.6.43 IntSym . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 569
5.6.44 IntTemplate . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 570
5.6.45 IntThrating . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 570
5.6.46 IntUrl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 571
5.6.47 IntUser . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 572
5.6.48 IntUserman . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 573
5.6.49 IntVec . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 574
5.6.50 IntVecobj . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 577
5.6.51 IntVersion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 578
5.6.52 IntViewbookmark . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 580
5.6.53 PltAxis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 580
5.6.54 PltBiasdiff . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 581
5.6.55 PltComplexdata . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 582
5.6.56 PltDataseries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 583
5.6.57 PltImpedancerx . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 585
5.6.58 PltLegend . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 586
5.6.59 PltLinebarplot . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 586
5.6.60 PltNetgraphic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 591
5.6.61 PltOvercurrent . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 592
5.6.62 PltPowerpq . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 593
5.6.63 PltTitle . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 594
5.6.64 PltVectorplot . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 595
5.6.65 RelChar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 598
5.6.66 RelFuse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 598
5.6.67 RelLogdip . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 599
5.6.68 RelLogic . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 599
5.6.69 RelToc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 600
5.6.70 RelZpol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 600
5.6.71 ScnFreq . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 601
5.6.72 ScnFrt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 603
7

---

CONTENTS CONTENTS
5.6.73 ScnSpeed . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 604
5.6.74 ScnSync . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 606
5.6.75 ScnVar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 608
5.6.76 ScnVolt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 609
5.6.77 StoMaint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 611
5.6.78 TriCont . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 612
5.6.79 TriDisc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 612
5.6.80 TriFile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 612
5.6.81 TriVal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 613
5.6.82 TypAsmo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 613
5.6.83 TypCtcore . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 614
5.6.84 TypLne . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 615
5.6.85 TypMdl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 615
5.6.86 TypQdsl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 616
5.6.87 TypTr2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 618
5.6.88 VisPath . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 619
5.6.89 VisPcompdiffplt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 621
5.6.90 VisPlottz . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 622
5.6.91 VisValue . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 624
Index 625
8

---

CHAPTER 1. GENERAL DESCRIPTION
# 1 # General Description
This reference manual describes the syntax of all available functions and methods provided
by the PowerFactory module. The used Python interface version is 2 (new in PowerFactory
2016). For syntax of the Python interface version 1 (PowerFactory 15.x) please use the DPL
reference with the extended return values.
Note: function calls with named arguments are not yet supported.
Please refer to the PowerFactory User Manual for general information about Python as script-
ing language and its usage.
1

---

CHAPTER 2. POWERFACTORY MODULE
# 2 # PowerFactory # Module
Overview
__version__
GetApplication
GetApplicationExt
__version__
Holds the version of PowerFactory e.g. "17.0.9" for PowerFactory 2017 SP7.
powerfactory.__version__
GetApplication
This function is deprecated, because PowerFactory will not be closed regularly (so the log file
will not be closed). Please use GetApplicationExt().
Creates a powerfactory.Application object and returns it. When the Python script is started from
external PowerFactory will be started. Please hold the created application object as long as
you use PowerFactory from Python and do not call this function twice.
Application powerfactory.GetApplication([str username = None,]
[str password = None,]
[str commandLineArguments = None])
ARGUMENTS
username (optional)
Name of the user to log in to PowerFactory (default None). None enforces the
default behaviour as if PowerFactory was started via shortcut.
password (optional)
The password for the user which should be logged in (default None). None omits
the password.
commandLineArguments (optional)
Additional command line options (default None). These need to be specified in
the same way as if PowerFactory was started via a command shell. None omits
the command line arguments.
RETURNS
Application object on success, otherwise None.
2

---

CHAPTER 2. POWERFACTORY MODULE
SEE ALSO
GetApplicationExt()
GetApplicationExt
Same as powerfactory.GetApplication() but throwing an exception with an error code when
PowerFactory was not able to start. Furthermore if PowerFactory exits due to an error, power-
factory.ExitError can be caught in an Python script for doing clean-up. A detailed description of
all error codes can be found in the Error Codes documentation.
When PowerFactory was started by a Python script from external and the application object
is deleted then PowerFactory is terminated but the current process keeps running. In this
situation it is not possible to start PowerFactory again in the same process.
Application powerfactory.GetApplicationExt([str username = None,]
[str password = None,]
[str commandLineArguments = None])
RETURNS
Application object on success. In the error case an exception with a detailed error code is
thrown.
EXAMPLE
The following example starts PowerFactory from external and handles initialisation errors:
import sys;
sys.path.append(r"C:\Program Files\DIgSILENT\PowerFactory 2017\python\3.6")
import powerfactory
try:
app = powerfactory.GetApplicationExt()
# ... some calculations ...
except powerfactory.ExitError as error:
print(error)
print('error.code = %d' % error.code)
SEE ALSO
GetApplication()
3

---

CHAPTER 3. APPLICATION METHODS
# 3 # Application Methods
Overview
ActivateProject
ClearRecycleBin
CommitTransaction
ConvertGeometryStringToMDL
CreateFaultCase
CreateProject
DecodeColour
DefineTransferAttributes
DeleteUntouchedObjects
EncodeColour
ExecuteCmd
GetActiveCalculationStr
GetActiveNetworkVariations
GetActiveProject
GetActiveScenario
GetActiveScenarioScheduler
GetActiveStages
GetActiveStudyCase
GetAllUsers
GetAttributeDescription
GetAttributeUnit
GetAvailableAttributes
GetAvailableAttributesAsJson
GetBorderCubicles
GetBrowserSelection
GetCalcRelevantObjects
GetCalculationBalancedMode
GetCalculationDescription
GetCalculations
GetCalculationsAsJson
GetClassDescription
GetClassId
GetCurrentDiagram
GetCurrentScript
GetCurrentSelection
GetCurrentUser
GetCurrentZoomScaleLevel
GetDataFolder
GetDesktop
GetDiagramSelection
GetFlowOrientation
GetFromStudyCase
4

---

CHAPTER 3. APPLICATION METHODS
GetGlobalLibrary
GetInterfaceVersion
GetLanguage
GetLocalLibrary
GetMem
GetObjectByDbObjectKey
GetProjectFolder
GetRecordingStage
GetSettings
GetSummaryGrid
GetTouchedObjects
GetTouchingExpansionStages
GetTouchingStageObjects
GetTouchingVariations
GetUnitPrefixFactor
GetUserManager
GetUserSettings
Hide
ImportDz
ImportSnapshot
IsAttributeModeInternal
IsLdfValid
IsNAN
IsRmsValid
IsScenarioAttribute
IsShcValid
IsSimValid
IsWriteCacheEnabled
LicenceHasModule
LoadProfile
MarkInGraphics
MigrateAllProjects
OutputFlexibleData
PostCommand
PrepForUntouchedDelete
Rebuild
ReloadProfile
ResetCalculation
ResGetData
ResGetDescription
ResGetFirstValidObject
ResGetFirstValidObjectVariable
ResGetFirstValidVariable
ResGetIndex
ResGetMax
ResGetMin
ResGetNextValidObject
ResGetNextValidObjectVariable
ResGetNextValidVariable
ResGetObject
ResGetUnit
ResGetValueCount
ResGetVariable
ResGetVariableCount
ResLoadData
ResReleaseData
5

---

CHAPTER 3. APPLICATION METHODS
ResSortToVariable
SaveAsScenario
SearchObjectByForeignKey
SearchObjectsByCimId
SelectToolbox
SetAttributeInRootAndStageObjects
SetAttributeModeInternal
SetInterfaceVersion
SetShowAllUsers
SetWriteCacheEnabled
Show
SplitLine
StatFileGetXrange
StatFileResetXrange
StatFileSetXrange
WriteChangesToDb
ActivateProject
Activates a project with its name.
int Application.ActivateProject(str name)
ARGUMENTS
name Name ("Project"), full qualified name ("Project.IntPrj") or full qualified path
("\User\Project.IntPrj") of a project.
RETURNS
0 on success and 1 if project can not be found or activated.
ClearRecycleBin
Clears the recylce bin of currently logged in user.
None Application.ClearRecycleBin()
CommitTransaction
Writes pending changes to database.
While a script is running none of the changes are written to the database unless the script
terminates. PowerFactory can be forced to write all pending changes to the database using
this function.
None Application.CommitTransaction()
ConvertGeometryStringToMDL
Conversion of string geometry used in PowerFactory versions < 23.
str Application.ConvertGeometryStringToMDL(str orgString,
DataObject intGrfOrLayer)
6

---

CHAPTER 3. APPLICATION METHODS
ARGUMENTS
orgString String to be converted.
intGrfOrLayer
IntGrf or IntGrflayer which contains the text.
RETURNS
The converted MDL-string.
CreateFaultCase
Create fault cases from the given elements.
int Application.CreateFaultCase(set elms,
int mode,
[int createEvt = 0],
[DataObject folder = None]
)
ARGUMENTS
elms Selected elements to create fault cases.
mode How the fault cases are created:
0 Single fault case containing all elements.
1 n-1 (multiple cases).
2 n-2 (multiple cases).
3 Collecting coupling elements and create fault cases for line couplings.
createEvt (optional)
Switch event:
0 Do NOT create switch events (default).
1 Create switch events.
folder (optional)
Folder in which the fault case is stored.
RETURNS
0 On success.
1 On error.
CreateProject
Creates a new Project inside the parent object. The default project stored in the Configura-
tion/Default folder will be copied and if it contains any Study Cases the first will be used instead
of creating a new one. If desired, a new grid can also be created. Returns the newly created
project.
DataObject Application.CreateProject(str projectName,
str gridName,
[DataObject parent = None])
DataObject Application.CreateProject(str projectName,
[DataObject parent = None])
7

---

CHAPTER 3. APPLICATION METHODS
ARGUMENTS
projectName
Name of the new project. Leave empty to open up the IntPrj dialog and let the
user enter a name.
gridName
Name of the grid that‘s created for the new project. Use an empty string to open
up the ElmNet dialog and let the user enter a name.
Leave out this argument completely to not create a grid.
parent The parent for the new project. Can be omitted to use the currently logged on user
as default.
DecodeColour
Decodes a colour value stored in PowerFactory’s internal colour representation, and splits it into
its RGBA components.
[int red,
int green,
int blue,
int alpha] Application.DecodeColour(int encodedColour)
ARGUMENTS
encodedColour
Colour value given in PowerFactory’s internal colour representation, as read from
any colour attribute.
red (out) Red colour channel. Range [0,255].
green (out)
Green colour channel. Range [0,255].
blue (out) Blue colour channel. Range [0,255].
alpha (out)
Colour transparency. Range [0,255], with 0 being fully transparent and 255 being
fully opaque.
DefineTransferAttributes
Defines for a given classname the attributes for blockwise access via DataObject.GetAttributes()
and DataObject.SetAttributes().
None Application.DefineTransferAttributes(str classname,
str attributes
)
ARGUMENTS
classname
Name of a class.
attributes Comma separated names of attributes.
8

---

CHAPTER 3. APPLICATION METHODS
SEE ALSO
DataObject.GetAttributes(), DataObject.SetAttributes()
DeleteUntouchedObjects
Delete all objects stored in the grid (or stored in set) which are not modified. Requires call
of PrepForUntouchedDelete() first, see Application.PrepForUntouchedDelete(). Hint: function
should only be used when a variation is active. For details please contact support.
int Application.DeleteUntouchedObjects(DataObject grid)
int Application.DeleteUntouchedObjects(list grids)
EncodeColour
Encodes an RGBA colour value into PowerFactory’s internal colour representation. The re-
turned value is meant to be assigned to a colour attribute.
int Application.EncodeColour(int red,
int green,
int blue,
[int alpha = 255])
ARGUMENTS
red Red colour channel. Must be in the range [0,255].
green Green colour channel. Must be in the range [0,255].
blue Blue colour channel. Must be in the range [0,255].
alpha(optional)
Colour transparency. Must be in the range [0,255], with 0 being fully transparent
and 255 being fully opaque.
RETURNS
The encoded colour value. This value can be assigned to any colour attribute.
ExecuteCmd
Executes given command string as it would be executed if typed directly into the Input Window.
Current script will continue after the command has been executed.
This function is mainly intended for testing purpose and should be used by experienced users
only.
None Application.ExecuteCmd(str command)
ARGUMENTS
command
The command string
9

---

CHAPTER 3. APPLICATION METHODS
GetActiveCalculationStr
Gets the “string ID” of the currently valid calculation.
str Application.GetActiveCalculationStr()
RETURNS
String ID of the currently valid calculation, see Application.GetCalculations().
SEE ALSO
Application.GetCalculations(), Application.GetCalculationDescription(),
Application.GetCalculationBalancedMode(), Application.GetCalculationsAsJson() (not avail-
able in DPL)
GetActiveNetworkVariations
Returns all active variations for the 'Network Data' folder.
list Application.GetActiveNetworkVariations()
RETURNS
Returns currently active IntScheme objects. Set is empty in case of no scheme being
currently active.
GetActiveProject
This function returns the currently active project.
DataObject Application.GetActiveProject()
RETURNS
Returns currently active IntPrj object or None in case of no project being currently active.
GetActiveScenario
Returns the currently active scenario. None is returned if there is no active scenario.
DataObject Application.GetActiveScenario()
RETURNS
Returns currently active IntScenario object or None in case of no scenario being currently
active.
GetActiveScenarioScheduler
Returns currently active scenario scheduler.
DataObject Application.GetActiveScenarioScheduler()
RETURNS
Returns currently active IntScensched object or None in case of no scheduler being currently
active.
10

---

CHAPTER 3. APPLICATION METHODS
GetActiveStages
Returns all active stages currently active for a given folder, e.g. 'Network Data' folder.
list Application.GetActiveStages([DataObject variedFolder = None])
ARGUMENTS
variedFolder (optional)
Folder for which all active stages will be returned; by default, the project folder
'Network Data' is taken.
RETURNS
Returns currently active IntSstage objects. Set is empty in case of no stages being currently
active.
GetActiveStudyCase
Returns the active Study Case. None is returned if there is no active study case.
DataObject Application.GetActiveStudyCase()
RETURNS
The active study case (IntCase object) or None.
RETURNS
Returns currently active IntCase object or None in case of no study case being currently
active.
GetAllUsers
Returns all known users, regardless of any Data Manager filters.
list Application.GetAllUsers([int forceReload = 0])
ARGUMENTS
forceReload
0 Default, returns the cached state if function was called before.
1 Forces the cache to be cleared, may impact performance.
RETURNS
Returns a container with all known users.
GetAttributeDescription
Returns the description of an attribute.
str Application.GetAttributeDescription(str classname,
str name,
int short = 0)
11

---

CHAPTER 3. APPLICATION METHODS
ARGUMENTS
classname
Name of a class.
name Name of an attribute.
short 0 Return long attribute description (default).
1 Return short attribute description.
RETURNS
None For an invalid class or attribute name.
str Long or short attribute description.
SEE ALSO
Application.GetAttributeUnit()
GetAttributeUnit
Returns the unit of an attribute e.g. km, MW. . . .
str Application.GetAttributeUnit(str classname,
str name
)
ARGUMENTS
classname
Name of a class.
name Name of an attribute.
RETURNS
None For an invalid class or attribute name.
str Attribute unit.
SEE ALSO
Application.GetAttributeDescription()
GetAvailableAttributes
Gets all variables available for a class.
str Application.GetAvailableAttributes(str className,
[str calculation,]
[int balanced,]
[str nameSpace])
ARGUMENTS
className
Name of a PowerFactory class
calculation (optional)
Calculation page value, see Application.GetCalculations()
Empty Attributes for all calculations (default)
12

---

CHAPTER 3. APPLICATION METHODS
Set Only attributes for given calculation. Please note that for "basic" you
will get all calculation results that are available for all calculations (names-
pace ’b’). In case you want to get the input attributes, please use the
namespace filter ’e’.
balanced (optional)
Calculation type (only considered if calculation is set).
0 Unbalanced calculation
1 Balanced calculation (default)
nameSpace (optional)
Attribute namespace
Empty Attributes for all namespaces (default)
Set Only attributes of given namespace.
Namespace Attribute group
e Input data (built-in)
p Input data (data extensions)
b Calculation quantities (independent of calculation)
c Calculation quantities (results)
m Calculation quantities (results per connection)
n Calculation quantities (results per bus)
s Calculation quantities (signals and states)
x Calculation quantities (user-defined)
RETURNS
List of attribute names with one attribute name per line.
GetAvailableAttributesAsJson
Gets attributes available for a class with additional information as string in JSON format.
JSON schema:
{
"$schema": "http://json-schema.org/draft/2019-09/schema",
"title": "Attributes",
"type": "object",
"required": ["class", "attributes"],
"properties": {
"class": {
"type": "string"
},
"attributes": {
"type": ["array", "null"],
"items": {
"type": "object"
},
"required": ["namespace", "name", "instances"],
"properties": {
"namespace": {
"type": "string"
},
13

---

CHAPTER 3. APPLICATION METHODS
"name": {
"type": "string"
},
"busses": {
"type": "array",
"items": {
"type": "string"
}
},
"instances": {
"type": "array",
"items": {
"type": "object"
},
"properties": {
"description": {
"type": string
},
"unit": {
"type": "string"
},
"data_type": {
"type": "string"
},
"subindex_dimension": {
"type": "integer
},
"phases": {
"type": "array",
"items": {
"type": "string"
}
},
"functions": {
"type": "array",
"items": {
"type": "string"
}
},
"statistics": {
"type": "array",
"items": {
"type": "string"
}
},
"signal_type": {
"type": "string"
},
"calculations_balanced": {
"type": "array of strings"
},
"calculations_unbalanced": {
"type": "array of strings"
}
}
}
14

---

CHAPTER 3. APPLICATION METHODS
}
}
}
}
The resulting JSON could look like (attribute list is elided):
{
"class": "ElmLne",
"attributes": [
{
"namespace": "e",
"name": "loc_name",
"instances": [
{
"description": "Name",
"unit": null,
"data_type": "string",
},
]
},
{
"namespace": "m",
"name": "uinet",
"busses": ["bus1", "bus2],
"instances": [
{
"description":
"Phase Voltage, Imaginary Part, referred to network",
"unit": "p.u.",
"data_type": "double",
"phases": ["A", "B", "C"],
"calculations_balanced": [],
"calculations_unbalanced": ["ldf"],
"model": "BasMon_ldf_rst"
},
{
"description":
"Phase Voltage, Imaginary Part, referred to network",
"unit": "p.u.",
"data_type": "double",
"calculations_balanced":
["ldf", "dcldf", "dccontopf", "optcapo"],
"calculations_unbalanced": [],
"model": "BasMon_ldf_sym"
},
]
},
{
"namespace": "s",
"name": "iL1",
"instances": [
{
"description": "Line-Current (bus1)",
"unit": "",
15

---

CHAPTER 3. APPLICATION METHODS
"data_type": "double",
"functions": ["dt"],
"signal_type": "STATE, continuous",
"calculations_balanced": [],
"calculations_unbalanced": ["emt"],
"model": "CalLnedcshc_ins_rst"
}
]
},
...
]
}
str Application.GetAvailableAttributesAsJson(str className,
[str calculation,]
[int balanced,]
[str nameSpace,]
[str properties])
ARGUMENTS
className
Name of a PowerFactory class
calculation (optional)
Calculation page value, see Application.GetCalculations()
Empty Attributes for all calculations (default)
Set Only attributes for given calculation. Please note that for "basic" you
will get all calculation results that are available for all calculations (names-
pace ’b’). In case you want to get the input attributes, please use the
namespace filter ’e’.
balanced (optional)
Calculation type (only considered if calculation is set).
0 Unbalanced calculation
1 Balanced calculation (default)
nameSpace (optional)
Attribute namespace, see Application.GetAvailableAttributes()
Empty Attributes for all namespaces (default)
Set Only attributes of given namespace
properties (optional)
Comma separated list of JSON attribute instance property keys to be serialized,
see JSON schema above.
Empty All available properties (default)
Set Only given properties
RETURNS
Attribute information in JSON format.
16

---

CHAPTER 3. APPLICATION METHODS
EXAMPLE
The following script gets all calculation bus results ("m:*") available for the class ElmLne
in balanced load flow and includes only the properties description and unit in the resulting
JSON:
import powerfactory
app = powerfactory.GetApplicationExt()
attributes = app.GetAvailableAttributesAsJson("ElmLne", "ldf", 1, "m",
"description,unit");
SEE ALSO
Application.GetAvailableAttributes() Application.GetCalculations()
GetBorderCubicles
This function returns the border cubicles of the parent station of passed element topologically
reachable from that element.
A cubicle (StaCubic) is considered to be a border cubicle if it resides inside the station
• and points to an element that sits outside the station
• or to a branch element that is connected to a terminal outside the station.
list Application.GetBorderCubicles(DataObject element)
ARGUMENTS
element Element from which the search for border cubicles starts
RETURNS
A set, containing border cubicles StaCubic. If the element does not reside in any substation
or no border cubicles exist, the set is empty.
GetBrowserSelection
Returns all objects marked in the “on top” Data Manager (Browser, right side). In comparison to
Application.GetCurrentSelection() this is independently of how the script is executed.
list Application.GetBrowserSelection()
RETURNS
Objects marked in the “on top” Data Manager (Browser, right side).
SEE ALSO
Application.GetCurrentSelection(), Application.GetDiagramSelection()
17

---

CHAPTER 3. APPLICATION METHODS
GetCalcRelevantObjects
Returns all currently calculation relevant objects, i.e. the objects which are used by the calcula-
tions.
The set of objects depends on active study case, active grid(s) and variation(s).
In contrast to DataObject.IsCalcRelevant() it does not return objects of the active study case
e.g. simulation events (Evt*).
list Application.GetCalcRelevantObjects([str nameFilter = "*.*",]
[int includeOutOfService = 1,]
[int topoElementsOnly = 0,]
[int bAcSchemes = 0])
ARGUMENTS
nameFilter (optional)
(Class) name filter. Wildcards are supported. Multiple filters to be separated by
comma ’,’. Must not contain a backslash ’\’.
If omitted, all objects are returned (corresponds to ’*.*’).
Examples for valid filter strings:
• ’ElmTerm’
• ’A*.ElmTerm’
• ’*.ElmLod,*.ElmSym’
includeOutOfService (optional)
Flag whether to include out of service objects. Default is 1 (=included).
topoElementsOnly (optional)
Flag to filter for topology relevant objects only. Default is 0 (=all objects).
bAcSchemes (optional)
Flag to include hidden objects in active schemes. Default is 0 (=not included).
RETURNS
The currently calculation relevant objects, according to the given arguments. The order of
the set is undefined.
SEE ALSO
DataObject.IsCalcRelevant()
GetCalculationBalancedMode
Gets balanced/unbalanced mode for a calculation.
int Application.GetCalculationBalancedMode(str calculationId)
ARGUMENTS
calculationId
Calculation string ID, see Application.GetCalculations().
RETURNS
0 Calculation is available as balanced and unbalanced
1 Calculation is only available as balanced
2 Calculation is only available as unbalanced
18

---

CHAPTER 3. APPLICATION METHODS
SEE ALSO
Application.GetCalculations(), Application.GetActiveCalculationStr(),
Application.GetCalculationDescription(), Application.GetCalculationsAsJson() (not available
in DPL)
GetCalculationDescription
Gets the description text for a calculation as displayed on the pages of the object dialogs.
str Application.GetCalculationDescription(str calculationId)
ARGUMENTS
calculationId
Calculation string ID, see Application.GetCalculations().
RETURNS
Description text.
SEE ALSO
Application.GetCalculations(), Application.GetActiveCalculationStr(),
Application.GetCalculationBalancedMode(), Application.GetCalculationsAsJson() (not avail-
able in DPL)
GetCalculations
Gets “string IDs” of all calculations available.
String ID Dialog Page Name balanced unbalanced
basic Basic Data X
ldf Load Flow AC X X
dcldf Load Flow DC X
lvldf Low Voltage Load Flow X X
acsens AC Load Flow Sensitivities X X
dcsens DC Load Flow Sensitivities X
shc Short-Circuit VDE/IEC X X
shcfull Short-Circuit Complete X X
shcansi Short-Circuit ANSI X X
shc61363 Short-Circuit IEC61363 X
shcdc Short-Circuit DC X
accont Contingency Analysis AC X
dccont Contingency Analysis DC X
acldfsweep Quasi-dynamic Simulation AC X X
dcldfsweep Quasi-dynamic Simulation DC X
rms RMS-Simulation X X
emt EMT-Simulation X
modal Modal/Eigenvalue Analysis X
prot Protection X X
arcflash Arc Flash Calculation X X
cabsize Cable Sizing: International Standard X X
cabsizerf Cable Sizing: User Defined X X
19

---

CHAPTER 3. APPLICATION METHODS
cabsizevf Cable Sizing: Verification X X
cabamp Cable Amplicity X X
harm Power Quality/Harmonics X X
fsweep Frequency Sweep X X
dachcz Connection Request D-A-CH-CZ X
bdew Connection Request BDEW X
vde4100 Connection Request VDE 4100/4105 X
vde4110 Connection Request VDE 4110 X
topo Tie Open Point Opt. X X
mvplan Voltage Profile Optimisation X
balance Phase Balance Optimisation X
optcapo Optimal Capacitor Placement X X
backbone Backbone Calculation X
rel Reliability X
omr Optimal Manual Restoration X
optrcs Optimal RCS Placement X
genrel Generation Adequacy X
cntrest Contingency Restoration Analysis X
hostcap Hosting Capacity Analysis X
powpark Power Park Energy Analysis X
acsto Probabilistic Load Flow AC X X
dcsto Probabilistic Load Flow DC X
acopfsto Probabilistic OPF AC X
dcopfsto Probabilistic OPF DC X
dcopfctsto Probabilistic OPF with Contingencies DC X
opf Optimal Power Flow AC X
dcopf Optimal Power Flow DC X
dccontopf OPF with Contingencies DC X
acuc Unit Commitment AC X
dcuc Unit Commitment DC X
placeopt Optimal Equipment Placement X
est State Estimation X X
motstart Motor Starting Calculation X X
usercalc User defined calculation X
tececo Techno-Economical Calculation X
str Application.GetCalculations()
RETURNS
List of calculation string IDs with one ID per line.
SEE ALSO
Application.GetActiveCalculationStr(), Application.GetCalculationDescription(),
Application.GetCalculationBalancedMode(), Application.GetCalculationsAsJson() (not avail-
able in DPL)
20

---

CHAPTER 3. APPLICATION METHODS
GetCalculationsAsJson
Gets all calculations available including additional information in JSON format.
JSON schema:
{
"$schema": "http://json-schema.org/draft/2019-09/schema",
"title": "Calculation Pages",
"type": "object",
"required": ["calculation_pages"],
"properties":
{
"calculation_pages":
{
"type": "array",
"items":
{
"type": "object"
},
"required":
["id", "description", "balanced", "unbalanced", "group"],
"properties":
{
"id":
{
"type": "string"
},
"description":
{
"type": "string"
},
"balanced":
{
"type": "boolean"
},
"unbalanced":
{
"type": "boolean"
},
"group":
{
"type": "string"
}
}
}
}
}
str Application.GetCalculationsAsJson()
RETURNS
Calculation information in JSON format.
21

---

CHAPTER 3. APPLICATION METHODS
SEE ALSO
Application.GetCalculations(), Application.GetActiveCalculationStr(),
Application.GetCalculationDescription(), Application.GetCalculationBalancedMode()
GetClassDescription
Returns a description for a PowerFactory class.
str Application.GetClassDescription(str name)
ARGUMENTS
name Name of a PowerFactory class
RETURNS
Returns the description of a valid PowerFactory class, otherwise an empty string.
GetClassId
Returns a class identifier number.
Each class name corresponds to one unique number. The mapping of class name might
be different for different build numbers of PowerFactory , but it is guaranteed that it will not
changed while an Api instance exists. (Do not keep these numbers static, get them dynamically
in your code using this method).
int Application.GetClassId(str className)
ARGUMENTS
className
Class name e.g. "ElmTerm".
0 Class name invalid.
>0 Class id of valid class name.
GetCurrentDiagram
This function offers access to the current diagram object (IntGrfnet).
DataObject Application.GetCurrentDiagram()
GetCurrentScript
Returns the current script (ComPython).
DataObject Application.GetCurrentScript()
RETURNS
The current script (ComPython) or None if started from external.
22

---

CHAPTER 3. APPLICATION METHODS
GetCurrentSelection
Returns all objects marked in the “on top” Data Manager (Browser, right side) or diagram when
the script is executed via the right-click menu entry ’Execute Script’. When the script is executed
e.g via the edit dialog or via a toolbar button then it always returns an empty selection.
list Application.GetCurrentSelection()
RETURNS
Objects marked in the “on top” Data Manager (Browser, right side) or diagram.
SEE ALSO
Application.GetBrowserSelection(), Application.GetDiagramSelection()
GetCurrentUser
Returns the PowerFactory user of current session.
DataObject Application.GetCurrentUser()
RETURNS
Returns an IntUser object, never None.
GetCurrentZoomScaleLevel
Returns the zoom or scale level of the currently active diagram. If the active diagram is geo-
graphic, then the scale level is returned, otherwise the zoom level is returned.
int Application.GetCurrentZoomScale()
RETURNS
Zoom or scale level of the active diagram as integer.
• For geographic diagrams the scale level is returned. E.g. returns 50000 if 1:50000 is in
the zoom/ratio combo box
• For all other diagrams the zoom level is returned. E.g. returns 150 if 150
A value of -1 is returned in case of no open diagram.
GetDataFolder
This function returns the folder in which the network data for the given class are stored.
DataObject Application.GetDataFolder(str classname,
[int iCreate = 0])
ARGUMENTS
classname
Classname of the elements:
ElmBmu
ElmArea
ElmZone
23

---

CHAPTER 3. APPLICATION METHODS
ElmRoute
ElmOwner
ElmOperator
ElmFeeder
ElmCircuit
ElmBoundary
IntScales
iCreate(optional)
0 The folder is searched and returned if found. If the folder does not
exist, None is returned (default).
1 The folder is created if it does not exist. The found or created folder is
returned.
RETURNS
The network data folder, which is found or created.
SEE ALSO
DataObject.IsNetworkDataFolder()
GetDesktop
Returns the currently active Desktop.
DataObject Application.GetDesktop()
RETURNS
The desktop object
GetDiagramSelection
Returns all objects marked in the “on top” diagram. In comparison to
Application.GetCurrentSelection() this is independently of how the script is executed.
list Application.GetDiagramSelection()
RETURNS
Objects marked in the “on top” diagram.
SEE ALSO
Application.GetCurrentSelection(), Application.GetBrowserSelection()
GetFlowOrientation
This function returns the flow orientation setting of the active project.
int Application.GetFlowOrientation()
24

---

CHAPTER 3. APPLICATION METHODS
RETURNS
-1 No project is active
0 Flow orientation of active project is “MIXED MODE”
1 Flow orientation of active project is “LOAD ORIENTED”
2 Flow orientation of active project is “GENERATOR ORIENTED”
GetFromStudyCase
Returns the first found object of class “className” from the currently active study case. The
object is created when no object of the given name and/or class was found.
For commands the returned instance corresponds to the one that is used if opened via the main
menue load-flow, short-circuit, transient simulation, etc.,
DataObject Application.GetFromStudyCase(str className)
ARGUMENTS
className
Class name of the object (“Class”), optionally preceded by an object name without
wildcards and a dot (“Name.Class”).
RETURNS
The found or created object.
GetGlobalLibrary
Returns the global library for object-types of class “ClassName”. ClassName may be omitted,
in which case the complete global library folder is returned.
DataObject Application.GetGlobalLibrary([str ClassName = ""])
ARGUMENTS
ClassName (optional)
The classname of the objects for which the library folder is sought
RETURNS
The libary folder
SEE ALSO
Application.GetLocalLibrary()
GetInterfaceVersion
Returns the currently set interface version.
It holds the value set with SetInterfaceVersion() or the interface version from the current script
(parameter ’interfaceVersion’) if the python script is executed from within PowerFactory.
Have a look into the PowerFactor user manual to get more informations about the interface
version of a script.
int Application.GetInterfaceVersion()
25

---

CHAPTER 3. APPLICATION METHODS
RETURNS
The currently set interface version or 0 if PowerFactory is started from external and SetInter-
faceVersion() is not called.
GetLanguage
Returns a string for the current program language setting.
str Application.GetLanguage()
RETURNS
en English
de German
es Spanish
fr French
ru Russian
cn Simplified Chinese
tr Turkish
GetLocalLibrary
Returns the local library for object-types of class “ClassName”. ClassName may be omitted, in
which case the complete local library folder is returned.
DataObject Application.GetLocalLibrary([str ClassName = ""])
ARGUMENTS
ClassName (optional)
The classname of the objects for which the library folder is sought
RETURNS
The libary folder
SEE ALSO
Application.GetGlobalLibrary()
GetMem
Allows to trace memory consumption (current working set size).
int Application.GetMem([int calculateDelta=0],
[int inMegaByte=0]
)
ARGUMENTS
calculateDelta (optional)
Measure absolute memory consumption if 0, measure the delta since the last time
it was called if 1 (default: 0).
inMegaByte (optional)
Returns consumption in byte if 0, in megabyte if 1 (default: 0).
26

---

CHAPTER 3. APPLICATION METHODS
RETURNS
The current working set size or the delta since the last call.
GetObjectByDbObjectKey
Returns the object for an Object Key.
DataObject Application.GetObjectByDbObjectKey(DataObject projectOrLibrary,
str dbObjectKey)
ARGUMENTS
projectOrLibrary
Project or library
dbObjectKey
The Object Key in the database
RETURNS
DataObject The object in the project/library with that Object Key if existing.
None Otherwise.
SEE ALSO
DataObject.GetDbObjectKey()
GetProjectFolder
Returns the project folder of a given type of active project. For each type (except ‘Generic’)
there exist not more than one folder per type.
DataObject Application.GetProjectFolder(str type, [int create = 0])
ARGUMENTS
type Type of the corresponding project folder. See IntPrjfolder.GetProjectFolderType()
for a list of possible values.
create Optional, default=0. Determines whether folder shall be created if it does not exist
(1=create, 0=don’t create).
RETURNS
An IntPrjFolder object. If no project is currently active or project folder of this type does not
exist and ’create’ is not given as 0, None is returned.
GetRecordingStage
Returns the currently active recording scheme stage.
DataObject Application.GetRecordingStage()
RETURNS
An IntSstage object; None if there is no recording stage.
27

---

CHAPTER 3. APPLICATION METHODS
GetSettings
Offers read-only access to some selected PowerFactory settings.
str Application.GetSettings(str key)
ARGUMENTS
key
Key Return type Description
username string Name of logged-in user
installationdir string Fully qualified path of installation directory of PowerFac-
tory
workingdir string Fully qualified path of working directory of PowerFactory
tempdir string Fully qualified path of temporary directory used by PowerFac-
tory
sessionid integer ID of current session
db_driver string Name of used database driver
logfile string Path of current log file
RETURNS
Value of settings as string
GetSummaryGrid
Returns the summary grid in the currently active Study Case. The summary grid is the combi-
nation of all active grids in the study case.
DataObject Application.GetSummaryGrid()
RETURNS
A ElmNet object, or a 'None ' object when no grids are active
GetTouchedObjects
Gets all root objects added, modified or deleted in the given variations and expansion stages.
list Application.GetTouchedObjects(object varOrStage)
list Application.GetTouchedObjects(list varsAndStages)
ARGUMENTS
varOrStage
Variation or expansion stage.
varsAndStages
Variations and expansion stages.
RETURNS
Matching root objects.
28

---

CHAPTER 3. APPLICATION METHODS
GetTouchingExpansionStages
Gets all expansion stages in which at least one of the given objects is added, modified or
deleted.
list Application.GetTouchingExpansionStages(object rootObject)
list Application.GetTouchingExpansionStages(list rootObjects)
ARGUMENTS
rootObject
Root object.
rootObjects
Root objects.
RETURNS
Matching expansion stages.
GetTouchingStageObjects
Gets all stage objects adding, modifying or deleting one of the given objects.
list Application.GetTouchingStageObjects(object rootObject)
list Application.GetTouchingStageObjects(list rootObjects)
ARGUMENTS
rootObject
Root object.
rootObjects
Root objects.
RETURNS
Matching expansion stages.
GetTouchingVariations
Gets all variations in which at least one of the given objects is added, modified or deleted.
list Application.GetTouchingVariations(object rootObject)
list Application.GetTouchingVariations(list rootObjects)
ARGUMENTS
rootObject
Root objects.
rootObjects
Root objects.
RETURNS
Matching variations.
29

---

CHAPTER 3. APPLICATION METHODS
GetUnitPrefixFactor
Get the factor for the given unit prefix, e.g. "k" or "M".
double Application.GetUnitPrefixFactor(str unitPrefix)
ARGUMENTS
unitPrefix The unit prefix:
Symbol a f p n u m
Name atto femto pico nano micro milli -
Factor 10
−18 
10
−15 
10
−12 
10
−9 
10
−6 
10
−3 
1
Symbol k M G T P E
Name kilo mega giga tera peta exa
Factor 10
3 
10
6 
10
9 
10
12 
10
15 
10
18
RETURNS
The factor for the given unit prefix or 0 for not supported unit prefixes.
SEE ALSO
DataObject.GetAttributeUnitPrefix(), DataObject.GetAttributeUnitPrefixFactor()
GetUserManager
Offers access to the user manager object (IntUserman) stored in the configuration folder.
DataObject Application.GetUserManager()
RETURNS
The user manager object
GetUserSettings
Convient routine to get the settings object (SetUser) of a user.
object Application.GetUserSettings([object user = None])
ARGUMENTS
user (optional)
If current user that executes the function is Administrator, passing a user object
(IntUser) will return the corresponding setting object for that user.
Note: For normal users, the argument is ignored and always the setting object of
current user is returned.
RETURNS
Returns the settings object (SetUser) for a user.
Hide
Hides the PowerFactory application window.
None Application.Hide()
30

---

CHAPTER 3. APPLICATION METHODS
SEE ALSO
Application.Show()
ImportDz
Imports a DZ file. Overwrites data if it already exists.
[int errorCode,
list importedObjects] Application.ImportDz(DataObject target,
str dzFilePath)
ARGUMENTS
target Target object for imported data.
dzFilePath
Path to the DZ file that should be imported.
importedObjects (out)
Collection of top-level objects imported.
RETURNS
0 Success
-1 Wrong file extension
nonzero Import failed
ImportSnapshot
Imports a Snapshot DZS file.
[int errorCode,
list importedObjects ] Application.ImportSnapshot(str dzsFilePath)
ARGUMENTS
dzsFilePath
Path to the DZ file that should be imported.
importedObjects (out)
Collection of top-level objects imported.
RETURNS
0 Success
-1 Wrong file extension
nonzero Import failed
IsAttributeModeInternal
Returns whether the attribute values are accessed as internally stored.
int Application.IsAttributeModeInternal()
31

---

CHAPTER 3. APPLICATION METHODS
RETURNS
0 Attribute values accessed as displayed in PowerFactory (unit conversion ap-
plied).
1 Attribute values accessed as internally stored.
SEE ALSO
Application.SetAttributeModeInternal()
IsLdfValid
Checks to see if the last load-flow results are still valid and available.
int Application.IsLdfValid()
RETURNS
0 if no load-flow results are available
IsNAN
Checks whether a double value is NAN (not a number).
int Application.IsNAN(float value)
ARGUMENTS
value Double value to check.
RETURNS
Returns 1, if value is NAN, 0 otherwise.
IsRmsValid
Checks to see if the last RMS simulation results are still valid and available.
int Application.IsRmsValid()
RETURNS
0 if no RMS simulation results are available
IsScenarioAttribute
Checks if a given attribute of a given class is recorded in scenario. It does not check whether a
concrete instance is recorded at all. The check is just performed against the scenario configu-
ration and is independent of a concrete scenario.
int Application.IsScenarioAttribute(str classname, str attributename)
ARGUMENTS
classname
Name of a PowerFactory class.
attributename
Name of an attribute of given class.
32

---

CHAPTER 3. APPLICATION METHODS
RETURNS
1 If attribute is scenario relevant according to current scenario configuration.
0 If attribute is not scenario relevant.
IsShcValid
Checks to see if the last short-circuit results are still valid and available.
int Application.IsShcValid()
RETURNS
0 if no short-circuit results are available
IsSimValid
Checks to see if the last simulation results are still valid and available.
int Application.IsSimValid()
RETURNS
0 if no simulation results are available
IsWriteCacheEnabled
Returns whether or not the cache method for optimizing performances is enabled. For more
informations, see Application.SetWriteCacheEnabled().
int Application.IsWriteCacheEnabled()
RETURNS
0 Write cache is disabled.
1 Write cache is enabled.
SEE ALSO
Application.SetWriteCacheEnabled(), Application.WriteChangesToDb()
LicenceHasModule
Checks whether the current licence contains a module.
The following licence module abbreviations can be used:
• ai - Artificial Intelligence
• anaredefas - ANAREDE/ANAFAS Export
• arcflash - Arc-Flash Analysis
• c37 - C37 Simulation Interface
• cabOpt - Cable Analysis
• cimEentso - CIM Import/Export (ENTSO-E Profile)
33

---

CHAPTER 3. APPLICATION METHODS
• cimEentsoCorp - CIM Import/Export (ENTSO-E Profile) - corp.
• cimIentso - CIM Import (ENTSO-E Profile)
• conrequest - Connection Request Assessment
• contingency - Contingency Analysis
• cosim - Co-Simulation Interface
• crypt - DPL/DSL/QDSL Encryption
• dist - Distance Protection
• distr - Distribution Network Tools
• econom - Economic Analysis Tools
• fmuexp - FMU Model Export
• harm - Power Quality and Harmonic Analysis
• integral - Integral Export
• masterstation - PFM Master Station
• motstart - Motor Starting Functions
• muld - Multi-User Database
• netred - Network Reduction
• opc - OPC Interface
• opfact - OPF (Economic Dispatch)
• opfreact - OPF (Reactive Power Optimisation)
• paramid - System Parameter Identification
• probAnalysis - Probabilistic Analysis
• prot - Time-Overcurrent Protection
• psse - PSS/E Export
• qdynsim - Quasi - Dynamic Simulation
• reli - Reliablity and Restoration Analysis
• script - Scripting and Automation
• smallsig - Small Signal Stability (Eigenvalue Analysis)
• stab - Stability Analysis Functions (RMS)
• stabemt - Electromagnetic Transients (EMT)
• staest - State Estimation
• transmission - Transmission Network Tools
• unitcomm - Unit Commitment and Dispatch Optimisation
int Application.LicenceHasModule(str module)
34

---

CHAPTER 3. APPLICATION METHODS
ARGUMENTS
module Abbreviated name of the licence module, e.g. "prot". See list above.
RETURNS
1 Module is contained in the current licence. Corresponding functionality can be
used.
0 Module is not contained in the current licence.
LoadProfile
Activates a profile for current user. This corresponds to the select profile action via main menu
“TOOLS-Profiles”.
int Application.LoadProfile(str profileName)
ARGUMENTS
profileName
Name of profile to be loaded.
RETURNS
0 On error, e.g. profile with given name not found.
1 On success.
SEE ALSO
Application.ReloadProfile()
MarkInGraphics
This function is not supported in GUI-less mode.
Marks all objects in the diagram in which the elements are found by hatch crossing them.
None Application.MarkInGraphics(list objects,
[int searchOpenedDiagramsOnly = 0])
ARGUMENTS
objects Objects to be marked.
searchOpenedDiagramsOnly (optional)
Search can be restricted to currently shown diagrams on the desktop, instead of
all diagrams.
0 Searching all diagrams, not only the ones which are currently shown
on the desktop. If there is more than one occurrence the user will be
prompted which diagrams shall be opened (default).
1 Only search in currently opened diagrams and open the first diagram
in which the elements were found.
35

---

CHAPTER 3. APPLICATION METHODS
MigrateAllProjects
Migrates all projects in the database to the current PowerFactory version. In multi-user databases
this function can be run only as Administrator user.
int Application.MigrateAllProjects()
RETURNS
0 On success.
1 On error.
OutputFlexibleData
Outputs the Flexible Data of the given objects to the output window.
Has identical functionality to that implemented in the Object Filter dialogue, whereby the user
can right-click on a single row or multiple rows in a Flexible Data page and select Output
. . . Flexible Data. The OutputFlexibleData() function assumes that the user has already defined
a Flexible Data page for the objects in the set. Upon execution of this function, all Flexible
Data defined for the objects in the set is output to the PowerFactory output window in a tabular
format.
None Application.OutputFlexibleData(list objects,
[str flexibleDataPage = ''])
ARGUMENTS
objects Objects to output the Flexible Data for.
flexibleDataPage (optional)
Name of the Flexible Data page to be outputed. If multiple Flexible Data pages
are defined and no or an empty string is given then a dialog to select a Flexible
Data page is shown.
PostCommand
Adds a command as string to the command pipe of the “input window”. The posted command
string will be executed after the currently running script has finished.
None Application.PostCommand(str commandString)
None Application.PostCommand(DataObject command)
ARGUMENTS
commandString
A command as string e.g ’exit’ for ComExit.
command
A command. Internally the command is converted to a command string including
all its properties.
36

---

CHAPTER 3. APPLICATION METHODS
PrepForUntouchedDelete
Mark (as not modified) all objects stored in the grid (or stored in set). Required for function
Application.DeleteUntouchedObjects().
None Application.PrepForUntouchedDelete(DataObject grid)
None Application.PrepForUntouchedDelete(list grids)
Rebuild
Rebuilds the currently visible single line diagram or plot.
None Application.Rebuild([int iMode = 1])
ARGUMENTS
iMode (optional)
0 Draws graphic objects only
1 (default) Reads graphic objects (IntGrf) from database and draws
2 For single line diagrams: Reads graphic objects (IntGrf) from database,
re-calculates intersections and draws.
For plot pages: Adjust view to page format and re-create plots.
ReloadProfile
Reloads currently selected user profile. (See main menue “TOOLS-Profiles”)
None Application.ReloadProfile()
SEE ALSO
Application.LoadProfile()
ResetCalculation
Resets all calculations and deletes all calculation results.
Results that have been written to result objects (for display in graphs) will not be destroyed. All
results that are visible in the single line diagrams, however, will be destroyed.
None Application.ResetCalculation()
SEE ALSO
Application.IsAutomaticCalculationResetEnabled(),
Application.SetAutomaticCalculationResetEnabled()
ResGetData
This function is deprecated. Please use ElmRes.GetValue() or IntComtrade.GetValue() in-
stead.
[int error,
float d ] Application.ResGetData(DataObject resultObject,
int iX,
[int col])
37

---

CHAPTER 3. APPLICATION METHODS
ResGetDescription
This function is deprecated. Please use ElmRes.GetDescription() or
IntComtrade.GetDescription() instead.
str Application.ResGetDescription(DataObject resultObject,
int col,
[int ishort])
ResGetFirstValidObject
This function is deprecated. Please use ElmRes.GetFirstValidObject() instead.
int Application.ResGetFirstValidObject(DataObject resultFile,
int row,
[str classNames,]
[str variableName,]
[float limit,]
[int limitOperator,]
[float limit2,]
[int limitOperator2])
int Application.ResGetFirstValidObject([DataObject resultFile,]
[int row,]
[list objects])
ResGetFirstValidObjectVariable
This function is deprecated. Please use ElmRes.GetFirstValidObjectVariable() instead.
int Application.ResGetFirstValidObjectVariable(DataObject resultFile,
[str variableNames])
ResGetFirstValidVariable
This function is deprecated. Please use ElmRes.GetFirstValidVariable() instead.
int Application.ResGetFirstValidVariable(DataObject resultFile,
int row,
[str variableNames])
ResGetIndex
This function is deprecated. Please use ElmRes.FindColumn() or IntComtrade.FindColumn()
instead.
int Application.ResGetIndex(DataObject resultFile,
DataObject obj,
[str varName])
int Application.ResGetIndex(DataObject resultFile,
DataObject obj,
[int colIndex])
int Application.ResGetIndex(DataObject resultFile,
[str varName,]
[int colIndex])
38

---

CHAPTER 3. APPLICATION METHODS
ResGetMax
This function is deprecated. Please use ElmRes.FindMaxInColumn() or
IntComtrade.FindMaxInColumn() instead.
[int row,
float value] Application.ResGetMax(DataObject resultFile,
int col)
ResGetMin
This function is deprecated. Please use ElmRes.FindMinInColumn() or
IntComtrade.FindMinInColumn() instead.
[int row,
float value] Application.ResGetMin(DataObject resultFile,
int col)
ResGetNextValidObject
This function is deprecated. Please use ElmRes.GetNextValidObject() instead.
int Application.ResGetNextValidObject(DataObject resultFile,
[str classNames,]
[str variableName,]
[float limit,]
[int limitOperator,]
[float limit2,]
[int limitOperator2])
int Application.ResGetNextValidObject(DataObject resultFile,
list objects)
ResGetNextValidObjectVariable
This function is deprecated. Please use ElmRes.GetNextValidObjectVariable() instead.
int Application.ResGetNextValidObjectVariable(DataObject resultFile,
[str variableNames])
ResGetNextValidVariable
This function is deprecated. Please use ElmRes.GetNextValidVariable() instead.
int Application.ResGetNextValidVariable(DataObject resultFile,
[str variableNames])
ResGetObject
This function is deprecated. Please use ElmRes.GetObject() instead.
DataObject Application.ResGetObj(DataObject resultObject,
int col)
39

---

CHAPTER 3. APPLICATION METHODS
ResGetUnit
This function is deprecated. Please use ElmRes.GetUnit() or IntComtrade.GetUnit() instead.
str Application.ResGetUnit(DataObject resultObject,
int col)
ResGetValueCount
This function is deprecated. Please use ElmRes.GetNumberOfRows() or
IntComtrade.GetNumberOfRows() instead.
int Application.ResGetValueCount(DataObject resultObject,
[int col])
ResGetVariable
This function is deprecated. Please use ElmRes.GetVariable() or IntComtrade.GetVariable()
instead.
str Application.ResGetVariable(DataObject resultObject,
int col)
ResGetVariableCount
This function is deprecated. Please use ElmRes.GetNumberOfColumns() or
IntComtrade.GetNumberOfColumns() instead.
int Application.ResGetVariableCount(DataObject resultObject)
ResLoadData
This function is deprecated. Please use ElmRes.Load() or IntComtrade.Load() instead.
None Application.ResLoadData(DataObject resultObject)
ResReleaseData
This function is deprecated. Please use ElmRes.Release() or IntComtrade.Release() instead.
None Application.ResReleaseData(DataObject resultObject)
ResSortToVariable
This function is deprecated. Please use ElmRes.SortAccordingToColumn() or
IntComtrade.SortAccordingToColumn() instead.
int Application.ResSortToVariable(DataObject resultObject,
int col)
40

---

CHAPTER 3. APPLICATION METHODS
SaveAsScenario
Saves the operational data or relevant network elements as a new scenario.
DataObject Application.SaveAsScenario(str pName,
int iSetActive)
ARGUMENTS
pName Name of the new scenario.
iSetActive
1 Activate the new scenario afterwards.
0 Do not activate the new scenario.
RETURNS
Returns newly created IntScenario object. None is returned in case of creation of a new
scenario was not allowed (e.g. no active project).
SearchObjectByForeignKey
Searches for an object by foreign key within an active project.
DataObject Application.SearchObjectByForeignKey(str foreignKey)
ARGUMENTS
foreignKey
Foreign key
RETURNS
Object if found, otherwise None.
SearchObjectsByCimId
Searches for objects by CIM RDF ID within an active project.
list Application.SearchObjectsByCimId(str cimId)
ARGUMENTS
cimId CIM RDF ID
RETURNS
Matching objects.
EXAMPLE
The following example shows how to search for objects by CIM RDF ID:
import powerfactory
app = powerfactory.GetApplicationExt()
objects = app.SearchObjectsByCimId("_17086487-56ba-4979-b8de-064025a6b4da")
for object in objects:
app.PrintInfo(object)
41

---

CHAPTER 3. APPLICATION METHODS
SelectToolbox
Sets tool box to be displayed at a switchable tool box group.
int Application.SelectToolbox(int toolbar,
str groupName,
str toolboxName)
ARGUMENTS
toolbar 1 Main tool bar
2 Drawing tool bar (SGL)
groupName
Name of tool box group.
toolboxName
Name of tool box to be selected.
RETURNS
0 On error, e.g. no matching tool box found.
1 On success.
SetAttributeInRootAndStageObjects
Sets an attribute value in all occurences of an object, i.e. in the root object and all stage objects
referring to that root object.
int Application.SetAttributeInRootAndStageObjects(DataObject obj,
str attributeName,
str value)
int Application.SetAttributeInRootAndStageObjects(list objs,
str attributeName,
str value)
ARGUMENTS
obj Object to be modified.
objs Objects to be modified.
attributeName
Name of attribute to be modified, including prefix and subindices.
value New attribute value.
RETURNS
0 OK
1 Error
SetAttributeModeInternal
Changes the way how attribute values are accessed.
None Application.SetAttributeModeInternal(int internalMode)
42

---

CHAPTER 3. APPLICATION METHODS
ARGUMENTS
internalMode 0 Access attribute values as displayed in PowerFactory (unit con-
version applied).
1 Access attribute values as internally stored.
SEE ALSO
Application.IsAttributeModeInternal()
SetInterfaceVersion
Sets the current interface version. Only values which can be set to the python script parameter
’interfaceVersion’ are allowed. Setting the interface version does not affect the parameter
’interfaceVersion’ of the current script.
Have a look into the PowerFactor user manual to get more informations about the interface
version of a script.
int Application.SetInterfaceVersion(int version)
ARGUMENTS
version interface version to be set
RETURNS
0 if the version is successfully set, otherwise 1.
SetShowAllUsers
Enables or disables the filtering of all available users in data manager. All users are only
visualised in data manager when enabled.
int Application.SetShowAllUsers(int enabled)
ARGUMENTS
enabled
0 Disabled, only Demo, Public Area Users and current user are shown
1 Enabled, all available users are listed
RETURNS
Returns previous setting.
1 If enabled before.
0 If disabled before.
43

---

CHAPTER 3. APPLICATION METHODS
SetWriteCacheEnabled
This function intends to optimize performances or disable the value consistency check of at-
tributes. In order to modify objects in PowerFactory , those must be set in a special edit mode
before any value can be changed. Switching back and forth between edit mode and stored
mode is time consuming; enabling the write cache flag will set objects in edit mode and they will
not be switched back until Application.WriteChangesToDb() is called.
Another purpose of this function is to disable the value consistency check executed whenever
an attribute is set. Note: Enabling the write cache delays the value consistency check until
Application.WriteChangesToDb() is called or the write cache is disabled. This might be required
when dependent attributes are set where the object is temporarily left in an invalid state until all
attributes are set. In DPL please use SetConsistencyCheck() for the same purpose.
None Application.SetWriteCacheEnabled(int enabled)
ARGUMENTS
enabled 0 Disables the write cache.
1 Enables the write cache.
SEE ALSO
Application.IsWriteCacheEnabled(), Application.WriteChangesToDb()
Show
Shows the PowerFactory application window (only possible with a full license, not supported
for engine licenses).
None Application.Show()
SEE ALSO
Application.Hide()
SplitLine
Splits the passed line or ElmBranch-object at a given position and inserts a new terminal. With
the optional parameters for specifying the bay end terminals of a substation it is possible to set
the new connection nodes within an already existing substation.
DataObject Application.SplitLine(DataObject Line,
[float percent = 50,]
[int createSwitchSide0 = 0,]
[int createSwitchSide1 = 0,]
[int graphicSplit = 0,]
[DataObject bayEndTerm1 = None,]
[DataObject bayEndTerm2 = None])
ARGUMENTS
double percent (optional)
Position in percent from the first connection side where line shall be split.
int createSwitchSide0 (optional - will be ignored if a substation is inserted)
0 (default) Do not create switch on first connection side. Will be ignored
if a ’bayEndTerm1’ or ’bayEndTerm2’ is set.
1 Create switch on first connection side.
44

---

CHAPTER 3. APPLICATION METHODS
int createSwitchSide1 (optional - will be ignored if a substation is inserted)
0 (default) Do not create switch on second connection side. Will be
ignored if a ’bayEndTerm1’ or ’bayEndTerm2’ is set.
1 Create switch on second connection side.
int graphicSplit (optional)
0 (default) Do not perform line split graphically.
1 Split line also graphically.
object bayEndTerm1 (optional - only needed when connecting into an existing substation)
First (bay end) terminal inside substation.
object bayEndTerm2 (optional - only needed when connecting into an existing substation)
Second (bay end) terminal inside substation.
RETURNS
Inserted terminal or None on error.
StatFileGetXrange
Gets the x-range for the statistic result file.
[int error,
float min,
float max] Application.StatFileGetXrange()
ARGUMENTS
min (out) First point in time considered in statistics.
max (out) Last point in time considered in statistics.
RETURNS
0 If time range of statistic result file was found.
1 On errors (There is no statistic result file).
StatFileResetXrange
Reset the user defined x-range of the statistic result file. The complete x-range will be consid-
ered in the statistic results after calling this function.
None Application.StatFileResetXrange()
StatFileSetXrange
Sets the user defined x-range of the statistic result file. The statistic results consider only the
given time range.
None Application.StatFileSetXrange(float min,
float max)
45

---

3.1. FILE SYSTEM CHAPTER 3. APPLICATION METHODS
ARGUMENTS
min First point in time to be considered in statistics.
max Last point in time to be considered in statistics.
WriteChangesToDb
This function combined with Application.SetWriteCacheEnabled() is meant to optimize perfor-
mances. If the write cache flag is enabled all objects remain in edit mode until WriteChangesToDb()
is called and all the modifications made to the objects are saved into the database.
None Application.WriteChangesToDb()
SEE ALSO
Application.SetWriteCacheEnabled(), Application.IsWriteCacheEnabled()
## 3.1 ## File System
Overview
GetInstallationDirectory
GetTemporaryDirectory
GetWorkspaceDirectory
GetInstallationDirectory
Returns the installation directory of PowerFactory .
str Application.GetInstallationDirectory()
RETURNS
Full path to installation directory of current PowerFactory .
DEPRECATED NAMES
GetInstallDir
SEE ALSO
Application.GetTemporaryDirectory(), Application.GetWorkspaceDirectory()
GetTemporaryDirectory
Returns the temporary directory of used by PowerFactory .
str Application.GetTemporaryDirectory()
RETURNS
Full path to a directory where temporary data can be stored. This directory is also used by
PowerFactory to store temporary data.
46

---

3.2. DATE/TIME CHAPTER 3. APPLICATION METHODS
DEPRECATED NAMES
GetTempDir
SEE ALSO
Application.GetWorkspaceDirectory(), Application.GetInstallationDirectory()
GetWorkspaceDirectory
Returns the workspace directory of PowerFactory .
str Application.GetWorkspaceDirectory()
RETURNS
Full path to the directory where currently used workspace is stored.
DEPRECATED NAMES
GetWorkingDir
SEE ALSO
Application.GetTemporaryDirectory(), Application.GetInstallationDirectory()
## 3.2 ## Date/Time
Overview
GetStudyTimeObject
GetStudyTimeObject
Returns the date and time object (SetTime) from the study case. This is the object being used
by the characteristics, scenarios, ...
RETURNS
SetTime or None.
47

---

3.3. DIALOGUE BOXES CHAPTER 3. APPLICATION METHODS
## 3.3 ## Dialogue Boxes
Overview
CloseTableReports
GetTableReports
ShowModalBrowser
ShowModalSelectBrowser
ShowModelessBrowser
UpdateTableReports
CloseTableReports
This function is not supported in GUI-less mode.
Closes all open table reports.
Please note: Table reports currently running one of their scripts are not closed.
None Application.CloseTableReports()
GetTableReports
This function is not supported in GUI-less mode.
Returns all open table reports.
list Application.GetTableReports()
ShowModalBrowser
This function is not supported in GUI-less mode.
Opens a modal browser window and lists all given objects.
None Application.ShowModalBrowser(list objects,
[int detailMode = 0,]
[str title = '',]
[str page = ''])
ARGUMENTS
objects Objects to be listed. The listing is in detailed mode, if only one kind of objects (e.g.
only ElmTerm) is contained.
detailMode (optional)
0 Show browser in normal mode (default).
1 Show browser in detail mode.
title (optional)
String for user defined window title. The default window title is shown when no or
an empty string is given.
page (optional)
Name of page to be shown in browser e.g. 'Flexible Data' (only in detailed mode).
The default page is shown when no or an empty string is given.
48

---

3.3. DIALOGUE BOXES CHAPTER 3. APPLICATION METHODS
ShowModalSelectBrowser
This function is not supported in GUI-less mode.
Opens a modal browser window and lists all given objects. The user can make a selection from
the list.
list Application.ShowModalSelectBrowser(list objects,
[str title,]
[str classFilter,]
[str page = ''])
ARGUMENTS
objects Objects to be listed. The listing is in detailed mode, if only one kind of objects (e.g.
only ElmTerm) is contained.
title (optional)
String for user defined window title. The default window title is shown when no or
an empty string is given.
classFilter (optional)
Class name filter. If set, only objects matching that filter will be listed in the dialog
e.g. ’Elm*’, ’ElmTr?’ or ’ElmTr2,ElmTr3’.
page (optional)
Name of page to be shown in browser e.g. 'Flexible Data' (only in detailed mode).
The default page is shown when no or an empty string is given.
RETURNS
Set of selected objects. The set is empty if “cancel” is pressed.
ShowModelessBrowser
This function is not supported in GUI-less mode.
Opens a modeless browser window and lists all given objects.
None Application.ShowModelessBrowser(list objects,
[int detailMode = 0,]
[str title = '',]
[str page = ''])
ARGUMENTS
objects Objects to be listed. The listing is in detailed mode, if only one kind of objects (e.g.
only ElmTerm) is contained.
detailMode (optional)
0 Show browser in normal mode (default).
1 Show browser in detail mode.
title (optional)
String for user defined window title. The default window title is shown when no or
an empty string is given.
page (optional)
Name of page to be shown in browser e.g. 'Flexible Data' (only in detailed mode).
The default page is shown when no or an empty string is given.
49

---

3.4. ENVIRONMENT CHAPTER 3. APPLICATION METHODS
UpdateTableReports
This function is not supported in GUI-less mode.
Updates all open table reports.
None Application.UpdateTableReports()
## 3.4 ## Environment
Overview
EchoOff
EchoOn
GetApplicationColourScheme
IsAutomaticCalculationResetEnabled
IsFinalEchoOnEnabled
SetAutomaticCalculationResetEnabled
SetFinalEchoOnEnabled
SetGraphicUpdate
SetGuiUpdateEnabled
SetProgressBarUpdatesEnabled
SetUserBreakEnabled
EchoOff
Freezes (de-activates) the user-interface. For each EchoOff(), an EchoOn() should be called.
An EchoOn() is automatically executed at the end of the execution of a ComDpl or ComPython.
This could be changed with Application.SetFinalEchoOnEnabled().
None Application.EchoOff()
SEE ALSO
Application.EchoOn(),
Application.IsFinalEchoOnEnabled(),
Application.SetFinalEchoOnEnabled()
EchoOn
Re-activates the user interface. For more informations see Application.EchoOff().
None Application.EchoOn()
SEE ALSO
Application.EchoOff(),
Application.IsFinalEchoOnEnabled(),
Application.SetFinalEchoOnEnabled()
50

---

3.4. ENVIRONMENT CHAPTER 3. APPLICATION METHODS
GetApplicationColourScheme
Returns the colour scheme used by the application.
int Application.GetApplicationColourScheme()
RETURNS
1 Light mode
2 Dark mode
IsAutomaticCalculationResetEnabled
Returns whether the automatic calculation reset while setting attributes is enabled. See Appli-
cation.SetAutomaticCalculationResetEnabled() for more informations.
int Application.IsAutomaticCalculationResetEnabled()
SEE ALSO
Application.SetAutomaticCalculationResetEnabled(), Application.ResetCalculation()
IsFinalEchoOnEnabled
Returns whether the automatic Application.EchoOn() at the end of each ComDpl or ComPython
is enabled.
int Application.IsFinalEchoOnEnabled()
RETURNS
1 Final Application.EchoOn() is enabled.
0 Final Application.EchoOn() is disabled.
SEE ALSO
Application.SetFinalEchoOnEnabled(), Application.EchoOn(), Application.EchoOff()
SetAutomaticCalculationResetEnabled
Enables or disables the automatic calculation reset while setting attributes.
In Python/API the automatic calculation reset is by default enabled. Thus changing an object
attribute could lead to a calculation reset, e.g. changing the scaling factor of a load, but do not
have to, e.g. renaming an object.
Even if the automatic calculation reset is disabled, changing the ”outserv” attribute of an arbitrary
network element or the ”on_off” attribute of a switch device resets automatically the current
calculation.
When the calculation is reset the load-flow will be calculated with a flat start. Thus switching
the automatic calculation reset off can be helpful e.g. when calculating a load-flow without a flat
start. On the other side it could lead to wrong results e.g. doing short-circuit calculations after
changing the short-circuit-location of a branch without calling Application.ResetCalculation().
None Application.SetAutomaticCalculationResetEnabled(int enabled)
51

---

3.4. ENVIRONMENT CHAPTER 3. APPLICATION METHODS
SEE ALSO
Application.IsAutomaticCalculationResetEnabled(), Application.ResetCalculation()
SetFinalEchoOnEnabled
Enables or disables the automatic Application.EchoOn() at the end of each ComDpl or ComPython.
None Application.SetFinalEchoOnEnabled(int enabled)
ARGUMENTS
enabled
1 Enables the final Application.EchoOn().
0 Disables the final Application.EchoOn().
SEE ALSO
Application.IsFinalEchoOnEnabled(), Application.EchoOn(), Application.EchoOff()
SetGraphicUpdate
Enables or disables the updates of the single line graphics.
None Application.SetGraphicUpdate(int enabled)
ARGUMENTS
enabled
0 disabled (graphic will not be updated automatically)
1 enabled
SetGuiUpdateEnabled
Enables or disables updates of the graphical user interface (e.g. application window) while the
script is running.
This can be useful to get maximum execution performance. However, the user interface might
look frozen and becomes not responsive.
Please note that the progress bar, which is located in the status bar of the application window,
is not affected by this. Updates of the progress bar can be enabled or disabled separately by
invoking Application.SetProgressBarUpdatesEnabled().
The updates will automatically be re-enabled after termination of the script. In case of sub-
scripts, the restore is done at termination of main script.
int Application.SetGuiUpdateEnabled(int enabled)
ARGUMENTS
enabled
0 Disables GUI updates.
1 Enables GUI updates.
52

---

3.4. ENVIRONMENT CHAPTER 3. APPLICATION METHODS
RETURNS
Previous state before the function was called
0 GUI updates were disabled before.
1 GUI updates were enabled before.
DEPRECATED NAMES
SetRescheduleFlag
SEE ALSO
Application.SetProgressBarUpdatesEnabled(), Application.SetGraphicUpdate()
SetProgressBarUpdatesEnabled
Enables or disables updates of the progress bar (located in the status bar of the application
window) while the script is running. Other components of the status bar are not affected.
If a script executes a high number of small, fast commands that report progress (noticable by
the progress bar repeatedly and quickly filling up), disabling progress bar updates can provide
an immense performance boost.
The updates will automatically be re-enabled after termination of the script. In case of sub-
scripts, the restore is done at termination of main script.
int Application.SetProgressBarUpdatesEnabled(int enabled)
ARGUMENTS
enabled
0 Disables progress bar updates.
1 Enables progress bar updates.
RETURNS
Previous state before the function was called
0 Progress bar updates were disabled before.
1 Progress bar updates were enabled before.
SEE ALSO
Application.SetGuiUpdateEnabled(), Application.SetGraphicUpdate()
SetUserBreakEnabled
Enables or disables the “Break” button of the main tool bar. After script execution it is disabled
automatically.
Disabling the “Break” button before executing a lot of Python code e.g a large loop can provide
an immense performance boost. Disabling the “Break” button does not lead to a further perfor-
mance improvement when the GUI updates are already disabled (see
Application.SetGuiUpdateEnabled()).
None Application.SetUserBreakEnabled(int enabled)
53

---

3.5. MATHEMATICS CHAPTER 3. APPLICATION METHODS
ARGUMENTS
enabled
0 Disables “Break” button.
1 Enable “Break” button.
DEPRECATED NAMES
SetEnableUserBreak
## 3.5 ## Mathematics
Overview
GetRandomNumber
GetRandomNumberEx
InvertMatrix
RndExp
RndGetMethod
RndGetSeed
RndNormal
RndSetup
RndUnifInt
RndUnifReal
RndWeibull
SetRandomSeed
GetRandomNumber
This function is marked as deprecated since PowerFactory 2017. Please use
Application.RndUnifReal() instead.
Draws a uniformly distributed random number. Uses the ’global random number generator’. If
x1 and x2 are omitted, the distribution will be uniform in the interval [0, 1]. If only x1 is given, the
distribution is uniform in [0, x1] and with both x1 and x2, the distribution is uniform in [x1, x2].
float Application.GetRandomNumber([float x1,]
[float x2])
ARGUMENTS
x1 (optional)
x2 not given: maximum; x1 and x2 given: minimum
x2 (optional)
maximum
RETURNS
A uniformly distributed random number
54

---

3.5. MATHEMATICS CHAPTER 3. APPLICATION METHODS
GetRandomNumberEx
This function is marked as deprecated since PowerFactory 2017. Please use
Application.RndUnifReal(), Application.RndNormal() or Application.RndWeibull() instead.
Draws a random number according to a specific probability distribution. Uses the ’global random
number generator’.
float Application.GetRandomNumberEx(int distribution,
[float p1,]
[float p2])
ARGUMENTS
distribution
0 uniform distribution
1 normal distribution
2 weibull distribution
else returns 0.0
p1 (optional)
distribution = 0 (uniform), argument p2 is also given: min
distribution = 0 (uniform), argument p2 is not given: max (min is as-
sumed to be 0).
distribution = 1 (normal) : mean
distribution = 2 (weibull) : scale
p2 (optional)
distribution = 0 (uniform) : max
distribution = 1 (normal) : stddev
distribution = 2 (weibull) : weibull
RETURNS
double Newly drawn random number from the specified distribution.
0.0 On failure e.g. non-supported mode.
InvertMatrix
This routine calculates the inverse matrix by the Gauss-Jordan method. It uses scaled partial
pivoting preceeded by column equilibration of the input matrix. The routine can be called in two
different versions:
• Real Inversion: Only one matrix, realP art, is provided as an input to the function. Then,
realP art is inverted and the result, realP art
−1
, is stored into the input matrix realP art on
success.
• Complex Inversion: Two matrices, realP art and imaginaryP art, are provided as inputs
to this function. Then, a complex matrix C is formed, with entries
C(i,j) = A(i,j) + j · imaginaryP art(i,j).
The complex matrix C is inverted and, on success, the resulting real part of C
−1 
is written
to realP art whereas the resulting imaginary part of C
−1 
is written to imaginaryP art.
Please note that realP art and imaginaryP art must have the same dimensions.
int Application.InvertMatrix(DataObject realPart,
[DataObject imaginaryPart])
55

---

3.5. MATHEMATICS CHAPTER 3. APPLICATION METHODS
ARGUMENTS
realPart If imaginaryPart is not set, realpart is the matrix to invert on input. In case of
success, it will be overwritten by the inverted input matrix. If imaginaryPart is set,
it holds the real part of the complex matrix to invert on input and is overwritten by
the real part of the inverted complex matrix on output.
imaginaryPart
If this is set, it should hold the imaginary part of the matrix to invert on input and
is overwritten by the imaginary part of the inverted matrix on output.
RETURNS
1 Matrix inversion failed. The provided input matrix is singular.
0 Matrix inversion was successful. Resulting inverted matrix returned in input ma-
trix/matrices.
RndExp
Returns a random number distributed according to exponential distribution with given rate. See
the example given in the DPL description of Application.RndSetup().
float Application.RndExp(float rate, [int rngNum])
ARGUMENTS
rate Rate of exponetial distribution.
rngNum (optional)
Number of the random number generator.
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
RETURNS
double Random number
RndGetMethod
Returns the used method of a random number generator. See the example given in the DPL
description of Application.RndSetup().
str Application.RndGetMethod([int rngNum])
ARGUMENTS
rngNum (optional)
Number of the random number generator of which the method type is returned.
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
RETURNS
string Name of the used method
56

---

3.5. MATHEMATICS CHAPTER 3. APPLICATION METHODS
RndGetSeed
Returns the used seed of a random number generator. See the example given in the DPL
description of Application.RndSetup().
int Application.RndGetSeed([int rngNum])
ARGUMENTS
rngNum (optional)
Number of the random number generator.
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
RETURNS
int Used seed
RndNormal
Returns a random number distributed according to normal distribution with given mean and
standard deviation. See the example given in the DPL description of Application.RndSetup().
float Application.RndNormal(float mean, float stddev, [int rngNum])
ARGUMENTS
mean Mean of normal distribution.
stddev Standard deviation of normal distribution.
rngNum (optional)
Number of the random number generator.
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
RETURNS
double Random number
RndSetup
Initializes a random number generator. Allows to choose:
1. Whether to seed automatically or not.
2. The seed, if not automatically seeded.
3. The type or random number generator.
4. The random number generator to use.
Supported types of random number generators:
1. Mersenne Twister,
2. Linear Congruential,
57

---

3.5. MATHEMATICS CHAPTER 3. APPLICATION METHODS
3. Additive Lagged Fibonacci.
Internally a vector of random number generators is used. These can be accessed via the
number passed as last argument. Number 0 corresponds to the ’global random number gener-
ator’, updated also in ComInc and ComGenrelinc. Numbers 1,2, . . . will access different random
number generators, which can be setup individually.
None Application.RndSetup(int seedAutomatic,
[int seed],
[int rngType],
[int rngNum])
ARGUMENTS
seedAutomatic
Seed the random number generator automatically
0 Do not seed automatically.
1 Seed automatically.
seed (optional)
Seed for the random number generator. (default: 0) Note, that for the Additive
Lagged Fibonacci generator, only the seeds 0,...,9 are supported.
rngType (optional)
Type of random number generator
0 Mersenne Twister (recommended) (default).
1 Linear Congruential.
2 Additive Lagged Fibonacci.
rngNum (optional)
Number of random number generator to be used
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
RndUnifInt
Returns a random number distributed according to uniform distribution on the set of numbers
{min, . . . , max}. See the example given in the DPL description of Application.RndSetup().
int Application.RndUnifInt(int min, int max, [int rngNum])
ARGUMENTS
min Smallest possible number
max Largest possible number
rngNum (optional)
Number of the random number generator.
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
58

---

3.5. MATHEMATICS CHAPTER 3. APPLICATION METHODS
RETURNS
int Random number
RndUnifReal
Returns a random number distributed according to uniform distribution on the intervall [min,max].
See the example given in the DPL description of Application.RndSetup().
float Application.RndUnifReal(float min, float max, [int rngNum])
ARGUMENTS
min Lower endpoint of interval [min, max]
max Upper endpoint of interval [min, max]
rngNum (optional)
Number of the random number generator.
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
RETURNS
double Random number
RndWeibull
Returns a random number distributed according to Weibull distribution with given shape and
scale parameters. See the example given in the DPL description of Application.RndSetup().
float Application.RndWeibull(float shape, float scale, [int rngNum])
ARGUMENTS
shape Shape parameter of Weibull distribution.
scale Scale parameter of Weibull distribution.
rngNum (optional)
Number of the random number generator.
0 (default) ’Global random number generator’.
1, 2, ... Other random number generators accessible via this number.
RETURNS
double Random number
SetRandomSeed
This function is marked as deprecated since PowerFactory 2017. Please use
Application.RndSetup() instead.
Initializes the ’global random number generator’ as Additive Lagged Fibonacci random number
generator. Sets the seed for the random number generator. One out of 10 predefined initializa-
tion seeds can be selected.
None Application.SetRandomSeed(int seed)
59

---

3.6. OUTPUT WINDOW CHAPTER 3. APPLICATION METHODS
ARGUMENTS
seed seed 0..9
## 3.6 ## Output Window
Overview
ClearOutputWindow
FlushOutputWindow
GetOutputWindow
PrintError
PrintInfo
PrintPlain
PrintWarn
SetOutputWindowState
ClearOutputWindow
Clears the output window.
None Application.ClearOutputWindow()
FlushOutputWindow
Calling this function ensures that all previously printed and potentially buffered messages are
visible in the output window.
None Application.FlushOutputWindow()
EXAMPLE
import powerfactory
app = powerfactory.GetApplicationExt()
app.PrintInfo('It is not guaranteed that this message is \
shown immediately in the output window as it could be buffered.')
# After this call all previously printed messages
# are guaranteed to be visible in the output window.
app.FlushOutputWindow()
GetOutputWindow
Returns the PowerFactory Output Window.
OutputWindow Application.GetOutputWindow()
RETURNS
An instance of the class OutputWindow.
60

---

3.6. OUTPUT WINDOW CHAPTER 3. APPLICATION METHODS
EXAMPLE
import powerfactory
app = powerfactory.GetApplicationExt()
outputWindow = app.GetOutputWindow()
outputWindow.Print(powerfactory.OutputWindow.MessageType.Plain,
"Hello World!")
PrintError
Prints a message as error into the PowerFactory Output Window. See OutputWindow.Print()
for more informations.
None Application.PrintError(str message)
PrintInfo
Prints a message as information into the PowerFactory Output Window. See OutputWin-
dow.Print() for more informations.
None Application.PrintInfo(str message)
PrintPlain
Prints a message as normal text into the PowerFactory Output Window. See OutputWin-
dow.Print() for more informations.
None Application.PrintPlain(str message)
PrintWarn
Prints a message as warning into the PowerFactory Output Window. See OutputWindow.Print()
for more informations.
None Application.PrintWarn(str message)
SetOutputWindowState
Changes the display state of the output window.
None Application.SetOutputWindowState(int newState)
ARGUMENTS
newState
0 Minimized output window.
1 Maximized output window.
-1 Restore previous state.
61

---

CHAPTER 4. OUTPUT WINDOW
# 4 # Output Window
Overview
Clear
Flush
GetContent
Print
Save
SetState
Clear
Clears the output window.
None OutputWindow.Clear()
Flush
Calling this function ensures that all previously printed and potentially buffered messages are
visible in the output window.
None OutputWindow.Flush()
GetContent
Returns the content (unfiltered or filtered) of the output window.
[str] OutputWindow.GetContent()
[str] OutputWindow.GetContent(MessageType filter)
ARGUMENTS
filter (optional)
If given, then only text from messages of this type will be returned.
RETURNS
List of texts of output window messages (unfiltered or filtered).
SEE ALSO
OutputWindow.Print()
62

---

CHAPTER 4. OUTPUT WINDOW
Print
Prints a message as normal text, as information, as warning or as error into the PowerFactory
Output Window.
None OutputWindow.Print(str message)
None OutputWindow.Print(MessageType type, str message)
ARGUMENTS
type Type of message to print:
OutputWindow.MessageType.Plain Normal text.
OutputWindow.MessageType.Info Information.
OutputWindow.MessageType.Warn Warning.
OutputWindow.MessageType.Error Error.
The message is printed as normal text if no message type is given.
message Message to print.
EXAMPLE
import powerfactory
app = powerfactory.GetApplicationExt()
outputWindow = app.GetOutputWindow()
outputWindow.Print(powerfactory.OutputWindow.MessageType.Plain,
"Hello World!")
Save
Saves the content of current output window to a file.
None OutputWindow.Save(str filePath)
ARGUMENTS
filePath Full file name with path e.g. d:\data\output.txt. Possible file formats are html, txt
and out.
SetState
Changes the display state of the output window.
None OutputWindow.SetState(int newState)
ARGUMENTS
newState
0 Minimized output window.
1 Maximized output window.
-1 Restore previous state.
63

---

CHAPTER 5. OBJECT METHODS
# 5 # Object Methods
## 5.1 ## General Methods
Overview
AddCopy
CopyData
CreateObject
Delete
Energize
GetAttribute
GetAttributeDescription
GetAttributeLength
GetAttributes
GetAttributeShape
GetAttributeType
GetAttributeUnit
GetAttributeUnitPrefix
GetAttributeUnitPrefixFactor
GetChildren
GetClassName
GetCombinedProjectSource
GetConnectedElements
GetConnectionCount
GetContents
GetControlledNode
GetCubicle
GetDbObjectId
GetDbObjectKey
GetDbProjectId
GetFullName
GetImpedance
GetInom
GetNode
GetOperator
GetOwner
GetParent
GetReferences
GetRegion
GetSupplyingSubstations
GetSupplyingTransformers
GetSupplyingTrfstations
GetSystemGrounding
GetUnom
64

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
GetZeroImpedance
HasAttribute
HasReferences
HasResults
IsCalcRelevant
IsDeleted
IsEarthed
IsEnergized
IsHidden
IsInFeeder
IsNetworkDataFolder
IsNode
IsObjectActive
IsObjectModifiedByVariation
Isolate
IsOutOfService
IsReducible
IsShortCircuited
MarkInGraphics
Move
PasteCopy
PurgeUnusedObjects
ReportUnusedObjects
SearchObject
SetAttribute
SetAttributeInRootAndStageObjects
SetAttributeLength
SetAttributes
SetAttributeShape
ShowEditDialog
ShowModalSelectTree
SwitchOff
SwitchOn
WriteChangesToDb
AddCopy
Adds a copy of a single object or a set of objects to this object (= target object).
When copying a single object it is possible to give the new name. The new name will be
concatenated by the given name parts.
The target object must be able to receive a copy of the objects.
Copying a set of objects will respect all internal references between those objects. Copying a
set of lines and their types, for example, will result in a set of copied lines and line types, where
the copied lines will use the copied line types.
When source object(s) and target object are inside different projects the method DataOb-
ject.PasteCopy() has to be used instead, since it adapts all references automatically.
DataObject DataObject.AddCopy(DataObject objectToCopy,
[int|str partOfName0,]
[...])
DataObject DataObject.AddCopy(list objectsToCopy)
65

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
ARGUMENTS
objectToCopy
Object to copy.
objectNameParts (optional)
Specifies one or more segments to be concatenated to form the name of the new
copy. Usually, this parameter is set to the desired name of the copied object, but
providing multiple segments can be useful for adding indices or other identifiers to
the object name.
objectsToCopy
Set of objects to copy.
RETURNS
Returns the copy that has been created on success or None, when copying a single object.
SEE ALSO
DataObject.PasteCopy(), DataObject.Move(), Application.Delete()
EXAMPLE
The following example creates three copies of an object received as script input argument.
The resulting copies will be named ’Copied Object 0’, ’Copied Object 1’, ’Copied Object 2’:
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
targetFolder = script.targetFolder
sourceObject = script.sourceObject
for i in range(3):
copy = targetFolder.AddCopy(sourceObject, "Copied Object ", i)
app.PrintInfo(f"Copied {str(sourceObject)} to {str(copy)}")
CopyData
Copies all parameters except for loc_name and containers from one object to another.
None DataObject.CopyData(DataObject source)
ARGUMENTS
source Object from which parameters are to be copied
RETURNS
0 ok
1 error
66

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
CreateObject
Creates a new object of given class and name in the target object. The object name will be
concatenated by the given object name parts. The target object must be able to store an object
of the given class in its content otherwise the currently running script will stop with an error.
DataObject DataObject.CreateObject(str className,
[int|str objectNamePart0,]
[...]
)
ARGUMENTS
className
The class name of the object to create.
objectNameParts (optional)
Parts of the name of the object to create (without classname) which will be con-
catenated to the object name.
RETURNS
object Newly created object.
None When no object was created.
Delete
Deletes the object from the database. The object is not destroyed but moved to the recycle bin.
int DataObject.Delete()
RETURNS
0 Object successfully deleted.
̸= 0 Deletion failed e.g. not allowed.
SEE ALSO
DataObject.CreateObject()
Energize
Performs an “energize” action on the network element. This corresponds to removing earthings
from current region (if any) followed by a “switch on” action on the element.
The action is identical to that in the context menue.
[int error,
list changedSwitches] DataObject.Energize([int resetRA])
ARGUMENTS
changedSwitches (optional, out)
All switches whose switching state was changed by the action are filled into this
set.
resetRA (optional)
Determines whether an active running arrangement that would prevent switching
action should be deactivated or not.
67

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
1 All running arrangements that cause blocking of relevant switches are
applied and reset automatically before the switching is performed.
0 (default) Active running arrangements are not reset. Blocked switches
will cause the switching action to fail.
RETURNS
Information about the success of the action:
0 Action was successful.
1 Action failed.
SEE ALSO
DataObject.SwitchOn(), DataObject.SwitchOff(), DataObject.Isolate()
GetAttribute
Returns the value of an attribute.
int|float|str|DataObject|list DataObject.GetAttribute(str name)
ARGUMENTS
name Name of an attribute.
RETURNS
Value of an attribute name in its current unit (like in the edit dialog seen). An
exception is thrown for invalid attribute names.
SEE ALSO
DataObject.SetAttribute(), DataObject.GetAttributeType()
GetAttributeDescription
Returns the description of an attribute.
str DataObject.GetAttributeDescription(str name,
int short = 0)
ARGUMENTS
name Name of an attribute.
short 0 Return long attribute description (default).
1 Return short attribute description.
RETURNS
None For an invalid attribute name.
str Long or short attribute description.
SEE ALSO
DataObject.GetAttributeType(), DataObject.GetAttributeUnit()
68

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
GetAttributeLength
Returns the length of a vector or matrix attribute. The length of a matrix attribute is the number
of rows.
int DataObject.GetAttributeLength(str name)
ARGUMENTS
name Name of an attribute.
RETURNS
> 0 Length of a valid vector or matrix attribute.
0 All other valid attributes.
−1 For invalid attribute names.
SEE ALSO
DataObject.GetAttributeShape(), DataObject.SetAttributeLength(),
DataObject.GetAttributeType()
GetAttributes
Gets the values of the transfer attributes defined via Application.DefineTransferAttributes().
list DataObject.GetAttributes()
RETURNS
List of values for the defined transfer attributes. An exception is thrown for invalid attribute
names.
SEE ALSO
DataObject.SetAttributes(), Application.DefineTransferAttributes()
GetAttributeShape
Returns the shape of an attribute. The shape is a list of the form [number of rows, number of
colums].
[int rows,
int columns ] DataObject.GetAttributeShape(str name)
ARGUMENTS
name Name of an attribute.
RETURNS
[≥ 0, ≥ 0 ] Shape of a valid vector or matrix attribute.
[0, 0 ] All other valid attributes.
[−1, 0 ] For invalid attribute names.
SEE ALSO
DataObject.GetAttributeLength(), DataObject.SetAttributeShape(),
DataObject.GetAttributeType()
69

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
GetAttributeType
Returns the type of an attribute.
The following attribute types exist:
AttributeType.INVALID Attribute does not exist.
AttributeType.INTEGER Integer attribute.
AttributeType.INTEGER_VEC Integer vector attribute.
AttributeType.DOUBLE Double attribute.
AttributeType.DOUBLE_VEC Double vector attribute.
AttributeType.DOUBLE_MAT Double matrix attribute.
AttributeType.OBJECT Data object attribute.
AttributeType.OBJECT_VEC Data object vector attribute.
AttributeType.STRING String attribute.
AttributeType.STRING_VEC String vector attribute.
AttributeType.INTEGER64 64-bit integer attribute.
AttributeType.INTEGER64_VEC 64-bit integer vector attribute.
AttributeType DataObject.GetAttributeType(str name)
ARGUMENTS
name Name of an attribute.
RETURNS
The type of an attribute or AttributeType.INVALID for an invalid attribute name.
SEE ALSO
DataObject.GetAttribute(), DataObject.SetAttribute()
GetAttributeUnit
Returns the unit of an attribute e.g. km, MW. . . .
str DataObject.GetAttributeUnit(str name)
ARGUMENTS
name Name of an attribute.
RETURNS
None For an invalid attribute name.
str Attribute unit.
SEE ALSO
DataObject.GetAttributeType(), DataObject.GetAttributeDescription()
GetAttributeUnitPrefix
This function returns the unit prefix (e.g. "k" or "M") of the given attribute.
str DataObject.GetAttributeUnitPrefix(str name,
[int type = 0])
70

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
ARGUMENTS
name The name of the attribute.
type (optional)
The type of the attribute unit.
0 The unit prefix of the displayed unit (Default).
1 The unit prefix of the internal unit.
RETURNS
The unit prefix (e.g. "k" or "M") of the given attribute. See the unit prefix table for more
information.
SEE ALSO
Application.GetUnitPrefixFactor(), DataObject.GetAttributeUnitPrefixFactor()
GetAttributeUnitPrefixFactor
This function returns the unit prefix factor (e.g. 1000) of the given attribute.
double DataObject.GetAttributeUnitPrefixFactor(str name,
[int type = 0])
double DataObject.GetAttributeUnitPrefixFactor(str name,
str relativeToPrefix,
[int type = 0])
ARGUMENTS
name The name of the attribute.
relativeToPrefix (optional)
The unit prefix relative to, e.g. "k" or "M".
type (optional)
The type of the attribute unit.
0 The unit prefix factor of the displayed unit (Default).
1 The unit prefix factor of the internal unit.
2 The unit prefix factor of the displayed unit divided by the unit prefix
factor of the internal unit (not allowed when relativeToPrefix is given).
RETURNS
The unit prefix factor (e.g. 1000) of the given attribute or 0 on error. See the unit prefix table
for more information.
SEE ALSO
Application.GetUnitPrefixFactor(), DataObject.GetAttributeUnitPrefix()
GetChildren
This function returns the objects that are stored within the object the function was called on.
In contrast to DataObject.GetContents() this function gives access to objects that are currently
hidden due to scheme management.
list DataObject.GetChildren(int hiddenMode,
[str filter,]
[int subfolders])
71

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
ARGUMENTS
hiddenMode
Determines how hidden objects are handled.
0 Hidden objects are ignored. Only nonhidden objects are returned.
1 Hidden objects and nonhidden objects are returned.
2 Only hidden objects are returned. Nonhidden objects are ignored.
filter (optional)
Name filter, possibly containing '*' and '?' characters.
subfolder (optional)
Determines if children of subfolders are returned.
0 Only direct children are returned, children of subfolders are ignored
(Default).
1 Also children of subfolders are returned.
RETURNS
Objects that are stored in the called object.
SEE ALSO
DataObject.GetContents()
GetClassName
Returns the class name of the object.
str DataObject.GetClassName()
RETURNS
The class name of the object.
GetCombinedProjectSource
For an object in a combined project return the intermediate folder where the object is contained,
indicating the original source project.
DataObject DataObject.GetCombinedProjectSource()
RETURNS
The intermediate folder for that object or nothing when not applicable.
GetConnectedElements
Returns the set of connected elements. Only electrically connected elements are returned when
the conditions of all switches are regarded. Possible connections will also be returned when rBrk
and/or rDis is zero, in the case of open breakers and/or disconnectors. The default values are
(0,0,0).
list DataObject.GetConnectedElements([int rBrk],
[int rDis],
[int rOut])
72

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
ARGUMENTS
rBrk (optional)
if 1, regards position of breakers
rDis (optional)
if 1, regards position of disconnectors
rOut (optional)
if 1, regards in-service or out-of-service status
RETURNS
The set of connected elements.
GetConnectionCount
Returns the number of electrical connections.
ARGUMENTS
includeNeutral (optional)
1, also separate neutral conductor connections are taken into account.
int DataObject.GetConnectionCount([int includeNeutral=0])
RETURNS
The number of electrical connections.
GetContents
Returns the objects that are stored in the object and whose name matches the argument name.
No object is returned if the object's container is empty, or if the object is not capable of storing
objects. The argument name may contain the complete name and classname, or parts of the
name with wildcard and class name.
list DataObject.GetContents([str Name,]
[int recursive])
ARGUMENTS
Name (optional)
loc name.class name, name possibly contains wildcards: '*' and '?' characters
recursive (optional)
1 All contained objects will be added recursively.
0 (default) Only direct children of current object will be collected.
RETURNS
Objects that are stored in the object.
73

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
GetControlledNode
Returns the target terminal and the resulting target voltage for generators and other voltage
regulating units.
[DataObject node,
float targetVoltage] DataObject.GetControlledNode(int bus,
[int check])
ARGUMENTS
bus)
-1 currently controlled bus
0 HV bus
1 MV/ LV bus
2 LV bus
targetVoltage (out)
The target voltage of the voltage regulating unit in pu.
check (optional)
0 (default) Do not check if the control mode is set to voltage control.
1 Only return the controlled node if the control mode is set to voltage
control.
RETURNS
Controlled node, None if no controlled terminal exists (or not voltage controlled if check=1)
GetCubicle
Returns the cubicle of an object at the connection with index n, or None if there is no cubicle
inside the object.
DataObject DataObject.GetCubicle(int side)
ARGUMENTS
side The connection number.
RETURNS
The cubicle object or None.
GetDbObjectId
Returns the Id for an object (depends to the current database).
int DataObject.GetDbObjectId([int asString])
str DataObject.GetDbObjectId([int asString])
ARGUMENTS
asString Set the return type:
0 Return the id as int (default). If Id is greater than 2
31 
(out of integer
range) then returns a negative number.
1 Return the id as string (required if Id greater than 2
31
).
74

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
RETURNS
The Object Id in the current database.
SEE ALSO
DataObject.GetDbObjectKey(), DataObject.GetDbProjectId()
GetDbObjectKey
Returns the Object Key for an object.
str DataObject.GetDbObjectKey()
RETURNS
The Object Key e.g. "T4108k/RnUyenmjUh7iR0w".
SEE ALSO
Application.GetObjectByDbObjectKey(), DataObject.GetDbObjectId(),
DataObject.GetDbProjectId()
GetDbProjectId
Returns the project Id for an object (depends to the current database).
int DataObject.GetDbProjectId([int asString])
str DataObject.GetDbProjectId([int asString])
ARGUMENTS
asString Set the return type:
0 Return the id as int (default). If Id is greater than 2
31 
(out of integer
range) then returns a negative number.
1 Return the id as string (required if Id greater than 2
31
).
RETURNS
The Project Id of the object in the current database.
SEE ALSO
DataObject.GetDbObjectId(), DataObject.GetDbObjectKey()
GetFullName
Returns the full name of the object as a string.
str DataObject.GetFullName([int type])
ARGUMENTS
type(optional)
Is used to determine the format of the returned full name:
not given
No special formatting.
75

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
= 0
The full name (complete database path including the name and class name)
of the object. It becomes a clickable link if printed to the output window.
> 0 (but less or equal to 190)
Formatted exactly to this length and also clickable if printed to the output
window.
RETURNS
The fullname (complete database path including the name and class name) of the object.
GetImpedance
Returns the positive sequence impedance of an element referred to a given voltage.
[int error,
float real,
float imag] DataObject.GetImpedance(float refVoltage,
[int i3Trf])
ARGUMENTS
real (out) Real part of the impedance in Ohm.
imag (out)
Imaginary part of the impedance in Ohm.
refVoltage
Reference voltage for the impedance in kV.
i3Trf (optional)
When used with an ElmTr3
0 Return the HV-MV impedance.
1 Return the HV-LV impedance.
2 Return the MV-LV impedance.
RETURNS
1 An error occurred.
0 Otherwise.
SEE ALSO
object.GetZeroImpedance()
GetInom
Returns the nominal current of the object at given bus index.
float DataObject.GetInom([int busIndex = 0],
[int inclChar = 0])
ARGUMENTS
busIndex (optional)
Bus index, default value is 0.
76

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
inclChar (optional)
option to consider thermal rating objects and values modified by characteristics
on the (de-)rating factor.
0 Not considering thermal rating objects or values modified by charac-
teristics on the (de-)rating factor (default).
1 Considering thermal rating objects and values modified by character-
istics on the (de-)rating factor.
2 Considering thermal rating objects but not values modified by charac-
teristics on the (de-)rating factor.
RETURNS
The nominal current at bus index.
SEE ALSO
DataObject.GetUnom()
GetNode
Returns the node connected to the object at specified bus index.
DataObject DataObject.GetNode(int busIndex,
[int considerSwitches = 0])
ARGUMENTS
busIndex Bus index.
considerSwitches (optional)
0 Ignore the status of the switches (default).
1 Consider the status of the switches.
RETURNS
object Connected node object at specified bus index.
None If no node at bus index is found.
GetOperator
Returns the element’s operator (ElmOperator ).
DataObject DataObject.GetOperator()
RETURNS
Object of class ElmOperator determined according to following rules
• If operator is set in current object instance (attribute “pOperator”) this operator object is
retured.
• Else the operator inherited from its parent is used (recursively applied).
• None if none if its parents have an operator set.
77

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
GetOwner
Returns the elements’s owner (ElmOwner ).
DataObject DataObject.GetOwner()
RETURNS
Object of class ElmOwner determined according to following rules
• If owner is set in current object instance (attribute “pOwner”) this owner object is retured.
• Else the owner inherited from its parent is used (recursively applied).
• None if none if its parents have an operator set.
GetParent
Returns the parent folder object (same as parameter ’fold_id’).
DataObject DataObject.GetParent()
RETURNS
DataObject The parent folder object.
None On the root database folder e.g. parent of a user.
SEE ALSO
DataObject.GetContents()
GetReferences
Returns a set containing all objects with references to the object the method was called on. By
default, references from IntSubset objects or hidden objects are ignored.
list DataObject.GetReferences([str filter = '*',]
[int includeSubsets = 0,]
[int includeHiddenObjects = 0,]
[int includeDataExtensions = 0])
ARGUMENTS
filter (optional)
Object filter to get only objects whose name matches this filter string, e.g. '*.ElmLne'.
(default: ’*’)
includeSubsets (optional)
Forces references from IntSubset objects to be evaluated. These are normally not
included for performance reasons. (default: 0)
includeHiddenObjects (optional)
Include also hidden objects. By default they are not included. In contrast hidden
objects are always included in the ’Reference List’ output of the data browser.
(default: 0)
includeDataExtensions (optional)
References from Data Extension parameters are also included. These are nor-
mally not included for performance reasons. (default: 0)
78

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
RETURNS
Set of objects with references to the object the method was called on.
SEE ALSO
DataObject.GetReferences()
GetRegion
All network components are internally associated with an artificial region. A region consists of
topologically connected elements. This means, two elements elm1 and elm2 are topologically
connected ⇔ elm1.GetRegion() == elm2.GetRegion().
A region is simply identified by a number that can be access via this function.
int DataObject.GetRegion()
RETURNS
Region index >0. A value of ‘-1’ means status is unknown for that element (normally for not
topology relevant elements).
GetSupplyingSubstations
Returns the closest supplying substation(s) for a network component.
“Closest” means that there is no other supplying element of same type in topological path
between network component and the supplying component(s) returned by this function.
list DataObject.GetSupplyingSubstations()
RETURNS
List of substations (objects of class ElmSubstat). Can be empty.
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmTr3.GetSuppliedElements(),
ElmSubstat.GetSuppliedElements(), ElmTrfstat.GetSuppliedElements(),
DataObject.GetSupplyingTransformers(), DataObject.GetSupplyingTrfstations()
GetSupplyingTransformers
Returns the closest supplying transformer(s) for a network component. “Closest” means that
there is no other supplying element of same type in topological path between network compo-
nent and the supplying component(s) returned by this function.
list DataObject.GetSupplyingTransformers()
RETURNS
List of transformers (objects of class ElmTr2 or ElmTr3). Can be empty.
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmTr3.GetSuppliedElements(),
ElmSubstat.GetSuppliedElements(), ElmTrfstat.GetSuppliedElements(),
DataObject.GetSupplyingSubstations(), DataObject.GetSupplyingTrfstations()
79

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
GetSupplyingTrfstations
Returns the closest supplying transformer station(s) for a network component.
“Closest” means that there is no other supplying element of same type in topological path
between network component and the supplying component(s) returned by this function.
list DataObject.GetSupplyingTrfstations()
RETURNS
List of transformer stations (objects of class ElmTrfstat). Can be empty.
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmTr3.GetSuppliedElements(),
ElmSubstat.GetSuppliedElements(), ElmTrfstat.GetSuppliedElements(),
DataObject.GetSupplyingTransformers(), DataObject.GetSupplyingSubstations()
GetSystemGrounding
Returns the grounding type employed in the grounding area of the grid the object belongs to.
The grounding area is defined by network components separating the zero sequence system
(e.g. star-delta transformers).
int DataObject.GetSystemGrounding()
RETURNS
-1 grounding type can not be determined
0 system is solidly grounded
1 system is compensated
2 system is isolated
GetUnom
Returns the nominal voltage of the object.
float DataObject.GetUnom([int busIndex = 0])
ARGUMENTS
busIndex (optional)
Bus index, default value is 0.
RETURNS
The nominal voltage at bus index.
SEE ALSO
DataObject.GetInom()
GetZeroImpedance
Returns the zero sequence impedance of an element referred to a given voltage.
[int error,
float real,
float imag] DataObject.GetZeroImpedance(float refVoltage,
[int i3Trf])
80

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
ARGUMENTS
real (out) Real part of the impedance in Ohm.
imag (out)
Imaginary part of the impedance in Ohm.
refVoltage
Reference voltage for the impedance in kV.
i3Trf (optional)
When used with an ElmTr3
0 Return the HV-MV impedance.
1 Return the HV-LV impedance.
2 Return the MV-LV impedance.
RETURNS
1 An error occurred.
0 Otherwise.
SEE ALSO
object.GetImpedance()
HasAttribute
Returns whether the given name is a currently valid attribute name.
int DataObject.HasAttribute(str name)
ARGUMENTS
name Name of an attribute.
RETURNS
0 Given name is not a currently valid attribute name.
1 Given name is a currently valid attribute name.
SEE ALSO
DataObject.GetAttribute(), DataObject.SetAttribute()
HasReferences
Find out whether there are objects with references to the object the method was called on.
int DataObject.HasReferences()
RETURNS
0 There are no such objects
1 There is one or more such objects
81

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
SEE ALSO
DataObject.GetReferences()
HasResults
Checks if the object has calculated result parameters.
int DataObject.HasResults([int ibus])
ARGUMENTS
ibus (optional)
Bus index
-1(default) Checks if “c:” quantities exist
>= 0 Checks if 'm:xxxx:bus ' quantities exist for bus index=ibus
2 Hidden objects are returned
RETURNS
0 no results available
1 results exist
IsCalcRelevant
Returns whether the object is relevant for calculation.
In contrast to Application.GetCalcRelevantObjects() it also returns 1 for objects in the active
study case e.g. simulation events (Evt*).
int DataObject.IsCalcRelevant()
RETURNS
0 When the object is not used for calculations.
1 When the object is currently used for calculations.
SEE ALSO
Application.GetCalcRelevantObjects()
IsDeleted
Returns 1 if the object is deleted.
int DataObject.IsDeleted()
RETURNS
1 Object is already deleted.
0 Object is not deleted.
82

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
IsEarthed
Checks if a network component is topologically connected to any earthed component. Earthing
components are terminals / busbars (ElmTerm) with attribute ‘iEarth’ = 1 and all closed ground-
ing switches (ElmGndswt). An energized component is never considered to be earthed.
int DataObject.IsEarthed()
RETURNS
1 Component is earthed (connected to an earthing component)
0 Component is not earthed
IsEnergized
Checks if a network component is energized. A component is considered to be energized, if it is
topologically connected to a generator. All other elements are considered to be deenergized.
int DataObject.IsEnergized()
RETURNS
1 Component is energized
0 Component is deenergized
-1 Component has no energizing status (status unknown)
IsHidden
Checks whether an object is hidden with respect to currently activated variation. An object is
hidden if it is
• deleted in currently active variation or
• added in a variation that is currently not active
int DataObject.IsHidden()
RETURNS
0 not hidden, currently ’active’
1 hidden, currently ’inactive’
IsInFeeder
Checks if the object is part of the given feeder. A network element is considered being part of a
feeder if a topological path from the feeder definition to the element exists.
This function is based on load flow calculation results. Therefore, it can only be used after such
a calculation has been successfully executed and as long as the results are available.
int DataObject.IsInFeeder(DataObject Feeder,
[int OptNested=0])
ARGUMENTS
Feeder The Feeder definition object ElmFeeder
OptNested (optional
0 Nested feeders are not considered.
1 Nested feeders are considered.
83

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
RETURNS
1 If “Feeder” is a feeder definition and the object is part of that feeder.
0 Otherwise
SEE ALSO
ElmFeeder.GetAll()
IsNetworkDataFolder
Checks whether given object is a special folder within a project that stores specific data ele-
ments. Each project can not have more than one instance per folder type.
The following folder types are distinguished (PowerFactory class names):
IntArea stores ElmArea objects
IntBbone stores ElmBbone and SetBbone objects
IntBmu stores ElmBmu objects
IntBoundary stores ElmBoundary objects
IntCircuit stores ElmCircuit objects
IntFeeder stores ElmFeeder objects
IntMeteostat stores ElmMeteostat objects
IntOperator stores ElmOperator objects
IntOwner stores ElmOwner objects
IntPath stores SetPath objects
IntRoute stores ElmRoute objects
IntScales stores Tri* objects
int DataObject.IsNetworkDataFolder()
RETURNS
0 false, object is not a network data folder
1 true, object is a network data folder
SEE ALSO
Application.GetDataFolder()
IsNode
Indicates wtheter an object is a node (terminal or busbar).
int DataObject.IsNode()
84

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
RETURNS
1 Object is a node.
0 Otherwise.
IsObjectActive
Check if an object is active for specific time.
int DataObject.IsObjectActive(int time)
ARGUMENTS
time Time in seconds since 01.01.1970 00:00:00.
RETURNS
0 Object is not active (hidden or deleted).
1 Object is active.
IsObjectModifiedByVariation
Check if an object is active for specific time.
int DataObject.IsObjectModifiedByVariation(int considerADD,
int considerDEL,
int considerDELTA)
ARGUMENTS
considerADD
checks if an ADD-object exists
0 ignore ADD-objects
1 consider ADD-objects
considerDEL
check if a DELETE-Object exists or exist for the parent objects
0 ignore DELETE-objects
1 consider DELETE-objects
considerDELTA
check if a DELTA-Object exists
0 ignore DELTA-objects
1 consider DELTA-objects
RETURNS
0 Object is not modified by an active variation
1 Object is modified by an active variation
85

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
Isolate
Performs an “isolate” action on the network element. This corresponds to performing a “switch
off” action followed by an additional earthing of switched off region.
The action is identical to that in the context menue.
[int error,
list changedSwitches] DataObject.Isolate([int resetRA,]
[int isolateCBs])
ARGUMENTS
changedSwitches (optional, out)
All switches whose switching state was changed by the action are filled into this
set
resetRA (optional)
Determines whether an active running arrangement that would prevent switching
action should be deactivated or not.
1 All running arrangements that cause blocking of relevant switches are
applied and reset automatically before the switching is performed.
0 (default) Active running arrangements are not reset. Blocked switches
will cause the switching action to fail
isolateCBs (optional)
Determines if, in addition, circuit breakers should be isolated by opening its adja-
cent disconnectors (if not given, default will be taken from project settings)
0 No additional opening of disconnectors
1 Also open disconnectors adjacent to switched circuit breakers)
RETURNS
Information about the success of the action:
0 Action was successful
1 Action failed
SEE ALSO
DataObject.SwitchOn(), DataObject.SwitchOff(), DataObject.Energize()
IsOutOfService
Indicates whether or not the object is currently out of service.
int DataObject.IsOutOfService()
RETURNS
0 When the object is in service.
1 When the object is out of service.
IsReducible
Checks if object can be reduced during network reduction.
int DataObject.IsReducible()
86

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
RETURNS
0 object can never be reduced.
1 object can be reduced (e.g. switch, zero-length lines)
2 in principle the object can be reduced, but not now (e.g. switch that is set to be
detailed)
IsShortCircuited
Returns whether an element is short-circuited or not.
int DataObject.IsShortCircuited()
RETURNS
0 No short-circuit found.
1 Element is short-circuited.
MarkInGraphics
This function is not supported in GUI-less mode.
Marks the object in the diagram in which the element is found by hatch crossing it. By default
all the currently opened diagrams are searched for the element to mark beginning with the
diagram shown. The first diagram in which the element is found will be opened and the element
is marked.
Alternatively the search can be extended to all existing diagrams by passing 1 as parameter. If
the element exists in more than one diagram the user can select from a list of diagrams which
diagram shall be opened.
None DataObject.MarkInGraphics([int searchAllDiagramsAndSelect = 0])
ARGUMENTS
searchAllDiagramsAndSelect (optional)
Search can be extended to all diagrams, not only the ones which are currently
shown on the desktop.
0 Only search in currently opened diagrams and open the first diagram
in which the element was found. (default)
1 Searching all diagrams, not only the ones which are currently shown
on the desktop. If there is more than one occurrence the user will be
prompted which diagrams shall be opened.
RETURNS
A diagram in which the element is drawn is opened and the element is marked.
Move
Moves an object or a set of objects to this folder.
int DataObject.Move(DataObject objectToMove)
int DataObject.Move(list objectsToMove)
87

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
ARGUMENTS
objectToMove
Object to move.
objectToMove
Set of objects to move.
RETURNS
0 On success.
1 On error.
SEE ALSO
DataObject.AddCopy(), DataObject.PasteCopy(), Application.Delete()
PasteCopy
Pastes a copy of a single object or a set of objects to this object (= target object) using the
merge tool when source object(s) and target object are inside different projects (equivalent to a
manual copy&paste operation).
[int error,
DataObject newObject] DataObject.PasteCopy(DataObject objectToCopy,
[int resetMissingReferences = 0])
int DataObject.PasteCopy(list objectsToCopy)
ARGUMENTS
objectToCopy
Object to be copied.
objectsToCopy
Set of objects to copy.
newObject (out)
The new object copy of objectToCopy is assigned on success.
resetMissingReferences (optional)
Determines how to handle missing references.
0 No action is taken, the operation is cancelled with an error (default).
1 Missing references are automatically reset.
RETURNS
0 Object(s) successfully copied.
1 Error.
SEE ALSO
DataObject.AddCopy(), DataObject.Move(), Application.Delete()
88

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
PurgeUnusedObjects
The function deletes the following child objects:
1. All 'hidden' objects without corresponding "Add" object. These objects are only deleted, if
the condition is fulfilled for all child objects (hidden without corresponding 'Add' object).
2. All internal expansion stage objects with invalid target object (target object reference is
missing).
It’s crucial that there is no study case active when executing the function.
None DataObject.PurgeUnusedObjects()
SEE ALSO
DataObject.ReportUnusedObjects()
ReportUnusedObjects
Prints a report in the PowerFactory output window, which object will be deleted when function
DataObject.PurgeUnusedObjects() is called. It’s crucial that there is no study case active when
executing the function.
None DataObject.ReportUnusedObjects()
SEE ALSO
DataObject.PurgeUnusedObjects()
SearchObject
Searches for an object with a full name, such as
'rootfolder.class\subfolder.class\...\locname.class '.
DataObject DataObject.SearchObject(str name)
ARGUMENTS
name string to search
RETURNS
Returns the searched object.
SEE ALSO
DataObject.GetFullName()
SetAttribute
Sets the value of an attribute.
None DataObject.SetAttribute(str name,
int|float|str|DataObject|list value)
ARGUMENTS
name Name of an attribute.
value Value to be set in its current unit (like in the edit dialog seen). An exception is
thrown for invalid attribute names.
89

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
SEE ALSO
DataObject.GetAttribute(), DataObject.GetAttributeType()
SetAttributeInRootAndStageObjects
Sets an attribute value in all occurences of an object, i.e. in the root object and all stage objects
referring to that root object.
int DataObject.SetAttributeInRootAndStageObjects(str attributeName,
str value)
ARGUMENTS
attributeName
Name of attribute to be modified, including prefix and subindices.
value New attribute value.
RETURNS
0 OK
1 Error
SetAttributeLength
Sets the length of a vector or matrix attribute. The length of a matrix attribute is the number of
rows.
int DataObject.SetAttributeLength(str name, int length)
ARGUMENTS
name Name of an attribute.
length New length of the attribute.
RETURNS
0 On success.
1 On error.
SEE ALSO
DataObject.SetAttributeShape(), DataObject.GetAttributeLength(),
DataObject.GetAttributeType()
SetAttributes
Sets the values of the transfer attributes defined via Application.DefineTransferAttributes().
None DataObject.SetAttributes(list values)
ARGUMENTS
values Values to be set in its current unit (like in the edit dialog seen). The internal unit
can be used with Application.SetAttributeModeInternal(). An exception is thrown
for invalid attribute names or values.
90

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
SEE ALSO
Application.DefineTransferAttributes(), DataObject.GetAttributes()
SetAttributeShape
Sets the shape of a matrix or vector attribute. The shape is a list of the form [number of rows,
number of colums]. Number of colums has to be 0 for vectors.
int DataObject.SetAttributeShape(str name, list shape)
ARGUMENTS
name Name of an attribute.
shape New shape of the attribute.
RETURNS
0 On success.
1 On error.
SEE ALSO
DataObject.SetAttributeLength(), DataObject.GetAttributeShape(),
DataObject.GetAttributeType()
ShowEditDialog
This function is not supported in GUI-less mode.
Opens the edit dialogue of the object. Command objects (such as ComLdf ) will have their
“Execute” button disabled. The execution of the running script will be halted until the edit
dialogue is closed again.
Editing of command objects (ComDPL, ComPython) is not supported.
int DataObject.ShowEditDialog()
RETURNS
1 Edit dialogue was cancelled by the user.
0 Otherwise.
ShowModalSelectTree
This function is not supported in GUI-less mode.
Shows a modal window with the database object tree of the object on which the function is
called on.
DataObject DataObject.ShowModalSelectTree([str title,]
[str filter])
ARGUMENTS
title (optional)
Title of the dialog. If omitted, a default title will be used.
91

---

5.1. GENERAL METHODS CHAPTER 5. OBJECT METHODS
filter (optional)
Classname filter e.g. 'ElmLne' or 'Com*'. If set, a selection is only accepted if the
classname of the selected object matches that filter.
RETURNS
DataObject Selected object.
None No object selcted e.g. 'Cancel' clicked.
SwitchOff
Performs a “switch off” action on the network element. This action is identical to that in the
context menue.
[int error,
list changedSwitches] DataObject.SwitchOff([int resetRA,]
[int simulateOnly])
ARGUMENTS
changedSwitches (optional, out)
All switches whose switching state was changed by the action are filled into this
set
resetRA (optional)
Determines whether an active running arrangement that would prevent switching
action should be deactivated or not.
1 All running arrangements that cause blocking of relevant switches are
applied and reset automatically before the switching is performed.
0 (default) Active running arrangements are not reset. Blocked switches
will cause the switching action to fail
simulateOnly (optional)
Can be used to get the switches that would be changed. No switching is performed
if set to ‘1’. (default is ’0’)
RETURNS
Information about the success of the action:
0 Action was successful
1 Action failed
SEE ALSO
DataObject.SwitchOn(), DataObject.Isolate(), DataObject.Energize()
SwitchOn
Performs a “switch on” action on the network element. This action is identical to that in the
context menue.
[int error,
list changedSwitches] DataObject.SwitchOn([int resetRA,]
[int simulateOnly])
92

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
changedSwitches (optional, out)
All switches whose switching state was changed by the action are filled into this
set
resetRA (optional)
Determines whether an active running arrangement that would prevent switching
action should be deactivated or not.
1 All running arrangements that cause blocking of relevant switches are
applied and reset automatically before the switching is performed.
0 (default) Active running arrangements are not reset. Blocked switches
will cause the switching action to fail
simulateOnly (optional)
Can be used to get the switches that would be changed. No switching is performed
if set to ‘1’. (default is ’0’)
RETURNS
Iinformation about the success of the action:
0 Action was successful
1 Action failed
SEE ALSO
DataObject.SwitchOff(), DataObject.Isolate(), DataObject.Energize()
WriteChangesToDb
See Application.WriteChangesToDb() for a detailed description.
None DataObject.WriteChangesToDb()
## 5.2 ## Network Elements
### 5.2.1 ### ElmArea
Overview
CalculateInterchangeTo
CalculateVoltageLevel
CalculateVoltInterVolt
DefineBoundary
GetAll
GetBranches
GetBuses
GetObjs
93

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
CalculateInterchangeTo
Calculates interchange power to the given area (calculated quantities are: Pinter, Qinter, Pex-
port, Qexport, Pimort, Qimport). Prior the calculation the valid load flow calculation is required.
int ElmArea.CalculateInterchangeTo(DataObject area)
ARGUMENTS
area Area to which the interchange is calculated
RETURNS
< 0 Calculation error (i.e. no valid load flow, empty area...)
0 No interchange power to the given area
1 Interchange power calculated
CalculateVoltageLevel
Internal funciton to calculate per voltage level the corresponding summary results. The values
are stored in current area (values from the previous load flow calculation are overwritten):
int ElmArea.CalculateVoltageLevel(double U)
ARGUMENTS
U for voltage level (in kV)
RETURNS
< 0 error
= 0 voltage level not exists in the area
> 0 ok
CalculateVoltInterVolt
This function calculates the power flow from voltage level to voltage level. The values are stored
in current area in the following attributes (values from the previous load flow calculation are
overwritten):
- Pinter: Active Power Flow
- Qinter: Reactive Power Flow
- ExportP: Export Active Power Flow
- ExportQ: Export Reactive Power Flow
- ImportP: Import Active Power Flow
- ImportQ: Import Reactive Power Flow
int ElmArea.CalculateVoltInterVolt(double Ufrom,
double Uto)
ARGUMENTS
Ufrom from voltage level (in kV)
Uto to voltage level (in kV)
94

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
< 0 error
= 0 voltage levels not exists in the area, no interchange exists
> 0 ok
DefineBoundary
Defines boundary with this area as interior part. Resulting cubicles of boundary are busbar-
oriented towards the area.
DataObject ElmArea.DefineBoundary(int shift)
ARGUMENTS
shift Elements outside the area that are within a distance of shift many elements to
a boundary cubicle of the area are added to the interior part of the resulting
boundary
RETURNS
The defined boundary is returned in case of success. Otherwise NULL, if an error appeared
in the definition of the boundary.
GetAll
Returns all objects which belong to this area.
list ElmArea.GetAll()
RETURNS
The set of contained objects.
GetBranches
Returns all branches which belong to this area.
list ElmArea.GetBranches()
RETURNS
The set of branch objects.
GetBuses
Returns all buses which belong to this area.
list ElmArea.GetBuses()
RETURNS
The set of objects.
95

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetObjs
Returns all objects of the given class which belong to this area.
list ElmArea.GetObjs(str classname)
ARGUMENTS
classname
Name of the class (i.e. "ElmTr2").
RETURNS
The set of objects.
### 5.2.2 ### ElmAsm
Overview
CalcEfficiency
GetAvailableGenPower
GetElecTorque
GetGroundingImpedance
GetMechTorque
GetMotorStartingFlag
GetStepupTransformer
IsPQ
CalcEfficiency
Calculate efficiency for connected storage model at given active power value.
float ElmAsm.CalcEfficiency(float activePowerMW)
ARGUMENTS
activePowerMW
Active power value to calculate efficiency for.
RETURNS
Returns the resulting efficiency in p.u.
GetAvailableGenPower
Returns the available power that can be dispatched from the generator, for the particular study
time.
For the case of conventional generators (no wind generation selected), the available power is
equal to the nominal power specified.
For wind generators, the available power will depend on the wind model specified:
• No Wind Model: No available power.
• Stochastic Wind Model: Given the specified mean wind speed, the available power is
calculated from the Power Curve. If the units of the Power Curve are in MW, the returned
value is directly the available power. In the other hand, if the units are in PU, the returned
value is multiplied by the nominal power of the generator to return the available power.
96

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
• Time Series Characteristics of Active Power Contribution: The available power is the
average of the power values (in MW) obtained from all the specified time characteristics
for the current study time.
• Time Series Characteristics of Wind Speed: The available power is calculated with the
average of the power values (in MW) calculated for all the specified time characteristics.
A power value for any time characteristic is calculated by obtaining the wind speed for the
current study time, and then calculating the power from the specified Power Curve. If the
units of the Power Curve are in MW, the returned value is directly the power value. In the
other hand, if the units are in PU, the returned value is multiplied by the nominal power of
the generator to return the power value.
For motors, the available power is zero.
float ElmAsm.GetAvailableGenPower()
RETURNS
Available generation power
GetElecTorque
Calculates the electrical torque for a given speed and voltage.
float ElmAsm.GetElecTorque(float speed,
float uReal,
[float addZReal,]
[float addZImag]
)
ARGUMENTS
speed speed value in p.u.
uReal voltage value (real part) in p.u.
addZReal (optional)
additional impedance (real part) in p.u.
addZImag (optional)
additional impedance (imaginary part) in p.u.
RETURNS
Returns the calculated electrical torque.
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmAsm.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
97

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetMechTorque
Calculates the electrical torque for a given speed and voltage.
float ElmAsm.GetMechTorque(float speed,
float uReal
)
ARGUMENTS
speed speed value in p.u.
uReal voltage value (real part) in p.u.
RETURNS
Returns the calculated mechanical torque.
GetMotorStartingFlag
Returns the starting motor condition.
int ElmAsm.GetMotorStartingFlag()
RETURNS
Returns the motor starting condition. Possible values are:
-1 in the process of being calculated
0 not calculated
1 successful start
2 unsuccessful start
GetStepupTransformer
Performs a topological search to find the step-up transformer of the asynchronous machine.
DataObject ElmAsm.GetStepupTransformer(float Voltage,
int swStatus
)
ARGUMENTS
hvVoltage
voltage level at which the search will stop
ignSwtStatus
consideration of switch status. Possible values are:
98

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
0 consider all switch status
1 ignore breaker status
2 ignore all switch status
RETURNS
Returns the first collected step-up transformer object. It is empty if not found (e.g. start
terminal already at hvVoltage).
IsPQ
Informs whether or not it is a "PQ" machine (constant Q control mode).
int ElmAsm.IsPQ()
RETURNS
Returns 1 if it is a "PQ" machine.
### 5.2.3 ### ElmAsmsc
Overview
GetAvailableGenPower
GetGroundingImpedance
GetStepupTransformer
GetAvailableGenPower
Returns the available power that can be dispatched from the generator, for the particular study
time.
For the case of conventional generators (no wind generation selected), the available power is
equal to the nominal power specified.
For wind generators, the available power will depend on the wind model specified:
• No Wind Model: No available power.
• Stochastic Wind Model: Given the specified mean wind speed, the available power is
calculated from the Power Curve. If the units of the Power Curve are in MW, the returned
value is directly the available power. In the other hand, if the units are in PU, the returned
value is multiplied by the nominal power of the generator to return the available power.
• Time Series Characteristics of Active Power Contribution: The available power is the
average of the power values (in MW) obtained from all the specified time characteristics
for the current study time.
• Time Series Characteristics of Wind Speed: The available power is calculated with the
average of the power values (in MW) calculated for all the specified time characteristics.
A power value for any time characteristic is calculated by obtaining the wind speed for the
current study time, and then calculating the power from the specified Power Curve. If the
units of the Power Curve are in MW, the returned value is directly the power value. In the
other hand, if the units are in PU, the returned value is multiplied by the nominal power of
the generator to return the power value.
99

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
For motors, the available power is zero.
float ElmAsmsc.GetAvailableGenPower()
RETURNS
Available generation power
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmAsmsc.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetStepupTransformer
Performs a topological search to find the step-up transformer of the asynchronous machine.
DataObject ElmAsmsc.GetStepupTransformer(float Voltage,
int swStatus
)
ARGUMENTS
hvVoltage
voltage level at which the search will stop
ignSwtStatus
consideration of switch status. Possible values are:
0 consider all switch status
1 ignore breaker status
2 ignore all switch status
RETURNS
Returns the first collected step-up transformer object. It is empty if not found (e.g. start
terminal already at hvVoltage).
100

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.2.4 ### ElmBbone
Overview
CheckBbPath
GetBbOrder
GetCompleteBbPath
GetFOR
GetMeanCs
GetMinCs
GetTieOpenPoint
GetTotLength
HasGnrlMod
CheckBbPath
Check whether the backbone object is still valid. This means:
a Terminals determining backbone path are still directly connected.
b One switch is open on the path of an inter-feeder backbone.
c Contents of backbone match specified starting-feeder (and end feeder).
d Start and end of feeder are calculation-relevant.
e Path is unique via the defined terminals (no parallel elements (only warning!)).
int ElmBbone.CheckBbPath(int outputMsg)
ARGUMENTS
outputMsg
1 Output resulting messages of check function.
0 Only check, no output of messages.
RETURNS
0 Backbone is valid.
1 Backbone is invalid because of one or more of the above listed reasons.
GetBbOrder
Get order of backbone object, determined by backbone calculation according to the selected
criterion.
int ElmBbone.GetBbOrder()
RETURNS
The order of the backbone object. The smaller the returned value, the better the backbone
according to chosen criterion. The order 1 is returned for the best backbone.
101

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetCompleteBbPath
Get the complete (ordered) path containing all terminals and connecting elements of the back-
bone.
list ElmBbone.GetCompleteBbPath(int iReverse,
[int iStopAtTieOpen = 0])
ARGUMENTS
AllElmsOnBb (out)
Ordered path containing all terminals and connecting elements of the backbone.
iReverse
0 Return ordered path from start feeder to end feeder
1 Return ordered path from end feeder to start feeder
iStopAtTieOpen
0 return complete path
1 only return part of path in start feeder (iReverse=0) / in end feeder
(iReverse=1)
GetFOR
Get aggregated forced outage rate (FOR) of all elements on the path of the backbone.
float ElmBbone.GetFOR()
RETURNS
The aggregated forced outage rate (FOR) of all elements on the path of the backbone [in
1/a].
GetMeanCs
Get mean cross section value of all elements on the path of the backbone. Every cross section
value is weighted with the relative length corresponding to the total length of the backbone.
float ElmBbone.GetMeanCs()
RETURNS
The mean cross section of the elements on the backbone path [in mm2].
GetMinCs
Get minimum cross section value of all elements on the path of the backbone. Optional: a set
with all elements on the backbone path featuring this cross section may be returned.
[float minCs,
set ElmsMinCs] ElmBbone.ElmBoundary.IsSplitting()
ARGUMENTS
ElmsMinCs
Elements on the backbone path featuring minimum cross section value.
102

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
The minimum cross section of all elements on the backbone path [in mm2].
GetTieOpenPoint
Search and obtain the first open switching device (ElmCoup, StaSwitch) on the backbone path
(starting from the infeeding point of the starting feeder).
DataObject ElmBbone.GetTieOpenPoint()
RETURNS
The switching device (ElmCoup or StaSwitch) or None if backbone is invalid.
GetTotLength
Get total lenth of all elements on the path of the backbone.
float ElmBbone.GetTotLength()
RETURNS
The total length of the backbone path [in km].
HasGnrlMod
Check whether backbone object ElmBbone has a valid CalBbone where corresponding results
are stored. This is only the case after a backbone calculation by scoring method (until the
calculation is reset).
int ElmBbone.HasGnrlMod()
RETURNS
1 ElmBbone has a calculation model,
0 no calculation model available.
### 5.2.5 ### ElmBmu
Overview
Apply
Update
Apply
Applies the power dispatch. Depending on the selected 'Distribution Mode ' this is done by a
built-in algorithm based on 'Merit Order' or by a user-defined DPL script that is stored in the
contents of the virtual power plant object.
int ElmBmu.Apply()
103

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 on success, no error occurred
1 error during dispatch by virtual power plant. Please note, a value of 1 is also
returned in case the power plant is current set out-of-service.
Update
Updates the list of machines in the tables: 'Dispatchable Machines' and 'Non-dispatchable
(fixed) Machines'.
None ElmBmu.Update()
### 5.2.6 ### ElmBoundary
Overview
AddCubicle
CalcShiftedReversedBoundary
Clear
GetInterior
IsSplitting
Resize
Update
AddCubicle
Adds a given cubicle with given orientation to an existing boundary. The cubicle is added only if
it is not already contained within the boundary.
int ElmBoundary.AddCubicle(DataObject cubicle,
int orientation
)
RETURNS
0 cubicle was successfully added
1 cubicle was not added because it is already contained (including given orienta-
tion)
CalcShiftedReversedBoundary
Defines boundary where exterior and interior part of this boundary are exchanged. Resulting
boundary cubicles are branch-oriented.
[int error,
DataObject boundary] ElmBoundary.CalcShiftedReversedBoundary(float shift)
ARGUMENTS
shift Elements that are within a distance of shift many elements to a boundary cubicle
of this boundary are added to the exterior part of the resulting boundary.
boundary (out)
Defined boundary.
104

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 Successful call, boundary defined.
1 Error during determination of boundary cubicles.
Clear
Removes all boundary cubicles from an existing boundary.
None ElmBoundary.Clear()
GetInterior
Returns a set of all elements that are contained in the interior region of the boundary.
list ElmBoundary.GetInterior()
RETURNS
Returns the set of interior elements.
IsSplitting
Checks if the boundary splits the network into two regions. A boundary is called splitting, if and
only if, for each boundary cubicle, the adjacent terminal and the adjacent branch component
belong to different sides of the boundary.
[int isSplitting,
list notSplittingCubicles] ElmBoundary.IsSplitting()
ARGUMENTS
notSplittingCubicles (optional, out)
All cubicles that prevent the boundary from being splitting are filled into this set.
RETURNS
0 not splitting boundary
1 splitting boundary
Resize
Resizes the boundary cubicle vector or the cubicle orientation vector. It is strongly advised that
the size of both vectors must be the same.
None ElmBoundary.Resize(float size,
str name
)
ARGUMENTS
size size of the referenced vector (number of cubicles)
name reference to the vector (’iorient’ or ’cubicles’)
105

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
If the resize is unsuccessful the error message shall be issued.
Update
Updates cached information (such as topological interiour). Required when boundary definition
was changed via DPL or Python.
None ElmBoundary.Update()
### 5.2.7 ### ElmBranch
Overview
Update
Update
Updates connection points and contained elements of the branch. If the branch element exter-
nally modified by the user, then the update shall refresh all connections in the correct manner.
Behaves same as the update button within the ElmBranch.
None ElmBranch.Update()
### 5.2.8 ### ElmCabsys
Overview
FitParams
GetLineCable
Update
FitParams
Calculates distributed parameters for cable system elements. Whether this function calculates
constant parameters or frequency dependent parameters depends on the user setting of the
parameter 'i_model' in the ElmCabsys dialog. The settings are as follows: i_model=0: constant
parameters; i_model=1: frequency dependent parameters.
int ElmCabsys.FitParams()
RETURNS
0 on success
1 on error
106

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetLineCable
Gets cable type for the corresponding line, within the cable system.
DataObject ElmCabsys.GetLineCable(int line)
ARGUMENTS
line Index of line.
RETURNS
cable type On success.
None On error.
Update
Updates cable system element depending on configuration of the associated cable system
type.
int ElmCabsys.Update()
RETURNS
1 Cable system was updated.
0 Update was not required.
### 5.2.9 ### ElmComp
Overview
SlotUpdate
SlotUpdate
Performs a slot update for the composite model, to try to reassign each model found in the
composite model contents to the corresponding slot.
None ElmComp.SlotUpdate()
DEPRECATED NAMES
Slotupd
107

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.2.10 ### ElmCoup
Overview
Close
GetRemoteBreakers
IsBreaker
IsClosed
IsOpen
Open
Close
Closes the switch by changing its status to ’close’. This action will fail if the status is currently
determined by an active running arrangement.
int ElmCoup.Close()
RETURNS
0 On success
̸= 0 On error
SEE ALSO
ElmCoup.Open()
GetRemoteBreakers
Returns the remote circuit breakers or connected bus bars.
This information is determined by a topological search that starts at given breaker in all direc-
tions, generally stopping at
• switches of type circuit breaker
• switches that are open
• busbars (ElmTerm::iUsage == 0)
If the search reaches a busbar while only reducible components have been passed (see DataOb-
ject.IsReducible()) it stops and returns the connected busbar (no breaker found). In case of
non-reducible components have been passed, the search continues until next circuit breaker is
found. Only breakers with given breaker state are returned.
[list remoteBreakers,
list foundBreakers,
list foundBusbars ] ElmCoup.GetRemoteBreakers(int desiredBreakerState)
ARGUMENTS
desiredBreakerState
Only breakers with given status are collected.
-1 Return all remote circuit breakers
1 Return all closed remoted circuit breakers
0 Return all opened remoted circuit breakers
108

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
foundBreakers (out)
The list of the remote circuit breakers
foundBusbars (optional, out)
The list of the local bus bars
IsBreaker
Checks if type of current switch is ’circuit-breaker’.
int ElmCoup.IsBreaker()
RETURNS
1 Switch is a circuit-breaker.
0 Switch is not a circuit-breaker.
IsClosed
Returns information about current switch state.
int ElmCoup.IsClosed()
RETURNS
1 switch is closed
0 switch is open
SEE ALSO
ElmCoup.IsOpen()
IsOpen
Returns information about current switch state.
int ElmCoup.IsOpen()
RETURNS
1 switch is open
0 switch is closed
SEE ALSO
ElmCoup.IsClosed()
Open
Opens the switch by changing its status to ’open’. This action will fail if the status is currently
determined by an active running arrangement.
int ElmCoup.Open()
109

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success
̸= 0 On error
SEE ALSO
ElmCoup.Close()
### 5.2.11 ### ElmDcu
Overview
GetGroundingImpedance
GetGroundingImpedance
Returns the impedance of the internal grounding. Voltage source with a setpoint of zero are
considered as grounding devices themselves; i.e. the Ri paramter is used.
[int valid,
float resistance,
float reactance ] ElmDcu.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
### 5.2.12 ### ElmDsl
Overview
ExportToClipboard
ExportToFile
ExportToClipboard
Export the parameter list to clipboard.
None ElmDsl.ExportToClipboard([str colSeparator],
[int useLocalHeader]
)
110

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
colSeparator (optional)
Separator between the columns (default: tab character).
useLocalHeader (optional)
Use the localised version of the header. Possible values are:
1 Yes (default).
0 No (use English language header).
ExportToFile
Export the parameter list to CSV file(s).
None ElmDsl.ExportToFile(str filePath,
[str colSeparator],
[int useLocalHeader]
)
ARGUMENTS
filePath Path of the CSV target file. In case of array and matrix parameters (names:
“array_NAME” and “matrix_NAME”), additional CSV files are created in the same
location with names obtained by appending “_array_NAME” and “_matrix_NAME”
to the target file name.
colSeparator (optional)
Separator between the columns (default: “;”).
useLocalHeader (optional)
Use the localised version of the header. Possible values are:
1 Yes (default).
0 No (use English language header).
### 5.2.13 ### ElmFeeder
Overview
CalcAggrVarsInRadFeed
GetAll
GetBranches
GetBuses
GetNodesBranches
GetObjs
CalcAggrVarsInRadFeed
Computes all the aggregated variables in radial feeders.
int ElmFeeder.CalcAggrVarsInRadFeed([int lookForRoot,]
[int considerNested])
111

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
lookForRoot (optional)
Calculates the variables from the deepest root. Possible values are:
0 Start from this feeder
1 (default) Find the deepest root.
considerNested (optional)
Calculates the variables also for any nested subfeeders. Possible values are:
0 Ignore any nested feeders
1 (default) Consider nested feeders.
RETURNS
Returns whether or not the aggregated variables were calculated. Possible values are:
0 error during calculation
1 calculated correctly
GetAll
Returns a set with all objects belonging to this feeder.
list ElmFeeder.GetAll([int iNested])
ARGUMENTS
iNested (optional)
Affects the collection of objects in case of nested feeders:
0 Only the objects of this feeder will be returned.
1 (default) All elements including those of nested feeders will be re-
turned.
RETURNS
The set of network elements belonging to this feeder. Can be empty.
SEE ALSO
DataObject.IsInFeeder()
GetBranches
Returns a set with all branch elements belonging to this feeder.
list ElmFeeder.GetBranches([int iNested])
ARGUMENTS
iNested (optional)
Affects the collection of objects in case of nested feeders:
0 Only the objects of this feeder will be returned.
1 (default) All elements including those of nested feeders will be re-
turned.
112

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
The set of bus and branch elements in feeder.
GetBuses
Returns a set with all buses belonging to this feeder.
list ElmFeeder.GetBuses([int iNested])
ARGUMENTS
iNested (optional)
Affects the collection of objects in case of nested feeders:
0 Only the objects of this feeder will be returned.
1 (default) All elements including those of nested feeders will be re-
turned.
RETURNS
The set of bus elements in feeder.
GetNodesBranches
Returns a set with all buses and branches belonging to this feeder.
list ElmFeeder.GetNodesBranches([int iNested])
ARGUMENTS
iNested (optional)
Affects the collection of objects in case of nested feeders:
0 Only the objects of this feeder will be returned.
1 (default) All elements including those of nested feeders will be re-
turned.
RETURNS
The set of bus and branch elements in feeder.
GetObjs
Returns a set with all objects of class 'ClassName' which belong to this feeder.
list ElmFeeder.GetObjs(str ClassName,
[int iNested])
ARGUMENTS
iNested (optional)
Affects the collection of objects in case of nested feeders:
0 Only the objects of this feeder will be returned.
1 (default) All elements including those of nested feeders will be re-
turned.
113

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
The set of feeder objects.
### 5.2.14 ### ElmFile
Overview
LoadFile
SaveFile
LoadFile
(Re)Loads the file into a buffer.
int ElmFile.LoadFile([int loadComplete = 1])
ARGUMENTS
loadComplete (optional)
0 Removes all points in the future simulation time and adds all points
from the file (including the current interpolated value).
1 Clears the buffer and reloads the complete file (default).
RETURNS
0 On success.
̸= 0 On error.
SaveFile
Saves the buffer and overwrites the file.
int ElmFile.SaveFile()
RETURNS
0 On success.
̸= 0 On error.
### 5.2.15 ### ElmFilter
Overview
GetGroundingImpedance
114

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetGroundingImpedance
Returns the impedance of the internal grounding. Single phase filters connected to neutral
are considered as grounding devices themselves; i.e. instead of the dedicated grounding
parameters, the filters parameters are used.
[int valid,
float resistance,
float reactance ] ElmFilter.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
### 5.2.16 ### ElmGenstat
Overview
CalcEfficiency
Derate
Disconnect
GetAvailableGenPower
GetGroundingImpedance
GetStepupTransformer
IsConnected
Reconnect
ResetDerating
CalcEfficiency
Calculate efficiency for connected storage model at given active power value.
float ElmGenstat.CalcEfficiency(float activePowerMW)
ARGUMENTS
activePowerMW
Active power value to calculate efficiency for.
RETURNS
Returns the resulting efficiency in p.u.
115

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
Derate
Derates the value of the Max. Active Power Rating according to the specified value given in
MW.
The following formula is used: P max_uc = P max_uc − ”Deratingvalue”.
None ElmGenstat.Derate(float deratingP)
ARGUMENTS
deratingP Derating value
Disconnect
Disconnects a static generator by opening the first circuit breaker. The topological search
performed to find such a breaker, stops at any busbar.
int ElmGenstat.Disconnect()
RETURNS
0 breaker already open or successfully opened
1 an error occurred (no breaker found, open action not possible (earthing / RA))
GetAvailableGenPower
Returns the available power that can be dispatched from the generator, for the particular study
time.
For the case of conventional generators (no wind generation selected), the available power is
equal to the nominal power specified.
For wind generators, the available power will depend on the wind model specified:
• No Wind Model: No available power.
• Stochastic Wind Model: Given the specified mean wind speed, the available power is
calculated from the Power Curve. If the units of the Power Curve are in MW, the returned
value is directly the available power. In the other hand, if the units are in PU, the returned
value is multiplied by the nominal power of the generator to return the available power.
• Time Series Characteristics of Active Power Contribution: The available power is the
average of the power values (in MW) obtained from all the specified time characteristics
for the current study time.
• Time Series Characteristics of Wind Speed: The available power is calculated with the
average of the power values (in MW) calculated for all the specified time characteristics.
A power value for any time characteristic is calculated by obtaining the wind speed for the
current study time, and then calculating the power from the specified Power Curve. If the
units of the Power Curve are in MW, the returned value is directly the power value. In the
other hand, if the units are in PU, the returned value is multiplied by the nominal power of
the generator to return the power value.
For motors, the available power is zero.
float ElmGenstat.GetAvailableGenPower()
116

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Available generation power
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmGenstat.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetStepupTransformer
Performs a topological search to find the step-up transformer of the static generator.
DataObject ElmGenstat.GetStepupTransformer(float voltage,
int swStatus
)
ARGUMENTS
voltage voltage level at which the search will stop
swStatus consideration of switch status. Possible values are:
0 consider all switch status
1 ignore breaker status
2 ignore all switch status
RETURNS
Returns the first collected step-up transformer object. It is empty if not found (e.g. start
terminal already at hvVoltage).
IsConnected
Checks if generator is topologically connected to any busbar.
int ElmGenstat.IsConnected()
117

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 false, not connected to a busbar
1 true, generator is connected to a busbar
Reconnect
Connects a static generator by closing all switches (breakers and isolators) up to the first breaker
on the HV side of a transformer. The topological search to find all the switches, stops at any
busbar.
int ElmGenstat.Reconnect()
RETURNS
0 the machine was successfully closed
1 a error occurred and the machine could not be connected to any busbar
ResetDerating
Resets the derating value, setting the Max. Active Power Rating according to the rating factor.
The following formula is used: P max_uc = pmaxratf ∗ P n ∗ ngnum.
None ElmGenstat.ResetDerating()
### 5.2.17 ### ElmGndswt
Overview
Close
GetGroundingImpedance
IsClosed
IsOpen
Open
Close
Closes the switch by changing its status to ’close’. If closed, the connected node will be
considered as being earthed.
int ElmGndswt.Close()
RETURNS
1, always
SEE ALSO
ElmGndswt.Open()
118

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetGroundingImpedance
Returns the impedance of the internal grounding. ElmGndswt is only considered to have an
internal grounding if it is single phase and connected to neutral or DC.
[int valid,
float resistance,
float reactance ] ElmGndswt.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
IsClosed
Returns information about current switch state.
int ElmGndswt.IsClosed()
RETURNS
1 switch is closed
0 switch is open
SEE ALSO
ElmGndswt.IsOpen()
IsOpen
Returns information about current switch state.
int ElmGndswt.IsOpen()
RETURNS
1 switch is open
0 switch is closed
SEE ALSO
ElmGndswt.IsClosed()
Open
Opens the switch by changing its status to ’open’.
int ElmGndswt.Open()
119

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0, always
SEE ALSO
ElmGndswt.Close()
### 5.2.18 ### ElmLne
Overview
AreDistParamsPossible
CreateFeederWithRoutes
FitParams
GetIthr
GetType
GetY0m
GetY1m
GetZ0m
GetZ1m
GetZmatDist
HasRoutes
HasRoutesOrSec
IsCable
IsNetCoupling
MeasureLength
SetDetailed
AreDistParamsPossible
Check if the line fulfils conditions for the calculation of distributed parameters:
ElmLne No routes, no sections
TypTow only 1 circuit x 3 phases
TypGeo only 1 circuit x 3 phases
TypLne AC system, 3 phases and 0 neutral
TypCabsys only 1 circuit x 3 phases
int ElmLne.AreDistParamsPossible()
RETURNS
The returned value are:
0 All conditions fulfilled
1 Line contains routes
2 Line contains sections
3 Line has no type
4 TypTow/TypCabsys does not fulfil conditions for distributed paramters
5 TypLne does not fulfil conditions for distributed parameters
120

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
6 Short-circuit flag is set (EMT or RMS simulations)
7 TypLne/TypTow: B0 and B1 = 0
8 Error, no condition state could be determined
CreateFeederWithRoutes
Creates a new feeder in the line by splitting the line into 2 routes and inserting a terminal.
int ElmLne.CreateFeederWithRoutes(float dis,
float rem,
DataObject O)
int ElmLne.CreateFeederWithRoutes(float dis,
float rem,
DataObject O,
[int sw0,]
[int sw1])
ARGUMENTS
dis Inserting operation occurs after this distance
rem Remaining distance, percentage of distance ’dis’
O Branch object that is to be connected at the inserted terminal
sw0 If set to (1), switch is inserted on the first side
sw1 If set to (1), switch is inserted on the second side
RETURNS
0 Success, feeders created
1 Error
FitParams
Calculates distributed parameters of the line element. Whether this function calculates constant
parameters or frequency dependent parameters depends on the user setting of the parameter
'i_model' in the ElmLne dialogue. The settings are as follows: i_model=0: constant parameters;
i_model=1: frequency dependent parameters.
int ElmLne.FitParams([int isRMSModel = 0,]
[int modify = 1])
ARGUMENTS
isRMSModel
modify
RETURNS
0 Success
1 Error
121

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetIthr
Returns the rated short-time current of the line element.
float ElmLne.GetIthr()
RETURNS
Returns rated short-time current value
GetType
Returns the line type object.
DataObject ElmLne.GetType()
RETURNS
The TypLne object if exists or None
GetY0m
The function returns the zero-sequence mutual coupling admittance (G0m, B0m) in uS of the
line and input argument line (object Lne2). When Lne2 = line, the function returns the zero-
sequence self admittance.
[int error,
float G0m,
float B0m ] ElmLne.GetY0m(DataObject Lne2)
ARGUMENTS
Lne2 Line element
G0m (out)
Resulting G0m value
B0m (out)
Resulting B0m value
RETURNS
0 Success, data obtained
1 Error, e.g. no coupling objects defined
GetY1m
The function returns the positive-sequence mutual coupling admittance (G1m, B1m) in uS of
the line and input argument line (object Lne2). When Lne2 = line, the function returns the
positive-sequence self admittance.
[int error,
float G1m,
float B1m ] ElmLne.GetY1m (DataObject Lne2)
122

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
Lne2 Line element
G1m (out)
Resulting G1m value
B1m (out)
Resulting B1m value
RETURNS
0 Success, data obtained
1 Error, e.g. no coupling objects defined
GetZ0m
Gets the zero-sequence mutual coupling impedance (R0m, X0m) in Ohm of the line and input
argument line (object otherLine). When otherLine = line, the function returns the zero-sequence
self impedance.
[int error,
float R0m,
float X0m ] ElmLne.GetZ0m(DataObject otherLine)
ARGUMENTS
otherLine Line element
R0m (out)
To be obtained R0m value
X0m (out)
To be obtained X0m value
RETURNS
0 Success, data obtained
1 Error, e.g. no coupling objects defined
GetZ1m
The function returns the positive-sequence mutual coupling impedance (R1m, X1m) in Ohm
of the line and input argument line (object Lne2). When Lne2 = line, the function returns the
positive-sequence self impedance.
[int error,
float R1m,
float X1m ] ElmLne.GetZ1m(DataObject Lne2)
ARGUMENTS
Lne2 Line element
R1m (out)
Resulting R1m value
X1m (out)
Resulting X1m value
123

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 Success, data obtained
1 Error, e.g. no coupling objects defined
GetZmatDist
The function gets impedance matrix in phase domain (only amplitudes), for a line with distributed
parameters, short-circuit ended.
int ElmLne.GetZmatDist(float frequency,
int exact,
DataObject matrix)
ARGUMENTS
frequency
Frequency for which the calculation is carried out
exact 0: Approximated solution, 1: Exact solution for ‘frequency’
matrix Impedance matrix to be filled with the impedance amplitudes
RETURNS
The returned value reports if the impedance matrix acquired:
1 Error, no matrix acquired
0 Success, matrix acquired
HasRoutes
Checks if the line is subdivided into routes.
int ElmLne.HasRoutes()
RETURNS
0 When the line is a single line
1 When the line is subdivided into routes
HasRoutesOrSec
Checks if the line is subdivided into routes or sections.
int ElmLne.HasRoutesOrSec()
RETURNS
0 When the line is a single line
1 When the line is subdivided into routes
2 When the line is subdivided into sections
124

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
IsCable
Checks if this line is a cable.
int ElmLne.IsCable()
RETURNS
2 when line contains cable and overhead line sections
1 Line is a cable
0 Line is not a cable
IsNetCoupling
Checks if the line connects two grids.
int ElmLne.IsNetCoupling()
RETURNS
The returned value reports if the line is a coupler:
1 The line is a coupler (connects two grids)
0 The line is not a coupler
MeasureLength
Measures the length of this line using the active diagram. For graphical measurement the active
diagram needs to have a scaling factor. Geographic diagrams by default have a scaling factor.
If iUseGraphic = 1, the line length is determined directly from the positions given in (latitude/lon-
gitude) considering the earth as a perfect sphere. In this case no graphic needs to be open.
float ElmLne.MeasureLength([int iUseGraphic])
ARGUMENTS
iUseGraphic (optional)
Use SGL diagram for calculation or not.
1 Use displayed diagram for calculation (default)
0 Calculate distance without diagram
RETURNS
≥ 0 Returns the graphical length of this line in its current unit
< 0 Error: E.g. when line is not represented in the active diagram and iUseGraphic=1
SetDetailed
The function can be used to prevent the automatically reduction of a line e.g. if the line is a line
dropper (length = 0). The function should be called when no calculation method is valid (before
first load flow). The internal flag is automatically reset after the first calculation is executed.
int ElmLne.SetDetailed()
125

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.2.19 ### ElmLnesec
Overview
IsCable
IsCable
Checks if this line section is a cable.
int ElmLnesec.IsCable()
RETURNS
1 Line section is a cable
0 Line section is not a cable
-1 Error
### 5.2.20 ### ElmMdl
Overview
Check
ExportToClipboard
ExportToFile
Check
Checks the Modelica Model.
int ElmMdl.Check()
RETURNS
0 Modelica Model is correct.
1 Error found.
ExportToClipboard
Export the parameter list to clipboard.
None ElmMdl.ExportToClipboard([str colSeparator],
[int useLocalHeader]
)
ARGUMENTS
colSeparator (optional)
Separator between the columns (default: tab character).
useLocalHeader (optional)
Use the localised version of the header. Possible values are:
126

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
1 Yes (default).
0 No (use English language header).
ExportToFile
Export the parameter list to CSV file(s).
None ElmMdl.ExportToFile(str filePath,
[str colSeparator],
[int useLocalHeader]
)
ARGUMENTS
filePath Path of the CSV target file. In case of array and matrix parameters (names:
“array_NAME” and “matrix_NAME”), additional CSV files are created in the same
location with names obtained by appending “_array_NAME” and “_matrix_NAME”
to the target file name.
colSeparator (optional)
Separator between the columns (default: “;”).
useLocalHeader (optional)
Use the localised version of the header. Possible values are:
1 Yes (default).
0 No (use English language header).
### 5.2.21 ### ElmNec
Overview
GetGroundingImpedance
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmNec.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
127

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
### 5.2.22 ### ElmNet
Overview
Activate
CalculateInterchangeTo
CalculateVoltageLevel
CalculateVoltInterVolt
Deactivate
DefineBoundary
Activate
Adds a grid to the active study case. Can only be applied if there are is no currently active
calculation (i.e. running contingency analysis).
int ElmNet.Activate()
RETURNS
0 on success
1 on error
CalculateInterchangeTo
This function calculates the power flow from current grid to a connected grid. The values are
stored in current grid in the following attributes (values from the previous load flow calculation
are overwritten):
- Pinter: Active Power Flow
- Qinter: Reactive Power Flow
- ExportP: Export Active Power Flow
- ExportQ: Export Reactive Power Flow
- ImportP: Import Active Power Flow
- ImportQ: Import Reactive Power Flow
int ElmNet.CalculateInterchangeTo(DataObject net)
ARGUMENTS
net Connected grid
128

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
< 0 error
= 0 grids are not connected, no interchange exists
> 0 ok
CalculateVoltageLevel
Internal funciton to calculate per voltage level the corresponding summary results. The values
are stored in current grid (values from the previous load flow calculation are overwritten):
int ElmNet.CalculateVoltageLevel(double U)
ARGUMENTS
U for voltage level (in kV)
RETURNS
< 0 error
= 0 voltage level not exists in the grid
> 0 ok
CalculateVoltInterVolt
This function calculates the power flow from voltage level to voltage level. The values are stored
in current grid in the following attributes (values from the previous load flow calculation are
overwritten):
- Pinter: Active Power Flow
- Qinter: Reactive Power Flow
- ExportP: Export Active Power Flow
- ExportQ: Export Reactive Power Flow
- ImportP: Import Active Power Flow
- ImportQ: Import Reactive Power Flow
int ElmNet.CalculateVoltInterVolt(double Ufrom,
double Uto)
ARGUMENTS
Ufrom from voltage level (in kV)
Uto to voltage level (in kV)
RETURNS
< 0 error
= 0 voltage levels not exists in the grid, no interchange exists
> 0 ok
129

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
Deactivate
Removes a grid from the active study case.Can only be applied if there are is no currently active
calculation.
int ElmNet.Deactivate()
RETURNS
0 on success
1 on error
DefineBoundary
Defines boundary with this grid as interior part. Resulting cubicles of boundary are busbar-
oriented towards the grid.
DataObject ElmNet.DefineBoundary(int shift)
ARGUMENTS
shift Elements outside the grid that are within a distance of shift many elements to
a boundary cubicle of the grid are added to the interior part of the resulting
boundary
RETURNS
The defined boundary is returned in case of success. Otherwise NULL, if an error appeared
in the definition of the boundary.
### 5.2.23 ### ElmPvsys
Overview
CalcEfficiency
Derate
Disconnect
GetAvailableGenPower
GetGroundingImpedance
IsConnected
Reconnect
ResetDerating
CalcEfficiency
Calculate efficiency for connected storage model at given active power value.
float ElmPvsys.CalcEfficiency(float activePowerMW)
ARGUMENTS
activePowerMW
Active power value to calculate efficiency for.
130

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Returns the resulting efficiency in p.u.
Derate
Derates the value of the Max. Active Power Rating according to the specified value given in
MW.
The following formula is used: P max_uc = P max_uc − ”Deratingvalue”.
None ElmPvsys.Derate(float deratingP)
ARGUMENTS
deratingP Derating value
Disconnect
Disconnects a PV system by opening the first circuit breaker. The topological search performed
to find such a breaker, stops at any busbar.
int ElmPvsys.Disconnect()
RETURNS
0 breaker already open or successfully opened
1 an error occurred (no breaker found, open action not possible (earthing / RA))
GetAvailableGenPower
Returns the available power that can be dispatched from the generator, for the particular study
time.
For the case of conventional generators (no wind generation selected), the available power is
equal to the nominal power specified.
For wind generators, the available power will depend on the wind model specified:
• No Wind Model: No available power.
• Stochastic Wind Model: Given the specified mean wind speed, the available power is
calculated from the Power Curve. If the units of the Power Curve are in MW, the returned
value is directly the available power. In the other hand, if the units are in PU, the returned
value is multiplied by the nominal power of the generator to return the available power.
• Time Series Characteristics of Active Power Contribution: The available power is the
average of the power values (in MW) obtained from all the specified time characteristics
for the current study time.
• Time Series Characteristics of Wind Speed: The available power is calculated with the
average of the power values (in MW) calculated for all the specified time characteristics.
A power value for any time characteristic is calculated by obtaining the wind speed for the
current study time, and then calculating the power from the specified Power Curve. If the
units of the Power Curve are in MW, the returned value is directly the power value. In the
other hand, if the units are in PU, the returned value is multiplied by the nominal power of
the generator to return the power value.
For motors, the available power is zero.
131

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
float ElmPvsys.GetAvailableGenPower()
RETURNS
Available generation power
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmPvsys.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
IsConnected
Checks if a PV system is already connected to any busbar.
int ElmPvsys.IsConnected()
RETURNS
0 false, not connected to a busbar
1 true, generator is connected to a busbar
Reconnect
Connects a PV system by closing all switches (breakers and isolators) up to the first breaker
on the HV side of a transformer. The topological search to find all the switches, stops at any
busbar.
int ElmPvsys.Reconnect()
RETURNS
0 the machine was successfully closed
1 a error occurred and the machine could not be connected to any busbar
132

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ResetDerating
Resets the derating value, setting the Max. Active Power Rating according to the rating factor.
The following formula is used: P max_uc = pmaxratf ∗ P n ∗ ngnum.
None ElmPvsys.ResetDerating()
### 5.2.24 ### ElmRecmono
Overview
GetGroundingImpedance
GetGroundingImpedance
Returns the impedance of the internal grounding. Only thhe DC side is considered to to be
grounded.
[int valid,
float resistance,
float reactance ] ElmRecmono.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
### 5.2.25 ### ElmRelay
Overview
CalculateMaxFaultCurrents
CheckRanges
GetCalcRX
GetMaxFdetectCalcI
GetOperatedSwitches
GetSlot
GetUnom
IsStarted
SetImpedance
SetMaxI
SetMaxIearth
SetMinI
133

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
SetMinIearth
SetOutOfService
SetTime
SlotUpdate
CalculateMaxFaultCurrents
Calculates and stores the “Max. phase fault current” and the “Max. earth fault current”.
None ElmRelay.CalculateMaxFaultCurrents()
CheckRanges
Checks the settings of all elements in the relay for range violations.
int ElmRelay.CheckRanges()
RETURNS
0 All settings are valid.
1 At least one setting was forced into range.
-1 An error occurred.
GetCalcRX
Gets the calculated impedance from the polarising unit.
[int error,
float real,
float imag ] ElmRelay.GetCalcRX(int inSec,
int unit)
ARGUMENTS
inSec
0 Get the value in pri. Ohm.
1 Get the value in sec. Ohm.
unit
0 Get the value from Phase-Phase or Multifunctional polarizing.
1 Get the value from Phase-Earth or Multifunctional polarizing.
2 Get the value from Multifunctional polarizing
real (out) Real part of the impedance in Ohm.
imag (out)
Imaginary part of the impedance in Ohm.
RETURNS
0 No error occurred, the output is valid.
1 An error occurred, the output is invalid.
134

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetMaxFdetectCalcI
Get the current measured by the starting unit.
[int error,
float Iabs ] ElmRelay.GetMaxFdetectCalcI(int earth,
int unit
)
ARGUMENTS
Iabs (out) The measured current in A
earth
0 Get the phase current.
1 Get the earth current.
unit
0 Get the current in pri. A.
1 Get the current in sec. A.
RETURNS
0 No error, output is valid.
1 An error occurred, the output is invalid.
GetOperatedSwitches
Returns the operated switches of this relay.
list ElmRelay.GetOperatedSwitches()
RETURNS
Switches operated by any trip logic inside this relay.
SEE ALSO
RelLogic.GetOperatedSwitches(),
RelLogdip.GetOperatedSwitches(),
RelFuse.GetOperatedSwitches()
GetSlot
Returns the element in the slot with the given name.
DataObject ElmRelay.GetSlot(str name,
[int iShowErr]
)
ARGUMENTS
name Exact name of the slot to search for (no wildcards).
iShowErr (optional)
0 Do not show error messages.
1 Show error messages if a slot is not found or empty.
135

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
The object in the slot or None.
GetUnom
Returns the nominal voltage of the local bus of the relay.
float ElmRelay.GetUnom()
RETURNS
The nominal voltage of the local bus of the relay in kV.
IsStarted
Checks if the starting unit detected a fault.
int ElmRelay.IsStarted()
RETURNS
0 No fault was detected.
1 Fault was detected.
-1 An error occurred.
SetImpedance
Sets the the given impedance to the distance blocks matching the criteria.
int ElmRelay.SetImpedance(float real,
float imag,
int inSec,
int zone,
int unit
)
int ElmRelay.SetImpedance(float real,
float imag,
float lineAngle,
float Rarc,
int inSec,
int zone,
int unit
)
ARGUMENTS
real Real part of the impedance in Ohm.
imag Imaginary part of the impedance in Ohm.
inSec
0 The values are in pri. Ohm.
1 The values are in sec. Ohm.
zone Set the impedance for elments with this zone number.
unit
136

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
0 Set the impedance for Phase - Phase or Multifunctional elements.
1 Set the impedance for Phase - Earth or Multifunctional elements.
2 Set the impedance for Multifunctional elements.
ARGUMENTS
real Real part of the impedance in Ohm.
imag Imaginary part of the impedance in Ohm.
lineAngle The line angle in deg.
Rarc The arc resistance in Ohm.
inSec
0 The values are in pri. Ohm.
1 The values are in sec. Ohm.
zone Set the impedance for elments with this zone number.
unit
0 Set the impedance for Phase - Phase or Multifunctional elements.
1 Set the impedance for Phase - Earth or Multifunctional elements.
2 Set the impedance for Multifunctional elements.
RETURNS
0 No error occurred.
1 An error occurred or no element was found.
SetMaxI
Sets the “Max. Phase Fault Current” of the relay to the currently measured value.
None ElmRelay.SetMaxI()
SetMaxIearth
Sets the “Max. Earth Fault Current” of the relay to the currently measured value.
None ElmRelay.SetMaxIearth()
SetMinI
Sets the “Min. Phase Fault Current” of the relay to the currently measured value.
None ElmRelay.SetMinI()
SetMinIearth
Sets the “Min. Earth Fault Current” of the relay to the currently measured value.
None ElmRelay.SetMinIearth()
137

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
SetOutOfService
Sets the “Out of Service” flag of elements contained in the relay.
int ElmRelay.SetOutOfService(int outServ,
int type,
int zone,
int unit
)
ARGUMENTS
outServ
0 Set elements in service.
1 Set Elements out of service.
type
1 Set the flag for overcurrent elements.
2 Set the flag for distance elements.
zone Set the flag for elments with this zone number (only when settings distance ele-
ments).
unit
0 Set the flag for Phase-Phase or Multifunctional elements.
1 Set the flag for Phase-Earth or Multifunctional elements.
2 Set the flag for Multifunctional elements.
RETURNS
0 No error occurred.
1 An error occurred or no element was found.
SetTime
Sets the tripping time for elements contained in the relay.
int ElmRelay.SetTime(double time,
int type,
int zone,
int unit
)
ARGUMENTS
time Time in s.
type
1 Set the time for overcurrent elements.
2 Set the time for distance elements.
zone Set the time for elments with this zone number (only when settings distance
elements).
unit
0 Set the time for Phase-Phase or Multifunctional elements.
1 Set the time for Phase-Earth or Multifunctional elements.
2 Set the time for Multifunctional elements.
138

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 No error occurred.
1 An error occurred or no element was found.
SlotUpdate
Triggers a slot update of the relay.
None ElmRelay.SlotUpdate()
DEPRECATED NAMES
slotupd
### 5.2.26 ### ElmRes
Overview
AddVariable
Clear
ExecuteLoadingCommand
FindColumn
FindMaxInColumn
FindMaxOfVariableInRow
FindMaxRowsInColumns
FindMinInColumn
FindMinOfVariableInRow
FindMinRowsInColumns
FinishWriting
Flush
GetColumnValues
GetDescription
GetFirstValidObject
GetFirstValidObjectVariable
GetFirstValidVariable
GetNextValidObject
GetNextValidObjectVariable
GetNextValidVariable
GetNumberOfColumns
GetNumberOfRows
GetObj
GetObject
GetObjectValue
GetRelCase
GetSubElmRes
GetUnit
GetValue
GetVariable
InitialiseWriting
Load
Release
SetAsDefault
SetObj
139

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
SetSubElmResKey
SortAccordingToColumn
Write
WriteDraw
AddVariable
Adds a variable to the list of monitored variables for the Result object.
int ElmRes.AddVariable(DataObject element,
str varname)
ARGUMENTS
element An object.
varname Variable name for object element.
RETURNS
0 On success.
1 An error occurred during adding of variables.
DEPRECATED NAMES
AddVars
Clear
Clears all data (calculation results) written to the result file. The Variable definitions stored in
the contents of ElmRes are not modified.
int ElmRes.Clear()
RETURNS
Always 0 and can be ignored.
ExecuteLoadingCommand
Loads results into memory.
int ElmRes.ExecuteLoadingCommand()
RETURNS
0 Success
1 Failure
140

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
FindColumn
Returns the index of the first header column matching the given object and/or variable name.
ElmRes.Load() must be called before using this function.
int ElmRes.FindColumn(DataObject obj,
[str varName]
)
int ElmRes.FindColumn(DataObject obj,
[int startCol]
)
int ElmRes.FindColumn(DataObject obj,
str varName
)
ARGUMENTS
obj (optional)
Object of matching column.
varName (optional)
Variable name of matching column.
startCol (optional)
Index of first checked column; Search starts at first column if colIndex is not
given.
RETURNS
≥ 0 column index
< 0 no valid column found
The index can be used in the ElmRes method GetData to retrieve the value of the column.
FindMaxInColumn
Find the maximum value of the variable in the given column. ElmRes.Load() must be called
before using this function.
[int row,
float value] ElmRes.FindMaxInColumn(int column)
ARGUMENTS
column The column index.
value (optional, out)
The maximum value found. The value is 0. in case that the maximum value was
not found.
RETURNS
< 0 The maximum value of column was not found.
≥ 0 The row with the maximum value of the column.
141

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
FindMaxOfVariableInRow
Find the maximum value for the given row and variable. ElmRes.Load() must be called before
using this function.
[int col,
float maxValue] ElmRes.FindMaxOfVariableInRow(str variable,
int row)
ARGUMENTS
variable The variable name
variable The row
maxValue (optional, out)
The corresponding maximum value.
RETURNS
< 0 There is no valid value of the corresponding variable in the row.
≥ 0 Column index of variable.
FindMaxRowsInColumns
For a given vector of column indices, determines the row indices of the maxima of these
columns. ElmRes.Load() must be called before using this function.
int ElmRes.FindMaxRowsInColumns(DataObject colIndices,
DataObject& rowIndicesOfMaxima)
ARGUMENTS
colIndices
IntDplvec containing the column indices for which the maximum rows are required.
rowIndicesOfMaxima
IntDplvec. Will be resized to the same length as colIndices and filled with the in-
dices of the rows where the corresponding columns have their maximum. Indices
< 0 indicate that the column is empty or does not exist.
RETURNS
−2 Arguments are of wrong type
−1 Error reading results
0 Success
1 Invalid column indices found
FindMinInColumn
Find the minimum value of the variable in the given column. ElmRes.Load() must be called
before using this function.
[int row,
float value] ElmRes.FindMinInColumn(int column)
142

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
column The column index.
value (optional, out)
The minimum value found. The value is 0. in case that the minimum value was
not found.
RETURNS
< 0 The minimum value of column was not found.
≥ 0 The row with the minimum value of the column.
FindMinOfVariableInRow
Find the minimum value for the given row and variable. ElmRes.Load() must be called before
using this function.
[int col,
float minValue] ElmRes.FindMinOfVariableInRow(str variable,
int row)
ARGUMENTS
variable The variable name.
variable The row.
minValue (optional, out)
The corresponding minimum value.
RETURNS
< 0 There is no valid value of the corresponding variable in the row.
≥ 0 Column index of variable.
FindMinRowsInColumns
For a given vector of column indices, determines the row indices of the minima of these columns.
ElmRes.Load() must be called before using this function.
int ElmRes.FindMinRowsInColumns(DataObject colIndices,
DataObject& rowIndicesOfMinima)
ARGUMENTS
colIndices
IntDplvec containing the column indices for which the minimum rows are required.
rowIndicesOfMinima
IntDplvec. Will be resized to the same length as colIndices and filled with the
indices of the rows where the corresponding columns have their minimum. Indices
< 0 indicate that the column is empty or does not exist.
RETURNS
−2 Arguments are of wrong type
−1 Error reading results
0 Success
1 Invalid column indices found
143

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
FinishWriting
Finishes the writing of values to a result file.
None ElmRes.FinishWriting()
DEPRECATED NAMES
Close
SEE ALSO
ElmRes.InitialiseWriting(), ElmRes.Write(), ElmRes.WriteDraw()
Flush
This function is required in scripts which perform both file writing and reading operations. While
writing to a results object (ElmRes), a small portion of this data is buffered in memory. This
is required for performance reasons. Therefore, all data must be written to the disk before
attempting to read the file. 'Flush' copies all data buffered in memory to the disk. After calling
'Flush'all data is available to be read from the file.
int ElmRes.Flush()
GetColumnValues
Get complete column values. ElmRes.Load() must be called before using this function.
int ElmRes.GetColumnValues(DataObject dataVector,
int column)
ARGUMENTS
dataVector
IntVec which will be filled with column values.
column The column index. -1 for default (e.g. time).
RETURNS
= 0 Column values were found.
= 1 dataVector is None.
= 2 dataVector is not of class IntVec.
= 3 Column index is out of range.
GetDescription
Get the description of a column. ElmRes.Load() must be called before using this function.
str ElmRes.GetDescription([int column],
[int short]
)
ARGUMENTS
column (optional)
The column index. The description name of the default variable is returned if the
parameter is nor passed to the function.
144

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
short (optional)
0 long desc. (default)
1 short description
RETURNS
Returns the description which is empty in case that the column index is not part of the data.
GetFirstValidObject
Gets the index of the column for the first valid variable in the given line. Starts at the beginning of
the given line and sets the internal iterator of the result file to the found position. ElmRes.Load()
must be called before using this function.
int ElmRes.GetFirstValidObject(int row,
[str classNames,]
[str variableName,]
[float limit,]
[int limitOperator,]
[float limit2,]
[int limitOperator2]
)
int ElmRes.GetFirstValidObject(int row,
list objects
)
ARGUMENTS
row Result file row
classNames (optional)
Comma separated list of class names for valid objects. The next object of one
of the given classes is searched. If not set all objects are considered as valid
(default).
variableName (optional)
Name of the limiting variable. The searched object must have this variable. If not
set variables are not considered (default).
limit (optional)
Limiting value for the variable.
limitOperator (optional)
Operator for checking the limiting value:
0 all values are valid (default)
1 valid values must be < limit
2 valid values must be ≤ limit
3 valid values must be > limit
4 valid values must be ≥ limit
limit2 (optional)
Second limiting value for the variable.
limitOperator2 (optional)
Operator for checking the second limiting value:
< 0 first OR second criterion must match,
145

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
> 0 first AND second criterion must match,
0 all values are valid (default)
1/-1 valid values must be < limit2
2/-2 valid values must be ≤ limit2
3/-3 valid values must be > limit2
4/-4 valid values must be ≥ limit2
objects Valid objects
RETURNS
≥ 0 column index
< 0 no valid column found
GetFirstValidObjectVariable
Gets the index of the first valid variable of the current object in the current line. Starts at the
internal iterator of the given result file and sets it to the position found. ElmRes.Load() must be
called before using this function.
int ElmRes.GetFirstValidObjectVariable([str variableNames])
ARGUMENTS
variableNames (optional)
Comma separated list of valid variable names. The next column with one of
the given variables is searched. If empty all variables of the current object are
considered as valid (default).
RETURNS
≥ 0 column index
< 0 no valid column found
GetFirstValidVariable
Gets the index of the column for the first valid variable in the given line. Starts at the beginning of
the given line and sets the internal iterator of the result file to the found position. ElmRes.Load()
must be called before using this function.
int ElmRes.GetFirstValidVariable(int row,
[str variableNames]
)
ARGUMENTS
row Result file row.
variableNames (optional)
Comma separated list of valid variable names. The next column with one of
the given variables is searched. If not set all variables are considered as valid
(default).
146

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
≥ 0 column index
< 0 no valid column found
GetNextValidObject
Gets the index of the column for the next valid variable (after current iterator) in the given line.
Sets the internal iterator of the result file to the position found. ElmRes.Load() must be called
before using this function.
int ElmRes.GetNextValidObject([str classNames,]
[str variableName,]
[float limit,]
[int limitOperator,]
[float limit2,]
[int limitOperator2]
)
int ElmRes.GetNextValidObject(list objects)
ARGUMENTS
row Result file row.
classNames (optional)
Comma separated list of class names for valid objects. The next object of one
of the given classes is searched. If not set all objects are considered as valid
(default).
variableName (optional)
Name of the limiting variable. The searched object must have this variable. If not
set variables are not considered (default).
limit (optional)
Limiting value for the variable.
limitOperator (optional)
Operator for checking the limiting value:
0 all values are valid (default)
1 valid values must be < limit
2 valid values must be ≤ limit
3 valid values must be > limit
4 valid values must be ≥ limit
limit2 (optional)
Second limiting value for the variable.
limitOperator2 (optional)
Operator for checking the second limiting value:
< 0 first OR second criterion must match,
> 0 first AND second criterion must match,
0 all values are valid (default)
1/-1 valid values must be < limit2
2/-2 valid values must be ≤ limit2
3/-3 valid values must be > limit2
4/-4 valid values must be ≥ limit2
objects Valid objects
147

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
≥ 0 column index
< 0 no valid column found
GetNextValidObjectVariable
Gets the index of the column for the next valid variable of the current object in the current
line. Starts at the internal iterator of the given result file and sets it to the found position.
ElmRes.Load() must be called before using this function.
int ElmRes.GetNextValidObjectVariable([str variableNames])
ARGUMENTS
variableNames (optional)
Comma separated list of valid variable names. The next column with one of
the given variables is searched. If not set all variables are considered as valid
(default).
RETURNS
≥ 0 column index
< 0 no valid column found
GetNextValidVariable
Gets the index of the column for the next valid variable in the given line. Starts at the internal
iterator of the given line and sets the internal iterator of the result file to the found position.
ElmRes.Load() must be called before using this function.
int ElmRes.GetNextValidVariable([str variableNames])
ARGUMENTS
variableNames (optional)
Comma separated list of valid variable names. The next column with one of
the given variables is searched. If not set all variables are considered as valid
(default).
RETURNS
≥ 0 column index
< 0 no valid column found
GetNumberOfColumns
Returns the number of variables (columns) in result file excluding the default variable (e.g. time
for time domain simulation). ElmRes.Load() must be called before using this function.
int ElmRes.GetNumberOfColumns()
RETURNS
Number of variables (columns) in result file.
148

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetNumberOfRows
Returns the number of values per column (rows) stored in result object. ElmRes.Load() must
be called before using this function.
int ElmRes.GetNumberOfRows()
RETURNS
Returns the number of values per column stored in result object.
GetObj
Returns an object used in the result file. Positive index means objects for which parameters
are being monitored (i.e. column objects). Negative index means objects which occur in written
result rows as values. ElmRes.Load() must be called before using this function.
DataObject ElmRes.GetObj(int index)
ARGUMENTS
index index of the object.
RETURNS
The object found or None.
GetObject
Get object of given column. ElmRes.Load() must be called before using this function.
DataObject ElmRes.GetObject([int column])
ARGUMENTS
col Column index. Object of default column is returned if col is not passed.
RETURNS
The object of the variable stored in column ’column’.
GetObjectValue
Returns a value from a result object for row iX of curve col. ElmRes.Load() must be called
before using this function.
[int error,
DataObject o ] ElmRes.GetObjectValue(int iX,
[int col])
ARGUMENTS
o (out) The object retrieved from the data.
iX The row.
col (optional)
The curve number, which equals the variable or column number, first column value
(time,index, etc.) is returned when omitted.
149

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 when ok
1 when iX out of bound
2 when col out of bound
3 when invalid value is returned from a sparse file. Sparse files are written e.g.
by the contingency analysis, the value is invalid in case that it was not written,
because it was below the recording limit. Result files created using DPL/Python
are always full and will not return invalid values.
GetRelCase
Get the contingency object for the given case number from the reliability result file.
DataObject ElmRes.GetRelCase(int caseNumber)
ARGUMENTS
caseNumber
The reliability case number
RETURNS
Returns the contingency of case number. None is returned if there is no corresponding
contingency.
GetSubElmRes
Get sub-result file stored inside this.
DataObject ElmRes.GetSubElmRes(int value)
DataObject ElmRes.GetSubElmRes(DataObject obj)
ARGUMENTS
value The cnttime to look for
obj The pResElm to look for
RETURNS
None The sub result file with value=cnttime (obj=pResElm) was not found.
any other value The sub result file with value=cnttime (obj=pResElm).
GetUnit
Get the unit of a column. ElmRes.Load() must be called before using this function.
str ElmRes.GetUnit([int column])
ARGUMENTS
column (optional)
The column index. The unit of the default variable is returned if the parameter is
nor passed to the function.
150

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Returns the unit which is empty in case that the column index is not part of the data.
GetValue
Returns a value from a result object for row iX of curve col. ElmRes.Load() must be called
before using this function.
[int error,
float d ] ElmRes.GetValue(int iX,
[int col])
ARGUMENTS
d (out) The value retrieved from the data.
iX The row.
col (optional)
The curve number, which equals the variable or column number, first column value
(time,index, etc.) is returned when omitted.
RETURNS
0 when ok
1 when iX out of bound
2 when col out of bound
3 when invalid value is returned from a sparse file. Sparse files are written e.g.
by the contingency analysis, the value is invalid in case that it was not written,
because it was below the recording limit. Result files created using DPL/Python
are always full and will not return invalid values.
GetVariable
Get variable name of column. ElmRes.Load() must be called before using this function.
str ElmRes.GetVariable([int column])
ARGUMENTS
column (optional)
The column index. The variable name of the default variable is returned if the
parameter is nor passed to the function.
RETURNS
Returns the variable name which is empty in case that the column index is not part of the
data.
InitialiseWriting
Opens the result object for writing. This function must be called before writing data for result
files not stored in the script object. If arguments are passed to the function they specify the
variable name, unit... of the default variable (e.g. to be used by plots as x-axis).
151

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
int ElmRes.InitialiseWriting()
int ElmRes.InitialiseWriting(str variableName,
str unit,
str description,
[str shortDescription]
)
ARGUMENTS
variableName
The variable name for the default variable (e.g. “distance").
unit The unit (e.g. “km").
description
The description of the variable (e.g. “Distance from infeed").
shortDescription
The short description (e.g. “Dist. Infeed").
RETURNS
Always 0 and can be ignored
DEPRECATED NAMES
Init
SEE ALSO
ElmRes.FinishWriting(), ElmRes.Write(), ElmRes.WriteDraw()
Load
Loads the data of a result object (ElmRes) in memory for reading.
None ElmRes.Load()
Release
Releases the data loaded to memory. This function should be used whenever several result
objects are processed in a loop. Data is always released from memory automatically after
execution of the current script.
None ElmRes.Release()
SetAsDefault
Sets this results object as the default results object. Plots using the default result file will use
this file for displaying data.
None ElmRes.SetAsDefault()
SetObj
Adds an object to the objects assigned to the result file
int ElmRes.SetObj(DataObject element)
152

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
element Element to store in result file
RETURNS
The index which can be used to retrieve the object from the results file. The index is < 0 if
no results are recorded for the given object (e.g. a contingency in reliability calculation). The
index is ≥ if variables are recorded for the object.
SetSubElmResKey
Assigns a value or an object to the according ElmRes parameter.
None ElmRes.SetSubElmResKey(int value)
None ElmRes.SetSubElmResKey(DataObject obj)
ARGUMENTS
value Value to be assigned to parameter cnttime of ElmRes
value Object to be assigned to parameter pResElm of ElmRes
SortAccordingToColumn
Sorts all rows in the data loaded according to the given column. The ElmRes itself remains
unchanged. ElmRes.Load() must be called before using this function.
int ElmRes.SortAccordingToColumn(int column)
ARGUMENTS
col The column number.
RETURNS
0 The function executed correctly, the data was sorted correctly according to the
given column.
1 The column with index column does not exist.
Write
Writes the current results to the result object.
int ElmRes.Write([float defaultValue])
RETURNS
0 on success
SEE ALSO
ElmRes.WriteDraw(), ElmRes.InitialiseWriting(), ElmRes.FinishWriting()
153

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
WriteDraw
Writes current results to the result objects and updates all plots that display values from the
result object.
int ElmRes.WriteDraw()
RETURNS
0 on success
### 5.2.27 ### ElmShnt
Overview
GetGroundingImpedance
GetGroundingImpedance
Returns the impedance of the internal grounding. Single phase shunts connected to neutral
or R-L type DC shunts are considered as grounding devices themselves; i.e. instead of the
dedicated grounding parameters, the shunt parameters are used.
[int valid,
float resistance,
float reactance ] ElmShnt.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
### 5.2.28 ### ElmStactrl
Overview
GetControlledHVNode
GetControlledLVNode
GetStepupTransformer
Info
154

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetControlledHVNode
Returns the corresponding voltage controlled HV node for the machine at the specified index.
Switch status are always considered.
DataObject ElmStactrl.GetControlledHVNode([int index = 0])
ARGUMENTS
index (optional)
Index of machine (starting from 0 − . . . ). Default is 0.
RETURNS
object Busbar/Terminal ()
None not found
GetControlledLVNode
Returns the corresponding voltage controlled LV node for the machine at specified index. Switch
status are always considered.
DataObject ElmStactrl.GetControlledLVNode(int index)
ARGUMENTS
index Index of machine (starting from 0 − . . . ).
RETURNS
object Terminal ()
None not found
GetStepupTransformer
Performs a topological search to find the step-up transformer of the machine at the specified
index.
DataObject ElmStactrl.GetStepupTransformer([int index,]
[int iBrkMode]
)
ARGUMENTS
index Index of machine (starting from 0 − . . . ).
iBrkMode (optional)
0 (default) All switch status (open,close) are considered
1 Ignore breaker status (jump over open breakers)
2 Ignore all switch status (jump over open switches)
RETURNS
object step-up transformer
None step-up transformer not found
155

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
Info
Prints the control information in the output window. It is the same information that the button
"Info" of the Station Control dialog prints.
int ElmStactrl.Info()
### 5.2.29 ### ElmSubstat
Overview
ApplyAndResetRA
GetSplit
GetSplitCal
GetSplitIndex
GetSuppliedElements
OverwriteRA
ResetRA
SaveAsRA
SetRA
ApplyAndResetRA
This function applies switch statuses of currently selected running arrangement to correspond-
ing switches and resets the running arrangement selection afterwards. Nothing happens if no
running arrangement is selected.
int ElmSubstat.ApplyAndResetRA()
RETURNS
1 on success
0 otherwise, especially if no running arrangement is selected
GetSplit
A split of a station is a group of topologically connected elements. Such a group is called split
if all contained components are energized and there is at least one busbar (terminal of usage
'busbar') contained or it has connections to at least two main components (= all components
except switch devices and terminals).
These splits are ordered according to the count of nodes contained and according to their
priority. So each split becomes a unique index.
The function GetSplit offers access to the elements contained in a split. By calling GetSplit with
an index from 0 to n, the elements belonging to the corresponding split are filled into given sets
and returned.
[int error
list mainNodes,
list connectionCubicles,
list allElements ] ElmSubstat.GetSplit(int index)
156

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
index Index of the split used to access the elements of the corresponding split. Value
must be ≥ 0.
mainNodes (out)
Terminals of same usage considered to form the most important nodes for that
group. In most cases, this is the group of contained busbars.
connectionCubicles (optional, out)
All cubicles (of terminals inside the station) that point to an element that sits out-
side the station or to an element that is connected to a terminal outside the station
are filled into the set connectionCubicles. (The connection element (branch) can
be accessed by calling GetBranch() on each of these cubicles. The terminals
of these cubicles (parents) must not necessarily be contained in any split. They
could also be separated by a disconnecting component.)
allElements(optional, out)
All elements (class Elm*) of the split that have no connection to elements outside
the station are filled into this set.
RETURNS
0 success, split of that index exists and is returned.
1 indicates that there exists no split with given index. (Moreover, this means that
there is no split with index n greater than this value.)
SEE ALSO
ElmSubstat.GetSplitCal(), ElmSubstat.GetSplitIndex(),
GetSplitCal
This function determines the elements that belong to a split. In contrast to ElmSubstat.GetSplit()
it is based on calculation instead of pure edit object topology. This means the returned nodes
correspond to the calculation nodes, the interconnecting cubicles are those connecting nodes
of different splits.
Note: As this function relies on calculation nodes it can only be executed after a calculation has
been performed (e.g. load flow calculation).
[int error,
list nodes,
list connectionCubicles,
list elements ] ElmSubstat.GetSplitCal(int index)
ARGUMENTS
index Index of the split used to access the elements of the corresponding split. Refers
to same split as index in ElmSubstat.GetSplit().
Value must be ≥ 0.
nodes (out)
A set that is filled with terminals. There is one terminal returned for each calcula-
tion node in the split.
connectionCubicles (optional, out)
This set is filled with all cubicles that point from a calculation node of current split
to another calculation node that does not belong to that split. The connecting
element can be accessed by calling GetBranch() on such a cubicle.
157

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
elements (optional, out)
This set is filled with network elements that are connected to a calculation node of
current split and have exactly one connection, i.e. these elements are completely
contained in the split.
RETURNS
0 success, split of that index exists and is returned.
1 indicates that there exists no split with given index. (Moreover, this means that
there is no split with index n greater than this value.)
SEE ALSO
ElmSubstat.GetSplit()
GetSplitIndex
This function returns the index of the split that contains passed object.
int ElmSubstat.GetSplitIndex(DataObject o)
ARGUMENTS
o Object for which the split index is to be determined.
RETURNS
≥ 0 index of split in which element is contained
-1 given object does not belong to any split of that station
SEE ALSO
ElmSubstat.GetSplit()
GetSuppliedElements
Returns the network components that are supplied by the transformer (located in the station). A
network component is considered to be supplied by a transformer if a topological path from the
transformer to the component exists. A valid topological path in this sense is a path that starts
at the transformer’s HV side in direction of transformer (not in direction of HV connected node)
and stops at
• network components that are out of calculation,
• network components that are not active (e.g. hidden or those of currently inactive grids),
• open switches,
• connections leading to a higher voltage level.
Generally, all network components of such a path are considered to be supplied by the trans-
former.
Exceptions are components that are out of calculation or in-active. Those components are never
considered to be supplied by any transformer. A transformer is never considered to supply itself.
Composite components such as ElmBranch, ElmSubstat, ElmTrfstat are considered to be sup-
plied by a transformer if all energized components inside that composite are supplied by the
transformer.
list ElmSubstat.GetSuppliedElements([int inclNested])
158

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
inclNested (optional)
0 Do not include components that are supplied by nested supplying sta-
tions
1 (default) Include components that are supplied by nested stations
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmTr3.GetSuppliedElements()
OverwriteRA
This function overwrites switch statuses stored in an existing running arrangement with actual
switch statuses of the substation. This is only possible if the substation has no running arrange-
ment selected and given running arrangement is valid for substation the method was called
on.
int ElmSubstat.OverwriteRA(DataObject ra)
ARGUMENTS
ra Given running arrangement
RETURNS
1 If given running arrangement was successfully overwritten;
0 otherwise
ResetRA
This function resets the running arrangement selection for the substation it was called on.
None ElmSubstat.ResetRA()
SaveAsRA
When called on a substation that has no running arrangement selected, a new running ar-
rangement is created and all switch statuses of all running arrangement relevant switches (for
that substation) are saved in it. The running arrangement is stored in project folder "Running
Arrangement" and its name is set to given locname. The new running arrangement is not
selected automatically.
(No new running arrangement is created if this method is called on a substation that has
currently a running arrangement selected).
DataObject ElmSubstat.SaveAsRA(str locname)
ARGUMENTS
locname Name of the new running arrangement (if name is already used, an increment
(postfix) is added to make it unique).
RETURNS
Newly created 'IntRunarrange' object on success, otherwise None.
159

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
SetRA
This function sets the running arrangement selection for the substation it was called on. The
switch statuses are now determined by the values stored in the running arrangement.
int ElmSubstat.SetRA(DataObject ra)
ARGUMENTS
ra running arrangement that is valid for the substation
RETURNS
1 If given running arrangement was successfully set;
0 otherwise (e.g. given ra is not valid for that substation)
### 5.2.30 ### ElmSvs
Overview
GetStepupTransformer
GetStepupTransformer
Performs a topological search to find the step-up transformer of the static VAR system.
DataObject ElmSvs.GetStepupTransformer(float voltage,
int swStatus
)
ARGUMENTS
voltage voltage level at which the search will stop
swStatus consideration of switch status. Possible values are:
0 consider all switch status
1 ignore breaker status
2 ignore all switch status
RETURNS
Returns the first collected step-up transformer object. It is empty if not found (e.g. start
terminal already at hvVoltage).
160

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.2.31 ### ElmSym
Overview
CalcEfficiency
Derate
Disconnect
GetAvailableGenPower
GetGroundingImpedance
GetMotorStartingFlag
GetStepupTransformer
IsConnected
Reconnect
ResetDerating
CalcEfficiency
Calculate efficiency for connected storage model at given active power value.
float ElmSym.CalcEfficiency(float activePowerMW)
ARGUMENTS
activePowerMW
Active power value to calculate efficiency for.
RETURNS
Returns the resulting efficiency in p.u.
Derate
Derates the value of the Max. Active Power Rating according to the specified value given in
MW.
The following formula is used: P max_uc = P max_uc − ”Deratingvalue”.
None ElmSym.Derate(float deratingP)
ARGUMENTS
deratingP Derating value
Disconnect
Disconnects a synchronous machine by opening the first circuit breaker. The topological search
performed to find such a breaker, stops at any busbar.
int ElmSym.Disconnect()
RETURNS
0 breaker already open or successfully opened
1 an error occurred (no breaker found, open action not possible (earthing / RA))
161

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetAvailableGenPower
Returns the available power that can be dispatched from the generator, for the particular study
time.
For the case of conventional generators (no wind generation selected), the available power is
equal to the nominal power specified.
For wind generators, the available power will depend on the wind model specified:
• No Wind Model: No available power.
• Stochastic Wind Model: Given the specified mean wind speed, the available power is
calculated from the Power Curve. If the units of the Power Curve are in MW, the returned
value is directly the available power. In the other hand, if the units are in PU, the returned
value is multiplied by the nominal power of the generator to return the available power.
• Time Series Characteristics of Active Power Contribution: The available power is the
average of the power values (in MW) obtained from all the specified time characteristics
for the current study time.
• Time Series Characteristics of Wind Speed: The available power is calculated with the
average of the power values (in MW) calculated for all the specified time characteristics.
A power value for any time characteristic is calculated by obtaining the wind speed for the
current study time, and then calculating the power from the specified Power Curve. If the
units of the Power Curve are in MW, the returned value is directly the power value. In the
other hand, if the units are in PU, the returned value is multiplied by the nominal power of
the generator to return the power value.
For motors, the available power is zero.
float ElmSym.GetAvailableGenPower()
RETURNS
Available generation power
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmSym.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
162

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetMotorStartingFlag
Returns the starting motor condition.
int ElmSym.GetMotorStartingFlag()
RETURNS
Returns the motor starting condition. Possible values are:
-1 in the process of being calculated
0 not calculated
1 successful start
2 unsuccessful start
GetStepupTransformer
Performs a topological search to find the step-up transformer of the synchronous machine.
DataObject ElmSym.GetStepupTransformer(float voltage,
int swStatus
)
ARGUMENTS
voltage voltage level at which the search will stop
swStatus consideration of switch status. Possible values are:
0 consider all switch status
1 ignore breaker status
2 ignore all switch status
RETURNS
Returns the first collected step-up transformer object. It is empty if not found (e.g. start
terminal already at hvVoltage).
IsConnected
Checks if a synchronous machine is already connected to any busbar.
int ElmSym.IsConnected()
RETURNS
0 false, not connected to a busbar
1 true, generator is connected to a busbar
Reconnect
Connects a synchronous machine by closing all switches (breakers and isolators) up to the first
breaker on the HV side of a transformer. The topological search to find all the switches, stops
at any busbar.
int ElmSym.Reconnect()
163

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 the machine was successfully closed
1 a error occurred and the machine could not be connected to any busbar
ResetDerating
Resets the derating value, setting the Max. Active Power Rating according to the rating factor.
The following formula is used: P max_uc = pmaxratf ∗ P n ∗ ngnum.
None ElmSym.ResetDerating()
### 5.2.32 ### ElmTerm
Overview
GetBusType
GetCalcRelevantCubicles
GetConnectedBrkCubicles
GetConnectedCubicles
GetConnectedMainBuses
GetConnectionInfo
GetEquivalentTerminals
GetMinDistance
GetNextHVBus
GetNodeName
GetSepStationAreas
GetShortestPath
GetShortestPathWithIndex
HasCreatedCalBus
InitAllShortestPaths
IsElectrEquivalent
IsEquivalent
IsInternalNodeInStation
UpdateSubstationTerminals
GetBusType
Gets busbar calculation type.
int ElmTerm.GetBusType()
RETURNS
0 No valid calculation (load flow).
1 PQ busbar.
2 PV busbar.
3 Slack busbar.
164

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetCalcRelevantCubicles
This function gets calculation relevant cubicles of this terminal.
list ElmTerm.GetCalcRelevantCubicles()
RETURNS
Set of calculation relevant cubicles.
GetConnectedBrkCubicles
Function gets the set of cubicles connected with the breaker and this terminal.
list ElmTerm.GetConnectedBrkCubicles([int ignoreSwitchStates])
ARGUMENTS
ignoreSwitchStates (optional)
Ignore switch status flag 1 or not 0 (=default).
RETURNS
Set of cubicles.
GetConnectedCubicles
Function gets the set of cubicles connected with this terminal.
list ElmTerm.GetConnectedCubicles([int ignoreSwitchStates])
ARGUMENTS
ignoreSwitchStates (optional)
Ignore switch status flag 1 or not 0 (=default).
RETURNS
Set of cubicles.
GetConnectedMainBuses
Function gets the set of connected main buses.
list ElmTerm.GetConnectedMainBuses([int considerSwitches])
ARGUMENTS
considerSwitches (optional)
Consider switch state (default 1).
RETURNS
Set of main buses connected to the terminal.
165

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetConnectionInfo
Gets connection information of this terminal. Requires valid load flow calculation. Input argu-
ments are filled with the value after function call.
[int error,
float closedSwitches,
float allSwitches,
float nonSwitchingDevices,
float closedAndNonSwitchingDevices,
float allDevices,
float connectedNodes,
float mainNodes] ElmTerm.GetConnectionInfo()
ARGUMENTS
closedSwitches
Number of closed switch devices.
allSwitches
Number of total switch devices.
nonSwitchingDevices
Number of non-switch devices.
closedAndNonSwitchingDevices
Number of total closed and non-switch devices (closedSwitches + nonSwitch-
ingDevices).
allDevices
Number of total switch and non-switch devices (allSwitches + nonSwitchingDe-
vices).
connectedNodes
Number of total nodes connected via couplers.
mainNodes
Number of total main nodes.
RETURNS
Return value is always 0 and has no meaning.
GetEquivalentTerminals
Returns a set of all terminals that are equivalent to current one. Euqivalent means that those
terminals are topologically connected only by
• closed switching devices (ElmCoup, RelFuse) or
• lines of zero length (line droppers).
list ElmTerm.GetEquivalentTerminals()
RETURNS
All terminals that are equivalent to current one. Current one is also included so the set is
never empty.
166

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
SEE ALSO
ElmTerm.IsEquivalent()
GetMinDistance
This function determines the shortest path between the terminal the function was called on and
the terminal that was passed as first argument. The distance is determined on network topology
regarding the length of the traversed component (i.e. only lines have an influence on distance).
float ElmTerm.GetMinDistance(DataObject term)
[float minDistance,
list path ] ElmTerm.GetMinDistance(DataObject term,
[int considerSwitches,]
[list& path,]
[list limitToNodes,]
[list elementsToIgnore]
)
ARGUMENTS
term Terminal to which the shortest path is determined.
considerSwitches (optional)
0 Traverse all components, ignore switch states
1 Do not traverse open switch devices (default)
path (optional, out)
If given, all components of the found shortest path are put into this set.
limitToNodes(optional)
If given, the shortest path is searched only within this set of nodes. Please note,
when limiting search to a given set of nodes, the start and end terminals (for which
the distance is determined) must be part of this set (otherwise distance =-1).
elementsToIgnore(optional)
If given, these objects (e.g. nodes) are ignored in the search and not traversed
(=considered as not existing).
RETURNS
< 0 If there is no path between the two terminals
≥ 0 Distance of shortest path in km
SEE ALSO
ElmTerm.GetShortestPath()
GetNextHVBus
This function returns the nearest connected busbar that has a higher voltage level. To detect
this bus, a breadth-first search on the net topology is executed. The traversal stops on each
element that is out of service and on each opened switch device. The criterion for higher voltage
level is passing a transformer to HV side. No junction nor internal nodes shall be considered.
Two winding transfomers with equal voltage on both sides are ignored (simply passed by the
search).
DataObject ElmTerm.GetNextHVBus()
167

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
object First busbar found.
None If no busbar was found.
GetNodeName
For terminals inside a station, this function returns a unique name for the split the terminal is
located in. The name is built on first five characters of the station‘s short name plus the split
index separated by an underscore. E.g. “USTAT_1”.
For terminals inside a branch (ElmBranch) the returned name is just a concatenation of the
branch name and the terminal‘s name.
For all other terminals not inside a branch or a station the node name corresponds to the
terminal‘s name.
str ElmTerm.GetNodeName()
RETURNS
Node name as described above. Never empty.
GetSepStationAreas
Function gets all separate areas within the substation linked to this terminal. In this manner,
area is any part between two nodes.
list ElmTerm.GetSepStationAreas([int considerSwitches])
ARGUMENTS
considerSwitches (optional)
Consider switch state (default 1).
RETURNS
Set of all separate areas in this substation.
GetShortestPath
This function determines the shortest path between the terminal the function was called on
and the terminal that was passed as argument. The shortest path is determined on net-
work topology according to the given settings. If all shortest paths should be returned, use
ElmTerm.InitAllShortestPaths() followed by ElmTerm.GetShortestPathWithIndex().
float ElmTerm.GetShortestPath(DataObject term)
[float minDistance,
list path ] ElmTerm.GetShortestPath(int criterion,
DataObject term,
[int considerSwitches,]
[list& path,]
[list limitToNodes,]
[list elementsToIgnore]
)
ARGUMENTS
criterion
168

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
0 According to line length, same as ElmTerm.GetMinDistance()
1 According to node count
2 According to impedance
3 According to resistance
4 According to reactance
term Terminal to which the shortest path is determined.
considerSwitches (optional)
0 Traverse all components, ignore switch states
1 Do not traverse open switch devices (default)
path (optional, out)
If given, all components of the found shortest path are put into this set.
limitToNodes(optional)
If given, the shortest path is searched only within this set of nodes. Please note,
when limiting search to a given set of nodes, the start and end terminals (for which
the distance is determined) must be part of this set (otherwise distance =-1).
elementsToIgnore(optional)
If given, these objects (e.g. nodes) are ignored in the search and not traversed
(=considered as not existing).
RETURNS
< 0 If there is no path between the two terminals
≥ 0 Distance of shortest path according to given criterion
SEE ALSO
ElmTerm.GetMinDistance()
GetShortestPathWithIndex
This function returns the shortest path of the given index in the previously cached shortest
paths. Requires function call to ElmTerm.InitAllShortestPaths() beforehand.
list ElmTerm.GetShortestPathWithIndex(int index)
ARGUMENTS
index Index of the path to be retrieved.
RETURNS
Path at the given index.
EXAMPLE
#assume startTerm and endTerm are objects of class ElmTerm
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
criterion = 0 #Linelength
number = script.startTerm.InitAllShortestPaths(criterion,endTerm)
app.PrintPlain(number)
for i in range(number):
path = startTerm.GetShortestPathWithIndex(i)
app.PrintPlain(path)
169

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
HasCreatedCalBus
This function checks if the valid calculation exists for this terminal (i.e. load flow). If it exists,
then the calculation parameters could be retrieved.
int ElmTerm.HasCreatedCalBus()
RETURNS
1 Valid calculation exists.
0 No valid calculation.
InitAllShortestPaths
This function computes all shortest paths between the terminal the function was called on and
the terminal that was passed as argument. The shortest paths are determined on network
topology according to the given settings. Paths can be retrieved using the function
ElmTerm.GetShortestPathWithIndex().
int ElmTerm.InitAllShortestPaths(int criterion,
DataObject term,
[int considerSwitches,]
[int pathDifferenceType,]
[list limitToNodes,]
[list elementsToIgnore]
)
ARGUMENTS
criterion
0 According to line length
1 According to node count
2 According to impedance
3 According to resistance
4 According to reactance
term Terminal to which the shortest paths are determined.
considerSwitches (optional)
0 Traverse all components, ignore switch states
1 Do not traverse open switch devices (default)
pathDifferenceType
0 Paths differ in at least one node (default)
1 Paths are edge-disjoint
2 Paths are node-disjoint
limitToNodes(optional)
If given, the shortest paths are searched only within this set of nodes. Please
note, when limiting search to a given set of nodes, the start and end terminals
must be part of this set.
elementsToIgnore(optional)
If given, these objects (e.g. nodes) are ignored in the search and not traversed
(=considered as not existing).
170

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Number of shortest paths found.
IsElectrEquivalent
Function checks if two terminals are electrically equivalent. Two terminals are said to be
electrically equivalent if they are topologically connected only by
• closed switching devices (ElmCoup, RelFuse) or
• lines of zero length (line droppers) or
• branch components whose impedance is below given thresholds (R ≤ maxR and X ≤
maxX)
int ElmTerm.IsElectrEquivalent(DataObject terminal,
float maxR,
float maxX
)
ARGUMENTS
terminal Terminal to which the 'method called terminal' is connected to.
maxR Given threshold for the resistance of branch elements (must be given in Ohm).
maxX Given threshold for the reactance of branch elements (must be given in Ohm).
RETURNS
1 If terminal on which the method was called is electrical equivalent to terminal that
was passed as argument
0 Otherwise
SEE ALSO
ElmTerm.IsEquivalent()
IsEquivalent
Function checks if two terminals are topologically connected only by
• closed switching devices (ElmCoup, RelFuse) or
• lines of zero length (line droppers).
IsEquivalent() defines a relation that is
• symmetric (Term1.IsEquivalent(Term2) -> Term2.IsEquivalent(Term1)),
• reflexive (Term1.IsEquivalent(Term1)) and
• transitive (Term1.IsEquivalent(Term2) and Term2.IsEquivalent(Term3)
-> Term1.IsEquivalent(Term3)).
int ElmTerm.IsEquivalent(DataObject terminal)
171

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
terminal Terminal (object of class ElmTerm) that is checked to be equivalent to the terminal
on which the function was called on. Passing None is not allowed and will result
in a scripting error.
RETURNS
1 If terminal on which the method was called is connected to terminal that was
passed as argument only by closed switching devices or by lines of zero length.
0 Otherwise (terminals are not connected or connected by other components than
switching devices / lines of zero length).
SEE ALSO
ElmTerm.GetEquivalentTerminals() ElmTerm.IsElectrEquivalent()
IsInternalNodeInStation
Function checks if the terminal is an internal node located in a station (ElmSubstat, ElmTrfstat).
int ElmTerm.IsInternalNodeInSubStation()
RETURNS
1 Terminal is a node of usage ‘internal’ and is located in a station.
0 Not internal node or not in a station, or both.
UpdateSubstationTerminals
Updates all nodes within the substation to the new voltage and/or phase technology. Applicable
for all busbars and junction nodes. The highest voltage is taken as the leading one.
None ElmTerm.UpdateSubstationTerminals(int volt,
int phs
)
ARGUMENTS
volt Updates nominal voltages (<> 0)
phs Updates phase technology (<> 0)
### 5.2.33 ### ElmTow
Overview
Update
Update
Updates line couplings element depending on configuration of the associated tower types or
tower geometries.
None ElmTow.Update()
172

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
1 Line couplings element was updated.
0 Update was not required.
### 5.2.34 ### ElmTr2
Overview
CreateEvent
GetGroundingImpedance
GetSuppliedElements
GetTapPhi
GetTapRatio
GetZ0pu
GetZpu
IsQuadBooster
NTap
CreateEvent
For the corresponding transformer, a Tap Event (EvtTap) is created for the simulation.
int ElmTr2.CreateEvent([int tapAction,]
[int tapPos]
)
ARGUMENTS
tapAction (optional)
0=increase tap; 1=decrease tap; 2=set tap to tapPos; 3=manual; 4=automatic
tapPos (optional)
Position of tap.
RETURNS
0 on success
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmTr2.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
173

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetSuppliedElements
Returns the network components that are supplied by the transformer.
A transformer is treated as supplying if it is located in a station. Transformers outside stations
are not supplying in this sense.
A network component is considered to be supplied by a transformer if a topological path from
the transformer to the component exists. A valid topological path in this sense is a path that
starts at the transformer's HV side in direction of transformer (not in direction of HV connected
node) and stops at
• network components that are out of calculation,
• network components that are not active (e.g. hidden or those of currently inactive grids),
• open switches,
• connections leading to a higher voltage level.
Generally all network components of such a path are considered to be supplied by the trans-
former. Exceptions are components that are out of calculation or in-active. Those components
are never considered to be supplied by any transformer.
A transformer is never considered to supply itself.
Composite components such as ElmBranch, ElmSubstat, ElmTrfstat are considered to be sup-
plied by a transformer if all energized components inside that composite are supplied by the
transformer.
list ElmTr2.GetSuppliedElements([int inclNested])
ARGUMENTS
inclNested (optional)
0 Only include components which are directly supplied by the transformer
(not nested components)
1 Include nested components and components that are directly supplied
by the transformer (default)
RETURNS
Elements supplied by this transformer. The set is empty if the transfomer is located outside
a station or if no element is topologically connected its HV side.
SEE ALSO
ElmTr3.GetSuppliedElements(), ElmSubstat.GetSuppliedElements(),
ElmTrfstat.GetSuppliedElements()
GetTapPhi
Gets the tap phase shift in deg of the transformer for given tap position.
float ElmTr2.GetTapPhi(int itappos,
int inclPhaseShift
)
174

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
itappos Tap position
inclPhaseShift
1 = Includes the vector group phase shift, 0 = consider only the tap phase shift
RETURNS
Returns the tap phase shift angle of the transformer for given tap position
GetTapRatio
Gets the voltage ratio of the transformer for given tap position.
float ElmTr2.GetTapRatio(int itappos,
int onlyTapSide,
int includeNomRatio
)
ARGUMENTS
itappos Tap position
onlyTapSide
1 = ratio only for given side., 0 = total ratio
includeNomRatio
1 = Includes nominal ratio of the transformer, 0 = consider only tap ratio
RETURNS
Returns the voltage ratio of the transformer for given tap position
GetZ0pu
Gets the zero-sequence impedance in p.u. of the transformer for the specified tap position. If
the tap position is out of the tap changer range, the respective min. or max. position will be
used.
[float r0pu,
float x0pu ] ElmTr2.GetZ0pu(int itappos,
int systembase)
ARGUMENTS
itappos Tap position
r0pu (out)
Resistance in p.u.
x0pu (out)
Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
175

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetZpu
Gets the impedance in p.u. of the transformer for the specified tap position. If the tap position is
out of the tap changer range, the respective min. or max. position will be used.
[float rpu,
float xpu ] ElmTr2.GetZpu(int itappos,
int systembase)
ARGUMENTS
itappos Tap position
rpu (out) Resistance in p.u.
xpu (out) Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
IsQuadBooster
Returns whether transformer is a quadbooster; i.e. checks phase shift angle modulus 180
◦
.
int ElmTr2.IsQuadBooster()
RETURNS
'1' if quadbooster, else '0'
NTap
Gets the transformer tap position.
int ElmTr2.NTap()
RETURNS
The tap position.
### 5.2.35 ### ElmTr3
Overview
CreateEvent
GetGroundingImpedance
GetSuppliedElements
GetTapPhi
GetTapRatio
GetTapZDependentSide
GetZ0pu
GetZpu
IsQuadBooster
NTap
176

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
CreateEvent
For the corresponding transformer, a Tap Event (EvtTap) is created for the simulation.
None ElmTr3.CreateEvent([int tapAction = 2,]
[int tapPos = 0,]
[int busIdx = 0]
)
ARGUMENTS
tapAction (optional)
0=increase tap; 1=decrease tap; 2=set tap to tapPos; 3=manual; 4=automatic
tapPos (optional)
Position of tap.
busIdx (optional)
Bus index.
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmTr3.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetSuppliedElements
Returns the network components that are supplied by the transformer.
A transformer is treated as supplying if it is located in a station. Transformers outside stations
are not supplying in this sense.
A network component is considered to be supplied by a transformer if a topological path from
the transformer to the component exists. A valid topological path in this sense is a path that
starts at the transformer's HV side in direction of transformer (not in direction of HV connected
node) and stops at
• network components that are out of calculation,
• network components that are not active (e.g. hidden or those of currently inactive grids),
• open switches,
177

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
• connections leading to a higher voltage level.
Generally all network components of such a path are considered to be supplied by the trans-
former. Exceptions are components that are out of calculation or in-active. Those components
are never considered to be supplied by any transformer.
A transformer is never considered to supply itself.
Composite components such as ElmBranch, ElmSubstat, ElmTrfstat are considered to be sup-
plied by a transformer if all energized components inside that composite are supplied by the
transformer.
list ElmTr3.GetSuppliedElements([int inclNested])
ARGUMENTS
inclNested (optional)
0 Only include components which are directly supplied by the transformer
(not nested components)
1 Include nested components and components that are directly supplied
by the transformer (default)
RETURNS
Elements supplied by this transformer. The set is empty if the transfomer is located outside
a station or if no element is topologically connected its HV side.
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmSubstat.GetSuppliedElements(),
ElmTrfstat.GetSuppliedElements()
GetTapPhi
Gets the tap phase shift in deg of the transformer for given tap position and side.
float ElmTr2.GetTapPhi(int iSide,
int itappos,
int inclPhaseShift
)
ARGUMENTS
iSide for tap at side (0=Hv, 1=Mv, 2=Lv)
itappos Tap position for corresponding side
inclPhaseShift
1 = Includes the vector group phase shift, 0 = consider only the tap phase shift
RETURNS
Returns the tap phase shift angle of the transformer for given tap position and side
GetTapRatio
Gets the voltage ratio of the transformer for given tap position and side.
float ElmTr2.GetTapRatio(int iSide,
int itappos,
int includeNomRatio
)
178

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
iSide for tap at side (0=Hv, 1=Mv, 2=Lv)
itappos Tap position at corresponding side
includeNomRatio
1 = Includes nominal ratio of the transformer, 0 = consider only tap ratio
RETURNS
Returns the voltage ratio of the transformer for given tap position and side
GetTapZDependentSide
Get tap side used for the dependent impedance
int ElmTr3.GetTapZDependentSide()
RETURNS
-1 if no tap dependent impedance is defined
0 for HV tap
1 for MV tap
2 for LV tap
GetZ0pu
Gets the zero-sequence impedance in p.u. of the transformer for the specified tap position. If
the tap position is out of the tap changer range, the respective min. or max. position will be
used.
[float r0pu,
float x0pu ] ElmTr3.GetZ0pu(int itappos,
int iSide,
int systembase)
ARGUMENTS
itappos Tap position of the z-dependent tap
iSide
0 Get the HV-MV impedance.
1 Get the MV-LV impedance.
2 Get the LV-HV impedance.
r0pu (out)
Resistance in p.u.
x0pu (out)
Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
179

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetZpu
Gets the impedance in p.u. of the transformer for the specified tap position. If the tap position is
out of the tap changer range, the respective min. or max. position will be used.
[float rpu,
float xpu ] ElmTr3.GetZpu(int itappos,
int iSide,
int systembase)
ARGUMENTS
itappos Tap position of the z-dependent tap
iSide
0 Get the HV-MV impedance.
1 Get the MV-LV impedance.
2 Get the LV-HV impedance.
rpu (out) Resistance in p.u.
xpu (out) Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
IsQuadBooster
Returns whether transformer is a quadbooster or not, i.e. checks phase shift angle modulus
180
◦
.
int ElmTr3.IsQuadBooster()
RETURNS
'1' if the transformer phase shift angle modulus 180
◦ 
does not equal 0 at any of the sides LV,
MV, HV, else '0'
NTap
Gets the transformer tap position of a given bus.
int ElmTr3.NTap(int bus)
ARGUMENTS
bus 0=HV, 1=MV, 2=LV
RETURNS
The tap position.
180

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.2.36 ### ElmTr4
Overview
CreateEvent
GetGroundingImpedance
GetSuppliedElements
GetTapPhi
GetTapRatio
GetTapZDependentSide
GetZ0pu
GetZpu
IsQuadBooster
NTap
CreateEvent
For the corresponding transformer, a Tap Event (EvtTap) is created for the simulation.
None ElmTr4.CreateEvent([int tapAction = 2,]
[int tapPos = 0,]
[int busIdx = 0]
)
ARGUMENTS
tapAction (optional)
0=increase tap; 1=decrease tap; 2=set tap to tapPos; 3=manual; 4=automatic
tapPos (optional)
Position of tap.
busIdx (optional)
Bus index.
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmTr4.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
181

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetSuppliedElements
Returns the network components that are supplied by the transformer.
A transformer is treated as supplying if it is located in a station. Transformers outside stations
are not supplying in this sense.
A network component is considered to be supplied by a transformer if a topological path from
the transformer to the component exists. A valid topological path in this sense is a path that
starts at the transformer's HV side in direction of transformer (not in direction of HV connected
node) and stops at
• network components that are out of calculation,
• network components that are not active (e.g. hidden or those of currently inactive grids),
• open switches,
• connections leading to a higher voltage level.
Generally all network components of such a path are considered to be supplied by the trans-
former. Exceptions are components that are out of calculation or in-active. Those components
are never considered to be supplied by any transformer.
A transformer is never considered to supply itself.
Composite components such as ElmBranch, ElmSubstat, ElmTrfstat are considered to be sup-
plied by a transformer if all energized components inside that composite are supplied by the
transformer.
list ElmTr4.GetSuppliedElements([int inclNested])
ARGUMENTS
inclNested (optional)
0 Only include components which are directly supplied by the transformer
(not nested components)
1 Include nested components and components that are directly supplied
by the transformer (default)
RETURNS
Elements supplied by this transformer. The set is empty if the transfomer is located outside
a station or if no element is topologically connected its HV side.
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmSubstat.GetSuppliedElements(),
ElmTrfstat.GetSuppliedElements()
GetTapPhi
Gets the tap phase shift in deg of the transformer for given tap position and side.
float ElmTr4.GetTapPhi(int iSide,
int itappos,
int inclPhaseShift
)
182

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
iSide for tap at side (0=HV, 1=LV1, 2=Lv2, 3=Lv3)
itappos Tap position for corresponding side
inclPhaseShift
1 = Includes the vector group phase shift, 0 = consider only the tap phase shift
RETURNS
Returns the tap phase shift angle of the transformer for given tap position and side
GetTapRatio
Gets the voltage ratio of the transformer for given tap position and side.
float ElmTr4.GetTapRatio(int iSide,
int itappos,
int includeNomRatio
)
ARGUMENTS
iSide for tap at side (0=HV, 1=LV1, 2=Lv2, 3=Lv3)
itappos Tap position at corresponding side
includeNomRatio
1 = Includes nominal ratio of the transformer, 0 = consider only tap ratio
RETURNS
Returns the voltage ratio of the transformer for given tap position and side
GetTapZDependentSide
Get tap side used for the dependent impedance
int ElmTr4.GetTapZDependentSide()
RETURNS
-1 if no tap dependent impedance is defined
0 for HV tap
1 for LV1 tap
2 for LV2 tap
2 for LV3 tap
GetZ0pu
Gets the zero-sequence impedance in p.u. of the transformer for the specified tap position. If
the tap position is out of the tap changer range, the respective min. or max. position will be
used.
[float r0pu,
float x0pu ] ElmTr4.GetZ0pu(int itappos,
int iSide,
int systembase)
183

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
itappos Tap position of the z-dependent tap
iSide
0 Get the HV-LV1 impedance.
1 Get the HV-LV2 impedance.
2 Get the HV-LV3 impedance.
3 Get the LV1-LV2 impedance.
4 Get the LV1-LV3 impedance.
5 Get the LV2-LV3 impedance.
r0pu (out)
Resistance in p.u.
x0pu (out)
Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
GetZpu
Gets the impedance in p.u. of the transformer for the specified tap position. If the tap position is
out of the tap changer range, the respective min. or max. position will be used.
[float rpu,
float xpu ] ElmTr4.GetZpu(int itappos,
int iSide,
int systembase)
ARGUMENTS
itappos Tap position of the z-dependent tap
iSide
0 Get the HV-LV1 impedance.
1 Get the HV-LV2 impedance.
2 Get the HV-LV3 impedance.
3 Get the LV1-LV2 impedance.
4 Get the LV1-LV3 impedance.
5 Get the LV2-LV3 impedance.
rpu (out) Resistance in p.u.
xpu (out) Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
184

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
IsQuadBooster
Returns whether transformer is a quadbooster or not, i.e. checks phase shift angle modulus
180
◦
.
int ElmTr4.IsQuadBooster()
RETURNS
'1' if the transformer phase shift angle modulus 180
◦ 
does not equal 0 at any of the sides HV,
LV1, LV2, LV3, else '0'
NTap
Gets the transformer tap position.
int ElmTr4.NTap(float busIdx)
ARGUMENTS
busIdx 0=HV, 1=MV, 2=LV
RETURNS
The tap position.
### 5.2.37 ### ElmTrain
Overview
SetPosition
SetPosition
Set the position (line and postion in km) of the train
int ElmTrain.SetPosition(DBObject* line, double position)
RETURNS
1 error, train position cannot be set
0 ok
### 5.2.38 ### ElmTrb
Overview
GetGroundingImpedance
185

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmTrb.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
### 5.2.39 ### ElmTrfstat
Overview
GetSplit
GetSplitCal
GetSplitIndex
GetSuppliedElements
GetSplit
A split of a station is a group of topologically connected elements. Such a group is called split
if all contained components are energized and there is at least one busbar (terminal of usage
'busbar') contained or it has connections to at least two main components (= all components
except switch devices and terminals).
These splits are ordered according to the count of nodes contained and according to their
priority. So each split becomes a unique index.
The function GetSplit offers access to the elements contained in a split. By calling GetSplit with
an index from 0 to n, the elements belonging to the corresponding split are filled into given sets
and returned.
[int error
list mainNodes,
list connectionCubicles,
list allElements ] ElmTrfstat.GetSplit(int index)
ARGUMENTS
index Index of the split used to access the elements of the corresponding split. Value
must be ≥ 0.
mainNodes (out)
Terminals of same usage considered to form the most important nodes for that
group. In most cases, this is the group of contained busbars.
186

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
connectionCubicles (optional, out)
All cubicles (of terminals inside the station) that point to an element that sits out-
side the station or to an element that is connected to a terminal outside the station
are filled into the set connectionCubicles. (The connection element (branch) can
be accessed by calling GetBranch() on each of these cubicles. The terminals
of these cubicles (parents) must not necessarily be contained in any split. They
could also be separated by a disconnecting component.)
allElements(optional, out)
All elements (class Elm*) of the split that have no connection to elements outside
the station are filled into this set.
RETURNS
0 success, split of that index exists and is returned.
1 indicates that there exists no split with given index. (Moreover, this means that
there is no split with index n greater than this value.)
SEE ALSO
ElmTrfstat.GetSplitCal(), ElmTrfstat.GetSplitIndex(),
GetSplitCal
This function determines the elements that belong to a split. In contrast to ElmTrfstat.GetSplit()
it is based on calculation instead of pure edit object topology. This means the returned nodes
correspond to the calculation nodes, the interconnecting cubicles are those connecting nodes
of different splits.
Note: As this function relies on calculation nodes it can only be executed after a calculation has
been performed (e.g. load flow calculation).
[int error,
list nodes,
list connectionCubicles,
list elements ] ElmTrfstat.GetSplitCal(int index)
ARGUMENTS
index Index of the split used to access the elements of the corresponding split. Refers
to same split as index in ElmTrfstat.GetSplit().
Value must be ≥ 0.
nodes (out)
A set that is filled with terminals. There is one terminal returned for each calcula-
tion node in the split.
connectionCubicles (optional, out)
This set is filled with all cubicles that point from a calculation node of current split
to another calculation node that does not belong to that split. The connecting
element can be accessed by calling GetBranch() on such a cubicle.
elements (optional, out)
This set is filled with network elements that are connected to a calculation node of
current split and have exactly one connection, i.e. these elements are completely
contained in the split.
RETURNS
0 success, split of that index exists and is returned.
1 indicates that there exists no split with given index. (Moreover, this means that
there is no split with index n greater than this value.)
187

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
SEE ALSO
ElmTrfstat.GetSplit()
GetSplitIndex
This function returns the index of the split that contains passed object.
int ElmTrfstat.GetSplitIndex(DataObject o)
ARGUMENTS
o Object for which the split index is to be determined.
RETURNS
≥ 0 index of split in which element is contained
-1 given object does not belong to any split of that station
SEE ALSO
ElmTrfstat.GetSplit()
GetSuppliedElements
Returns the network components that are supplied by the transformer (located in the station). A
network component is considered to be supplied by a transformer if a topological path from the
transformer to the component exists. A valid topological path in this sense is a path that starts
at the transformer’s HV side in direction of transformer (not in direction of HV connected node)
and stops at
• network components that are out of calculation,
• network components that are not active (e.g. hidden or those of currently inactive grids),
• open switches,
• connections leading to a higher voltage level.
Generally, all network components of such a path are considered to be supplied by the trans-
former.
Exceptions are components that are out of calculation or in-active. Those components are never
considered to be supplied by any transformer. A transformer is never considered to supply itself.
Composite components such as ElmBranch, ElmSubstat, ElmTrfstat are considered to be sup-
plied by a transformer if all energized components inside that composite are supplied by the
transformer.
list ElmTrfstat.GetSuppliedElements([int inclNested])
ARGUMENTS
inclNested (optional)
0 Do not include components that are supplied by nested supplying sta-
tions
1 (default) Include components that are supplied by nested stations
188

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmTr3.GetSuppliedElements()
### 5.2.40 ### ElmTrmult
Overview
CreateEvent
GetGroundingImpedance
GetSuppliedElements
GetTapPhi
GetTapRatio
GetZpu
IsQuadBooster
NTap
CreateEvent
For the corresponding transformer, a Tap Event (EvtTap) is created for the simulation.
None ElmTrmult.CreateEvent([int tapAction = 2,]
[int tapPos = 0,]
)
ARGUMENTS
tapAction (optional)
0=increase tap; 1=decrease tap; 2=set tap to tapPos; 3=manual; 4=automatic
tapPos (optional)
Position of tap.
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmTrmult.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
189

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
GetSuppliedElements
Returns the network components that are supplied by the transformer.
A transformer is treated as supplying if it is located in a station. Transformers outside stations
are not supplying in this sense.
A network component is considered to be supplied by a transformer if a topological path from
the transformer to the component exists. A valid topological path in this sense is a path that
starts at the transformer's HV side in direction of transformer (not in direction of HV connected
node) and stops at
• network components that are out of calculation,
• network components that are not active (e.g. hidden or those of currently inactive grids),
• open switches,
• connections leading to a higher voltage level.
Generally all network components of such a path are considered to be supplied by the trans-
former. Exceptions are components that are out of calculation or in-active. Those components
are never considered to be supplied by any transformer.
A transformer is never considered to supply itself.
Composite components such as ElmBranch, ElmSubstat, ElmTrfstat are considered to be sup-
plied by a transformer if all energized components inside that composite are supplied by the
transformer.
list ElmTrmult.GetSuppliedElements([int inclNested])
ARGUMENTS
inclNested (optional)
0 Only include components which are directly supplied by the transformer
(not nested components)
1 Include nested components and components that are directly supplied
by the transformer (default)
RETURNS
Elements supplied by this transformer. The set is empty if the transfomer is located outside
a station or if no element is topologically connected its HV side.
SEE ALSO
ElmTr2.GetSuppliedElements(), ElmSubstat.GetSuppliedElements(),
ElmTrfstat.GetSuppliedElements()
GetTapPhi
Gets the tap phase shift in deg of the transformer for given tap position and side.
float ElmTrmult.GetTapPhi(int iSide,
int itappos,
int inclPhaseShift
)
ARGUMENTS
iSide for tap at side iSide
itappos Tap position for corresponding side
inclPhaseShift
1 = Includes the vector group phase shift, 0 = consider only the tap phase shift
190

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Returns the tap phase shift angle of the transformer for given tap position and side
GetTapRatio
Gets the voltage ratio of the transformer for given tap position and side.
float ElmTrmult.GetTapRatio(int iSide,
int itappos,
int includeNomRatio
)
ARGUMENTS
iSide for tap at side iSide
itappos Tap position at corresponding side
includeNomRatio
1 = Includes nominal ratio of the transformer, 0 = consider only tap ratio
RETURNS
Returns the voltage ratio of the transformer for given tap position and side
GetZpu
Gets the impedance in p.u. of the transformer between iSide1 and iSide2. The resistance is
that of iSide1 winding.
[float rpu,
float xpu ] ElmTrmult.GetZpu(int iSide1,
int iSide2,
int systembase)
ARGUMENTS
iSide1
iSide2
rpu (out) Resistance in p.u.
xpu (out) Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
IsQuadBooster
Returns whether transformer is a quadbooster or not, i.e. checks phase shift angle modulus
180
◦
.
int ElmTrmult.IsQuadBooster()
191

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
'1' if the transformer phase shift angle modulus 180
◦ 
does not equal 0, else '0'
NTap
Gets the transformer tap position.
int ElmTrmult.NTap()
RETURNS
The tap position.
### 5.2.41 ### ElmVac
Overview
GetGroundingImpedance
GetGroundingImpedance
Returns the impedance of the internal grounding. Single phase voltage source connected to
neutral are considered as grounding devices themselves; i.e. instead of the dedicated grounding
parameters, the R1,X1 parameters are used.
[int valid,
float resistance,
float reactance ] ElmVac.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
192

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.2.42 ### ElmVoltreg
Overview
CreateEvent
GetGroundingImpedance
GetZpu
NTap
CreateEvent
For the corresponding voltage regulator, a Tap Event (EvtTap) is created for the simulation.
None ElmVoltreg.CreateEvent([int tapAction = 2,]
[float tapPos = 0]
)
ARGUMENTS
tapAction (optional)
0=increase tap; 1=decrease tap; 2=set tap to tapPos; 3=manual; 4=automatic
tapPos (optional)
Position of tap
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmVoltreg.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetZpu
Gets the impedance in p.u. of the voltage regulator for the specified tap position. If the tap
position is out of the tap changer range, the respective min. or max. position will be used.
[float rpu,
float xpu ] ElmVoltreg.GetZpu(int itappos,
int systembase)
193

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
itappos Tap position
rpu (out) Resistance in p.u.
xpu (out) Reactance in p.u.
systembase
0 p.u. is based on rated power.
1 p.u. is based on system base (e.g. 100MVA).
NTap
Gets the voltage regulator tap position.
int ElmVoltreg.NTap(int tap)
ARGUMENTS
tap 0=Tap 1, 1=Tap 2, 2=Tap 3
RETURNS
The tap position.
### 5.2.43 ### ElmVscmono
Overview
GetGroundingImpedance
GetGroundingImpedance
Returns the impedance of the internal grounding. Only thhe DC side is considered to to be
grounded.
[int valid,
float resistance,
float reactance ] ElmVscmono.GetGroundingImpedance(int busIdx)
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
194

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
### 5.2.44 ### ElmXnet
Overview
CalcEfficiency
Disconnect
GetGroundingImpedance
GetStepupTransformer
Reconnect
CalcEfficiency
Calculate efficiency for connected storage model at given active power value.
float ElmXnet.CalcEfficiency(float activePowerMW)
ARGUMENTS
activePowerMW
Active power value to calculate efficiency for.
RETURNS
Returns the resulting efficiency in p.u.
Disconnect
Disconnects a static generator by opening the first circuit breaker. The topological search
performed to find such a breaker, stops at any busbar.
int ElmXnet.Disconnect()
RETURNS
0 breaker already open or successfully opened
1 an error occurred (no breaker found, open action not possible (earthing / RA))
GetGroundingImpedance
Returns the impedance of the internal grounding.
[int valid,
float resistance,
float reactance ] ElmXnet.GetGroundingImpedance(int busIdx)
195

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
busIdx Bus index where the grounding should be determined.
resistance (out)
Real part of the grounding impedance in Ohm.
reactance (out)
Imaginary part of the grounding impedance in Ohm.
RETURNS
0 The values are invalid (e.g. because there is no internal grounding)
1 The values are valid.
GetStepupTransformer
Performs a topological search to find the step-up transformer of an external grid
DataObject ElmXnet.GetStepupTransformer(float voltage,
int swStatus
)
ARGUMENTS
voltage voltage level at which the search will stop
swStatus consideration of switch status. Possible values are:
0 consider all switch status
1 ignore breaker status
2 ignore all switch status
RETURNS
Returns the first collected step-up transformer object. It is empty if not found (e.g. start
terminal already at hvVoltage).
Reconnect
Connects a static generator by closing all switches (breakers and isolators) up to the first breaker
on the HV side of a transformer. The topological search to find all the switches, stops at any
busbar.
int ElmXnet.Reconnect()
RETURNS
0 the machine was successfully closed
1 a error occurred and the machine could not be connected to any busbar
196

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.2.45 ### ElmZone
Overview
CalculateInterchangeTo
CalculateVoltageLevel
CalculateVoltInterVolt
DefineBoundary
GetAll
GetBranches
GetBuses
GetObjs
SetLoadScaleAbsolute
CalculateInterchangeTo
Calculates interchange power to the given zone (calculated quantities are: Pinter, Qinter, Pex-
port, Qexport, Pimort, Qimport). Prior the calculation the valid load flow calculation is required.
int ElmZone.CalculateInterchangeTo(DataObject zone)
ARGUMENTS
zone zone to which the interchange is calculated
RETURNS
< 0 calculation error (i.e. no valid load flow, empty zone...)
0 no interchange power to the given zone
1 interchange power calculated
CalculateVoltageLevel
Internal funciton to calculate per voltage level the corresponding summary results. The values
are stored in current zone (values from the previous load flow calculation are overwritten):
int ElmZone.CalculateVoltageLevel(double U)
ARGUMENTS
U for voltage level (in kV)
RETURNS
< 0 error
= 0 voltage level not exists in the zone
> 0 ok
197

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
CalculateVoltInterVolt
This function calculates the power flow from voltage level to voltage level. The values are stored
in current area in the following attributes (values from the previous load flow calculation are
overwritten):
- Pinter: Active Power Flow
- Qinter: Reactive Power Flow
- ExportP: Export Active Power Flow
- ExportQ: Export Reactive Power Flow
- ImportP: Import Active Power Flow
- ImportQ: Import Reactive Power Flow
int ElmZone.CalculateVoltInterVolt(double Ufrom,
double Uto)
ARGUMENTS
Ufrom from voltage level (in kV)
Uto to voltage level (in kV)
RETURNS
< 0 error
= 0 voltage levels not exists in the area, no interchange exists
> 0 ok
DefineBoundary
Defines boundary with this zone as interior part. Resulting cubicles of boundary are busbar-
oriented towards the zone.
DataObject ElmZone.DefineBoundary(int shift)
ARGUMENTS
shift Elements outside the zone that are within a distance of shift many elements to
a boundary cubicle of the zone are added to the interior part of the resulting
boundary
RETURNS
The defined boundary is returned in case of success. Otherwise NULL, if an error appeared
in the definition of the boundary.
GetAll
Returns all objects which belong to this zone.
list ElmZone.GetAll()
198

---

5.2. NETWORK ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
The set of objects.
GetBranches
Returns all branches which belong to this zone.
list ElmZone.GetBranches()
RETURNS
The set of branch objects.
GetBuses
Returns all buses which belong to this zone.
list ElmZone.GetBuses()
RETURNS
The set of objects.
GetObjs
Returns all objects of the given class which belong to this zone.
list ElmZone.GetObjs(str classname)
ARGUMENTS
classname
name of the class (i.e. "ElmTr2")
RETURNS
The set of contained objects.
SetLoadScaleAbsolute
Readjusts zonal load scaling factor to the given active power. The zonal load scaling factor is
the ratio of the given active power and the loads total actual power.
None ElmZone.SetLoadScaleAbsolute(float Pin)
ARGUMENTS
Pin active power in MW used for the load scaling factor.
199

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
## 5.3 ## Station Elements
### 5.3.1 ### StaCt
Overview
SetPrimaryTap
SetPrimaryTap
Determines the best matching primary tap for the connected branch, so that IN om,Branch ·
mltF actor ≤ IP ri. If no tap satisfies the equation, the largest tap is used.
int StaCt.SetPrimaryTap([float mltFactor])
ARGUMENTS
mltFactor (optional)
Multiplication factor (default 1.0)
RETURNS
0 Correctly set.
1 Error.
### 5.3.2 ### StaCubic
Overview
GetAll
GetBranch
GetConnectedMajorNodes
GetConnections
GetNearestBusbars
GetPathToNearestBusbar
IsClosed
IsConnected
GetAll
This function returns a set of network components that are collected by a topological traversal
starting from this cubicle.
list StaCubic.GetAll([int direction = 1,]
[int ignoreOpenSwitches = 0]
)
200

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
direction (optional)
Specifies the direction in which the network topology is traversed.
1 Traversal to the branch element (default).
0 Traversal to the terminal element.
ignoreOpenSwitches (optional)
Determines whether to pass open switches or to stop at them.
0 The traversal stops in a direction if an open switch is reached (default).
1 Ignore all switch statuses and pass every switch.
RETURNS
A set of network components that are collected by a topological traversal starting at the
cubicle (StaCubic) where the function is called.
GetBranch
Function gets the branch of this cubicle.
DataObject StaCubic.GetBranch()
RETURNS
Branch object.
GetConnectedMajorNodes
This function returns all busbars being part of a split (inside a station) that can be reached by
starting a topology search from the cubicle in direction of the branch element.
list StaCubic.GetConnectedMajorNodes ([float swtStat])
ARGUMENTS
swtStat
0 (default) First perform a search that respects switch states (stoping at open
switches). If no switches are found, an additional search with ignoring
switch states.
1 Perform one search ignoring switch states (passing open and closed
switches).
2 Search with respecting switch states. But do no additional search when
switch is found.
RETURNS
A set of all busbars that can be reached starting a topology search from the cubicle in
direction of the branch element.
GetConnections
Function gets all elements connected with this cubicle.
list StaCubic.GetConnections(int swtStat)
201

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
swtStat Consider switch status (1) or not (0).
RETURNS
Set of elements.
GetNearestBusbars
Function searches for connected and connectable nearest busbars starting at the cubicle.
Search stops at the nearest busbars and out of service elements. Internal and junction nodes,
all types of branch elements and all types of switches - i.e. circuit breakers and disconnectors -
are passed.
Connected busbars are all busbars which are topologically connected to the start cubicle pass-
ing at least one closed switch and stopping at open switches. Connectable busbars are all
busbars which are connectable to the start cubicle by closing switches. If the start cubicles
terminal is a busbar then this busbar is not included in the result sets.
If more than one path exists between cubicle and a nearest busbar the relevant busbar is added
only once to the result set.
[list connectedBusbars,
list connectableBusbars] StaCubic.GetNearestBusbars(int searchDirection, [int excludeZPUs])
ARGUMENTS
connectedBusbars (out)
Found connected busbars.
connectableBusbars (out)
Found connectable busbars.
searchDirection
Direction of the search relative to the cubicle. Possible values are
0 search in all directions
1 search in direction of cubicles terminal
2 search towards connected branch element
excludeZPUs (optional)
Whether ZPU (ElmZpu) should be ignored in the search. Default=0.
GetPathToNearestBusbar
Function determines the path from the cubicle to the given busbar. The busbar must be
connected or connectable to the start cubicle without passing additional busbars. If the given
busbar is not a nearest busbar in relation to the cubicle an empty path is returned.
If more than one closed path exists between cubicle and busbar the elements of all these paths
are combined.
list StaCubic.GetPathToNearestBusbar(DataObject nearestBusbar,
[int excludeZPUs])
202

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
nearestBusbar
Nearest busbar in relation to cubicle.
excludeZPUs (optional)
Whether ZPU (ElmZpu) should be ignored in the search. Default=0.
RETURNS
Net elements of the path from cubicle to busbar.
IsClosed
Function checks if this cubicle is directly connected with the busbar, considering the switch
status.
int StaCubic.IsClosed()
RETURNS
0 Disconnected cubicle.
1 Connected cubicle.
IsConnected
Function checks if the cubicle is connected to the passed terminal or coupler.
int StaCubic.IsConnected(DataObject elm,
int swtStat
)
ARGUMENTS
elm Terminal or coupler to check connection with.
swtStat Consider switch status (1) or not (0).
RETURNS
0 Not connected.
1 Connected.
203

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.3.3 ### StaExtbrkmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtbrkmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for the switch position currently stored in the measurement object.
[int error,
float value] StaExtbrkmea.GetMeaValue()
ARGUMENTS
value (out)
Value for switch status.
RETURNS
0 on success
1 error searching position in mapping table
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtbrkmea.SetStatus() for details on the status bits.
int StaExtbrkmea.GetStatuts()
204

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtbrkmea.SetStatus() for details on the status bits.
int StaExtbrkmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtbrkmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtbrkmea.SetStatus() for details
on the status bits.
int StaExtbrkmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtbrkmea.SetStatus() for details on the status bits.
int StaExtbrkmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
205

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtbrkmea.SetStatus() for details on the status
bits.
None StaExtbrkmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtbrkmea.SetStatus()
for details on the status bits.
None StaExtbrkmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value for the switch position currently stored in the measurement object.
int StaExtbrkmea.SetMeaValue(int value)
ARGUMENTS
value New value for switch status.
RETURNS
Return value has no meaning. It is always 0.
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
206

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtbrkmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtbrkmea.SetStatus() for details on the status
bits.
None StaExtbrkmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtbrkmea.SetStatus()
for details on the status bits.
None StaExtbrkmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
207

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtbrkmea.SetStatus() for details on
the status bits.
None StaExtbrkmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtbrkmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtbrkmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
208

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.3.4 ### StaExtcmdmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtcmdmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for command interpreted as floating point value.
[int error,
float value] StaExtcmdmea.GetMeaValue()
ARGUMENTS
value (out)
Value obtained by parsing stored command string as floating point value.
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtcmdmea.SetStatus() for details on the status bits.
int StaExtcmdmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
209

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtcmdmea.SetStatus() for details on the status bits.
int StaExtcmdmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtcmdmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtcmdmea.SetStatus() for details
on the status bits.
int StaExtcmdmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtcmdmea.SetStatus() for details on the status bits.
int StaExtcmdmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtcmdmea.SetStatus() for details on the
status bits.
None StaExtcmdmea.ResetStatusBit(int mask, int dbSync)
210

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtcmdmea.SetStatus()
for details on the status bits.
None StaExtcmdmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtcmdmea.SetMeaValue(float value)
ARGUMENTS
value New value.
RETURNS
Return value has no meaning. It is always 0.
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
211

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtcmdmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtcmdmea.SetStatus() for details on the status
bits.
None StaExtcmdmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtcmdmea.SetStatus()
for details on the status bits.
None StaExtcmdmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtcmdmea.SetStatus() for details on
the status bits.
None StaExtcmdmea.SetStatusTmp(int status)
212

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtcmdmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtcmdmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
213

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.3.5 ### StaExtdatmea
Overview
CopyExtMeaStatusToStatusTmp
CreateEvent
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtdatmea.CopyExtMeaStatusToStatusTmp()
CreateEvent
Creates a “parameter change” event for controller object (’pCtrl’) and attribute (’varName’). The
event is stored in simulation event list and executed immediately.
None StaExtdatmea.CreateEvent()
GetMeaValue
Returns the value stored in the measurement object.
[int error,
float value] StaExtdatmea.GetMeaValue([int unused,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value, optionally modified by configured multiplicator
unused (optional)
Not used.
applyMultiplicator (optional)
If 1 (default), returned value will be modified by the multiplicator stored in the
measurement object (depending on Mode incremental/absolute). If 0, raw value
will be returned.
214

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtdatmea.SetStatus() for details on the status bits.
int StaExtdatmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtdatmea.SetStatus() for details on the status bits.
int StaExtdatmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtdatmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtdatmea.SetStatus() for details
on the status bits.
int StaExtdatmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
215

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtdatmea.SetStatus() for details on the status bits.
int StaExtdatmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtdatmea.SetStatus() for details on the status
bits.
None StaExtdatmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtdatmea.SetStatus()
for details on the status bits.
None StaExtdatmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtdatmea.SetMeaValue(float value)
ARGUMENTS
value New value.
RETURNS
Return value has no meaning. It is always 0.
216

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtdatmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtdatmea.SetStatus() for details on the status
bits.
None StaExtdatmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
217

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtdatmea.SetStatus()
for details on the status bits.
None StaExtdatmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtdatmea.SetStatus() for details on
the status bits.
None StaExtdatmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtdatmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtdatmea.UpdateCtrl(int dbSync)
218

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.6 ### StaExtfmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtfmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for frequency currently stored in the measurement object.
[int error,
float value] StaExtfmea.GetMeaValue()
ARGUMENTS
value (out)
Value for frequency.
RETURNS
Return value has no meaning. It is always 0.
219

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtfmea.SetStatus() for details on the status bits.
int StaExtfmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtfmea.SetStatus() for details on the status bits.
int StaExtfmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtfmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtfmea.SetStatus() for details on
the status bits.
int StaExtfmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtfmea.SetStatus() for details on the status bits.
int StaExtfmea.IsStatusBitSetTmp(int mask)
220

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtfmea.SetStatus() for details on the status
bits.
None StaExtfmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtfmea.SetStatus()
for details on the status bits.
None StaExtfmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtfmea.SetMeaValue(float value)
ARGUMENTS
value New value.
RETURNS
Return value has no meaning. It is always 0.
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
221

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtfmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtfmea.SetStatus() for details on the status bits.
None StaExtfmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtfmea.SetStatus() for
details on the status bits.
None StaExtfmea.SetStatusBitTmp(int mask)
222

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtfmea.SetStatus() for details on the
status bits.
None StaExtfmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtfmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtfmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
223

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.7 ### StaExtfuelmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtfuelmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for fuel currently stored in the measurement object.
[int error,
float value] StaExtfuelmea.GetMeaValue([int unused,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value for fuel, optionally multiplied by configured multiplicator
unused (optional)
Not used.
applyMultiplicator (optional)
If 1 (default), returned value will be multiplied by the multiplicator stored in the
measurement object. If 0, raw value will be returned.
224

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtfuelmea.SetStatus() for details on the status bits.
int StaExtfuelmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtfuelmea.SetStatus() for details on the status bits.
int StaExtfuelmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtfuelmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtfuelmea.SetStatus() for details
on the status bits.
int StaExtfuelmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
225

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtfuelmea.SetStatus() for details on the status bits.
int StaExtfuelmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtfuelmea.SetStatus() for details on the status
bits.
None StaExtfuelmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtfuelmea.SetStatus()
for details on the status bits.
None StaExtfuelmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtfuelmea.SetMeaValue(float value)
ARGUMENTS
value New value.
RETURNS
Return value has no meaning. It is always 0.
226

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtfuelmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtfuelmea.SetStatus() for details on the status
bits.
None StaExtfuelmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
227

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtfuelmea.SetStatus()
for details on the status bits.
None StaExtfuelmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtfuelmea.SetStatus() for details on
the status bits.
None StaExtfuelmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtfuelmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtfuelmea.UpdateCtrl(int dbSync)
228

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.8 ### StaExtimea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtimea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for current currently stored in the measurement object.
[int error,
float value] StaExtimea.GetMeaValue([int phase,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value for current, optionally multiplied by configured multiplicator
phase (optional)
If measurement is unbalanced specifies which value to get.
229

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
0 Current of phase 1 (default)
1 Current of phase 2
2 Current of phase 3
applyMultiplicator (optional)
If 1 (default), returned value will be multiplied by the multiplicator stored in the
measurement object. If 0, raw value will be returned.
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtimea.SetStatus() for details on the status bits.
int StaExtimea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtimea.SetStatus() for details on the status bits.
int StaExtimea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtimea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtimea.SetStatus() for details on
the status bits.
int StaExtimea.IsStatusBitSet(int mask)
230

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtimea.SetStatus() for details on the status bits.
int StaExtimea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtimea.SetStatus() for details on the status
bits.
None StaExtimea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtimea.SetStatus()
for details on the status bits.
None StaExtimea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtimea.SetMeaValue(float value,
[int phase,]
[int copyToCtrlObj,]
[int dbSync])
231

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
value New value.
phase (optional)
If measurement is unbalanced specifies which value to set.
0 Current of phase 1 (default)
1 Current of phase 2
2 Current of phase 3
copyToCtrlObj (optional)
Only for balanced measurement object. Default 0 (=off), else sets value addition-
ally to variables of controlled object with given “dbSync” mode.
dbSync (optional)
Only relevant if parameter “copyToCtrlObj” is non-zero, see descriptiong there.
RETURNS
0 on success
1 copying to controlled object was selected but measurement is unbalanced
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtimea.SetStatus(int status, int dbSync)
232

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtimea.SetStatus() for details on the status bits.
None StaExtimea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtimea.SetStatus() for
details on the status bits.
None StaExtimea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtimea.SetStatus() for details on the
status bits.
None StaExtimea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtimea.UpdateControl(int dbSync)
233

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtimea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.9 ### StaExtpfmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
234

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtpfmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for power factor currently stored in the measurement object.
[int error,
float value] StaExtpfmea.GetMeaValue([int unused,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value for current, optionally multiplied by configured multiplicator
unused (optional)
Not used.
applyMultiplicator (optional)
If 1 (default), returned value will be multiplied by the multiplicator stored in the
measurement object. If 0, raw value will be returned.
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtpfmea.SetStatus() for details on the status bits.
int StaExtpfmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtpfmea.SetStatus() for details on the status bits.
int StaExtpfmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
235

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtpfmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtpfmea.SetStatus() for details on
the status bits.
int StaExtpfmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtpfmea.SetStatus() for details on the status bits.
int StaExtpfmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtpfmea.SetStatus() for details on the status
bits.
None StaExtpfmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
236

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtpfmea.SetStatus()
for details on the status bits.
None StaExtpfmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtpfmea.SetMeaValue(float value)
ARGUMENTS
value New value.
RETURNS
Return value has no meaning. It is always 0.
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtpfmea.SetStatus(int status, int dbSync)
237

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtpfmea.SetStatus() for details on the status
bits.
None StaExtpfmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtpfmea.SetStatus() for
details on the status bits.
None StaExtpfmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtpfmea.SetStatus() for details on
the status bits.
None StaExtpfmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
238

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtpfmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtpfmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.10 ### StaExtpmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
239

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtpmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for active power stored in the measurement object.
[int error,
float value] StaExtpmea.GetMeaValue([int phase,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value for active power, optionally multiplied by configured multiplicator
phase (optional)
If measurement is unbalanced specifies which value to get.
0 Active power of phase 1 (default)
1 Active power of phase 2
2 active power of phase 3
applyMultiplicator (optional)
If 1 (default), returned value will be multiplied by the multiplicator stored in the
measurement object. If 0, raw value will be returned.
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtpmea.SetStatus() for details on the status bits.
int StaExtpmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
240

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtpmea.SetStatus() for details on the status bits.
int StaExtpmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtpmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtpmea.SetStatus() for details on
the status bits.
int StaExtpmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtpmea.SetStatus() for details on the status bits.
int StaExtpmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtpmea.SetStatus() for details on the status
bits.
None StaExtpmea.ResetStatusBit(int mask, int dbSync)
241

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtpmea.SetStatus()
for details on the status bits.
None StaExtpmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtpmea.SetMeaValue(float value,
[int phase,]
[int copyToCtrlObj,]
[int dbSync])
ARGUMENTS
value New value.
phase (optional)
If measurement is unbalanced specifies which value to set.
0 Active power of phase 1 (default)
1 Active power of phase 2
2 Active power of phase 3
copyToCtrlObj (optional)
Only for balanced measurement object. Default 0 (=off), else sets value addition-
ally to variables of controlled object with given “dbSync” mode.
dbSync (optional)
Only relevant if parameter “copyToCtrlObj” is non-zero, see descriptiong there.
RETURNS
0 on success
1 copying to controlled object was selected but measurement is unbalanced
242

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtpmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtpmea.SetStatus() for details on the status
bits.
None StaExtpmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
243

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtpmea.SetStatus() for
details on the status bits.
None StaExtpmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtpmea.SetStatus() for details on
the status bits.
None StaExtpmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtpmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtpmea.UpdateCtrl(int dbSync)
244

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.11 ### StaExtqmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtqmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for reactive power currently stored in the measurement object.
[int error,
float value] StaExtqmea.GetMeaValue([int phase,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value for reactive power, optionally multiplied by configured multiplicator
phase (optional)
If measurement is unbalanced specifies which value to get.
245

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
0 Reactive power of phase 1 (default)
1 Reactive power of phase 2
2 Reactive power of phase 3
applyMultiplicator (optional)
If 1 (default), returned value will be multiplied by the multiplicator stored in the
measurement object. If 0, raw value will be returned.
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtqmea.SetStatus() for details on the status bits.
int StaExtqmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtqmea.SetStatus() for details on the status bits.
int StaExtqmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtqmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtqmea.SetStatus() for details on
the status bits.
int StaExtqmea.IsStatusBitSet(int mask)
246

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtqmea.SetStatus() for details on the status bits.
int StaExtqmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtqmea.SetStatus() for details on the status
bits.
None StaExtqmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtqmea.SetStatus()
for details on the status bits.
None StaExtqmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtqmea.SetMeaValue(float value,
[int phase,]
[int copyToCtrlObj,]
[int dbSync])
247

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
value New value.
phase (optional)
If measurement is unbalanced specifies which value to set.
0 Reactive power of phase 1 (default)
1 Reactive power of phase 2
2 Reactive power of phase 3
copyToCtrlObj (optional)
Only for balanced measurement object. Default 0 (=off), else sets value addition-
ally to variables of controlled object with given “dbSync” mode.
dbSync (optional)
Only relevant if parameter “copyToCtrlObj” is non-zero, see descriptiong there.
RETURNS
0 on success
1 copying to controlled object was selected but measurement is unbalanced
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtqmea.SetStatus(int status, int dbSync)
248

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtqmea.SetStatus() for details on the status
bits.
None StaExtqmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtqmea.SetStatus() for
details on the status bits.
None StaExtqmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtqmea.SetStatus() for details on
the status bits.
None StaExtqmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
249

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtqmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtqmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.12 ### StaExtsmea
Overview
CopyExtMeaStatusToStatusTmp
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetStatus
SetStatusBit
250

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtsmea.CopyExtMeaStatusToStatusTmp()
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtsmea.SetStatus() for details on the status bits.
int StaExtsmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtsmea.SetStatus() for details on the status bits.
int StaExtsmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtsmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtsmea.SetStatus() for details on
the status bits.
int StaExtsmea.IsStatusBitSet(int mask)
251

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtsmea.SetStatus() for details on the status bits.
int StaExtsmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtsmea.SetStatus() for details on the status
bits.
None StaExtsmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtsmea.SetStatus()
for details on the status bits.
None StaExtsmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
252

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtsmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtsmea.SetStatus() for details on the status
bits.
None StaExtsmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtsmea.SetStatus() for
details on the status bits.
None StaExtsmea.SetStatusBitTmp(int mask)
253

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtsmea.SetStatus() for details on
the status bits.
None StaExtsmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtsmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtsmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
254

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.13 ### StaExttapmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExttapmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for tap position and tap info currently stored in the measurement object.
[int error,
float value] StaExttapmea.GetMeaValue([int type,]
[int useTranslationTable])
ARGUMENTS
value (out)
Value.
type (optional)
type of value to return
0 tap position (default)
1 operation mode
2 tap changer command
3 tap operation mode
4 tap operation mode command
255

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
useTranslationTable (optional)
Only supported if type=0 (tap step), if 1 (default) returned value will be translated
according to given table. If 0 is passed, the raw value will be returned.
RETURNS
0 on success
1 on error, e.g. unsupported type
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExttapmea.SetStatus() for details on the status bits.
int StaExttapmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExttapmea.SetStatus() for details on the status bits.
int StaExttapmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExttapmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExttapmea.SetStatus() for details
on the status bits.
int StaExttapmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
256

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExttapmea.SetStatus() for details on the status bits.
int StaExttapmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExttapmea.SetStatus() for details on the status
bits.
None StaExttapmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExttapmea.SetStatus()
for details on the status bits.
None StaExttapmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExttapmea.SetMeaValue(float value,
[int type],
[int copyToCtrlObj],
[int dbSync])
ARGUMENTS
value New value.
type (optional)
type of value to set
0 tap position (default)
1 operation mode
257

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
2 tap changer command
3 tap operation mode
4 tap operation mode command
copyToCtrlObj (optional)
Only for “type” is 0 or 1. Default 0 (=off), else sets value additionally to variables
of controlled object with given “dbSync” mode.
dbSync (optional)
Default 1(=on), synchronices set value to DB.
RETURNS
0 on success
0 on error
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExttapmea.SetStatus(int status, int dbSync)
258

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExttapmea.SetStatus() for details on the status
bits.
None StaExttapmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExttapmea.SetStatus()
for details on the status bits.
None StaExttapmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExttapmea.SetStatus() for details on
the status bits.
None StaExttapmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
259

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExttapmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExttapmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.14 ### StaExtv3mea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
260

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtv3mea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for voltage currently stored in the measurement object.
[int error,
float value] StaExtv3mea.GetMeaValue([int unused,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value for voltage, optionally multiplied by configured multiplicator
phase (optional)
Index of desired phase. Index must be 0 (default), 1 or 2.
applyMultiplicator (optional)
If 1 (default), returned value will be multiplied by the multiplicator stored in the
measurement object. If 0, raw value will be returned.
RETURNS
0 on success
1 on error, e.g. phase index does not exist
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtv3mea.SetStatus() for details on the status bits.
int StaExtv3mea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtv3mea.SetStatus() for details on the status bits.
int StaExtv3mea.GetStatusTmp()
261

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtv3mea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtv3mea.SetStatus() for details
on the status bits.
int StaExtv3mea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtv3mea.SetStatus() for details on the status bits.
int StaExtv3mea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtv3mea.SetStatus() for details on the status
bits.
None StaExtv3mea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
262

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtv3mea.SetStatus()
for details on the status bits.
None StaExtv3mea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtv3mea.SetMeaValue(float value,
[int meaIdx])
ARGUMENTS
value New value.
meaIdx (optional)
Specifies which value to set.
0 Measured voltage of measurement 1 (default)
1 Measured voltage of measurement 2
2 Measured voltage of measurement 3
RETURNS
0 on success
1 on error, meaIdx out of range
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
263

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtv3mea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBit
Sets specific bits in the status bitfield. See StaExtv3mea.SetStatus() for details on the status
bits.
None StaExtv3mea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtv3mea.SetStatus() for
details on the status bits.
None StaExtv3mea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtv3mea.SetStatus() for details on
the status bits.
None StaExtv3mea.SetStatusTmp(int status)
264

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtv3mea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtv3mea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
265

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
### 5.3.15 ### StaExtvmea
Overview
CopyExtMeaStatusToStatusTmp
GetMeaValue
GetStatus
GetStatusTmp
InitTmp
IsStatusBitSet
IsStatusBitSetTmp
ResetStatusBit
ResetStatusBitTmp
SetMeaValue
SetStatus
SetStatusBit
SetStatusBitTmp
SetStatusTmp
UpdateControl
UpdateCtrl
CopyExtMeaStatusToStatusTmp
Copies the (persistent) status of current measurement object to temporary (in memory) status.
None StaExtvmea.CopyExtMeaStatusToStatusTmp()
GetMeaValue
Returns the value for voltage currently stored in the measurement object.
[int error,
float value] StaExtvmea.GetMeaValue([int phase,]
[int applyMultiplicator])
ARGUMENTS
value (out)
Value for voltage, optionally multiplied by configured multiplicator
phase (optional)
If measurement is unbalanced specifies which value to get, also depending on
voltage input type of the measurement object.
0 Measured voltage of Phase 1 - Ground or Phase 1 - Phase 2 (default)
1 Measured voltage of Phase 2 - Ground or Phase 2 - Phase 3
2 Measured voltage of Phase 3 - Ground or Phase 3 - Phase 1
applyMultiplicator (optional)
If 1 (default), returned value will be multiplied by the multiplicator stored in the
measurement object. If 0, raw value will be returned.
266

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
Return value has no meaning. It is always 0.
GetStatus
Returns the status flags. Please note, this value is interpreted as a bitfield. See
StaExtvmea.SetStatus() for details on the status bits.
int StaExtvmea.GetStatuts()
RETURNS
Status bitfield as an integer value.
GetStatusTmp
Returns the temporary (in memory) status flags. Please note, this value is interpreted as a
bitfield. See StaExtvmea.SetStatus() for details on the status bits.
int StaExtvmea.GetStatusTmp()
RETURNS
Status bitfield as an integer value.
InitTmp
Initialises the temporary (in memory) fields of the measurement object with the values currently
stored in the corresponding persistent fields. This affects temporary measurement value and
temporary status fields. The temporary measurement value is used internally for comparison of
new and old values for deadband violation. The temporary status is used during calculation in
order to not modify initial value.
This function should be called once after the link has been established and before the calculation
loop is executed.
None StaExtvmea.InitTmp()
IsStatusBitSet
Checks if specific bit(s) are set in the status bitfield. See StaExtvmea.SetStatus() for details on
the status bits.
int StaExtvmea.IsStatusBitSet(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
267

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
IsStatusBitSetTmp
Checks if specific bit(s) are set in the temporary (in memory) status bitfield. See
StaExtvmea.SetStatus() for details on the status bits.
int StaExtvmea.IsStatusBitSetTmp(int mask)
RETURNS
0 if at least one bit in mask is not set
1 if all bit(s) in mask are set
ResetStatusBit
Resets specific bits in the status bitfield. See StaExtvmea.SetStatus() for details on the status
bits.
None StaExtvmea.ResetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
ResetStatusBitTmp
Resets specific bits in the temporary (in memory) status bitfield. See StaExtvmea.SetStatus()
for details on the status bits.
None StaExtvmea.ResetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 0. A bit is unchanged if already unset before.
SetMeaValue
Sets the value stored in the measurement object.
int StaExtvmea.SetMeaValue(float value,
[int phase],
[int copyToCtrlObj],
[int dbSync])
ARGUMENTS
value New value.
phase (optional)
If measurement is unbalanced specifies which value to set, also depending on
voltage input type of the measurement object.
0 Measured voltage of Phase 1 - Ground or Phase 1 - Phase 2 (default)
268

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
1 Measured voltage of Phase 2 - Ground or Phase 2 - Phase 3
2 Measured voltage of Phase 3 - Ground or Phase 3 - Phase 1
copyToCtrlObj (optional)
Only for balanced measurement object. Default 0 (=off), else sets value addition-
ally to variables of controlled object with given “dbSync” mode.
dbSync (optional)
Only relevant if parameter “copyToCtrlObj” is non-zero, see descriptiong there.
RETURNS
0 on success
1 copying to controlled object was selected but measurement is unbalanced
SetStatus
Sets the status flags of the measurement object. Please note, this value is interpreted as
a bitfield where the bits have the following meaning. An option is considered enabled if the
corresponding bit is set to 1.
bit0 0x00000001 Manually entered data
bit1 0x00000002 Tele-Measurement
bit2 0x00000004 Disturbance
bit3 0x00000008 Protection
bit4 0x00000010 Marked suspect
bit5 0x00000020 Violated constraint
bit6 0x00000040 On Event
bit7 0x00000080 Event Block.
bit8 0x00000100 Alarm Block.
bit9 0x00000200 Update Block.
bit10 0x00000400 Control Block.
bit29 0x20000000 Read
bit30 0x40000000 Write
bit31 0x80000000 Neglected by SE
None StaExtvmea.SetStatus(int status, int dbSync)
ARGUMENTS
status Bitfield for status flags, see above
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
269

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
SetStatusBit
Sets specific bits in the status bitfield. See StaExtvmea.SetStatus() for details on the status
bits.
None StaExtvmea.SetStatusBit(int mask, int dbSync)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
dbSync (optional)
0 New status flags are applied in memory only
1 Default, new status flags are stored on db (persistent)
SetStatusBitTmp
Sets specific bits in the temporary (in memory) status bitfield. See StaExtvmea.SetStatus() for
details on the status bits.
None StaExtvmea.SetStatusBitTmp(int mask)
ARGUMENTS
mask Mask of bits to set to 1. A bit is unchanged if already set before.
SetStatusTmp
Sets the temporary (in memory) status flags of the measurement object. This temporary value
is used during calculations so that changes do not lead to object modifications and initial value
remains unchanged.
Please note, this value is interpreted as a bitfield. See StaExtvmea.SetStatus() for details on
the status bits.
None StaExtvmea.SetStatusTmp(int status)
ARGUMENTS
status Bitfield for status flags, see above
UpdateControl
Transfers the value of current measurement object to the controller object (target object 'pCtrl'
and target attribute 'varName'). If target object is a command, it is automatically executed
afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtvmea.UpdateControl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
270

---

5.3. STATION ELEMENTS CHAPTER 5. OBJECT METHODS
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
UpdateCtrl
Transfers the value of current measurement object to the controlled object (target object 'pOb-
ject' and target attribute 'variabName'). If target object is a command, it is automatically exe-
cuted afterwards.
Note: Calculation results will not be reset by this value transfer.
int StaExtvmea.UpdateCtrl(int dbSync)
ARGUMENTS
dbSync (optional)
0 Value is copied in memory only
1 Default, copied value is stored on db (persistent)
RETURNS
0 on success
1 on error, e.g. target object does not have an attribute with given name
### 5.3.16 ### StaSwitch
Overview
Close
IsClosed
IsOpen
Open
Close
Closes the switch by changing its status to ’close’. This action will fail if the status is currently
determined by an active running arrangement.
int StaSwitch.Close()
RETURNS
0 On success
̸= 0 On error
SEE ALSO
StaSwitch.Open()
IsClosed
Returns information about current switch state.
int StaSwitch.IsClosed()
271

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
1 switch is closed
0 switch is open
SEE ALSO
StaSwitch.IsOpen()
IsOpen
Returns information about current switch state.
int StaSwitch.IsOpen()
RETURNS
1 switch is open
0 switch is closed
SEE ALSO
StaSwitch.IsClosed()
Open
Opens the switch by changing its status to ’open’. This action will fail if the status is currently
determined by an active running arrangement.
int StaSwitch.Open()
RETURNS
0 On success
̸= 0 On error
SEE ALSO
StaSwitch.Close()
## 5.4 ## Commands
Overview
Execute
Execute
Executes the command.
int Com*.Execute()
272

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.1 ### ComAddlabel
Overview
Execute
Execute
This function executes the Add Statistic Labels command itself for a given plot and curve.
int ComAddlabel.Execute(DataObject plot, int curveIndex)
ARGUMENTS
plot The plot to modify.
curveIndex
The index of the curve inside the plot’s table. The index is zero based, therefore
the index of the first curve is 0.
RETURNS
0 The function executed without any errors.
1 The plot is visible on a single line graphic only.
2 The parameter plot is None.
3 The parameter plot is not a valid plot object (classname should either be
PltLinebarplot or it should start with Vis).
4 The object plot was found in any open graphic.
5 The object plot is not a diagram.
6 An internal error occured (plot is incomplete).
### 5.4.2 ### ComAddon
Overview
CreateModule
DefineDouble
DefineDoubleMatrix
DefineDoublePerConnection
DefineDoubleVector
DefineDoubleVectorPerConnection
DefineInteger
DefineIntegerPerConnection
DefineIntegerVector
DefineIntegerVectorPerConnection
DefineObject
DefineObjectPerConnection
DefineObjectVector
DefineObjectVectorPerConnection
DefineString
DefineStringPerConnection
273

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
DeleteModule
FinaliseModule
GetActiveModule
ModuleExists
SetActiveModule
CreateModule
Creates the calculation module of this AddOn. Volatile object parameters are created for all
variable definitions stored inside this command. They are accessible like any other built in
object parameter.
int ComAddon.CreateModule()
RETURNS
0 Ok, module was created.
1 An error occurred.
SEE ALSO
ComAddon.FinaliseModule() ComAddon.DeleteModule()
DefineDouble
Creates a new floating-point-number parameter for the given type of objects.
int ComAddon.DefineDouble(str class,
str name,
str desc,
str unit,
float initial)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
274

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComAddon.DefineDoublePerConnection()
DefineDoubleMatrix
Creates a new floating-point-matrix parameter for the given type of objects.
int ComAddon.DefineDoubleMatrix(string class,
str name,
str desc,
str unit,
float initial,
int rows,
int columns)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter.
desc Parameter description.
unit Parameter’s unit.
initial Default value for all entries of new parameter.
rows Number of initial rows. Number of rows will be 0 if a value smaller than 0 is given.
columns Number of initial columns. Number of columns will be 0 if a value smaller than 0
is given.
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
DefineDoublePerConnection
Creates a new floating-point-number parameter for every connection for the given type of ob-
jects.
int ComAddon.DefineDoublePerConnection(str class,
str name,
str desc,
str unit,
float initial)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
275

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
• The elements of class are not branch elements. Therefore there is no con-
nection count. DefineDouble shall be used instead.
SEE ALSO
ComAddon.DefineDouble()
DefineDoubleVector
Creates a new floating-point-number vector parameter for the given type of objects.
int ComAddon.DefineDoubleVector(str class,
str name,
str desc,
str unit,
float initial,
int size)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
size Initial size of vector. Size will be 0 if a value smaller than 0 is given.
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
276

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComAddon.DefineDouble() ComAddon.DefineDoublePerConnection()
DefineDoubleVectorPerConnection
Creates a new floating-point-number vector parameter for the given type of objects for every
connection of the object.
int ComAddon.DefineDoubleVectorPerConnection(str class,
str name,
str desc,
str unit,
float initial,
int size)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
size Initial size of vector. Size will be 0 if a value smaller than 0 is given.
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
• The elements of class are not branch elements. Therefore there is no con-
nection count. DefineDoubleVector shall be used instead.
SEE ALSO
ComAddon.DefineDoubleVector()
DefineInteger
Creates a new integer parameter for the given type of objects.
int ComAddon.DefineInteger(str class,
str name,
str desc,
str unit,
int initial)
277

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
SEE ALSO
ComAddon.DefineIntegerPerConnection()
DefineIntegerPerConnection
Creates a new integer parameter for every connection for the given type of objects.
int ComAddon.DefineIntegerPerConnection(str class,
str name,
str desc,
str unit,
int initial)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
• The elements of class are not branch elements. Therefore there is no con-
nection count. DefineInteger shall be used instead.
278

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComAddon.DefineInteger()
DefineIntegerVector
Creates a new integer vector parameter for the given type of objects.
int ComAddon.DefineIntegerVector(str class,
str name,
str desc,
str unit,
int initial,
int size)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
size Initial size of vector. Size will be 0 if a value smaller than 0 is given.
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
SEE ALSO
ComAddon.DefineInteger() ComAddon.DefineIntegerPerConnection()
DefineIntegerVectorPerConnection
Creates a new integer vector parameter for the given type of objects for every connection of the
object.
int ComAddon.DefineIntegerVectorPerConnection(str class,
str name,
str desc,
str unit,
int initial,
int size)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
279

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
size Initial size of vector. Size will be 0 if a value smaller than 0 is given.
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
• The elements of class are not branch elements. Therefore there is no con-
nection count. DefineIntegerVector shall be used instead.
SEE ALSO
ComAddon.DefineIntegerVector()
DefineObject
Creates a new object parameter for the given type of objects.
int ComAddon.DefineObject(str class,
str name,
str desc,
DataObject initial)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
initial Default object of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
SEE ALSO
ComAddon.DefineObjectPerConnection()
280

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
DefineObjectPerConnection
Creates a new object parameter for every connection for the given type of objects.
int ComAddon.DefineObjectPerConnection(str class,
str name,
str desc,
DataObject initial)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
initial Default value of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
• The elements of class are not branch elements. Therefore there is no con-
nection count. DefineObject shall be used instead.
SEE ALSO
ComAddon.DefineObject()
DefineObjectVector
Creates a new object vector parameter for the given type of objects.
int ComAddon.DefineObjectVector(str class,
str name,
str desc,
DataObject initial,
int size)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter.
desc Parameter description.
initial Default value of new parameter.
size Initial size of vector. Size will be 0 if a value smaller than 0 is given.
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
281

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComAddon.DefineObject() ComAddon.DefineObjectPerConnection()
DefineObjectVectorPerConnection
Creates a new object vector parameter for the given type of objects for every connection of the
object.
int ComAddon.DefineObjectVectorPerConnection(str class,
str name,
str desc,
DataObject initial,
int size)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter.
desc Parameter description.
initial Default value of new parameter.
size Initial size of vector. Size will be 0 if a value smaller than 0 is given.
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
• The elements of class are not branch elements. Therefore there is no con-
nection count. DefineObjectVector shall be used instead.
SEE ALSO
ComAddon.DefineObjectVector()
DefineString
Creates a new text parameter for the given type of objects.
int ComAddon.DefineString(str class,
str name,
str desc,
str unit,
str initial)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
282

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
unit Parameter’s unit
initial Default value of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
SEE ALSO
ComAddon.DefineStringPerConnection()
DefineStringPerConnection
Creates a new text parameter for every connection for the given type of objects.
int ComAddon.DefineStringPerConnection(str class,
str name,
str desc,
str unit,
str initial)
ARGUMENTS
class The type of objects for which the new parameter is to be created, e.g. ElmLne for
the line.
name Name of the new parameter
desc Parameter description
unit Parameter’s unit
initial Default value of new parameter
RETURNS
0 Ok, Parameter was created.
Other than 0 An error occurred, possible reasons:
• The module of this add on does not exist.
• An object with the given class does not exist in PowerFactory.
• The parameter name for the given class already exists in the module.
• The elements of class are not branch elements. Therefore there is no con-
nection count. DefineString shall be used instead.
SEE ALSO
ComAddon.DefineString()
283

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
DeleteModule
Deletes the module of this add on.
int ComAddon.DeleteModule()
0 Success. The module is deleted completely.
1 Failure. The module does not exist and can therefore not be deleted.
SEE ALSO
ComAddon.CreateModule()
FinaliseModule
Finalises a user defined module which was created using the mthod CreateModule. All user
defined variables defined for this module are read-only after the call of finalise module. The
module is the one being used in the flexible data, single line graphic text boxes and colouring.
It can be reset like any other built-in calculation using the reset button.
int ComAddon.FinaliseModule()
RETURNS
0 Ok, module was finalised.
1 An error occurred, this command is not the one being currently active.
SEE ALSO
ComAddon.CreateModule()
GetActiveModule
Gets the key of the module being currently active. An empty string is returned if there is no
active module.
str ComAddon.GetActiveModule()
RETURNS
The key of the active module. an empty string is returned if there is no active module.
SEE ALSO
ComAddon.SetActiveModule()
ModuleExists
Checks if the module for this add-on was already created using the method CreateModule.
int ComAddon.ModuleExists()
RETURNS
0 The module was not created yet.
1 The module was already created.
284

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComAddon.CreateModule() ComAddon.FinaliseModule() ComAddon.DeleteModule()
SetActiveModule
Set this module as active module. This method is required only if several modules are created
concurrently. In case that only one module is being used, there is no need to use this method,
because CreateModule sets the created module automatically as active module.
int ComAddon.SetActiveModule()
RETURNS
0 Success. This command is set as active module.
1 Failure. This command is already the active module.
SEE ALSO
ComAddon.CreateModule() ComAddon.FinaliseModule() ComAddon.DeleteModule()
### 5.4.3 ### ComAmpacity
Overview
ExecuteAmpacityCalc
ExecuteAmpacityCalc
The function executes ampacity calculation with or without the tabular report at the end.
int ComAmpacity.ExecuteAmpacityCalc([int ireport = 1])
ARGUMENTS
ireport (optional)
Show report or not, default = 1.
### 5.4.4 ### ComArcreport
Overview
GetLocationsToReport
GetUnitFor
GetValueFor
IsDguv
IsEpri
GetLocationsToReport
Returns the accessible locations with stored results, i.e. which can be reported.
list ComArcreport.GetLocationsToReport()
285

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
Container with reportable accessible locations.
GetUnitFor
Returns the unit for the given variable. The unit corresponds the selected display unit for each
variable at the time the result file was read.
str ComArcreport.GetUnitFor(str variable)
ARGUMENTS
variable Variable for which to retrieve the unit.
RETURNS
The unit or an empty string if no stored result exists for the given arguments.
GetValueFor
Returns the stored value for the given location and variable.
float ComArcreport.GetValueFor(DataObject location,
str variable,
[int arc])
ARGUMENTS
location Accessible location for which to retrieve the result.
variable Variable for which to retrieve the result. In addition to the arc-flash related monitor
variables stored in the result file, the following artificial variables can be retrieved.
The availablility of the artificial variables dependes on the arc-flash standard used
to write the result file.
m:Ik Short-circuit current
m:Ikmax Max. short-circuit current
m:Ikmin Min. short-circuit current
arc (optional)
Flag which result should be retrieved:
-1 Worst case (default)
0 Full arcing current
1 Reduced arcing current
RETURNS
The stored value or 0.0 if no stored result exists for the given arguments.
IsDguv
Returns whether or not the results were written for a DGUV 203-077 calculation.
int ComArcreport.IsDguv()
286

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
1 The results were written for a DGUV 203-077 calculation.
0 The results were written for different calculation.
IsEpri
Returns whether or not the results were written for an EPRI calculation.
int ComArcreport.IsEpri()
RETURNS
1 The results were written for an EPRI calculation.
0 The results were written for a different calculation.
### 5.4.5 ### ComAuditlog
Overview
Check
Check
Checks integrity of Audit Log.
int ComAuditlog.Check()
RETURNS
number of errors
### 5.4.6 ### ComBoundary
Overview
GetCreatedBoundaries
GetCreatedBoundaries
Gets created boundaries after the command has been executed.
list ComBoundary.GetCreatedBoundaries()
RETURNS
Container of created boundaries.
287

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.7 ### ComCapo
Overview
ConnectShuntToBus
LossCostAtBusTech
TotalLossCost
ConnectShuntToBus
Connects the equivalent shunt in the specified terminal and executes the load flow command.
The shunt is not physically added in the database, just the susceptance is added for the
calculation.
int ComCapo.ConnectShuntToBus(DataObject terminal,
float phtech,
float Q
)
ARGUMENTS
terminal The terminal to which the shunt will be connected
phtech Phase technology. Possible values are
0 three-phase
1 ph-ph a-b
2 ph-ph b-c
3 ph-ph a-c
4 ph-e a
5 ph-e b
6 ph-e c
Note: In balanced load flow, the technology will always be three-phase.
Q Reactive power value in Mvar
RETURNS
0 On success.
1 An error occurred during load flow execution.
LossCostAtBusTech
Returns the losses cost of the selected terminal and configuration calculated during the sensi-
tivity analysis or the optimization.
float ComCapo.LossCostAtBusTech(DataObject terminal,
float phtech
)
288

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
terminal Specified bus
phtech Phase technology. Possible values are
0 three-phase
1 ph-ph a-b
2 ph-ph b-c
3 ph-ph a-c
4 ph-e a
5 ph-e b
6 ph-e c
RETURNS
Returns the losses cost
TotalLossCost
Returns the total cost calculated after the sensitivity analysis or the optimization.
float ComCapo.TotalLossCost([int iopt])
ARGUMENTS
iopt (optional)
Type of cost. Possible values are
0 Losses in MW (default)
1 Cost of losses
2 Cost of voltage violations
3 Cost of shunts
RETURNS
Returns losses in MW or cost value.
### 5.4.8 ### ComCimdbexp
Overview
Execute
Execute
Executes the export. In case of a validation error the export is not performed.
int ComCimdbexp.Execute([int validate])
289

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
validate (optional)
Option to execute CIM Data Validation before export. If not provided, the validation
is executed. Possible values are
0 Do not validate
1 Validate
RETURNS
0 OK
1 Error: export failed
EXAMPLE
The following example exports CIM archive to a file using a preconfigured CIM Data Export
command from the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
cimdbexp = app.GetFromStudyCase("ComCimdbexp")
result = cimdbexp.Execute()
if result == 0:
app.PrintInfo("OK")
else:
app.PrintError("Error: export failed")
### 5.4.9 ### ComCimdbimp
Overview
Execute
ImportAndConvert
Execute
Executes the import.
int ComCimdbimp.Execute([int validate])
ARGUMENTS
validate (optional)
Option to execute CIM Data Validation after import. If not provided, the validation
is executed. Possible values are
0 Do not validate
1 Validate
RETURNS
0 OK
1 Error: import failed
290

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
EXAMPLE
The following example creates a new CIM Data Import command, configures it and imports
the data into the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
cimdbimp = app.GetFromStudyCase("ComCimdbimp")
cimdbimp.SetAttribute("targetName", "testArchive")
cimdbimp.SetAttribute("fileName", "E:\\test\\test.zip")
result = cimdbimp.Execute()
if result == 0:
app.PrintInfo("OK")
else:
app.PrintError("Error: import failed")
ImportAndConvert
Imports CIM data from file path provided in the ’CIM Data Import’ command without storing
CIM data into database, and converts CIM to Grid using the ’CIM to Grid Conversion’ command
object provided in the function call as template. The CIM to Grid Conversion will be executed
with default settings if the command object is not provided in the function call.
int ComCimdbimp.ImportAndConvert([int validate],
[DataObject cimToGrid])
ARGUMENTS
validate (optional)
Option to execute CIM Data Validation after import. If not provided, the validation
is executed. Possible values are
0 Do not validate
1 Validate
cimToGrid (optional)
ComCimtogrid object with preconfigured settings for converting imported CIM
data. If not provided, the default CIM to Grid Conversion settings will be used.
RETURNS
0 OK
1 Error: import failed
2 Error: conversion failed
EXAMPLE
The following example imports and converts a CimArchive from a specified ZIP file.
import powerfactory
app = powerfactory.GetApplicationExt()
cimdbimp = app.GetFromStudyCase("ComCimdbimp")
cimdbimp.SetAttribute("fileName", "E:\\test\\test.zip")
result = cimdbimp.ImportAndConvert()
if result == 0:
app.PrintInfo("OK")
elif result == 1:
291

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
app.PrintError("Error: import failed")
else:
app.PrintError("Error: conversion failed")
### 5.4.10 ### ComCimtogrid
Overview
AppendMessage
GetMessageDescription
GetMessageObject
GetMessageSeverity
GetNumberOfMessages
AppendMessage
Appends the conversion message.
None ComCimtogrid.AppendMessage(str severity,
str description,
str objectFullname
)
ARGUMENTS
severity Message severity.
description
Message description.
objectFullname
Full name of the object for which the message is reported, or type and name of
the object.
EXAMPLE
The following example appends the conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimtogrid = app.GetFromStudyCase("ComCimtogrid")
objectFullname = cimtogrid.GetFullName()
cimtogrid.AppendMessage("Warning",
"This is a sample message.",
objectFullname)
GetMessageDescription
Returns the description from the selected conversion message.
str ComCimtogrid.GetMessageDescription(int messageIndex)
292

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
messageIndex
Index of the conversion message.
RETURNS
Message description.
EXAMPLE
The following example prints the description text from each conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimtogrid = app.GetFromStudyCase("ComCimtogrid")
nMessages = cimtogrid.GetNumberOfMessages()
for i in range(nMessages):
descriptionText = cimtogrid.GetMessageDescription(i)
app.PrintInfo("%s" % descriptionText)
GetMessageObject
Returns the object from the selected conversion message.
str ComCimtogrid.GetMessageObject(int messageIndex)
ARGUMENTS
messageIndex
Index of the conversion message.
RETURNS
Object for which the message is reported.
EXAMPLE
The following example prints the object from each conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimtogrid = app.GetFromStudyCase("ComCimtogrid")
nMessages = cimtogrid.GetNumberOfMessages()
for i in range(nMessages):
messageObject = cimtogrid.GetMessageObject(i)
app.PrintInfo("%s" % messageObject)
GetMessageSeverity
Returns the severity of the selected conversion message.
str ComCimtogrid.GetMessageSeverity(int messageIndex)
293

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
messageIndex
Index of the conversion message.
RETURNS
Message severity.
EXAMPLE
The following example prints the severity for each conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimtogrid = app.GetFromStudyCase("ComCimtogrid")
nMessages = cimtogrid.GetNumberOfMessages()
for i in range(nMessages):
severity = cimtogrid.GetMessageSeverity(i)
app.PrintInfo("%s" % severity)
GetNumberOfMessages
Returns the number of conversion messages generated.
int ComCimtogrid.GetNumberOfMessages()
RETURNS
Number of conversion messages.
EXAMPLE
The following example prints the number of conversion messages got for the last grid to CIM
conversion.
import powerfactory
app = powerfactory.GetApplicationExt()
cimtogrid = app.GetFromStudyCase("ComCimtogrid")
nMessages = cimtogrid.GetNumberOfMessages()
app.PrintInfo("Number of messages: %d" % nMessages)
294

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.11 ### ComCimvalidate
Overview
Execute
GetClassType
GetDescriptionText
GetInputObject
GetModel
GetModelId
GetNumberOfValidationMessages
GetObject
GetObjectId
GetProfile
GetSeverity
GetType
Execute
Executes the validation. Creates no validation report if no errors, or warnings were found.
int ComCimvalidate.Execute([int openReport])
ARGUMENTS
openReport (optional)
Option to open report after validation. If not provided, the report is opened.
Possible values are
0 Do not open report
1 Open report
RETURNS
0 OK
1 Error: validation failed
EXAMPLE
The following example executes the validation for the configured CIM Data Validation (Com-
Cimvalidate) command in the active project. In case of error the validation report is not
opened.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
error = cimvalidate.Execute(0)
if error == 0:
app.PrintInfo("OK")
else:
app.PrintError("Error: validation failed")
295

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetClassType
Returns the object class type from the selected validation message.
str ComCimvalidate.GetClassType(int messageIndex)
ARGUMENTS
messageIndex
Index of the validation message.
RETURNS
Object class type.
EXAMPLE
The following example prints the object class type from each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
classType = cimvalidate.GetClassType(i)
app.PrintInfo("%s" % classType)
GetDescriptionText
Returns the description from the selected validation message.
str ComCimvalidate.GetDescriptionText(int messageIndex)
ARGUMENTS
messageIndex
Index of the validation message.
RETURNS
Message description.
EXAMPLE
The following example prints the description text from each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
descriptionText = cimvalidate.GetDescriptionText(i)
app.PrintInfo("%s" % descriptionText)
296

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetInputObject
Returns the object selected for validation.
DataObject ComCimvalidate.GetInputObject()
RETURNS
Pointer to CimArchive, CimModel, or SetSelect.
EXAMPLE
The following example prints the class of object and object selected for validation in the active
project.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
selectedObject = cimvalidate.GetInputObject()
objectClass = selectedObject.GetClassName()
app.PrintInfo("%s: %s" % (objectClass, selectedObject))
GetModel
This function is deprecated. Please use ComCimValidate.GetObject() to access to the CIM
model, or CIM object affected by the validation message.
DataObject ComCimvalidate.GetModel(int messageIndex)
EXAMPLE
The following example prints the CimModel object for each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
object = cimvalidate.GetObject(i)
if object.GetClassName() == "CimModel":
cimModel = object
else:
cimClassFolder = object.GetParent()
cimModel = cimClassFolder.GetParent()
app.PrintInfo(cimModel)
GetModelId
This function is deprecated. Please use ComCimValidate.GetObject() to access to the CIM
model, or CIM object affected by the validation message.
str ComCimvalidate.GetModelId(int messageIndex)
297

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
EXAMPLE
The following example prints the ID of the CIM model for each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
object = cimvalidate.GetObject(i)
if object.GetClassName() == "CimModel":
modelId = object.GetAttribute("resID")
else:
cimClassFolder = object.GetParent()
model = cimClassFolder.GetParent()
modelId = model.GetAttribute("resID")
app.PrintInfo(modelId)
GetNumberOfValidationMessages
Returns the number of validation messages generated.
int ComCimvalidate.GetNumberOfValidationMessages()
RETURNS
Number of validation messages.
EXAMPLE
The following example prints the number of validation messages got for the last CIM data
validation.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
app.PrintInfo("Number of validation messages: %d" % nMessages)
GetObject
Returns the CimObject object from the selected validation message.
DataObject ComCimvalidate.GetObject(int messageIndex)
ARGUMENTS
messageIndex
Index of the validation message.
RETURNS
Pointer to CimObject.
298

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
EXAMPLE
The following example prints the CimObject object from each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
cimObject = cimvalidate.GetObject(i)
app.PrintInfo("%s" % cimObject)
GetObjectId
This function is deprecated. Please use ComCimValidate.GetObject() to access to the CIM
model, or CIM object affected by the validation message.
str ComCimvalidate.GetObjectId(int messageIndex)
EXAMPLE
The following example prints the object ID for each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
object = cimvalidate.GetObject(i);
objectId = object.GetAttribute("resID")
app.PrintInfo(objectId)
GetProfile
Returns the model profile from the selected validation message.
str ComCimvalidate.GetProfile(int messageIndex)
ARGUMENTS
messageIndex
Index of the validation message.
RETURNS
Model profile.
EXAMPLE
The following example prints the profile for each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
299

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
profile = cimvalidate.GetProfile(i)
app.PrintInfo("%s" % profile)
GetSeverity
Returns the severity of the selected validation message.
str ComCimvalidate.GetSeverity(int messageIndex)
ARGUMENTS
messageIndex
Index of the validation message.
RETURNS
Message severity.
EXAMPLE
The following example prints the severity for each validation message.
import powerfactory
app = powerfactory.GetApplicationExt()
cimvalidate = app.GetFromStudyCase("ComCimvalidate")
nMessages = cimvalidate.GetNumberOfValidationMessages()
for i in range(nMessages):
severity = cimvalidate.GetSeverity(i)
app.PrintInfo("%s" % severity)
GetType
This function is deprecated. There is no replacement function offered. Please use ComCimVal-
idate.GetDescriptionText() to retrieve the description of the validation message instead.
str ComCimvalidate.GetType(int messageIndex)
### 5.4.12 ### ComConreq
Overview
Execute
Execute
Performs a Connection Request Assessment according to the selected method. Results are
provided for connection request elements in the single line graphic, and are summarised in a
report in the output window.
int ComConreq.Execute()
300

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 OK
1 Error: calculation function
2 Error: settings/initialisation/load flow
### 5.4.13 ### ComContingency
Overview
ContinueTrace
CreateRecoveryInformation
GetGeneratorEvent
GetInterruptedPowerAndCustomersForStage
GetInterruptedPowerAndCustomersForTimeStep
GetLoadEvent
GetNumberOfGeneratorEventsForTimeStep
GetNumberOfLoadEventsForTimeStep
GetNumberOfSwitchEventsForTimeStep
GetNumberOfTimeSteps
GetObj
GetSwitchEvent
GetTimeOfStepInSeconds
GetTotalInterruptedPower
JumpToLastStep
RemoveEvents
StartTrace
StopTrace
ContinueTrace
Continues trace execution for this contingency.
int ComContingency.ContinueTrace()
RETURNS
0 On success.
1 On error.
CreateRecoveryInformation
Creates recovery information for a contingency. The recovery information can later be retrieved
e.g. via ComContingency.GetInterruptedPowerAndCustomersForStage().
Can only save one contingency at the same time.
int ComContingency.CreateRecoveryInformation(DataObject resultFileInput)
ARGUMENTS
resultFileInput
Read from this result file.
301

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 On error.
GetGeneratorEvent
Gets generator event of a certain time step during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
[ DataObject generator,
float changedP,
float changedQ ]
ComContingency.GetGeneratorEvent(int currentTimeStep,
int loadEvent)
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
switchEvent
Input: Number of generator events for a certain time step are get via ComContin-
gency.GetNumberOfSwitchEventsForTimeStep()
generator (out)
Output: Generator that dispatched
changedP (out)
Output: Changed active power
changedQ (out)
Output: Changed reactive power
GetInterruptedPowerAndCustomersForStage
Gets recovery information of a contingency.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
[ int error,
float interruptedPower,
float newInterruptedPower,
float interruptedCustomers,
float newInterruptedCustomers ]
ComContingency.
GetInterruptedPowerAndCustomersForStage(float timeOfStageInMinutes)
ARGUMENTS
timeOfStageInMinutes
Input: Get Information for this time.
interruptedPower (out)
Output: Interrupted Power at this time.
newInterruptedPower (out)
Output: New interrupted Power at this time.
302

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
interruptedCustomers (out)
Output: Interrupted Customers at this time.
newInterruptedCustomers (out)
Output: New interrupted Customers at this time.
RETURNS
0 On success.
1 On error.
GetInterruptedPowerAndCustomersForTimeStep
Gets recovery information of a contingency.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
[ float interruptedPower,
float newInterruptedPower,
float interruptedCustomers,
float newInterruptedCustomers ]
ComContingency.
GetInterruptedPowerAndCustomersForTimeStep(int currentTimeStep)
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
interruptedPower (out)
Output: Interrupted Power at this time.
newInterruptedPower (out)
Output: New interrupted Power at this time.
interruptedCustomers (out)
Output: Interrupted Customers at this time.
newInterruptedCustomers (out)
Output: New interrupted Customers at this time.
GetLoadEvent
Gets load event of a certain time step during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
[ DataObject load,
float changedP,
float changedQ,
int isTransfer ]
ComContingency.GetLoadEvent(int currentTimeStep,
int loadEvent)
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
303

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
switchEvent
Input: Number of load events for a certain time step are get via ComContin-
gency.GetNumberOfSwitchEventsForTimeStep()
load (out) Output: Load that is shed or transfered
changedP (out)
Output: Changed active power
changedQ (out)
Output: Changed reactive power
isTransfer (out)
Output: = 0 : is load shedding event. >0 is load transfer event.
GetNumberOfGeneratorEventsForTimeStep
Returns the number of generator events of a certain step during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
int ComContingency.GetNumberOfGeneratorEventsForTimeStep([int currentTimeStep])
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
GetNumberOfLoadEventsForTimeStep
Returns the number of load events of a certain step during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
int ComContingency.GetNumberOfLoadEventsForTimeStep([int currentTimeStep])
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
GetNumberOfSwitchEventsForTimeStep
Returns the number of switch events of a certain step during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
int ComContingency.GetNumberOfSwitchEventsForTimeStep([int currentTimeStep])
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
304

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetNumberOfTimeSteps
Returns the number of time steps during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
int ComContingency.GetNumberOfTimeSteps()
GetObj
Gets interrupted element by index (zero based).
DataObject ComContingency.GetObj(int index)
ARGUMENTS
index Element order index, 0 for the first object.
RETURNS
object Interupted element for given index.
None Index out of range.
GetSwitchEvent
Gets switch event of a certain time step during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
[ DataObject switchToBeActuated,
int isClosed,
int sectionalizingStep ]
ComContingency.GetSwitchEvent(int currentTimeStep,
int switchEvent)
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
switchEvent
Input: Number of switch event for a certain time step are get via ComContin-
gency.GetNumberOfSwitchEventsForTimeStep()
switchToBeActuated (out)
Output: Switch to be actuated
isClosed (out)
Output: > 0 if switch is closed
sectionalizingStep (out)
Output: sectionalizing step when this switch is actuated
GetTimeOfStepInSeconds
Returns the time of the current step during recovery.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
int ComContingency.GetTimeOfStepInSeconds(int currentTimeStep)
305

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
currentTimeStep
Input: Number of time steps are get via
ComContingency.GetNumberOfTimeSteps()
GetTotalInterruptedPower
Gets the total interrupted power (in kW) during restoration.
ComContingency.CreateRecoveryInformation() has to be called beforehand to collect the data.
float ComContingency.GetTotalInterruptedPower()
JumpToLastStep
Gets the last trace execution for this contingency.
int ComContingency.JumpToLastStep([int timeDelay])
ARGUMENTS
timeDelay (optional)
time delay in seconds between trace steps
RETURNS
0 On success.
1 On error.
RemoveEvents
Removes events from this contingency.
None ComContingency.RemoveEvents([float emitMessage])
None ComContingency.RemoveEvents(str whichEvents)
None ComContingency.RemoveEvents(float emitMessage,
str whichEvents
)
None ComContingency.RemoveEvents(str whichEvents,
float emitMessage
)
ARGUMENTS
emitMessage(optional)
0: no info message shall be issued after event removal
whichEvents(optional)
’lod’ removed load events, ’gen’ removes generator events, ’switch’ removes switch-
ing events
StartTrace
Starts trace execution for this contingency.
int ComContingency.StartTrace()
306

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 Error, e.g. Contingency is not in trace.
2 On error.
StopTrace
Stops trace execution for this contingency.
int ComContingency.StopTrace([int emitMessage])
ARGUMENTS
emitMessage (optional)
= 0: no trace-stop info messages shall be issued
RETURNS
0 On Success.
1 Contingency is not in Trace.
### 5.4.14 ### ComCoordreport
Overview
DevicesToReport
HasResultsForDirectionalBackup
HasResultsForFuse
HasResultsForInstantaneous
HasResultsForNonDirectionalBackup
HasResultsForOverload
HasResultsForOverreach
HasResultsForShortCircuit
HasResultsForZone
MaxZoneNumberFor
ResultForDirectionalBackupVariable
ResultForFuseVariable
ResultForInstantaneousVariable
ResultForMaxCurrent
ResultForNonDirectionalBackupVariable
ResultForOverloadVariable
ResultForOverreachVariable
ResultForShortCircuitVariable
ResultForZoneVariable
TopologyForDirectionalBackupVariable
TopologyForFuseVariable
TopologyForInstantaneousVariable
TopologyForMaxCurrent
TopologyForNonDirectionalBackupVariable
TopologyForOverloadVariable
TopologyForOverreachVariable
TopologyForShortCircuitVariable
TopologyForZoneVariable
307

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
TransferDirectionalBackupResultsTo
TransferNonDirectionalBackupResultsTo
TransferOverreachResultsTo
TransferResultsTo
TransferZoneResultsTo
DevicesToReport
Returns the devices with stored results, i.e. which can be reported.
list ComCoordreport.DevicesToReport()
RETURNS
Container with reportable devices.
HasResultsForDirectionalBackup
Checks whether there is a stored directional backup result for the given device.
int ComCoordreport.HasResultsForDirectionalBackup(DataObject device)
ARGUMENTS
device Device for which to check.
RETURNS
1 A directional backup result is stored for this device.
0 The device has no stored results or no result for the directional backup.
SEE ALSO
ComCoordreport.HasResultsForZone(),
ComCoordreport.HasResultsForOverreach(),
ComCoordreport.HasResultsForNonDirectionalBackup()
HasResultsForFuse
Checks whether there is a stored fuse result for the given device.
int ComCoordreport.HasResultsForFuse(DataObject device)
ARGUMENTS
device Device for which to check.
RETURNS
1 An fuse result is stored for this device.
0 The device has no stored results or no fuse result.
HasResultsForInstantaneous
Checks whether there is a stored instantaneous stage result for the given device.
int ComCoordreport.HasResultsForInstantaneous(DataObject device)
308

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
device Device for which to check.
RETURNS
1 An instantaneous stage result is stored for this device.
0 The device has no stored results or no result for the instantaneous stage.
SEE ALSO
ComCoordreport.HasResultsForOverload(),
ComCoordreport.HasResultsForShortCircuit()
HasResultsForNonDirectionalBackup
Checks whether there is a stored non-directional backup result for the given device.
int ComCoordreport.HasResultsForNonDirectionalBackup(object device)
ARGUMENTS
device Device for which to check.
RETURNS
1 A non-directional backup result is stored for this device.
0 The device has no stored results or no result for the non-directional backup.
SEE ALSO
ComCoordreport.HasResultsForZone(),
ComCoordreport.HasResultsForOverreach(),
ComCoordreport.HasResultsForDirectionalBackup()
HasResultsForOverload
Checks whether there is a stored overload stage result for the given device.
int ComCoordreport.HasResultsForOverload(DataObject device)
ARGUMENTS
device Device for which to check.
RETURNS
1 An overload stage result is stored for this device.
0 The device has no stored results or no result for the overload stage.
SEE ALSO
ComCoordreport.HasResultsForShortCircuit(),
ComCoordreport.HasResultsForInstantaneous()
HasResultsForOverreach
Checks whether there is a stored overreach zone result for the given device.
int ComCoordreport.HasResultsForOverreach(DataObject device)
309

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
device Device for which to check.
RETURNS
1 An overreach zone result is stored for this device.
0 The device has no stored results or no result for the overreach zone.
SEE ALSO
ComCoordreport.HasResultsForZone(),
ComCoordreport.HasResultsForDirectionalBackup(),
ComCoordreport.HasResultsForNonDirectionalBackup()
HasResultsForShortCircuit
Checks whether there is a stored short-circuit stage result for the given device.
int ComCoordreport.HasResultsForShortCircuit(DataObject device)
ARGUMENTS
device Device for which to check.
RETURNS
1 An short-circuit stage result is stored for this device.
0 The device has no stored results or no result for the short-circuit stage.
SEE ALSO
ComCoordreport.HasResultsForOverload(),
ComCoordreport.HasResultsForInstantaneous()
HasResultsForZone
Checks whether there is a stored result for the given device and zone number.
int ComCoordreport.HasResultsForZone(DataObject device,
int zoneNumber)
ARGUMENTS
device Device for which to check.
zoneNumber
Zone number to check (1-4).
RETURNS
1 A result is stored for this device and zone number.
0 The device has no stored results or no result for this zone number.
SEE ALSO
ComCoordreport.HasResultsForOverreach(),
ComCoordreport.HasResultsForDirectionalBackup(),
ComCoordreport.HasResultsForNonDirectionalBackup()
310

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
MaxZoneNumberFor
Returns the highest zone number in the stored results for the given device.
int ComCoordreport.MaxZoneNumberFor(DataObject device)
ARGUMENTS
device Device for which to retrieve the zone number.
RETURNS
Highest zone number in the stored results.
ResultForDirectionalBackupVariable
Provides access to the directional backup result for a given device and variable.
[ int error,
float result ] ComCoordreport.ResultForDirectionalBackupVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the result.
variable Variable for which to retrieve the result:
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
result (out)
Value of the stored result.
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
2 The corresponding topological search failed.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
SEE ALSO
ComCoordreport.ResultForZoneVariable(),
ComCoordreport.ResultForOverreachVariable(),
ComCoordreport.ResultForNonDirectionalBackupVariable()
ResultForFuseVariable
Provides access to the fuse result for a given device and variable.
[ int error,
float result ] ComCoordreport.ResultForFuseVariable(DataObject device,
str variable)
311

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
device Device for which to retrieve the result.
variable Variable for which to retrieve the result:
char Overcurrent characteristic
dir Tripping direction
Iset Overcurrent setpoint
result (out)
Value of the stored result.
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
5 The calculated value exceeded the calculated maximum current.
SEE ALSO
ComCoordreport.ResultForMaxCurrent()
ResultForInstantaneousVariable
Provides access to the instantaneous result for a given device and variable.
[ int error,
float result ]
ComCoordreport.ResultForInstantaneousVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the result.
variable Variable for which to retrieve the result:
char Overcurrent characteristic
dir Tripping direction
Iset Overcurrent setpoint
Tset Overcurrent delay
result (out)
Value of the stored result.
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
5 The calculated value exceeded the calculated maximum current.
312

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComCoordreport.ResultForOverloadVariable(),
ComCoordreport.ResultForShortCircuitVariable(),
ComCoordreport.ResultForMaxCurrent()
ResultForMaxCurrent
Provides access to the maximum current result for a given device.
[ int error,
float result ] ComCoordreport.ResultForMaxCurrent(DataObject device)
ARGUMENTS
device Device for which to retrieve the result.
result (out)
Value of the stored result.
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
6 The orientation of the device is ambuous.
SEE ALSO
ComCoordreport.ResultForOverloadVariable(),
ComCoordreport.ResultForShortCircuitVariable(),
ComCoordreport.ResultForInstantaneousVariable()
ResultForNonDirectionalBackupVariable
Provides access to the non-directional backup result for a given device and variable.
[ int error,
float result ]
ComCoordreport.ResultForNonDirectionalBackupVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the result.
variable Variable for which to retrieve the result:
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
result (out)
Value of the stored result.
313

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
2 The corresponding topological search failed.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
SEE ALSO
ComCoordreport.ResultForZoneVariable(),
ComCoordreport.ResultForOverreachVariable(),
ComCoordreport.ResultForDirectionalBackupVariable()
ResultForOverloadVariable
Provides access to the overload result for a given device and variable.
[ int error,
float result ] ComCoordreport.ResultForOverloadVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the result.
variable Variable for which to retrieve the result:
char Overcurrent characteristic
dir Tripping direction
Iset Overcurrent setpoint
Tset Overcurrent delay
result (out)
Value of the stored result.
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
5 The calculated value exceeded the calculated maximum current.
SEE ALSO
ComCoordreport.ResultForShortCircuitVariable(),
ComCoordreport.ResultForInstantaneousVariable(),
ComCoordreport.ResultForMaxCurrent()
314

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ResultForOverreachVariable
Provides access to the overreach result for a given device and variable.
[ int error,
float result ] ComCoordreport.ResultForOverreachVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the result.
variable Variable for which to retrieve the result:
X Polygonal reactance
R Polygonal phase-phase resistance
RE Polygonal phase-earth resistance
Z Circular impedance
phi Circular angle
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
result (out)
Value of the stored result.
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
2 The corresponding topological search failed.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
SEE ALSO
ComCoordreport.ResultForZoneVariable(),
ComCoordreport.ResultForDirectionalBackupVariable(),
ComCoordreport.ResultForNonDirectionalBackupVariable()
ResultForShortCircuitVariable
Provides access to the short-circuit result for a given device and variable.
[ int error,
float result ]
ComCoordreport.ResultForShortCircuitVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the result.
variable Variable for which to retrieve the result:
char Overcurrent characteristic
315

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
dir Tripping direction
Iset Overcurrent setpoint
Tset Overcurrent delay
result (out)
Value of the stored result.
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
5 The calculated value exceeded the calculated maximum current.
SEE ALSO
ComCoordreport.ResultForOverloadVariable(),
ComCoordreport.ResultForInstantaneousVariable(),
ComCoordreport.ResultForMaxCurrent()
ResultForZoneVariable
Provides access to the result for a given device, zone number and variable.
[ int error,
float result ] ComCoordreport.ResultForZoneVariable(DataObject device,
int zoneNumber,
str variable)
ARGUMENTS
device Device for which to retrieve the result.
zoneNumber
Zone number for which to retrieve the result (1-4).
variable Variable for which to retrieve the result:
X Polygonal reactance
R Polygonal phase-phase resistance
RE Polygonal phase-earth resistance
Z Circular impedance
phi Circular angle
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
result (out)
Value of the stored result.
316

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 The result is valid.
1 The result was not calculated or not found.
2 The corresponding topological search failed.
3 The corresponding topological search ended prematurely (e.g. end of network
reached).
4 The correponding equation required a nominal current and none could be deter-
mined.
SEE ALSO
ComCoordreport.ResultForOverreachVariable(),
ComCoordreport.ResultForDirectionalBackupVariable(),
ComCoordreport.ResultForNonDirectionalBackupVariable()
TopologyForDirectionalBackupVariable
Returns the associated directional backup topology for a given device and variable.
list ComCoordreport.TopologyForDirectionalBackupVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the topology.
variable Variable for which to retrieve the topology:
Tp Polygonal delay
Tc Circular delay
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForZoneVariable(),
ComCoordreport.TopologyForOverreachVariable(),
ComCoordreport.TopologyForNonDirectionalBackupVariable()
TopologyForFuseVariable
Returns the associated fuse topology for a given device and variable.
list ComCoordreport.TopologyForFuseVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the topology.
variable Variable for which to retrieve the topology:
Iset Overcurrent setpoint
RETURNS
Elements traversed by the topological search determining this variables result.
317

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComCoordreport.TopologyForMaxCurrent()
TopologyForInstantaneousVariable
Returns the associated instantaneous stage topology for a given device and variable.
list ComCoordreport.TopologyForInstantaneousVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the topology.
variable Variable for which to retrieve the topology:
Iset Overcurrent setpoint
Tset Overcurrent delay
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForOverloadVariable(),
ComCoordreport.TopologyForShortCircuitVariable(),
ComCoordreport.TopologyForMaxCurrent()
TopologyForMaxCurrent
Returns the associated maximum current topology for a given device.
list ComCoordreport.TopologyForMaxCurrent(DataObject device)
ARGUMENTS
device Device for which to retrieve the topology.
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForOverloadVariable(),
ComCoordreport.TopologyForShortCircuitVariable(),
ComCoordreport.TopologyForInstantaneousVariable()
TopologyForNonDirectionalBackupVariable
Returns the associated non-directional backup topology for a given device and variable.
list ComCoordreport.TopologyForNonDirectionalBackupVariable(DataObject device,
str variable)
318

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
device Device for which to retrieve the topology.
variable Variable for which to retrieve the topology:
Tp Polygonal delay
Tc Circular delay
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForZoneVariable(),
ComCoordreport.TopologyForOverreachVariable(),
ComCoordreport.TopologyForDirectionalBackupVariable()
TopologyForOverloadVariable
Returns the associated overload stage topology for a given device and variable.
list ComCoordreport.TopologyForOverloadVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the topology.
variable Variable for which to retrieve the topology:
Iset Overcurrent setpoint
Tset Overcurrent delay
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForShortCircuitVariable(),
ComCoordreport.TopologyForInstantaneousVariable(),
ComCoordreport.TopologyForMaxCurrent()
TopologyForOverreachVariable
Returns the associated overreach zone topology for a given device and variable.
list ComCoordreport.TopologyForOverreachVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the topology.
variable Variable for which to retrieve the topology:
X Polygonal reactance
R Polygonal phase-phase resistance
319

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RE Polygonal phase-earth resistance
Z Circular impedance
phi Circular angle
Tp Polygonal delay
Tc Circular delay
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForZoneVariable(),
ComCoordreport.TopologyForDirectionalBackupVariable(),
ComCoordreport.TopologyForNonDirectionalBackupVariable()
TopologyForShortCircuitVariable
Returns the associated short-circuit stage topology for a given device and variable.
list ComCoordreport.TopologyForShortCircuitVariable(DataObject device,
str variable)
ARGUMENTS
device Device for which to retrieve the topology.
variable Variable for which to retrieve the topology:
Iset Overcurrent setpoint
Tset Overcurrent delay
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForOverloadVariable(),
ComCoordreport.TopologyForInstantaneousVariable(),
ComCoordreport.TopologyForMaxCurrent()
TopologyForZoneVariable
Returns the associated topology for a given device, zone number and variable.
list ComCoordreport.TopologyForZoneVariable(DataObject device,
int zoneNumber,
str variable)
ARGUMENTS
device Device for which to retrieve the topology.
zoneNumber
Zone number for which to retrieve the topology (1-4).
variable Variable for which to retrieve the topology:
320

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
X Polygonal reactance
R Polygonal phase-phase resistance
RE Polygonal phase-earth resistance
Z Circular impedance
phi Circular angle
Tp Polygonal delay
Tc Circular delay
RETURNS
Elements traversed by the topological search determining this variables result.
SEE ALSO
ComCoordreport.TopologyForOverreachVariable(),
ComCoordreport.TopologyForDirectionalBackupVariable(),
ComCoordreport.TopologyForNonDirectionalBackupVariable()
TransferDirectionalBackupResultsTo
Transfers the results of the directional backup for the given variables to the device.
int ComCoordreport.TransferDirectionalBackupResultsTo(DataObject device,
str variables)
ARGUMENTS
device Device to transfer the results to.
variable Variables to transfer as semi-colon separated string:
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
RETURNS
0 Transfer did non succeed.
1 Result transfer successful.
SEE ALSO
ComCoordreport.TransferZoneResultsTo(),
ComCoordreport.TransferOverreachResultsTo(),
ComCoordreport.TransferNonDirectionalBackupResultsTo()
TransferNonDirectionalBackupResultsTo
Transfers the results of the non-directional backup for the given variables to the device.
int ComCoordreport.TransferNonDirectionalBackupResultsTo(DataObject device,
str variables)
321

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
device Device to transfer the results to.
variable Variables to transfer as semi-colon separated string:
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
RETURNS
0 Transfer did non succeed.
1 Result transfer successful.
SEE ALSO
ComCoordreport.TransferZoneResultsTo(),
ComCoordreport.TransferOverreachResultsTo(),
ComCoordreport.TransferDirectionalBackupResultsTo()
TransferOverreachResultsTo
Transfers the results of the overreach zone for the given variables to the device.
int ComCoordreport.TransferOverreachResultsTo(DataObject device,
str variables)
ARGUMENTS
device Device to transfer the results to.
variable Variables to transfer as semi-colon separated string:
X Polygonal reactance
R Polygonal phase-phase resistance
RE Polygonal phase-earth resistance
Z Circular impedance
phi Circular angle
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
RETURNS
0 Transfer did non succeed.
1 Result transfer successful.
SEE ALSO
ComCoordreport.TransferZoneResultsTo(),
ComCoordreport.TransferDirectionalBackupResultsTo(),
ComCoordreport.TransferNonDirectionalBackupResultsTo()
322

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
TransferResultsTo
Transfers the results for the given variables to one or more devices.
int ComCoordreport.TransferResultsTo(DataObject device,
str variables)
int ComCoordreport.TransferResultsTo(list devices,
str variables)
ARGUMENTS
devices Devices to transfer the results to.
variable Variables to transfer as semi-colon separated string:
X Polygonal reactance
R Polygonal phase-phase resistance
RE Polygonal phase-earth resistance
Z Circular impedance
phi Circular angle
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
char Overcurrent characteristic
Iset Overcurrent setpoint
Tset Overcurrent delay
RETURNS
0 At least one transfer did non succeed.
1 Result transfer successful.
TransferZoneResultsTo
Transfers the results of a particular zone for the given variables to the device.
int ComCoordreport.TransferZoneResultsTo(DataObject device,
int zoneNumber,
str variables)
ARGUMENTS
device Device to transfer the results to.
zoneNumber
Zone number for which to to transfer the results (1-4).
variable Variables to transfer as semi-colon separated string:
X Polygonal reactance
R Polygonal phase-phase resistance
RE Polygonal phase-earth resistance
Z Circular impedance
phi Circular angle
dir Tripping direction
Tp Polygonal delay
Tc Circular delay
323

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 Transfer did non succeed.
1 Result transfer successful.
SEE ALSO
ComCoordreport.TransferOverreachResultsTo(),
ComCoordreport.TransferDirectionalBackupResultsTo(),
ComCoordreport.TransferNonDirectionalBackupResultsTo()
### 5.4.15 ### ComCosim
Overview
PartitionNetwork
PartitionNetwork
Detects and defines regions usable for single-domain internal co-simulation. The regions are
displayed on the subpage ¨Regionsöf the ComCosim command window. Here, optimisation
parameters such as the number of regions and the minimum travel time of boundary elements
can be set too.
int ComCosim.PartitionNetwork()
RETURNS
0 on success, 1 otherwise.
### 5.4.16 ### ComDllmanager
Overview
Report
Report
Prints a status report of currently available external user-defined dlls (e.g. dpl, exdyn) to the
output window. (Same as pressing the ’Report’ button in the dialog.)
None ComDllmanager.Report()
324

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.17 ### ComDpl
Overview
CheckSyntax
Encrypt
Execute
GetExternalObject
GetInputParameterDouble
GetInputParameterInt
GetInputParameterString
IsEncrypted
ResetThirdPartyModule
SetExternalObject
SetInputParameterDouble
SetInputParameterInt
SetInputParameterString
SetThirdPartyModule
CheckSyntax
Checks the syntax and input parameter of the DPL script and all its subscripts.
int ComDpl.CheckSyntax()
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.Execute()
Encrypt
Encrypts a script and all its subscripts. An encrypted script can be executed without password
but decrypted only with password. If no password is given a ’Choose Password’ dialog appears.
int ComDpl.Encrypt([str password = ""],
[int removeObjectHistory = 1],
[int masterCode = 0])
ARGUMENTS
password (optional)
Password for decryption. If no password is given a ’Choose Password’ dialog
appears.
removeObjectHistory (optional)
Handling of unencrypted object history in database, e.g. used by project versions
or by undo:
0 Do not remove.
1 Do remove (default).
325

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
2 Show dialog and ask.
masterCode (optional)
Used for re-selling scripts. 3rd party licence codes already set in the script will be
overwritten by this value (default = 0).
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.IsEncrypted()
Execute
Executes the DPL script as subscript.
int ComDpl.Execute([input parameter])
ARGUMENTS
input parameter (optional)
All input parameter from the ’Basic Options’ page of the ’Edit’ dialog can be given
as arguments. If a parameter is not given then the value from the dialog is used.
The values from the dialog itself are not modified. These can be modified via
• ComDpl.SetInputParameterInt()
• ComDpl.SetInputParameterDouble()
• ComDpl.SetInputParameterString().
The arguments are not given by reference. Thus when a subscript changes the
value of a variable then the value from the main script is not changed.
RETURNS
For scripts without the use of Application.exit() the following values are returned:
0 On a successful execution.
1 An error occurred.
6 User hit the break button.
SEE ALSO
ComDpl.CheckSyntax()
GetExternalObject
Gets the external object defined in the ComDpl edit dialog.
[int error,
DataObject value] ComDpl.GetExternalObject(str name)
ARGUMENTS
name Name of the external object parameter.
value (out)
The external object.
326

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.SetExternalObject(), ComDpl.GetInputParameterInt(),
ComDpl.GetInputParameterDouble(), ComDpl.GetInputParameterString()
GetInputParameterDouble
Gets the double input parameter value defined in the ComDpl edit dialog.
[int error,
float value] ComDpl.GetInputParameterDouble(str name)
ARGUMENTS
name Name of the double input parameter.
value (out)
Value of the double input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.SetInputParameterDouble(), ComDpl.GetInputParameterInt(),
ComDpl.GetInputParameterString(), ComDpl.GetExternalObject()
GetInputParameterInt
Gets the integer input parameter value defined in the ComDpl edit dialog.
[int error,
int value ] ComDpl.GetInputParameterInt(str name)
ARGUMENTS
name Name of the integer input parameter.
value (out)
Value of the integer input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.SetInputParameterInt(), ComDpl.GetInputParameterDouble(),
ComDpl.GetInputParameterString(), ComDpl.GetExternalObject()
327

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetInputParameterString
Gets the string input parameter value defined in the ComDpl edit dialog.
[int error,
str value ] ComDpl.GetInputParameterString(str name)
ARGUMENTS
name Name of the string input parameter.
value (out)
Value of the string input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.SetInputParameterString(), ComDpl.GetInputParameterInt(),
ComDpl.GetInputParameterDouble(), ComDpl.GetExternalObject()
IsEncrypted
Returns the encryption state of the script.
int ComDpl.IsEncrypted()
RETURNS
1 Script is encrypted.
0 Script is not encrypted.
SEE ALSO
ComDpl.Encrypt()
ResetThirdPartyModule
Resets the third party licence. Only possible for non-encrypted scripts. Requires masterkey
licence for third party module currently set.
int ComDpl.ResetThirdPartyModule()
RETURNS
0 On success.
1 On error.
SetExternalObject
Sets the external object defined in the ComDpl edit dialog.
int ComDpl.SetExternalObject(str name,
DataObject value
)
328

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
name Name of the external object parameter.
value The external object.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.GetExternalObject(), ComDpl.SetInputParameterInt(),
ComDpl.SetInputParameterDouble(), ComDpl.SetInputParameterString()
SetInputParameterDouble
Sets the double input parameter value defined in the ComDpl edit dialog.
int ComDpl.SetInputParameterDouble(str name,
float value
)
ARGUMENTS
name Name of the double input parameter.
value Value of the double input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.GetInputParameterDouble(), ComDpl.SetInputParameterInt(),
ComDpl.SetInputParameterString(), ComDpl.SetExternalObject()
SetInputParameterInt
Sets the integer input parameter value defined in the ComDpl edit dialog.
int ComDpl.SetInputParameterInt(str name,
int value
)
ARGUMENTS
name Name of the integer input parameter.
value Value of the integer input parameter.
RETURNS
0 On success.
1 On error.
329

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComDpl.GetInputParameterInt(), ComDpl.SetInputParameterDouble(),
ComDpl.SetInputParameterString(), ComDpl.SetExternalObject()
SetInputParameterString
Sets the string input parameter value defined in the ComDpl edit dialog.
int ComDpl.SetInputParameterString(str name,
str value
)
ARGUMENTS
name Name of the string input parameter.
value Value of the string input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComDpl.GetInputParameterString(), ComDpl.SetInputParameterInt(),
ComDpl.SetInputParameterDouble(), ComDpl.SetExternalObject()
SetThirdPartyModule
Sets the third party licence to a specific value. Only possible for non-encrypted scripts with no
third party licence set so far. Requires masterkey licence for third party module to be set.
int ComDpl.SetThirdPartyModule(str companyCode,
str moduleCode
)
ARGUMENTS
companyCode
D isplay name or numeric value of company code.
moduleCode
D isplay name or numeric value of third party module.
RETURNS
0 On success.
1 On error.
330

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.18 ### ComFlickermeter
Overview
Execute
Execute
Calculates the short- and long-term flicker according to IEC 61000-4-15.
int ComFlickermeter.Execute()
RETURNS
0 OK
1 Error: column not found in file; other internal errors
2 Error: empty input file
3 Error: cannot open file
4 Internal error: matrix empty
### 5.4.19 ### ComGenrelinc
Overview
GetCurrentIteration
GetMaxNumIterations
GetCurrentIteration
The command returns the current iteration number of the ’Run Generation Adequacy’ command
(ComGenrel).
int ComGenrelinc.GetCurrentIteration()
RETURNS
Returns the current iteration number.
GetMaxNumIterations
The command returns the maximume number of iterations specified in the ’Run Generation
Adequacy’ command (ComGenrel).
int ComGenrelinc.GetMaxNumIterations()
RETURNS
Returns the maximum number of iterations.
331

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.20 ### ComGridtocim
Overview
AppendMessage
AssignCimRdfIds
ConvertAndExport
GetMessageDescription
GetMessageObject
GetMessageSeverity
GetNumberOfMessages
SetAuthorityUri
SetBoundaries
SetGridsToExport
AppendMessage
Appends the conversion message.
None ComGridtocim.AppendMessage(str severity,
str description,
str objectFullname
)
ARGUMENTS
severity Message severity.
description
Message description.
objectFullname
Full name of the object for which the message is reported, or type and name of
the object.
EXAMPLE
The following example appends the conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
gridtocim = app.GetFromStudyCase("ComGridtocim")
objectFullname = gridtocim.GetFullName()
gridtocim.AppendMessage("Warning","This is a sample message.",objectFullname)
AssignCimRdfIds
Assigns CIM RDF IDs for all PowerFactory objects in the active project.
int ComGridtocim.AssignCimRdfIds()
RETURNS
0 OK
1 Error: The active project was not found
2 Error: Duplicate CIM RDF IDs found in the active project
332

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
EXAMPLE
The following example sets CIM RDF IDs to all PowerFactory objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
gridtocim = app.GetFromStudyCase("ComGridtocim")
result = gridtocim.AssignCimRdfIds()
if result == 0:
app.PrintInfo("CIM RDF IDs are successfully assigned.")
elif result == 1:
app.PrintError("The active project was not found.")
elif result == 2:
app.PrintError("Duplicate CIM RDF IDs found in the active project.")
ConvertAndExport
Convert Grid to CIM and export CIM data to given file path without storing into database. If
no file path is provided, the file path from the corresponding CIM Data Export command in the
study will be used. In case of a validation error the export is not performed.
int ComGridtocim.ConvertAndExport([int validate])
int ComGridtocim.ConvertAndExport(str filePath,
[int validate])
ARGUMENTS
filePath File path for CIM data.
validate (optional)
Option to execute CIM Data Validation before export. If not provided, the validation
is executed. Possible values are
0 Do not validate
1 Validate
RETURNS
0 OK
1 Error: conversion failed
2 Error: export failed
EXAMPLE
This example converts the configured grids in the Grid to the CIM Conversion command, and
export the results to a specified ZIP archive.
import powerfactory
app = powerfactory.GetApplicationExt()
gridtocim = app.GetFromStudyCase("ComGridtocim")
error = gridtocim.ConvertAndExport("e:\export.zip", 1)
if error == 0:
app.PrintInfo("OK")
elif error == 1:
app.PrintError("Error: conversion failed")
else:
app.PrintError("Error: export failed")
333

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetMessageDescription
Returns the description from the selected conversion message.
str ComGridtocim.GetMessageDescription(int messageIndex)
ARGUMENTS
messageIndex
Index of the conversion message.
RETURNS
Message description.
EXAMPLE
The following example prints the description text from each conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
gridtocim = app.GetFromStudyCase("ComGridtocim")
nMessages = gridtocim.GetNumberOfMessages()
for i in range(nMessages):
descriptionText = gridtocim.GetMessageDescription(i)
app.PrintInfo("%s" % descriptionText)
GetMessageObject
Returns the object from the selected conversion message.
str ComGridtocim.GetMessageObject(int messageIndex)
ARGUMENTS
messageIndex
Index of the conversion message.
RETURNS
Object for which the message is reported.
EXAMPLE
The following example prints the object from each conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
gridtocim = app.GetFromStudyCase("ComGridtocim")
nMessages = gridtocim.GetNumberOfMessages()
for i in range(nMessages):
messageObject = gridtocim.GetMessageObject(i)
app.PrintInfo("%s" % messageObject)
334

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetMessageSeverity
Returns the severity of the selected conversion message.
str ComGridtocim.GetMessageSeverity(int messageIndex)
ARGUMENTS
messageIndex
Index of the conversion message.
RETURNS
Message severity.
EXAMPLE
The following example prints the severity for each conversion message.
import powerfactory
app = powerfactory.GetApplicationExt()
gridtocim = app.GetFromStudyCase("ComGridtocim")
nMessages = gridtocim.GetNumberOfMessages()
for i in range(nMessages):
severity = gridtocim.GetMessageSeverity(i)
app.PrintInfo("%s" % severity)
GetNumberOfMessages
Returns the number of conversion messages generated.
int ComGridtocim.GetNumberOfMessages()
RETURNS
Number of conversion messages.
EXAMPLE
The following example prints the number of conversion messages got for the last grid to CIM
conversion.
import powerfactory
app = powerfactory.GetApplicationExt()
gridtocim = app.GetFromStudyCase("ComGridtocim")
nMessages = gridtocim.GetNumberOfMessages()
app.PrintInfo("Number of messages: %d" % nMessages)
SetAuthorityUri
Sets the authority uri for a specific grid.
None ComGridtocim.SetAuthorityUri(DataObject grid,
str uri)
335

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
grid Grid for which the URI is to be set.
uri URI of the model authority to be set.
EXAMPLE
This example sets the URI of the model authority for all grids in Grid to the CIM Conversion
command in the active study case.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
grids = project.GetContents("*.ElmNet", 1)
gridtocim = app.GetFromStudyCase("ComGridtocim")
for grid in grids:
gridtocim.SetAuthorityUri(grid, "testUri")
SetBoundaries
Sets "Fictitious border grid" parameter on the grids.
None ComGridtocim.SetBoundaries(list grids)
ARGUMENTS
grids The grids to be set as boundary.
EXAMPLE
This example sets a selected grid as a boundary grid. The grid is selected in the grid variable
in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, grid] = script.GetExternalObject("grid")
boundaries = [grid] # create a list of boundary grids
gridtocim = app.GetFromStudyCase("ComGridtocim")
gridtocim.SetBoundaries(boundaries)
SetGridsToExport
Sets the grids as "Selected" and clears any previous setting.
None ComGridtocim.SetGridsToExport(list grids)
ARGUMENTS
grids The grids to be exported.
336

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
EXAMPLE
This example sets all non-boundary grids in the active project for conversion from grid to
CIM.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
gridsToExport = []
grids = project.GetContents("*.ElmNet", 1)
for grid in grids:
if grid.GetAttribute("fictborder") == 0:
gridsToExport.append(grid)
gridtocim = app.GetFromStudyCase("ComGridtocim")
gridtocim.SetGridsToExport(gridsToExport)
### 5.4.21 ### ComHostcap
Overview
CalcMaxHostedPower
CalcMaxHostedPower
The function executes predefined hosting capacty analysis command and returns the max.
hosted power (P, Q) at the given terminal. In addition, object where the violation has occured is
returned.
[int returnValue,
float P,
float Q,
violatedElement ] ComHostcap.CalcMaxHostedPower(DataObject terminal)
ARGUMENTS
terminal Hosting site.
P (out) Max. active power.
Q (out) Max. reactive power.
limitingComponent (out)
Element where the limiting violation occurs.
RETURNS
-1 Selected object is not a terminal.
0 Calculation OK. No violations.
1 Calculation failed.
2 Thermal violation.
3 Voltage violation.
4 Thermal and voltage violation.
337

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
5 Protection violation.
6 Power quality violation.
7 Base case violations.
8 Calculation interrupted.
### 5.4.22 ### ComImport
Overview
GetCreatedObjects
GetModifiedObjects
GetCreatedObjects
Returns the newly created objects after execution of a DGS import.
list ComImport.GetCreatedObjects()
RETURNS
Collection of objects that have been created during DGS import.
GetModifiedObjects
Returns the modified objects after execution of a DGS import.
list ComImport.GetModifiedObjects()
RETURNS
Collection of objects that have been modified during DGS import.
### 5.4.23 ### ComInc
Overview
CompileDynamicModelTypes
ZeroDerivative
CompileDynamicModelTypes
Compile automatically all relevant dynamic model types.
int ComInc.CompileDynamicModelTypes([int modelType = 0],
[int forceRebuild = 0],
[int outputLevel = 0])
338

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
modelType (optional)
0 All relevant dynamic model types are considered.
1 All relevant Modelica Model Types are considered.
2 All relevant DSL Model Types are considered.
forceRebuild (optional)
0 Dynamic model types already compiled and valid will not be recom-
piled.
1 Force all dynamic model types to be compiled.
outputLevel (optional)
0 No output messages regarding compilation of dynamic model types.
1 Warnings and error messages will be printed to the output window
regarding compilation of dynamic model types.
RETURNS
0 On success.
1 On success but some DSL Model Types will run interpreted.
2 On error.
ZeroDerivative
This function returns 1 if the state variable derivatives are less than the tolerance for the initial
conditions, provided that the Simulation method is set to RMS values and the Verify initial
conditions option is selected in the Calculation of initial conditions command. The tolerance
is defined on the Solver options page in the Maximum error for dynamic model equations field.
The function returns 0 if the aforementioned conditions are not met, or if at least one state
variable has a derivative larger than the tolerance.
int ComInc.ZeroDerivative()
RETURNS
0 At least one state variable has a derivative larger than the tolerance, or the re-
quired command options have not been set.
1 All state variable derivatives are less than the tolerance.
339

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.24 ### ComLdf
Overview
CheckControllers
DoNotResetCalc
EstimateOutage
Execute
IsAC
IsBalanced
IsDC
PrintCheckResults
SetOldDistributeLoadMode
CheckControllers
Check the conditions of all controllers based on available load flow results. The report will be
printed out in output window.
int ComLdf.CheckControllers()
RETURNS
Always return 1.
DoNotResetCalc
The load flow results will not be reset even the load flow calculation fails.
int ComLdf.DoNotResetCalc(int doNotReset)
ARGUMENTS
doNotReset
Specifies whether the results shall be reset or not.
0 Reset load flow results if load flow fails.
1 Load flow results will remain even load flow fails.
RETURNS
Always return 0.
EstimateOutage
Estimate the loading of all branches with outages of given set of branch elements.
int ComLdf.EstimateOutage(list branches,
int init
)
340

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
branches The branch elements to be in outage.
init Initialisation of sensitivities.
0 No need to calculate sensitivities; it assumes that sensitivities have
been calculated before hand.
1 Sensitivities will be newly calculated.
RETURNS
0 On success.
1 On error.
Execute
Performs a load flow analysis on a network. Results are displayed in the single line graphic and
available in relevant elements.
int ComLdf.Execute()
RETURNS
0 OK
1 Load flow failed due to divergence of inner loops.
2 Load flow failed due to divergence of outer loops.
IsAC
Check whether this load flow is configured as AC method or not.
int ComLdf.IsAC()
RETURNS
0 Is a DC method.
1 Is an AC method.
IsBalanced
Check whether this load flow command is configured as balanced or unbalanced.
int ComLdf.IsBalanced()
RETURNS
Returns true if the load flow is balanced.
IsDC
Check whether this load flow is configured as DC method or not.
int ComLdf.IsDC()
341

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 Is an AC method.
1 Is a DC method.
PrintCheckResults
Shows the verification report in the output window.
int ComLdf.PrintCheckResults()
RETURNS
Always return 1.
SetOldDistributeLoadMode
Set the old scaling mode in case of Distributed Slack by loads.
None ComLdf.SetOldDistributeLoadMode(int iOldMode)
ARGUMENTS
iOldMode The flag showing if the old model is used.
0 Use standard mode.
1 Use old mode.
### 5.4.25 ### ComLink
Overview
LoadMicroSCADAFile
ReceiveData
SendData
SentDataStatus
SetOPCReceiveQuality
SetSwitchShcEventMode
LoadMicroSCADAFile
Reads in a MicroSCADA snapshot file.
int ComLink.LoadMicroSCADAFile(str filename,
[int populate]
)
ARGUMENTS
filename name of the file to read
populate (optional)
determines whether new values should be populated to the network elements
(0=no, 1=yes)
342

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 On error.
ReceiveData
Reads and processes values for all (in PowerFactory configured) items from OPC server (OPC
only).
int ComLink.ReceiveData([int force])
ARGUMENTS
force (optional)
0 (default) Processes changed values (asynchronously) received by Pow-
erFactory via callback
1 Forces (synchronous) reading and processing of all values (independet
of value changes)
RETURNS
Number of read items
SendData
Sends values from configured measurement objects to OPC server (OPC only).
int ComLink.SendData([int force])
ARGUMENTS
force (optional)
0 (default) Send only data that have been changed and difference be-
tween old and new value is greater than configured deadband
1 Forces writing of all values (independet of previous value)
RETURNS
Number of written items
SentDataStatus
Outputs status of all items marked for sending to output window.
int ComLink.SentDataStatus()
RETURNS
Number of items configured for sending.
SetOPCReceiveQuality
Allows to override the actual OPC receive quality by this value. (Can be used for testing.)
int ComLink.SetOPCReceiveQuality(int quality)
343

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
quality new receive quality (bitmask)
RETURNS
0 On success.
1 On error.
SetSwitchShcEventMode
Configures whether value changes for switches are directly transferred to the object itself of
whether shc switch events shall be created instead.
None ComLink.SetSwitchShcEventMode(int enabled)
ARGUMENTS
enabled
0 Values are directly written to switches
1 For each value change a switch event will be created
### 5.4.26 ### ComMerge
Overview
CheckAssignments
Compare
CompareActive
CompareRecording
ExecuteRecording
ExecuteWithActiveProject
GetCorrespondingObject
GetModification
GetModificationResult
GetModifiedObjects
Merge
PrintComparisonReport
PrintModifications
Reset
SetAutoAssignmentForAll
SetObjectsToCompare
ShowBrowser
WereModificationsFound
CheckAssignments
Checks if all assignments are correct and merge can be done.
int ComMerge.CheckAssignments()
344

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 Cancelled by user.
2 Missing assignments found.
3 Conflicts found.
4 On other errors.
Compare
Starts a comparison according to the settings in this ComMerge object. The merge browser is
not shown.
int ComMerge.Compare()
RETURNS
0 On success.
1 On errors.
2 Cancelled by user.
CompareActive
Starts a comparison according to the settings in this ComMerge object. The merge browser is
not shown. Can compare with the active project.
int ComMerge.CompareActive()
RETURNS
0 On success.
1 On errors.
2 Cancelled by user.
CompareRecording
Starts a comparison according to the settings in this ComMerge object. Allows comparing to an
active target project and recording modifications in the active scenario and/or expansion stage
of the target project, but assignments are not set, the merge browser is not shown and no merge
is executed.
int ComMerge.CompareRecording()
RETURNS
0 On success.
1 On errors.
2 Cancelled by user.
345

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ExecuteRecording
Starts a comparison according to the settings in this ComMerge object and sets assignments,
shows the merge browser or merges automatically, depending on settings of this ComMerge.
Records modifications in the active scenario and/or expansion stage of the target project.
int ComMerge.ExecuteRecording()
RETURNS
0 On success.
1 Cancelled by user.
2 On other errors.
ExecuteWithActiveProject
Starts a comparison according to the settings in this ComMerge object and shows the merge
browser. Can compare with the active project.
None ComMerge.ExecuteWithActiveProject()
GetCorrespondingObject
Searches corresponding object for given object.
DataObject ComMerge.GetCorrespondingObject(DataObject sourceObj,
[int target]
)
ARGUMENTS
sourceObj
Object for which corresponding object is searched.
target
0 Get corresponding object from “Base” (default)
1 Get corresponding object from “1st”
2 Get corresponding object from “2nd”
RETURNS
object Corresponding object.
None Corresponding object not found.
GetModification
Gets kind of modification between corresponding objects of “Base” and “1st” or “2nd”.
int ComMerge.GetModification(DataObject sourceObj,
[int taget]
)
346

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
sourceObj
Object from any source for which modification is searched.
target
1 Get modification from “Base” to “1st” (default)
2 Get modification from “Base” to “2nd”
RETURNS
0 On error.
1 No modifications (equal).
2 Modified.
3 Added in “1st”/“2nd”.
4 Removed in “1st”/“2nd”.
GetModificationResult
Gets kind of modifications between compared objects in “1st” and “2nd”.
int ComMerge.GetModificationResult(DataObject obj)
ARGUMENTS
obj Object from any source for which modification is searched.
RETURNS
0 On error.
1 No modifications (equal).
2 Same modifications in “1st” and “2nd” (no conflict).
3 Different modifications in “1st” and “2nd” (conflict).
GetModifiedObjects
Gets all objects with a certain kind of modification.
list ComMerge.GetModifiedObjects(int modType,
[int modSource]
)
ARGUMENTS
modType
1 get unmodified objects
2 get modified objects
3 get added objects
4 get removed obejcts
modSource
1 consider modification between “Base” and “1st” (default)
2 consider modification between “Base” and “2nd”
347

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
Set with matching objects.
Unmodified, modified and added objects are always from given “modSource”, removed ob-
jects are always from “Base” .
Merge
Checks assignments, merges modifications according to assignments into target and prints
merge report to output window.
None ComMerge.Merge(int printReport)
ARGUMENTS
printReport
1 print merge report
0 do not print merge report
always set to 0 in paste and split mode
PrintComparisonReport
Prints the modifications of all compared objects as a report to the output window.
None ComMerge.PrintComparisonReport(int mode)
ARGUMENTS
mode
0 no report
1 only modified compare objects
2 all compare objects
PrintModifications
Prints modifications of given objects (if any) to the output window.
int ComMerge.PrintModifications(list objs)
int ComMerge.PrintModifications(DataObject obj)
ARGUMENTS
objs Set of objects for which the modifications are printed.
obj Object for which the modifications are printed.
RETURNS
0 On error: object(s) not found in comparison.
1 On success: modifications were printed.
348

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
Reset
Resets/clears and deletes all temp. object sets, created internally for the comparison.
None ComMerge.Reset()
SetAutoAssignmentForAll
Sets the assignment of all compared objects automatically.
None ComMerge.SetAutoAssignmentForAll(int conflictVal)
ARGUMENTS
conflictVal
Assignment of compared objects with undefined automatic values (e.g. conflicts)
0 no assignment
1 assign from “Base”
2 assign from 1st
3 assign from 2nd
SetObjectsToCompare
Sets top level objects for comparison.
None ComMerge.SetObjectsToCompare(DataObject base,
[DataObject first,]
[DataObject second]
)
ARGUMENTS
base Top level object to be set as “Base”
first Top level object to be set as “1st”
second Top level object to be set as “2nd”
ShowBrowser
Shows merge browser with initialized settings and all compared objects. Can only be called
after a comparison was executed.
int ComMerge.ShowBrowser()
RETURNS
0 The browser was left with ok button.
1 The browser was left with cancel button.
2 On error.
WereModificationsFound
Checks, if modifications were found in comparison.
int ComMerge.WereModificationsFound()
349

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 All objects in comparison are equal.
1 Modifications found in comparison.
### 5.4.27 ### ComMot
Overview
GetMotorConnections
GetMotorSwitch
GetMotorTerminal
GetMotorConnections
Finds the cables connecting the motor to the switch.
list ComMot.GetMotorConnections(DataObject motor)
ARGUMENTS
motor The motor element
RETURNS
Returns the set of cables connecting the motor to the switch.
GetMotorSwitch
Finds the switch which will connect the motor to the network.
DataObject ComMot.GetMotorSwitch(DataObject motor)
ARGUMENTS
motor The motor element
RETURNS
Returns the switch element.
GetMotorTerminal
Finds the terminal to which the motor will be connected.
DataObject ComMot.GetMotorTerminal(DataObject motor)
ARGUMENTS
motor The motor element
RETURNS
Returns the terminal element.
350

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.28 ### ComNmink
Overview
AddRef
Clear
GenerateContingenciesForAnalysis
GetAll
AddRef
Adds shortcuts to the objects to the existing selection.
None ComNmink.AddRef(DataObject O)
None ComNmink.AddRef(list S)
ARGUMENTS
O(optional)
an object
S(optional)
a Set of objects
Clear
Delete all contents, i.e. to empty the selection.
None ComNmink.Clear()
GenerateContingenciesForAnalysis
Generates Contingencies for Contingency Analysis. Similar to calling ’Execute’ but does not
pop-up the contingency command.
int ComNmink.GenerateContingenciesForAnalysis()
RETURNS
0 On success.
1 On error.
GetAll
Returns all objects which are of the class 'ClassName'.
list ComNmink.GetAll(str className)
ARGUMENTS
className
The object class name.
351

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
The set of objects
### 5.4.29 ### ComOmr
Overview
GetFeeders
GetOMR
GetRegionCount
GetFeeders
Get all feeders for which optimal manual switches have been determined. This function can be
used after execution of an Optimal Manual Restoration command only.
list ComOmr.GetFeeders()
RETURNS
The set of all feeders used for optimisation.
GetOMR
Get terminal and connected optimal manual switches determined by the optimisation for the
given feeder and its region(pocket) of the given index. For a detailed description of a pocket,
please consult the manual. This function can be used after execution of an Optimal Manual
Restoration command only.
list ComOmr.GetOMR(DataObject arg0,
int arg1
)
ARGUMENTS
arg0 The feeder to derive the resulting optimal terminal with its connected (optimal)
manual switches for.
arg1 The index of the region(pocket) inside the given feeder to derive the resulting
optimal terminal with its connected (optimal) manual switches for.
RETURNS
The resulting optimal terminal with its connected (optimal) manual switches for the region in
the feeder.
GetRegionCount
Get total number of regions(pockets) separated by infeeding point, feeder ends and certain
switches for the provided feeder. For a detailed description of a pocket, please consult the
manual. This function can be used after execution of an Optimal Manual Restoration command
only.
int ComOmr.GetRegionCount(DataObject feeder)
352

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
feeder Feeder to derive number of regions(pockets) for.
RETURNS
Number of regions(pockets) for the feeder.
### 5.4.30 ### ComOpc
Overview
GetCertificatePath
ReceiveData
SendData
GetCertificatePath
Gets the path to the PowerFactory certificate (OpenSSL file in DER format) used for the OPC
communication. The certificate is always placed in the workspace directory of the running
PowerFactory instance.
str ComOpc.GetCertificatePath([int create = 0])
ARGUMENTS
create (optional)
0 Do not create the certificate if it does not exist (default).
1 Create the certificate if it does not exist or has expired.
2 Always recreate the certificate.
RETURNS
The path to the certificate file. The string is empty if the certificate file does not exist.
ReceiveData
Reads and processes values for all (in PowerFactory configured) items from OPC server (OPC
only).
int ComOpc.ReceiveData([int force])
ARGUMENTS
force (optional)
1 Forces (synchronous) reading and processing of all values (independet
of value changes)
RETURNS
1 if successfully received data -1 if an error occurred -2 if the link is not connected
353

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SendData
Sends values from configured measurement objects to OPC server (OPC only).
int ComOpc.SendData([int force])
ARGUMENTS
force (optional)
0 (default) Send only data that have been changed and difference be-
tween old and new value is greater than configured deadband
1 Forces writing of all values (independet of previous value)
RETURNS
1 if successfully received data -1 if an error occurred -2 if the link is not connected
### 5.4.31 ### ComOutage
Overview
ContinueTrace
ExecuteTime
GetObject
RemoveEvents
SetObjs
StartTrace
StopTrace
ContinueTrace
Continue the next step of the trace.
int ComOutage.ContinueTrace()
RETURNS
0 On success.
̸= 0 On error.
ExecuteTime
Execute contingency (with multiple time phase) for the given time.
int ComOutage.ExecuteTime(float time)
ARGUMENTS
time the given time to be executed.
RETURNS
= 0 On success.
̸= 0 On error.
354

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetObject
Get the element stored in line number “line” in the table of ComOutage. The line index starts
with 0.
DataObject ComOutage.GetObject(int line)
ARGUMENTS
line line index, if index exceeds the range None is returned
RETURNS
the element of line “line” in the table.
RemoveEvents
Remove all events defined in this contingency.
None ComOutage.RemoveEvents ([int info])
None ComOutage.RemoveEvents (str type)
None ComOutage.RemoveEvents (int info, str type)
None ComOutage.RemoveEvents (str type, int info)
ARGUMENTS
type
none Hidden objects are ignored and not added to the set
'Lod' remove all EvtLod
'Gen' remove all EvtGen
'Switch' remove all EvtSwitch
info(optional)
1 show info message in output window (default)
0 do not show info message
SetObjs
To fill up the "interrupted components" with given elements.
Sets the list of objects according to S.
int ComOutage.SetObjs(list S)
ARGUMENTS
S the set of objects
RETURNS
0 On success.
1 On error.
StartTrace
Start trace all post fault events of this contingency.
int ComOutage.StartTrace()
355

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
= 0 On success.
̸= 0 On error.
StopTrace
To stop the trace.
int ComOutage.StopTrace([int msg])
ARGUMENTS
msg (optional)
Emit messages or not.
0 Suppress messages.
1 Emit messages.
RETURNS
= 0 On success.
̸= 0 On error.
### 5.4.32 ### ComPfdimport
Overview
GetImportedObjects
GetImportedObjects
Returns the imported objects of last execution of command.
list ComPfdimport.GetImportedObjects()
RETURNS
Returns the imported objects of the last execution of the command.
### 5.4.33 ### ComPrjconnector
Overview
GetSuccesfullyConnectedItems
GetUnsuccesfullyConnectedItems
356

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetSuccesfullyConnectedItems
Returns a list of elements which were correctly processed in the last run of the command
list ComPrjconnector.GetSuccesfullyConnectedItems()
GetUnsuccesfullyConnectedItems
Returns a list of elements which were not correctly processed in the last run of the command
list ComPrjconnector.GetUnsuccesfullyConnectedItems()
### 5.4.34 ### ComProtgraphic
Overview
AddToUpdatePages
ClearUpdatePages
AddToUpdatePages
Adds pages (*.SetVipage) to the user-defined selection of plot pages to update.
None ComProtgraphic.AddToUpdatePages(list pages)
ClearUpdatePages
Clears the user-defined selection of plot pages to update.
None ComProtgraphic.ClearUpdatePages()
### 5.4.35 ### ComPvcurves
Overview
FindCriticalBus
FindCriticalBus
Returns the critical bus for a given PV-Curve result file. The critical bus is the one with the
highest gradient at the last iteration. If a bus is found, whose voltage drop is twice as high, as
the one with the highest gradient, the bus with the higher voltage drop is the critical one.
DataObject ComPvcurves.FindCriticalBus(DataObject resultfile)
357

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.36 ### ComPython
Overview
GetExternalObject
GetInputParameterDouble
GetInputParameterInt
GetInputParameterString
SetExternalObject
SetInputParameterDouble
SetInputParameterInt
SetInputParameterString
GetExternalObject
Gets the external object defined in the ComPython edit dialog.
[int error,
DataObject value] ComPython.GetExternalObject(str name)
ARGUMENTS
name Name of the external object parameter.
value (out)
The external object.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComPython.SetExternalObject(), ComPython.GetInputParameterInt(),
ComPython.GetInputParameterDouble(), ComPython.GetInputParameterString()
GetInputParameterDouble
Gets the double input parameter value defined in the ComPython edit dialog.
[int error,
float value] ComPython.GetInputParameterDouble(str name)
ARGUMENTS
name Name of the double input parameter.
value (out)
Value of the double input parameter.
RETURNS
0 On success.
1 On error.
358

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComPython.SetInputParameterDouble(), ComPython.GetInputParameterInt(),
ComPython.GetInputParameterString(), ComPython.GetExternalObject()
GetInputParameterInt
Gets the integer input parameter value defined in the ComPython edit dialog.
[int error,
int value ] ComPython.GetInputParameterInt(str name)
ARGUMENTS
name Name of the integer input parameter.
value (out)
Value of the integer input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComPython.SetInputParameterInt(), ComPython.GetInputParameterDouble(),
ComPython.GetInputParameterString(), ComPython.GetExternalObject()
GetInputParameterString
Gets the string input parameter value defined in the ComPython edit dialog.
[int error,
str value ] ComPython.GetInputParameterString(str name)
ARGUMENTS
name Name of the string input parameter.
value (out)
Value of the string input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComPython.SetInputParameterString(), ComPython.GetInputParameterInt(),
ComPython.GetInputParameterDouble(), ComPython.GetExternalObject()
SetExternalObject
Sets the external object defined in the ComPython edit dialog.
int ComPython.SetExternalObject(str name,
DataObject value
)
359

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
name Name of the external object parameter.
value The external object.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComPython.GetExternalObject(), ComPython.SetInputParameterInt(),
ComPython.SetInputParameterDouble(), ComPython.SetInputParameterString()
SetInputParameterDouble
Sets the double input parameter value defined in the ComPython edit dialog.
int ComPython.SetInputParameterDouble(str name,
float value
)
ARGUMENTS
name Name of the double input parameter.
value Value of the double input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComPython.GetInputParameterDouble(), ComPython.SetInputParameterInt(),
ComPython.SetInputParameterString(), ComPython.SetExternalObject()
SetInputParameterInt
Sets the integer input parameter value defined in the ComPython edit dialog.
int ComPython.SetInputParameterInt(str name,
int value
)
ARGUMENTS
name Name of the integer input parameter.
value Value of the integer input parameter.
RETURNS
0 On success.
1 On error.
360

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SEE ALSO
ComPython.GetInputParameterInt(), ComPython.SetInputParameterDouble(),
ComPython.SetInputParameterString(), ComPython.SetExternalObject()
SetInputParameterString
Sets the string input parameter value defined in the ComPython edit dialog.
int ComPython.SetInputParameterString(str name,
str value
)
ARGUMENTS
name Name of the string input parameter.
value Value of the string input parameter.
RETURNS
0 On success.
1 On error.
SEE ALSO
ComPython.GetInputParameterString(), ComPython.SetInputParameterInt(),
ComPython.SetInputParameterDouble(), ComPython.SetExternalObject()
### 5.4.37 ### ComRed
Overview
LdfEquivalentVerification
ReductionInMemory
ResetReductionInMemory
SimEquivalentVerification
LdfEquivalentVerification
Right after Network Reduction execution, get the verification results of the load flow equivalents.
int ComRed.LdfEquivalentVerification()
RETURNS
-1 Calculation is not available or the varification is not enabled.
0 The reduced network is equivalent to the original network.
1 The load flow doesn’t converge after reduction.
2 The load flow converges after reduction but the results differ from original net-
work.
361

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ReductionInMemory
Execute network reduction in memory, no change to database. Note: afterwards, the function
ResetReductionInMemory() must be called to revert the reduction.
int ComRed.ReductionInMemory()
RETURNS
Returns 0 if successfully executed.
ResetReductionInMemory
Restore the network back to original after reduction in memory.
void ComRed.ResetReductionInMemory()
SimEquivalentVerification
Right after Network Reduction execution, get the verification results of the dynamic simulation
equivalents.
int ComRed.SimEquivalentVerification()
RETURNS
-1 Calculation is not available or the varification cannot be carried out.
0 The reduced network is equivalent to the original network.
1 The dynamic simulation fails after reduction.
2 The dynamic simulation works after reduction but the results differ from original
network.
### 5.4.38 ### ComRel3
Overview
AnalyseElmRes
ExeEvt
OvlAlleviate
RemoveEvents
RemoveOutages
ValidateConstraints
AnalyseElmRes
Evaluate the results object created by the last calculation.
int ComRel3.AnalyseElmRes([int error])
ARGUMENTS
error (optional)
0 do not display an error message (default)
1 display error messages in case of errors
362

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
= 0 On success.
̸= 0 On error.
ExeEvt
Executes a given event.
None ComRel3.ExeEvt([DataObject event])
ARGUMENTS
event The event that shall be executed.
OvlAlleviate
Performs an overload alleviation for given events.
int ComRel3.OvlAlleviate([list preCalcEvents])
ARGUMENTS
preCalcEvents (optional)
The events which will be executed before the calculation.
RETURNS
0 On success.
1 Failure in load flow.
2 No overloading detected.
> 2 On error.
RemoveEvents
Removes all events stored in all contingencies (*.ComContingency) inside the reliability com-
mand.
None ComRel3.RemoveEvents()
RemoveOutages
Removes all contingency definitions (*.ComContingencies) stored inside the reliability com-
mand.
None ComRel3.RemoveOutages([int msg])
ARGUMENTS
msg( optional)
1 Show info message in output window (default value).
0 Do not emit messages.
363

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ValidateConstraints
Checks if the restoration of a contingency violates any constraint according to the current
settings of the reliability calculation. These do not necessarily have to be the settings used
during calculation. Of course the selected calculation method of ComRel3 has to be ’Load flow
analysis’ to check for constraint violations.
int ComRel3.ValidateConstraints(DataObject contingency)
ARGUMENTS
contingency
The contingency which will be checked for constraint violations.
RETURNS
0 No constraint violations, or all constraint violations could be solved.
1 Constraints are violated.
−1 Contingency not valid.
−2 Load flow did not converge.
−3 Network error.
### 5.4.39 ### ComRelpost
Overview
CalcContributions
GetContributionOfComponent
CalcContributions
Calculates the contributions to load interruptions of the loads that are passed to this function.
The loads can be e.g. inside a feeder or a zone as well. If nothing is passed as input all loads
will be analysed.
int ComRelpost.CalcContributions([list elements])
ARGUMENTS
elements (optional)
Elements (Loads) for which the contributions shall be calculated (default: all loads,
if no argument is passed).
RETURNS
0 Calculation successful.
1 On error.
GetContributionOfComponent
Gets the contributions of a component to a certain reliability indice.
float ComRelpost.GetContributionOfComponent(int componentNr,
str indice)
364

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
componentNr 1. Lines
2. Cables
3. Transformers
4. Busbars
5. Generators
6. Common Modes
7. Double Earth Faults
indice Avalaible indices are: ’SAIFI’, ’SAIDI’, ’ASIFI’, ’ASIDI’, ’ENS’, ’EIC’
RETURNS
The contribution of this component to this reliability indice.
### 5.4.40 ### ComRelreport
Overview
GetContingencies
GetContributionOfComponent
GetContingencies
Gets all contingencies of reliability for reporting.
list ComRelpost.GetContingencies()
RETURNS
All contingencies of reliability for reporting.
GetContributionOfComponent
Is described in ComRelpost.GetContributionOfComponent().
float ComRelreport.GetContributionOfComponent(int componentNr,
str indice)
### 5.4.41 ### ComReltabreport
Overview
GetContingencies
GetContributionOfComponent
365

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetContingencies
Gets all contingencies of reliability for reporting.
list ComReltabreport.GetContingencies()
RETURNS
All contingencies of reliability for reporting.
GetContributionOfComponent
Is described in ComRelpost.GetContributionOfComponent().
float ComReltabreport.GetContributionOfComponent(int componentNr,
str indice)
### 5.4.42 ### ComReport
Overview
ExecuteWithCustomSelection
SetParameter
ExecuteWithCustomSelection
Executes report generation with the given reports as well as front matter and header/footer
template.
This method allows to override the regular report selection configured for the currently active
calculation as well as the configured front matter and header/footer template, with a freely
defined selection.
Since virtually any report templates can be selected (even those that were not designed for the
currently active calculation), this method should be employed by experienced users only.
int ComReport.ExecuteWithCustomSelection(list reports,
[DataObject frontMatter],
[DataObject headerFooter])
ARGUMENTS
reports The reports to be selected.
frontMatter (optional)
The front matter template to be used. If not given, no front matter will be selected.
headerFooter (optional)
The header/footer template to be used. If not given, no header/footer will be
selected.
RETURNS
The same return value as a regular ’Execute’ call.
366

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SetParameter
Overrides the initial value of the given report’s parameter with the given value.
This method is the scripting equivalent of overriding the value of a report parameter in the Report
Generation command (ComReport) dialog and should only be employed by experienced users.
int ComReport.SetParameter(DataObject report,
str parameterIdentifier,
int|float|str value)
ARGUMENTS
report The report that provides the desired parameter.
parameterIdentifier
The identifier (not the localised name) of the parameter.
value The new value for the parameter.
RETURNS
An error code. Possible values are
0 No error has occurred, the parameter has been successfully set.
1 The given object is not a report template (either a null reference or not of class
IntReport).
2 There is no valid report parameter with the given identifier.
3 The data type of the given value cannot be converted to the data type of the
parameter.
4 The data type of the given value is not supported by this method.
### 5.4.43 ### ComRes
Overview
ExportFullRange
FileNmResNm
ExportFullRange
Executes the export command for the whole data range.
None ComRes.ExportFullRange()
FileNmResNm
Sets the filename for the data export to the name of the result object being exported (classes:
ElmRes, IntComtrade)
None ComRes.FileNmResNm()
367

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.44 ### ComShc
Overview
ExecuteRXSweep
GetFaultType
GetOverLoadedBranches
GetOverLoadedBuses
ExecuteRXSweep
Calculates RX Sweep. If no impedance passed, the value from the command shall be used. If
argument passed then the impedance changes are stored to the command (Rf, Xf).
int ComShc.ExecuteRXSweep()
int ComShc.ExecuteRXSweep(float Zr,
float Zi
)
ARGUMENTS
Zr Impedance real part
Zi Impedance imaginary part
RETURNS
= 0 On success.
̸= 0 On error.
GetFaultType
Returns the short-circuit fault type.
int ComShc.GetFaultType()
RETURNS
0 three phase fault
1 single phase to ground
2 two phase fault
3 two phase to ground fault
4 three phase unbalanced fault
5 single phase to neutral fault
6 single phase, neutral to ground fault
7 two phase to neutral fault
8 two phase, neutral to ground fault
9 three phase to neutral fault
10 three phase, neutral to ground fault
20 DC fault
368

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetOverLoadedBranches
Get overloaded branches after a short-circuit calculation.
[int error,
list branches] ComShc.GetOverLoadedBranches(float ip,
float ith)
ARGUMENTS
ip Max. peak-current loading, in %
ith Max. thermal loading, in %
branches (out)
Set of branches which are checked
RETURNS
= 0 On error or 0 branches found.
̸= 0 Number of branches.
EXAMPLE
GetOverLoadedBuses
Get overloaded buses after a short-circuit calculation.
[int error,
list buses] ComShc.GetOverLoadedBuses(float ip,
float ith)
ARGUMENTS
ip Max. peak-current loading, in %
ith Max. thermal loading, in %
buses (optional, out)
Set of buses which are checked
RETURNS
= 0 On error or 0 buses found.
̸= 0 Number of buses.
EXAMPLE
369

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.45 ### ComShctrace
Overview
BlockSwitch
ExecuteAllSteps
ExecuteInitialStep
ExecuteNextStep
GetBlockedSwitches
GetCurrentTimeStep
GetDeviceSwitches
GetDeviceTime
GetNonStartedDevices
GetStartedDevices
GetSwitchTime
GetTrippedDevices
NextStepAvailable
BlockSwitch
Blocks a switch from operating for the remainder of the trace.
int ComShctrace.BlockSwitch(DataObject switchDevice)
ARGUMENTS
switchDevice
Switch device to block.
RETURNS
0 Switch can not be blocked (e.g. because it already operated).
1 Switch is blocked.
ExecuteAllSteps
Executes all steps of the short circuit trace. This function requires the trace to be already
running
int ComShctrace.ExecuteAllSteps()
RETURNS
0 No error occurred, trace is complete.
!=0 An error occurred, calculation was reset.
SEE ALSO
ComShctrce.ExecuteInitialStep()
ExecuteInitialStep
Executes the first step of the short circuit trace.
int ComShctrace.ExecuteInitialStep()
370

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 No error occurred, the short-circuit trace is now running.
!=0 An error occurred, calculation was reset.
ExecuteNextStep
Executes the next step of the short circuit trace. This function requires the trace to be already
running
int ComShctrace.ExecuteNextStep()
RETURNS
0 No error occurred, step was executed .
!=0 An error occurred, calculation was reset.
SEE ALSO
ComShctrce.ExecuteInitialStep()
GetBlockedSwitches
Returns all switches which are currently blocked.
list ComShctrace.GetBlockedSwitches()
RETURNS
All blocked switches.
GetCurrentTimeStep
Returns the current time step of the trace in seconds.
int ComShctrace.GetCurrentTimeStep()
RETURNS
The current time step in [s].
GetDeviceSwitches
Returns all switches operated by a protection device.
list ComShctrace.GetDeviceSwitches(DataObject device)
ARGUMENTS
device Protection device to get the switches for.
RETURNS
All switches devices operated by the protection device.
371

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetDeviceTime
Returns the time a protection device operated or will operate at.
int ComShctrace.GetDeviceTime(DataObject device)
ARGUMENTS
device Protection device to get the time for.
RETURNS
The tripping time of the device itself, if the device already tripped, or the prospective tripping
time.
GetNonStartedDevices
Returns all protection devices which are not started.
list ComShctrace.GetNonStartedDevices()
RETURNS
All protection devices which are not started.
GetStartedDevices
Returns all started but not yet tripped protection devices.
list ComShctrace.GetStartedDevices()
RETURNS
All started but not yet tripped protection devices.
GetSwitchTime
Returns the time a switch device operated or will operate at.
int ComShctrace.GetSwitchTime(DataObject device,
DataObject switchDevice
)
ARGUMENTS
device Reference protection device for the switch.
device Switch device to get the time for.
RETURNS
The tripping time of the switch device, based on the tripping time of the reference protection
device. If the switch already operated, the time of operation will be returned.
GetTrippedDevices
Returns all protection devices already tripped.
list ComShctrace.GetTrippedDevices()
372

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
All protection devices already tripped.
NextStepAvailable
Indicates whether or not a next time step can be executed.
int ComShctrace.NextStepAvailable()
RETURNS
0 Next step is not available, the trace is completed.
1 A next step is available.
### 5.4.46 ### ComSim
Overview
GetSimulationTime
GetTotalWarnA
GetTotalWarnB
GetTotalWarnC
GetViolatedScanModules
LoadSnapshot
SaveSnapshot
GetSimulationTime
Get the actual simulation time if the initial conditions are calculated.
int ComSim.GetSimulationTime()
RETURNS
Returns the simulation time in seconds. If the initial conditions are not calculated, then the
function returns ’nan’.
GetTotalWarnA
Returns the total number of type-A (serious) warnings related to the time-domain simulation.
int ComSim.GetTotalWarnA()
RETURNS
Returns the total number of type-A (serious) warnings.
GetTotalWarnB
Returns the total number of type-B (moderate) warnings related to the time-domain simulation.
int ComSim.GetTotalWarnB()
373

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
Returns the total number of type-B (moderate) warnings.
GetTotalWarnC
Returns the total number of type-C (minor) warnings related to the time-domain simulation.
int ComSim.GetTotalWarnC()
RETURNS
Returns the total number of type-C (minor) warnings.
GetViolatedScanModules
Returns a set of scan modules of which each have at least one violation.
list ComSim.GetViolatedScanModules()
RETURNS
Returns a set of scan modules of which each have at least one violation.
LoadSnapshot
Load the state of a dynamic simulation from a file.
int ComSim.LoadSnapshot([string snapshotFilePath], [int suppressUserMessage])
DEPRECATED NAMES
LoadSimulationState
ARGUMENTS
snapshotFilePath (optional)
The snapshot file to load. If no file is specified, the last snapshot stored in the
memory is used. (default = ”)
suppressUserMessage (optional)
Pop-up suppression level:
0 No pop-up suppression. All pop-ups are shown. (default)
1 The pop-up asking for data overwrite is suppressed.
2 All pop-ups are suppressed.
RETURNS
0 Saved simulation state has been loaded.
1 Saved simulation state cannot be loaded.
2 Saved simulation state does not match actual model. Calculation will be reset.
SaveSnapshot
Save the state of a dynamic simulation to memory and to a file.
int ComSim.SaveSnapshot(string snapshotFilePath, [int suppressUserMessage])
374

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
DEPRECATED NAMES
SaveSimulationState
ARGUMENTS
snapshotFilePath (optional)
The snapshot file to save. If no file is specified, the last snapshot is saved in the
non-persistent memory slot. (default = ”)
suppressUserMessage (optional)
The pop-up window asking for file overwriting is not displayed if this value is set to
1. (default = 0)
RETURNS
0 OK
1 Error
### 5.4.47 ### ComSimoutage
Overview
AddCntcy
AddContingencies
AddRas
ClearCont
CreateFaultCase
Execute
ExecuteAndCheck
GetNTopLoadedElms
MarkRegions
RemoveAllRas
RemoveContingencies
RemoveRas
Reset
SetLimits
Update
AddCntcy
Executes an (additional) ComOutage, without resetting results. The results of the outage
analysis will be added to the intermediate results. Object “O” must be a ComOutage object.
If the outage definition has already been analyzed, it will be ignored. The ComOutage will be
renamed to “name” when “name” is given.
int ComSimoutage.AddCntcy(DataObject O,
[str name]
)
ARGUMENTS
O The ComOutage object
name A name for the outage
375

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 On error.
AddContingencies
Adds contingencies for fault cases/groups selected by the user to the command. Shows a modal
window with the list of available fault cases and groups. Functionality as “Add Cases/Groups”
button in dialog.
None ComSimoutage.AddContingencies()
AddRas
Adds a reference to a given IntRas to the ComSimoutage.
int ComSimoutage.AddRas(DataObject ras)
ARGUMENTS
ras The IntRas object
RETURNS
0 If the reference to the IntRas has been added.
1 If the reference to the IntRas has already been there or on error.
ClearCont
Reset existing contingency analysis results and delete existing contingency cases.
int ComSimoutage.ClearCont()
RETURNS
0 On success.
1 On error.
CreateFaultCase
Create fault cases from the given elements.
int ComSimoutage.CreateFaultCase(list elms,
int mode,
[int createEvt],
[DataObject folder]
)
ARGUMENTS
elms Selected elements to create fault cases.
mode How the fault cases are created:
0 Single fault case containing all elements.
376

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
1 n-1 (multiple cases).
2 n-2 (multiple cases).
3 Collecting coupling elements and create fault cases for line couplings.
createEvt (optional)
Switch event:
0 Do NOT create switch events.
1 Create switch events.
folder (optional)
Folder in which the fault case is stored.
RETURNS
0 On success.
1 On error.
Execute
Execute contingency analysis.
int ComSimoutage.Execute()
RETURNS
0 On success.
1 On error.
ExecuteAndCheck
Executes contingency analysis and checks the violated constraints. The constraints are defined
in models, such as maximum and minimum voltage of buses, maximum loading of lines etc.
On the first occured constraint violation, the further contingency execution will be terminated,
making the calculation faster, but with less information.
int ComSimoutage.ExecuteAndCheck([int workMode,]
[int initMode,]
[int considerOPFflags,]
[int considerVstep]
)
ARGUMENTS
workMode (optional)
the mode how the contingency analysis is executed; default is 0
0 Normal execution (doesn’t check limits, write results file)
1 Check constraints (thermal loading, bus voltage range) and terminate
execution if violates any limit, writes result file
2 Check constraints (thermal loading, bus voltage range) and terminate
execution if violates any limit, does not write result file
3 Check thermal loading only and terminate execution if violates any
limit, writes result file
4 Check thermal loading only and terminate execution if violates any
limit, does not write result file
377

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
5 Check voltage limits only and terminate execution if violates any limit,
writes result file
6 Check voltage limits only and terminate execution if violates any limit,
does not write result file
7 Neither loading nor voltage limits are checked and terminate execution
if any contingency fails, writes result file
8 Neither loading nor voltage limits are checked and terminate execution
if any contingency fails, does not write result file
initMode (optional)
the mode how the contingency analysis is initialised; default is 0
0 full initialisation, new topology rebuild, and update all contingencies
1 new topology rebuild, but skip updating all contingencies
2 no topology rebuild, and no contingency update, which is the fastest
mode
considerOPFflags (optional)
whether the voltage limit settings on OPF page will be considered or not; default
is 1
0 the settings on OPF page are not considered.
1 the voltage limits are considered only when the check boxes on OPF
page are ticked.
considerVstep (optional)
whether the voltage step limits will be considered or not; default is 1
0 the voltage step limits are not considered.
1 the voltage step limits are considered.
RETURNS
0 contingencies successfully executed without any violation
1 calculation was interrupted by the user
2 error occurred during contingency analysis
3 initialisation failed, such as base case laod flow diverged
4 for AC/DC combined method, base case is already critical and calculation stopped
5 any loading constraint violated
6 any contingency cannot be analysed, non-convergent case
7 any voltage constraint violated
8 any constraint violated already in the base case
GetNTopLoadedElms
To get certain number of top loaded components (most close to its limit).
list ComSimoutage.GetNTopLoadedElms(int number)
378

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
number The number of elements to be found.
elements (out)
The top loaded elements.
MarkRegions
To execute Region marker for certain system status (like prefault, post fault etc.), which will
indentifies energizing mode for each element.
int ComSimoutage.MarkRegions(int stage)
ARGUMENTS
stage which system stage to be analyzed, 0<=stage<=2
RETURNS
0 On success.
1 On error.
RemoveAllRas
Removes all IntRas from to the ComSimoutage. Only deletes the references not the IntRas
itself.
None ComSimoutage.RemoveAllRas()
RemoveContingencies
Removes all contingencies from the command. Functionality as "Remove All" button in dialog.
None ComSimoutage.RemoveContingencies()
RemoveRas
Removes the reference to a given IntRas from the ComSimoutage.
int ComSimoutage.RemoveRas(DataObject ras)
ARGUMENTS
ras The IntRas object
RETURNS
0 If the reference to the IntRas has been successfully removed.
1 If the reference to the IntRas has not been in the container or on error.
Reset
Resets the intermediate results of the outage simulation.
int ComSimoutage.Reset()
379

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 On error.
SetLimits
Sets the recording limits for the Contingency Analysis.
None ComSimoutage.SetLimits(float vlmin,
float vlmax,
float ldmax)
ARGUMENTS
vlmin The minimum voltage
vlmax The maximum voltage
ldmax The maximum loading
Update
To update contingency cases via topology search. It will find interrupted elements, required
switch actions for each contingency.
int ComSimoutage.Update()
RETURNS
0 On success.
1 On error.
### 5.4.48 ### ComStationware
Overview
Connect
Disconnect
GetAuthenticationTicket
IsConnected
Connect
Connect to the StationWare server.
int ComStationware.Connect()
RETURNS
0 connect was successful
1 an error occurred
380

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
Disconnect
Disconnect from the StationWare server.
int ComStationware.Disconnect()
RETURNS
0 disconnect was successful
1 an error occurred
GetAuthenticationTicket
Returns authentication ticket used by the current connection to the StationWare server.
str ComStationware.GetAuthenticationTicket()
RETURNS
Authentication ticket or "" if there is currently no open connection.
IsConnected
Check whether PowerFactory is connected to a StationWare server.
int ComStationware.IsConnected()
RETURNS
0 there is no connection to StationWare server
1 the connection to StationWare server is opened
### 5.4.49 ### ComSvgexport
Overview
SetFileName
SetObject
SetObjects
SetFileName
Sets SVG file for export.
None ComSvgexport.SetFileName(str path)
ARGUMENTS
path Path of target SVG file
SetObject
Sets annotation layer or group for export.
None ComSvgexport.SetObject(DataObject obj)
381

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
obj Annotation layer (IntGrflayer) or group (IntGrfgroup) to be exported
SetObjects
Sets annotation layers and groups for export.
None ComSvgexport.SetObjects(set objs)
ARGUMENTS
objs Set of annotation layers (IntGrflayer) and/or groups (IntGrfgroup) to be exported
### 5.4.50 ### ComSvgimport
Overview
SetFileName
SetObject
SetFileName
Sets source SVG file for import.
None ComSvgimport.SetFileName(str path)
ARGUMENTS
path Path of SVG file to be imported
SetObject
Sets target annotation layer or group for import.
None ComSvgimport.SetObject(DataObject obj)
ARGUMENTS
obj Target annotation layer (IntGrflayer) or group (IntGrfgroup)
### 5.4.51 ### ComTablereport
Overview
ExportToExcel
ExportToHTML
382

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ExportToExcel
Exports the report with its current filter settings and sorting to Excel.
None ComTablereport.ExportToExcel([str file,]
[int show]
)
ARGUMENTS
file (optional)
Path and name of file to be written (default: empty = temp. file is written)
show (optional)
0 Write only
1 Open written file in default application (default)
ExportToHTML
Exports the report with its current filter settings and sorting to HTML.
None ComTablereport.ExportToHTML([str file,]
[int show]
)
ARGUMENTS
file (optional)
Path and name of file to be written (default: empty = temp. file is written)
show (optional)
0 Write only
1 Open written file in default application (default)
### 5.4.52 ### ComTasks
Overview
AppendCommand
AppendStudyCase
GetCommandsForStudyCase
GetNumberOfCommandsForStudyCase
GetNumberOfStudyCases
GetStudyCases
IsAdditionalResultsFlagSetForCommand
IsCommandIgnored
IsStudyCaseIgnored
RemoveCmdsForStudyCaseRow
RemoveCommand
RemoveStudyCase
RemoveStudyCases
SetAdditionalResultsFlagForCommand
SetIgnoreFlagForCommand
SetIgnoreFlagForStudyCase
383

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SetResultsFolder
AppendCommand
Appends a command for calculation.
int ComTasks.AppendCommand(DataObject command,
[int studyCaseRow]
)
RETURNS
0 Command could not be added for calculation.
1 Command has been successfully added for calculation.
ARGUMENTS
command
Command to add for calculation.
studyCaseRow
≤ 0 Command is added to the list of commands for its study case.
> 0 Optionally, the row in the study case table containing the study case
for which this command shall be added can be passed. This is helpful,
e.g., if a study case has been added multiple times for calculation with
different command lists.
AppendStudyCase
Appends a study case to the list of study cases for calculation.
int ComTasks.AppendStudyCase(DataObject studyCase)
RETURNS
0 Study case could not be added for calculation.
1 Study case has been successfully added for calculation.
ARGUMENTS
studyCase
Study case to add for calculation.
GetCommandsForStudyCase
Get all selected commands to be processed for a study case from the Task Automation com-
mand.
list ComTasks.GetCommandsForStudyCase(DataObject studyCase,
[int studyCaseRow])
RETURNS
Returns ordered set of all selected commands to be processed for a study case.
384

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
studyCase
Study case to get all selected commands to be processed from.
studyCaseRow
≤ 0 Commands for the first matching study case found will be returned.
> 0 Optionally, the row in the study case table containing the study case
for which commands shall be returned can be passed. This is helpful,
e.g., if a study case has been added multiple times for calculation with
different command lists.
GetNumberOfCommandsForStudyCase
Get number of all selected commands to be processed for a study case from the Task Automa-
tion command.
int ComTasks.GetNumberOfCommandsForStudyCase(DataObject studyCase,
[int studyCaseRow])
RETURNS
Returns number of all selected commands to be processed for a study case.
ARGUMENTS
studyCase
Study case to get number of selected commands to be processed from.
studyCaseRow
≤ 0 Number of commands for the first matching study case found will be
returned.
> 0 Optionally, the row in the study case table containing the study case
for which number of commands shall be returned can be passed. This
is helpful, e.g., if a study case has been added multiple times for
calculation with different command lists.
GetNumberOfStudyCases
Get number of selected study cases from the Task Automation command.
int ComTasks.GetNumberOfStudyCases()
RETURNS
Returns number of selected study cases from the Task Automation command.
GetStudyCases
Get all selected study cases from the Task Automation command.
list ComTasks.GetStudyCases()
385

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
Returns ordered set of all selected study cases from the Task Automation command, set is
empty on failure.
IsAdditionalResultsFlagSetForCommand
Returns whether additional results flag of a command is set or not (using study case row and
task row / using a command directly).
int ComTasks.IsAdditionalResultsFlagSetForCommand(int studyCaseRow,
int taskRow)
int ComTasks.IsAdditionalResultsFlagSetForCommand(DataObject command)
ARGUMENTS
studyCaseRow ≤ 0
The row in the study cases table of the command’s study case for which the
additional results flag shall be derived.
taskRow > 0
The row in the commands table for which the additional results flag shall be
derived.
command
The command to get the additional results flag for.
RETURNS
0 Additional results flag of command is not set.
1 Additional results flag of command is set.
-1 Additional results flag was not found for provided study case row and task row /
provided command.
IsCommandIgnored
Returns whether the processing of a command will be ignored or not (using study case row and
task row / using provided command).
int ComTasks.IsCommandIgnored(int studyCaseRow,
int taskRow)
int ComTasks.IsCommandIgnored(DataObject command)
ARGUMENTS
studyCaseRow ≤ 0
The row in the study cases table of the command’s study case for which the ignore
flag shall be derived.
taskRow > 0
The row in the commands table for which the ignore flag shall be derived.
command
The command to get the ignore-flag for.
386

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 Processing of command will be done.
1 Processing of command will be ignored.
-1 Command was not found (for provided study case row and task row / at all).
IsStudyCaseIgnored
Returns whether the command processing for a study case will be ignored or not.
int ComTasks.IsStudyCaseIgnored(DataObject studyCase,
[int studyCaseRow])
RETURNS
0 Command processing for study case will be done.
1 Command processing for study case will be ignored.
-1 study case or row was not found.
ARGUMENTS
studyCase
Study case to get ignore-flag from.
studyCaseRow
≤ 0 Ignore flag for the first matching study case found will be returned.
> 0 Optionally, the row in the study case table containing the study case
for which ignore-flag shall be returned can be passed. This is helpful,
e.g., if a study case has been added multiple times for calculation with
different command lists.
RemoveCmdsForStudyCaseRow
Removes all commands selected for calculation for a given row in the study case table.
int ComTasks.RemoveCmdsForStudyCaseRow(int studyCaseRow)
RETURNS
0 Commands could not be removed from calculation.
1 All commands of study case row were successfully removed from calculation.
ARGUMENTS
studyCaseRow> 0
The row in the study case table containing the study case for which all commands
shall be removed.
RemoveCommand
Remove a command from the calculation (for study case row and task row / for all appear-
ances).
int ComTasks.RemoveCommand(int studyCaseRow,
int taskRow
)
int ComTasks.RemoveCommand(DataObject command)
387

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
studyCaseRow> 0
The row in the study cases table of the command’s study case for which the
command shall be removed.
taskRow> 0
The row in the commands table for which the command shall be removed.
command
Command to remove.
RETURNS
0 Command could not be removed.
1 Command has been successfully removed.
RemoveStudyCase
Removes a study case from the study cases table.
int ComTasks.RemoveStudyCase(DataObject studyCase,
[int studyCaseRow]
)
RETURNS
0 Study case could not be removed.
1 Study case has been successfully removed.
ARGUMENTS
studyCase
Study case which shall be removed.
studyCaseRow
≤ 0 Study case is removed for all entries in the study cases table matching
the provided study case.
> 0 Optionally, the row in the study case table containing the study case
which shall be removed can be passed. This is helpful, e.g., if a
study case has been added multiple times for calculation with different
command lists.
RemoveStudyCases
Removes all study cases from calculation.
None ComTasks.RemoveStudyCases()
388

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
SetAdditionalResultsFlagForCommand
Set the flag whether to record an additional result file for a command of the calculation (using
study case row and task row / using command).
int ComTasks.SetAdditionalResultsFlagForCommand(int studyCaseRow,
int taskRow,
int addResVal
)
int ComTasks.SetAdditionalResultsFlagForCommand(DataObject command,
int addResVal
)
ARGUMENTS
studyCaseRow> 0
The row in the study cases table of the command’s study case for which the flag
to record additional results shall be set.
taskRow> 0
The row in the commands table for which the flag to record additional results shall
be set.
command
The command for which the flag to record additional results shall be set.
addResVal
1 Will set the command to record additional results for the calculation.
0 Will set the command to avoid recording of results for calculation.
RETURNS
0 Flag to record (or not record) additional results could not be set.
1 Flag to record (or not record) additional results has been successfully set.
SetIgnoreFlagForCommand
Set the flag whether to ignore a command for the calculation (using study case row and task
row / using command).
int ComTasks.SetIgnoreFlagForCommand(int studyCaseRow,
int taskRow,
int ignoreVal
)
int ComTasks.SetIgnoreFlagForCommand(DataObject command,
int ignoreVal
)
ARGUMENTS
studyCaseRow> 0
The row in the study cases table of the command’s study case for which the ignore
flag shall be set.
taskRow> 0
The row in the commands table for which the ignore flag shall be set.
command
Command for which the ignore flag shall be set.
389

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ignoreVal
1 Will set the command to be ignored for calculation.
0 Will set the command to be processed for calculation.
RETURNS
0 Ignore flag could not be set.
1 Ignore flag has been successfully set.
SetIgnoreFlagForStudyCase
Set the flag whether to ignore the processing of commands of a study case for the calculation.
int ComTasks.SetIgnoreFlagForStudyCase(DataObject studyCase,
int ignoreVal,
[int studyCaseRow]
)
RETURNS
0 Ignore flag could not be set.
1 Ignore flag has been successfully set.
ARGUMENTS
studyCase
Study case for which the ignore flag shall be set.
ignoreVal
1 Will set the flag to ignore the processing of commands of a study case.
0 Will set the flag to process the commands of a study case.
studyCaseRow
≤ 0 Ignore flag is set for all entries in the study cases table matching the
provided study case.
> 0 Optionally, the row in the study case table containing the study case
for which the ignore-flag shall be set can be passed. This is helpful,
e.g., if a study case has been added multiple times for calculation with
different command lists.
SetResultsFolder
Set a folder to store results for a given row in the study case table.
int ComTasks.SetResultsFolder(DataObject folder, int studyCaseRow)
RETURNS
0 New folder could not be set as results folder for the given row in the study case
table.
1 Folder was successfully set as resuls folder for given row in the study case table.
390

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
folder The new folder to store results in.
studyCaseRow
The row in the study case table containing the study case for which results folder
shall be set.
### 5.4.53 ### ComTececo
Overview
UpdateTablesByCalcPeriod
UpdateTablesByCalcPeriod
Update all calculation points with respect to a new start- and end year
int ComTececo.UpdateTablesByCalcPeriod(float start,
float end
)
ARGUMENTS
start Start year of the study period
end End year of the study period
RETURNS
0 Calculation points have been successfully set.
1 Invalid input data: end year of study period must be greater or equal to start year.
### 5.4.54 ### ComTececocmp
Overview
AppendStudyCase
CalcDiscountedEstimatedPaybackPeriod
CalcEstimatedPaybackPeriod
CalcInternalRateOfReturn
RemoveStudyCases
AppendStudyCase
Appends a study case to the list of study cases.
int ComTececocmp.AppendStudyCase(DataObject studyCase,
[int isIgnored = 0])
391

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
0 Study case could not be added for calculation.
1 Study case has been successfully added for calculation.
ARGUMENTS
studyCase
Study case to add for calculation.
isIgnored Sets the flag to ignore the study case to add or not (default 0).
CalcDiscountedEstimatedPaybackPeriod
Calculates the discounted estimated payback period (in years) for a grid expansion w.r.t. a
base grid configuration. The grid expansion and base configurations must be given by means
of two study cases and their configured variation. Moreover, these study cases must contain
corresponding result files calculated by techno-economical calculations. The calculatory interest
rate from the result file written by the Techno-economical Calculation to evaluate will be used
for discounting.
[int error,
float epp]
Application.CalcDiscountedEstimatedPaybackPeriod(DataObject strategyToEval,
DataObject baseStrategy)
ARGUMENTS
strategyToEval
Study case defining grid expansion to evaluate.
baseStrategy
Study case defining base grid configuration.
epp (out) Resulting discounted estimated payback period (in years).
RETURNS
Returns 0, if calculation was successfull and 1 otherwise.
CalcEstimatedPaybackPeriod
Calculates the estimated payback period (in years) for a grid expansion w.r.t. a base grid
configuration. The grid expansion and base configurations must be given by means of two study
cases and their configured variation. Moreover, these study cases must contain corresponding
result files calculated by techno-economical calculations.
[int error,
float epp]
ComTececocmp.CalcEstimatedPaybackPeriod(DataObject strategyToEval,
DataObject baseStrategy)
ARGUMENTS
strategyToEval
Study case defining grid expansion to evaluate.
baseStrategy
Study case defining base grid configuration.
epp (out) Resulting estimated payback period (in years).
392

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
RETURNS
Returns 0, if calculation was successfull and 1 otherwise.
CalcInternalRateOfReturn
Calculates the internal rate of return for a grid expansion w.r.t. a base grid configuration.
The grid expansion and base configurations must be given by means of two study cases and
their configured variation. Moreover, these study cases must contain corresponding result files
calculated by techno-economical calculations.
[int error,
float irr]
ComTececocmp.CalcInternalRateOfReturn(DataObject strategyToEval,
DataObject baseStrategy)
ARGUMENTS
strategyToEval
Study case defining grid expansion to evaluate.
baseStrategy
Study case defining base grid configuration.
irr (out) Resulting internal rate of return.
RETURNS
Returns 0, if calculation was successfull and 1 otherwise.
RemoveStudyCases
Removes all study cases from calculation.
None ComTececocmp.RemoveStudyCases()
### 5.4.55 ### ComTransfer
Overview
GetTransferCalcData
IsLastIterationFeasible
GetTransferCalcData
The function returns the calculated transfer capacity and the total number of iteration after the
transfer capacity command has been executed.
[float transferCapacity,
int totalIterations ] ComTransfer.GetTransferCalcData()
393

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
transferCapacity (out)
Transfer capacity value at the last feasible iteration.
totalIterations (out)
Total iteration number.
IsLastIterationFeasible
The function verifies if the last transfer calculation iteration resulted in a feasible solution or not.
int ComTransfer.IsLastIterationFeasible()
RETURNS
1 Last transfer calculation iteration resulted in a feasible solution.
0 Last transfer calculation iteration did not result in a feasible solution.
### 5.4.56 ### ComUcte
Overview
SetBatchMode
SetBatchMode
The batch mode allows to suppress all messages except error and warnings. This can be useful
when used in scripts where additional output might be confusing.
None ComUcte.SetBatchMode(int enabled)
ARGUMENTS
enabled
0 disables batch mode, all messages are printed to output window (de-
fault).
1 enables batch mode, only error and warning messages are printed to
output window.
394

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
### 5.4.57 ### ComUcteexp
Overview
BuildNodeNames
DeleteCompleteQuickAccess
ExportAndInitQuickAccess
GetConnectedBranches
GetFromToNodeNames
GetOrderCode
GetUcteNodeName
InitQuickAccess
QuickAccessAvailable
ResetQuickAccess
SetGridSelection
BuildNodeNames
Builds the node names as used in UCTE export and makes them accessible via :UcteNode-
Name attribute. The node names will only be available as long as topology has not been
changed. They must be re-build after any topology relevant modification.
Furthermore, the method fills the quick access cache given by the cache index for node names
and branch topologies as used in UCTE export. The quick access cache endures also topology
changes. The cache index is optional. If no cache index is given the default quick access cache
is used.
int ComUcteexp.BuildNodeNames([int cacheIndex])
ARGUMENTS
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
RETURNS
0 On success.
1 0n error (e.g. load flow calculation failed).
DeleteCompleteQuickAccess
Deletes all quick access caches.
None ComUcteexp.DeleteCompleteQuickAccess()
ExportAndInitQuickAccess
Performs an UCTE export and fills the quick access cache given by the cache index.
None ComUcteexp.ExportAndInitQuickAccess(int cacheIndex)
ARGUMENTS
cacheIndex
Index of the quick access cache (must be greater than or equals to 0)
395

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetConnectedBranches
Determines the connected branches for the given terminal from the quick access cache given
by the optional cache index. If no cache index is given the default quick access cache is used.
list ComUcteexp.GetConnectedBranches(DataObject terminal,
[int cacheIndex])
ARGUMENTS
terminal Terminal to determine the connected branches from
connectedBranches (out)
Connected branches for the given terminal
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
GetFromToNodeNames
Determines the UCTE node names of the branch ends from the quick access cache given by
the optional cache index. If no cache index is given the default quick access cache is used.
[str nodeNameFrom,
str nodeNameTo ] ComUcteexp.GetFromToNodeNames(DataObject branch,
[int cacheIndex])
ARGUMENTS
branch Branch to find the UCTE node names from
nodeNameFrom (out)
UCTE node name of start node
nodeNameTo (out)
UCTE node name of end node
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
GetOrderCode
Determines the order code of the given branch element as used for UCTE export from the quick
access cache given by the optional cache index. If no cache index is given the default quick
access cache is used.
str ComUcteexp.GetOrderCode(DataObject branch,
[int cacheIndex])
ARGUMENTS
branch Branch element to get the UCTE order code from
orderCode (out)
Order code of the given branch element
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
396

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
GetUcteNodeName
Determines the node name of the given terminal as used for UCTE export from the quick access
cache given by the optional cache index. If no cache index is given the default quick access
cache is used.
None ComUcteexp.GetOrderCode(DataObject terminal,
[int cacheIndex])
ARGUMENTS
terminal Terminal to get the UCTE node name from
ucteNodeName (out)
UCTE node name of the given terminal
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
InitQuickAccess
Initializes the quick access cache given by the optional cache index. The quick acess cache
contains node names and branch topologies as used in UCTE export and endures topology
changes. InitQuickAccess() requires a successful executed UCTE export as pre-condition. The
cache index is optional. If no cache index is given the default quick access cache is used.
None ComUcteexp.InitQuickAccess([int cacheIndex])
ARGUMENTS
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
QuickAccessAvailable
Checks if the quick access cache given by the optional cache index is available. If no cache
index is given the default quick access cache is checked for availability.
int ComUcteexp.QuickAccessAvailable([int cacheIndex])
ARGUMENTS
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
RETURNS
0 on success and 1 on error.
ResetQuickAccess
Resets the given quick access cache for node names and branch topologies as used in UCTE
export. The cache index is optional. If no cache index is given the default quick access cache
is reset.
None ComUcteexp.ResetQuickAccess([int cacheIndex])
397

---

5.4. COMMANDS CHAPTER 5. OBJECT METHODS
ARGUMENTS
cacheIndex (optional)
Index of the quick access cache (must be greater than or equals to 0)
SetGridSelection
Configures the selected grids in the UCTE export command.
None ComUcteexp.SetGridSelection(list gridsToExport)
ARGUMENTS
gridsToExport
Grids (instances of class ElmNet) to be selected for export. All not contained grids
will be de-selected.
### 5.4.58 ### ComWr
Overview
ExportGraphicTab
ExportGraphicTab
Exports the selected graphic tab to the specified file.
int ComWr.ExportGraphicTab(object graphicTab,
str filename
)
ARGUMENTS
graphicTab
Object that specifies the graphic tab (Diagram or Plot) to be exported.
filename Specifies the path of the exported file (including filetype).
RETURNS
0 On success.
1 On failure.
398

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
## 5.5 ## Settings
### 5.5.1 ### SetCluster
Overview
CalcCluster
GetNumberOfClusters
CalcCluster
Performs a load flow calculation for the cluster index passed to the function. To execute properly
this function requires that a valid load flow result is already calculated before calling it.
int SetCluster.CalcCluster(int clusterIndex,
[int messageOn]
)
ARGUMENTS
clusterIndex
The cluster index. Zero based value, the first cluster has index 0.
messageOn (optional)
Possible values:
0 Do not emit a message in the output window.
1 Emit a message in the output window in case that the function does
not execute properly.
RETURNS
0 On success.
1 There are no clusters, the number of clusters is 0.
2 The cluster index exceeds the number of clusters.
3 There is no load flow in memory before running CalcCluster.
GetNumberOfClusters
Get the number of clusters.
int SetCluster.GetNumberOfClusters()
RETURNS
The number of clusters.
399

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
### 5.5.2 ### SetColscheme
Overview
GetAlarmColouringMode
GetColouringMode
GetEnergisingColouringMode
SetColouring
SetFilter
GetAlarmColouringMode
Returns the alarm colouring number for the given or currently valid calculation.
int SetColscheme.GetAlarmColouringMode(str page)
ARGUMENTS
page
empty for currently valid calculation
set page (see dialog page name table)
RETURNS
The colouring number of "Alarm" colouring or negative value if not set.
GetColouringMode
Returns the "other" colouring number for the given or currently valid calculation.
int SetColscheme.GetColouringMode(str page)
ARGUMENTS
page
empty for currently valid calculation
set page (see dialog page name table)
RETURNS
The colouring number of "Other" colouring or negative value if not set.
GetEnergisingColouringMode
Returns the energising status colouring number for the given or currently valid calculation.
int SetColscheme.GetEnergisingColouringMode(str page)
ARGUMENTS
page
empty for currently valid calculation
set page (see dialog page name table)
400

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
The colouring number of "Energising Status" colouring or negative value if not set.
SetColouring
Sets colouring for given or currently valid calculation.
int SetColscheme.SetColouring(str page,
int energizing,
[int alarm,]
[int normal]
)
ARGUMENTS
page
empty set for currently valid calculation
set page for which modes are set (see dialog page name table)
energizing
Colouring for Energizing Status
-2 enable (set to previously selected mode),
-1 do not change
0 disable
>0 set to this mode (see table below)
alarm Colouring for Alarm
-2 enable (set to previously selected mode),
-1 do not change (default)
0 disable
>0 set to this mode (see table below)
normal Other Colouring
-2 enable (set to previously selected mode),
-1 do not change (default)
0 disable
>0 set to this mode (see table below)
401

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
Table 5.5.3
Dialog Page Name "page" value
Basic Data basic
Load Flow ldf
AC Load Flow Sensitivities acsens
AC Contingency Analysis accont
AC Quasi-dynamic Simulation acldfsweep
DC Load Flow dcldf
DC Load Flow Sensitivities dcsens
DC Contingency Analysis dccont
DC Quasi-dynamic Simulation dcldfsweep
VDE/IEC Short-Circuit shc
Complete Short-Circuit shcfull
ANSI Short-Circuit shcansi
IEC 61363 shc61363
DC Short-Circuit shcdc
RMS-Simulation rms
Modal Analysis modal
EMT-Simulation emt
Harmonics/Power Quality harm
Frequency Sweep fsweep
D-A-CH-CZ Connection Request dachcz
BDEW/VDE Connection Request bdewvde
Optimal Power Flow opf
DC Optimal Power Flow dcopf
DC OPF with Contingencies dccontopf
State Estimation est
Reliability rel
General Adequacy genrel
Tie Open Point Opt. topo
Motor Starting Calculation motstart
Arc Flash Calculation arcflash
Optimal Capacitor Placement optcapo
Voltage Profile Optimisation mvplan
Backbone Calculation backbone
Optimal RCS Placement optrcs
Optimal Manual Restoration omr
Phase Balance Optimisation balance
Hosting Capacity Analysis hostcap
User defined calculation usercalc
Table 5.5.4
Energizing State Name "energizing" value
De-energized 33
Out of Calculation 37
De-energised, Planned Outage 61
402

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
Table 5.5.5
Alarm Name "alarm" value
Voltage Violations / Overloading 29
Outages 32
Overloading of Thermal / Peak Short Circuit Current 31
Feeder Radiality Check 38
403

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
Table 5.5.6
Other Colouring Name Group "normal" value
Voltages / Loading Results 1
Voltage Levels Topology 2
Individual Individual 4
Connected Grid Components Topology 5
According to Filter User-defined see notes below table
Grids Groupings 7
Modifications in Variations / System Stages Variations / System Stages 8
Loading of Thermal / Peak Short-Circuit Current Results 9
Paths Groupings 10
System Type AC/DC and Phases Topology 11
Relays, Current and Voltage Transformers Secondary Equipment 12
Fault Clearing Times Results 13
Feeders Topology 14
Switches, Type of Usage Secondary Equipment 15
Measurement Locations Secondary Equipment 16
Missing graphical connections Topology 17
Zones Groupings 18
State Estimation Results 19
Boundaries (Interior Region) Topology 20
Station Connectivity Topology 21
Outage Check Topology 22
Energizing Status Topology 23
Modifications in Recording Expansion Stage Variations / System Stages 24
Areas Groupings 25
Owners Groupings 26
Routes Groupings 27
Operators Groupings 28
Layers Groupings 66
Original Locations Variations / System Stages 30
Boundaries (Definition) Topology 34
Meteo Stations Groupings 35
Station Connectivity (Beach Balls only) Topology 36
Power Restoration Secondary Equipment 43
Connected Components Topology 39
Connected Components, Voltage Level Topology 40
Year of Construction Primary Equipment 41
Cross Section Primary Equipment 42
Forced Outage Rate Primary Equipment 44
Forced Outage Duration Primary Equipment 45
Loads: Yearly interruption frequency Results 46
Loads: Yearly interruption time Results 47
Loads: Average Interruption Duration Results 48
Loads: Load Point Energy Not Supplied Results 49
Supplied by Substation Topology 50
Supplied by Secondary Substation Topology 51
Incident Energy Results 52
PPE-Category Results 53
Optimal Manual Restoration Results 54
Connection Request: Approval Status Results 55
Voltage Angle Results 56
Contributions to SAIDI Results 57
Contributions to SAIFI Results 58
Contributions to ENS Results 59
Contributions to EIC Results 60
Note: User-defined filters can be set with a “normal” value of 1000 or higher. The first filter in
the list has the value 1000, the next one has 1001 and so on.
404

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
0 error (at least one of the given colourings cannot be set, e.g. not available for
given page). Nothing is changed.
1 ok
SetFilter
Sets the "other" colouring for the given or currently valid calculation if that mode is available for
that calculation.
int SetColscheme.SetFilter(int modeNumber,
[int page]
)
int SetColscheme.SetFilter(DataObject obj,
[int page]
)
ARGUMENTS
modeNumber
Colouring mode number to be set (for numbers see table listed in
SetColscheme.SetColouring()).
obj User-defined filter to be set. The filter needs to be an "IntFiltset" stored inside the
project colour settings.
page (optional)
Dialog page number for which colouring is set (see table below).
405

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
Table 5.5.7
Dialog Page Name "page" value
Basic Data 101
Load Flow 102
AC Load Flow Sensitivities 120
AC Contingency Analysis 121
AC Quasi-dynamic Simulation 137
DC Load Flow 122
DC Load Flow Sensitivities 123
DC Contingency Analysis 124
DC Quasi-dynamic Simulation 138
VDE/IEC Short-Circuit 103
Complete Short-Circuit 111
ANSI Short-Circuit 112
IEC 61363 114
DC Short-Circuit 117
RMS-Simulation 104
Modal Analysis 128
EMT-Simulation 105
Harmonics/Power Quality 106
Frequency Sweep 127
D-A-CH-CZ Connection Request 139
BDEW/VDE Connection Request 142
Optimal Power Flow 108
DC Optimal Power Flow 130
DC OPF with Contingencies 135
State Estimation 113
Reliability 109
General Adequacy 115
Tie Open Point Opt. 116
Motor Starting Calculation 133
Arc Flash Calculation 129
Optimal Capacitor Placement 126
Voltage Profile Optimisation 125
Backbone Calculation 131
Optimal RCS Placement 132
Optimal Manual Restoration 136
Phase Balance Optimisation 141
User defined calculation 142
RETURNS
0 Ok.
1 Error (colouring mode or page not found).
406

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
### 5.5.3 ### SetDatabase
Overview
EmptyCache
EmptyCache
Empties characteristics cache for this database connection.
None SetDatabase.EmptyCache()
### 5.5.4 ### SetDataext
Overview
AddConfiguration
GetConfiguration
GetConfigurations
RemoveAllConfigurations
RemoveConfiguration
AddConfiguration
Adds a new IntAddonvars configuration object for the given classFilter with the descriptiveName
as object name. For the classFilter expressions like Elm* or ElmTr? are possible. If there
already is an object matching classFilter and descriptiveName exactly, this object is returned
instead.
DataObject SetDataext.AddConfiguration(str classFilter,
str descriptiveName)
ARGUMENTS
classFilter
The class filter of the IntAddonvars object
descriptiveName
The object name of the IntAddonvars object
RETURNS
The IntAddonvars object which exactly matches the classFilter and descriptive name or a
newly created one. Returns nothing if the object cannot be modified.
SEE ALSO
IntAddonvars.AddDouble(), IntAddonvars.AddDoubleMatrix(),
IntAddonvars.AddDoubleVector(), IntAddonvars.AddInteger(),
IntAddonvars.AddIntegerVector(), IntAddonvars.AddObject(),
IntAddonvars.AddObjectVector(), IntAddonvars.AddString(),
IntAddonvars.RemoveParameter()
407

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
GetConfiguration
Returns the IntAddonvars object which exactly matches the classFilter and descriptiveName, if
the latter is specified. If there are multiple matches the first object will be returned. Otherwise
nothing is returned.
DataObject SetDataext.GetConfiguration(str classFilter,
[str descriptiveName])
ARGUMENTS
classFilter
The class filter of the IntAddonvars object
descriptiveName (optional)
The object name of the IntAddonvars object
RETURNS
The IntAddonvars object which exactly matches the classFilter and optionally the descriptive-
Name or nothing.
SEE ALSO
IntAddonvars.AddDouble(), IntAddonvars.AddDoubleMatrix(),
IntAddonvars.AddDoubleVector(), IntAddonvars.AddInteger(),
IntAddonvars.AddIntegerVector(), IntAddonvars.AddObject(),
IntAddonvars.AddObjectVector(), IntAddonvars.AddString(),
IntAddonvars.RemoveParameter()
GetConfigurations
Returns all IntAddonvars objects by a given classFilter.
list SetDataext.GetConfigurations(str classFilter)
list SetDataext.GetConfigurations()
ARGUMENTS
classFilter
The class filter for the IntAddonvars object
RETURNS
A list of IntAddonvars objects matching the classFilter exactly. If no filter is specified all
IntAddonvars are returned.
SEE ALSO
IntAddonvars.AddDouble(), IntAddonvars.AddDoubleMatrix(),
IntAddonvars.AddDoubleVector(), IntAddonvars.AddInteger(),
IntAddonvars.AddIntegerVector(), IntAddonvars.AddObject(),
IntAddonvars.AddObjectVector(), IntAddonvars.AddString(),
IntAddonvars.RemoveParameter()
RemoveAllConfigurations
Removes all IntAddonvars objects effectively removing all Data Extensions.
None SetDataext.RemoveAllConfigurations()
408

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RemoveConfiguration
Removes the IntAddonvars object exactly matching classFilter and descriptive name.
None SetDataext.RemoveConfiguration(str classFilter,
[str descriptiveName])
ARGUMENTS
classFilter
The class filter of the IntAddonvars object
descriptiveName (optional)
The object name of the IntAddonvars object
### 5.5.5 ### SetDeskpage
Overview
Close
Show
Close
Closes the graphic page, if currently shown in the desktop.
int SetDeskpage.Close()
RETURNS
0 On success, no error occurred.
1 Otherwise
Show
Displays the diagram page in the desktop.
int SetDeskpage.Show()
RETURNS
0 On success, no error occurred.
1 Otherwise
409

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
### 5.5.6 ### SetDesktop
Overview
AddPage
BeginTabGroup
Close
CloseAllTemporaryTabs
DoAutoScaleX
EndTabGroup
Freeze
GetActivePage
GetCanvasSize
GetPage
GetSplitOrientation
GetTabGroups
IsFrozen
IsOpened
OpenScriptInTab
OpenTextFileInTab
RemovePage
SetAdaptX
SetAutoScaleX
SetResults
SetScaleX
SetSplitOrientation
SetViewArea
SetXVar
Show
Unfreeze
WriteWMF
ZoomAll
AddPage
Adds an existing page to a graphics and activates it
• Opens the desktop if not already open.
• Adds the page if it is not already part of the desktop.
DataObject SetDesktop.AddPage(DataObject page2add)
ARGUMENTS
page2add
The page to add to the desktop.
• Page is a plot page (GrpPage or SetVipage): A copy of the page is added.
• Page is an IntGrfnet (Single line graphic, block diagram): The graphic is
added.
RETURNS
The page displayed or None if the desktop was not changed.
410

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
BeginTabGroup
This function is not supported in GUI-less mode.
Collects all subsequently created or opened tabs in one new floating tab group.
After all desired tabs have been opened, the function SetDesktop.EndTabGroup() should be
called to end the collection mechanism and obtain a tab group object (SetTabgroup), which
can be used to perform further actions on the tab group.
None SetDesktop.BeginTabGroup()
EXAMPLE
The following example demonstrates the usage of this method.
import powerfactory
app = powerfactory.GetApplicationExt()
# get currently opened desktop
desktop = app.GetDesktop()
desktop.BeginTabGroup()
# open/create tabs here
tabGroup = desktop.EndTabGroup()
# optionally, perform operations on returned tab group
if tabGroup:
tabGroup.ExportAllTableReports(0)
SEE ALSO
SetDesktop.EndTabGroup()
Close
Closes the desktop, if it is currently shown.
int SetDesktop.Close()
RETURNS
0 on success
1 on error
CloseAllTemporaryTabs
This function is not supported in GUI-less mode.
Closes all temporary tabs, i.e. tabs that are not part of the Desktop (except Data Managers).
None SetDesktop.CloseAllTemporaryTabs()
411

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
DoAutoScaleX
Scales the x-axes of all plots in the desktop which use the x-axis scale defined in the desktop.
None SetDesktop.DoAutoScaleX()
EndTabGroup
This function is not supported in GUI-less mode.
Stops collecting newly created tabs in a single tab group and returns the tab group object
(SetTabgroup) of the tab group containing previously created tabs.
DataObject SetDesktop.EndTabGroup()
RETURNS
The tab group containing all tabs opened after the last SetDesktop.BeginTabGroup() call or
NULL/None if no tab group or no tabs were opened.
SEE ALSO
SetDesktop.BeginTabGroup()
Freeze
Enables the graphical freeze mode, preventing changes to open diagrams.
int SetDesktop.Freeze()
RETURNS
0 on success
1 on error
GetActivePage
Returns the page object of the currently shown page.
DataObject SetDesktop.GetActivePage()
RETURNS
Page object of the active page, or 0 if no page is active.
GetCanvasSize
Returns the pixel dimensions of the currently active (top-most) graphic page.
[int valid
int width,
int height] SetDesktop.GetCanvasSize()
ARGUMENTS
width (out)
Pixel width of the canvas. -1 if no graphics page is open.
height (out)
Pixel height of the canvas. -1 if no graphics page is open.
412

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
0 on success: canvas size could be determined
1 on error: no graphics page is open
GetPage
Searches, activates and returns a graphics page in the currently open desktop. If “create” is
true, then a new page will be created and added to the desktop if no page with name was
found.
DataObject SetDesktop.GetPage(str name,
[int create,]
[str class]
)
ARGUMENTS
name Name of the page.
create (optional)
Possible values:
0 do not create new plot page
1 create plot page if it does not exist already
class (optional)
Classname of the plot page object to create: either 'GrpPage' or 'SetVipage'. If
not specified, a 'GrpPage' will be created if the new plot framework is enabled in
the project settings, otherwise a 'SetVipage' will be created.
RETURNS
Plot page (GrpPage or SetVipage), or network graphic page (SetDeskpage)
GetSplitOrientation
This function is not supported in GUI-less mode.
Returns the current split orientation of the main window.
As soon as more than one tab group is open in the main window, its central area is either split
horizontally (aligning tab groups from left to right) or vertically (aligning tab groups from top to
bottom).
int SetDesktop.GetSplitOrientation()
RETURNS
A value representing the orientation of the main window:
0 Main window is split horizontally.
1 Main window is split vertically.
SEE ALSO
SetDesktop.SetSplitOrientation()
413

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
GetTabGroups
This function is not supported in GUI-less mode.
Returns the set of the currently opened tab groups. Each tab group is represented by a
SetTabgroup object.
The optional filter argument provides the possibility to limit the collection to only docked or only
floating tab groups.
list SetDesktop.GetTabGroups([int filter])
ARGUMENTS
filter Filter specifying which kind of tab groups are returned:
0 All tab groups (default).
1 Only docked tab groups.
2 Only floating tab groups.
RETURNS
The (optionally filtered) set of the currently opened tab groups.
IsFrozen
Returns whether the graphical freeze mode is currently enabled.
int SetDesktop.IsFrozen()
RETURNS
0 freeze mode is disabled, or the desktop is not open
1 desktop is open and freeze mode is enabled
IsOpened
Returns whether the desktop is currently shown.
int SetDesktop.IsOpened()
RETURNS
1 if desktop is shown
0 otherwise
OpenScriptInTab
This function is not supported in GUI-less mode.
Opens the script associated with the given attribute of the given object. Only scripts that can
also be opened in a new Editor tab using the graphical user interface can be opened this way.
Note that it is not possible to open scripts of read-only objects (e.g. objects located in an inactive
project).
int SetDesktop.OpenScriptInEditor(DataObject sourceObject,
str attribute
)
414

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
ARGUMENTS
sourceObject
The object that contains the desired script (e.g. a ComDpl object).
attribute The attribute of the desired script (e.g. ’xScript’ for the script stored in a ComDpl
object).
RETURNS
An error code. Possible values are
0 No error has occurred, the script has been opened successfully in a new Editor
tab.
1 The given object is NULL/None.
2 The given attribute does not exist or cannot be opened in the Editor.
SEE ALSO
SetDesktop.OpenTextFileInTab()
OpenTextFileInTab
This function is not supported in GUI-less mode.
Opens the given file in a new Editor tab. Only plain text files should be opened this way.
If the given file path ends in ’.py’ or ’.pyw’ the opened Editor will provide syntax highlighting for
the Python scripting language.
int SetDesktop.OpenTextFileInTab(str path)
ARGUMENTS
path The path to the text file to open.
RETURNS
An error code. Possible values are
0 No error has occurred, the file has been opened successfully in a new Editor tab.
1 The given path does not point to a valid file.
SEE ALSO
SetDesktop.OpenScriptInTab()
RemovePage
Removes a graphic page. The page to be removed can be identified either by its name or by its
page object.
int SetDesktop.RemovePage(str pageName)
int SetDesktop.RemovePage(DataObject pageObject)
ARGUMENTS
pageName
Name of graphics page.
pageObject
A graphics page object.
415

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
0 on success
1 on error
SetAdaptX
Sets the Adapt Scale option of the x-scale.
None SetDesktop.SetAdaptX(int mode,
[float trigger]
)
ARGUMENTS
mode Possible values:
0 off
1 on
trigger (optional)
Trigger value, unused if mode is off or empty
SetAutoScaleX
Sets automatic scaling mode of the x-scale. A warning is issued if an invalid mode is passed to
the function.
None SetDesktop.SetAutoScaleX(int mode)
ARGUMENTS
mode Possible values:
0 never
1 after simulation
2 during simulation
SetResults
Sets default results object of desktop.
None SetDesktop.SetResults(DataObject res)
ARGUMENTS
res Result object to set or None to reset. Valid result object is any of class ElmRes,
IntComtrade and IntComtradeset.
416

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
SetScaleX
Sets x-axis scale. A function call without arguments sets the Auto Scale setting to On without
changing the scale itself.
None SetDesktop.SetScaleX()
None SetDesktop.SetScaleX(float min,
float max,
[int log]
)
ARGUMENTS
min (optional)
Minimum of x-scale.
max (optional)
Maximum of x-scale.
log (optional)
Possible values:
0 linear
1 logarithmic
SetSplitOrientation
This function is not supported in GUI-less mode.
Sets the current split orientation of the main window, see SetDesktop.GetSplitOrientation() for
details on split orientations.
None SetDesktop.SetSplitOrientation(int orientation)
ARGUMENTS
orientation
The desired orientation of the main window:
0 Split main window horizontally.
1 Split main window vertically.
SEE ALSO
SetDesktop.GetSplitOrientation()
SetViewArea
Adjusts the view area of the currently active (top-most) graphic page. Coordinates are expected
in millimetres for schematic diagrams or in geographic coordinates for geographic diagrams,
respectively.
None SetDesktop.SetViewArea(float left,
float right,
float bottom,
float top)
417

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
SetXVar
Sets x-axis variable. If The default x-axis variable (time) is set if no argument is passed.
None SetDesktop.SetXVar()
None SetDesktop.SetXVar(DataObject obj,
str varname
)
ARGUMENTS
obj (optional)
x-axis object
varname (optional)
variable of obj
Show
Shows the virtual instrument panel with the same name as 'pageObject' or the page with name
'pageName' in the desktop. The object 'pageObject' is typically a object of class 'SetVipage'
(virtual instrument panel) but, as only its name is used, it may be any other type of object.
Calling the function without an argument opens the desktop.
int SetDesktop.Show()
int SetDesktop.Show(str pageName)
int SetDesktop.Show(DataObject pageObject)
ARGUMENTS
pageName (optional)
Name of graphics page.
pageObject (optional)
A graphics page oject.
RETURNS
0 on success
1 on error
Unfreeze
Disables the graphical freeze mode, allowing changes to open diagrams.
int SetDesktop.Unfreeze()
RETURNS
0 on success
1 on error
418

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
WriteWMF
Writes the currently open graphic to a windows metafile file (*.wmf).
Please use the Save File command (ComWr) for writing to other formats like *.pdf, *.png, *.svg,
*.emf or *.bmp.
int SetDesktop.WriteWMF(str filename)
ARGUMENTS
filename Filename without extension.
RETURNS
0 On error.
1 On success.
ZoomAll
Adjusts the zoom level of the currently active (top-most) graphic page such that the entire
diagram is shown.
int SetDesktop.ZoomAll()
RETURNS
0 on success
1 on error
### 5.5.7 ### SetDistrstate
Overview
CalcCluster
CalcCluster
Calculates a load flow with a given load distribution state applied.
int SetDistrstate.CalcCluster(int clusterIndex,
[int messageOn]
)
ARGUMENTS
clusterIndex
The cluster index. Zero based value, the first cluster has index 0.
messageOn (optional)
Possible values:
0 Do not emit a message in the output window.
1 Emit a message in the output window in case that the function does
not execute properly.
419

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
0 if ok. -1 if load flow of cluster did not converge.
### 5.5.8 ### SetFilt
Overview
Get
Get
Returns a container with the filtered objects.
list SetFilt.Get()
RETURNS
The set of filtered objects.
### 5.5.9 ### SetLevelvis
Overview
AdaptWidth
Align
ChangeFont
ChangeLayer
ChangeRefPoints
ChangeWidthVisibilityAndColour
CreateLayer
Mark
Reset
AdaptWidth
This function resizes the in the object specified group of text boxes regarding their text contents.
None SetLevelvis.AdaptWidth()
Align
This function aligns the text within a text box.
None SetLevelvis.Align(int iPos)
420

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
ARGUMENTS
iPos Alignment position
0 left
1 middle
2 right
ChangeFont
This function sets the font number for the specified group of text boxes.
None SetLevelvis.ChangeFont(int iFont)
ARGUMENTS
iFont Font number (default fonts range from 0 to 13)
ChangeLayer
This function sets the specified group of text boxes to a given layer.
None SetLevelvis.ChangeLayer(str sLayer)
ARGUMENTS
sLayer Layer name (e.g. 'Object Names', 'Results', 'Invisible Objects',..)
ChangeRefPoints
This function sets the reference points between a text box (second parameter) and its parent
object (first parameter), e.g. if the result box of a busbar shall be shown on top of a drawn
bar instead of below the bar the values change from (6,4) to (4,6). The first number specifies
the reference number of the text box. The integer values describe the position of the reference
points within a rectangle (0=centre, 1=middle right, 2=top right,..):
4 3 2
5 0 1
6 7 8
None SetLevelvis.ChangeRefPoints(int iParRef,
int iTBRef
)
ARGUMENTS
iParRef Defines the reference point on the parent object (e.g. busbar)
iTBRef Defines the reference point on the text box
421

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
ChangeWidthVisibilityAndColour
This function sets the visibility of the frame, the width (in number of letters), the visibility and the
colour of text boxes.
None SetLevelvis.ChangeWidthVisibilityAndColour([int iWidth,]
[int iVisibility,]
[int iColour]
)
ARGUMENTS
iWidth Sets the width in number of letters
0..n width
iVisibility Sets the visibility
0 not visible
1 visible
iColour Sets the colour
0..255 colour
CreateLayer
Creation of user-defined layers.
DataObject SetLevelvis.CreateLayer([str name,]
[int type]
)
ARGUMENTS
name Layer name
type Sets the visibility
2 Net elements, annotations, text boxes
3 Background image
5 Filtered
RETURNS
The created layer if successful, null-pointer otherwise.
Mark
Marks the specified group of text boxes in the currently shown diagram.
None SetLevelvis.Mark()
Reset
This function resets the individually modified text box settings.
None SetLevelvis.Reset(int iMode)
422

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
ARGUMENTS
iMode
0 Reset to default (changed reference points are not reset)
1 Only font
2 Shift to original layer (result boxes to layer 'Results', object names to
layer 'Object Names')
### 5.5.10 ### SetLvscale
Overview
AddCalcRelevantCoincidenceDefinitions
AddCalcRelevantCoincidenceDefinitions
Adds all calculation relevant coincidence definitions.
None SetLvscale.AddCalcRelevantCoincidenceDefinitions()
### 5.5.11 ### SetParalman
Overview
GetNumSlave
SetNumSlave
SetTransfType
GetNumSlave
To get the number of slaves which is currently configured.
int SetParalman.GetNumSlave()
RETURNS
the number of slaves which is currently configured.
SetNumSlave
To configue the number of slaves to be used for parallel computing.
int SetParalman.SetNumSlave(int numSlaves)
ARGUMENTS
numSlaves
Number of slaves to be used for parallel computing
−1 All cores available will be used.
> 0 The number of slaves to be used.
423

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
Always return 0.
SetTransfType
To change the data transfer type: via file or via socket communication.
int SetParalman.SetTransfType(int viaFile)
ARGUMENTS
viaFile
0 The data will be transferred via socket communication.
1 The data will be transferred via file.
RETURNS
0 the data will be transferred via socket communication.
1 the data will be transferred via file.
### 5.5.12 ### SetPath
Overview
AllBreakers
AllClosedBreakers
AllOpenBreakers
AllProtectionDevices
Create
CreateTimeOvercurrentPlot
GetAll
GetBranches
GetBuses
GetPathFolder
AllBreakers
Returns all breakers in the path definition.
list SetPath.AllBreakers()
RETURNS
The set of breakers.
AllClosedBreakers
Returns all closed breakers in the path definition.
list SetPath.AllClosedBreakers()
424

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
The set of closed breakers.
AllOpenBreakers
Returns all open breakers in the path definition.
list SetPath.AllOpenBreakers()
RETURNS
The set of open breakers.
AllProtectionDevices
Returns all protection devices in the path definition for a given direction.
list SetPath.AllProtectionDevices(int reverse)
ARGUMENTS
reverse
0 Return devices in forward direction.
1 Return devices in reverse direction.
RETURNS
The set of protection devices.
Create
Creates a path based on the provided elements.
DataObject SetPath.Create(list elements)
ARGUMENTS
elements Elements the path shall be created with. If two elements are provided, the re-
turned path will be the shortest path (SP) between those. If an incomplete path
v1,v2,...,vk is provided, then the result will be the concatenation of SP(v1,v2),
SP(v2,v3), ... (it is not possible to visit the same element twice). If the elements
form a complete path, this path will be returned.
RETURNS
DataObject Modification was successful.
None Modification failed. (e.g. elements can not be joined to a path.)
CreateTimeOvercurrentPlot
Generates and opens a graphic page containing a time-overcurrent plot showing the path’s
protection devices. In addition, the page shows a single line diagram of the path (SGL legend).
DataObject SetPath.CreateTimeOvercurrentPlot()
425

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
The generated graphic page (GrpPage).
GetAll
Returns all objects in the path definition.
list SetPath.GetAll()
RETURNS
The set of objects.
GetBranches
Returns all breanches in the path definition.
list SetPath.GetBranches([int reverse])
ARGUMENTS
reverse (optional)
0 Sort the branches in forward direction.
1 Sort the branches in reverse direction.
RETURNS
The set of branches.
GetBuses
Returns all busbars and terminals in the path definition.
list SetPath.GetBuses()
RETURNS
The set of busbars and terminals.
GetPathFolder
Returns the default folder for storing path objects.
DataObject SetPath.GetPathFolder([int create])
ARGUMENTS
create (optional)
0 Return only if the folder exists.
1 Create the folder if it does not exist.
RETURNS
DataObject Default folder for storing path.
None Default folder does not exist or could not be created.
426

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
### 5.5.13 ### SetPrj
Overview
GetFontID
SetFontFor
GetFontID
Determines the ID for given font. The font is automatically internally registered if it has not been
used before.
int SetPrj.GetFontID(const char* fontName,
int fontSize,
[int fontStyle = 0]
)
ARGUMENTS
fontName
Font name
fontSize Font size
fontStyle (optional)
Bitfield if bold, italic and/or underline
0 Regular (no style used
1 Bold
2 Italic
3 Bold and italic
4 Underline
RETURNS
Returns the font ID. The value is always greater than zero.
SetFontFor
Sets a font for a specified group of text boxes.
None SetPrj.SetFontFor(int sglOrBlock,
int labelResultOrTitle,
int nodesOrBranches,
string fontName,
int fontSize,
int fontStyle
)
ARGUMENTS
sglOrBlock
Font settings for single line or block diagrams
0 Single line diagrams
1 Block diagrams
427

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
labelResultOrTitle
Type of text box to be modified.
0 Labels
1 Results
2 Title and Legends
nodesOrBranches
Type of parent object
0 Nodes
1 Branches
fontName
Font name
fontSize Font size
fontStyle Font style
1 Bold
2 Italic
3 Bold and italic
4 Underline
### 5.5.14 ### SetScenario
Overview
Check
Default
Print
Check
Checks the scenario configuration. The action is identical to pressing the corresponding button
in the dialog.
NB: This function is only available if called on the configuration (SetScenario) of the currently
active project.
int IntScenario.Check()
RETURNS
0 Ok, check did not reveal any problems
1 Not ok, check found some problems. See the output window for details.
428

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
Default
Resets the scenario configuration to the default, built-in configuration. The action is identical to
pressing the corresponding button in the dialog.
NB: This function is only available if no scenario is active and called on the configuration
(SetScenario) of the currently active project.
None IntScenario.Default()
Print
Prints the scenario configuration to the output window. The action is identical to pressing the
corresponding button in the dialog.
NB: This function is only available if called on the configuration (SetScenario) of the currently
active project.
None IntScenario.Print()
### 5.5.15 ### SetSelect
Overview
AddRef
All
AllAsm
AllBars
AllBreakers
AllClosedBreakers
AllElm
AllLines
AllLoads
AllOpenBreakers
AllSym
AllTypLne
Clear
GetAll
AddRef
Adds a reference to the objects to the existing selection.
None SetSelect.AddRef(DataObject O)
None SetSelect.AddRef(list S)
ARGUMENTS
O An object.
S A set of objects.
429

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
All
Returns all objects in the selection.
list SetSelect.All()
RETURNS
The set of objects
AllAsm
Returns all asynchronous machines in the selection.
list SetSelect.AllAsm()
RETURNS
The set of objects
AllBars
Returns all busbars and terminals in the selection.
list SetSelect.AllBars()
RETURNS
The set of objects
AllBreakers
Returns all breakers in the selection.
list SetSelect.AllBreakers()
RETURNS
The set of objects
AllClosedBreakers
Returns all closed breakers in the selection.
list SetSelect.AllClosedBreakers()
RETURNS
The set of objects
AllElm
Returns all elements (Elm*) in the selection.
list SetSelect.AllElm()
430

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
The set of containing objects
AllLines
Returns all lines and line routes in the selection.
list SetSelect.AllLines()
RETURNS
The set of objects
AllLoads
Returns all loads in the selection.
list SetSelect.AllLoads()
RETURNS
The set of objects
AllOpenBreakers
Returns all open breakers in the selection.
list SetSelect.AllOpenBreakers()
RETURNS
The set of objects
AllSym
Returns all synchronous machines in the selection.
list SetSelect.AllSym()
RETURNS
The set of objects
AllTypLne
Returns all line types in the selection.
list SetSelect.AllTypLne()
RETURNS
The set of objects
431

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
Clear
Clears (deletes) the selection.
None SetSelect.Clear()
GetAll
Returns all objects in the selection which are of the class 'ClassName'.
list SetSelect.GetAll(str ClassName)
ARGUMENTS
ClassName
The object class name.
RETURNS
The set of objects
### 5.5.16 ### SetTabgroup
Overview
Activate
Close
CloseTab
ExportAllReportDocuments
ExportAllTableReports
GetTabCount
GetTabObject
GetTabTitle
GetTabType
IsClosed
IsInMainWindow
MoveTab
MoveTabs
MoveTabToMainWindow
MoveTabToNewFloatingGroup
MoveToMainWindow
MoveToNewFloatingWindow
Activate
This function is not supported in GUI-less mode.
Activates the tab group.
Calling this method before opening Graphic or Text Editor tabs will ensure that they are opened
in this group.
None SetTabgroup.Activate()
432

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
Close
This function is not supported in GUI-less mode.
Closes all tabs in the tab group, effectively closing the complete tab group.
None SetTabgroup.Close()
SEE ALSO
SetTabgroup.IsClosed()
CloseTab
This function is not supported in GUI-less mode.
Closes the specified tab.
None SetTabgroup.CloseTab(int tabIndex)
ARGUMENTS
tabIndex The index of the desired tab in the group. The first tab always has index 0.
ExportAllReportDocuments
This function is not supported in GUI-less mode.
Exports all report documents (displayed by PDF Viewer tabs) in the tab group to the specified
folder.
If no folder path is given, a folder selection dialog will pop up, allowing to manually select a
folder.
The names of the exported files are chosen based on the name of the corresponding report
document objects and are automatically adapted to avoid overwritting existing files.
int SetTabgroup.ExportAllReportDocuments([str folderPath])
ARGUMENTS
folderPath (optional)
The path to the folder the report documents should be exported to. If not given, a
folder selection dialog will pop up.
RETURNS
An error code:
0 No error occurred, export was successful.
1 User cancelled the folder selection dialog.
2 The specified folder path does not point to an existing folder.
3 User has no write access to the folder specified by the folder path.
4 This tab group does not contain any report documents.
433

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
ExportAllTableReports
This function is not supported in GUI-less mode.
Exports all tabular reports contained in the tab group in the selected format to the specified
folder.
If no folder path is given, a folder selection dialog will pop up, allowing to manually select a
folder.
The names of the exported files are chosen based on the name of the corresponding tabular
report objects and are automatically adapted to avoid overwritting existing files.
int SetTabgroup.ExportAllTableReports(int format,
[str folderPath]
)
ARGUMENTS
format The desired export format, specified by one of these values:
0 Excel (xlsx)
1 HTML
folderPath (optional)
The path to the folder the tabular reports should be exported to. If not given, a
folder selection dialog will pop up.
RETURNS
An error code:
0 No error occurred, export was successful.
1 User cancelled the folder selection dialog.
2 The specified folder path does not point to an existing folder.
3 User has no write access to the folder specified by the folder path.
4 This tab group does not contain any tabular reports.
GetTabCount
This function is not supported in GUI-less mode.
Returns the number of tabs in this tab group.
int SetTabgroup.GetTabCount()
RETURNS
The number of tabs in this tab group.
GetTabObject
This function is not supported in GUI-less mode.
Returns the object associated with the tab at the given index. Please note that not all tabs have
an associated object.
DataObject SetTabgroup.GetTabObject(int tabIndex)
434

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
ARGUMENTS
tabIndex The index of the desired tab in the group. The first tab always has index 0.
RETURNS
If the specified tab has an associated object this method returns one of these types:
SetDeskpage Graphics Page
GrpPage Plot Page
IntTextref Text reference (used by Text Editor tabs stored in Desktop)
ComTableport Tabular Report (only if report is stored in Desktop)
IntReportdoc Report document (displayed by PDF Viewer tab)
If the tab has no associated object or the given index is out of bounds, this method returns
NULL/None.
GetTabTitle
This function is not supported in GUI-less mode.
Returns the title of the tab at the given index.
str SetTabgroup.GetTabTitle(int tabIndex)
ARGUMENTS
tabIndex The index of the desired tab in the group. The first tab always has index 0.
RETURNS
The title of the specified tab (empty if index is out of bounds).
GetTabType
This function is not supported in GUI-less mode.
Returns the type of the tab at the given index.
int SetTabgroup.GetTabType(int tabIndex)
ARGUMENTS
tabIndex The index of the desired tab in the group. The first tab always has index 0.
RETURNS
The type of the specified tab:
-1 Error, the given tab index is out of bounds.
0 Graphic (Diagram, Plot, etc.)
1 Text Editor
2 Tabular Report
3 Variation Manager
4 Report document (displayed by PDF Viewer tab)
5 Data Manager
6 Network Model Manager
435

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
IsClosed
This function is not supported in GUI-less mode.
Determines wether the group is closed. Closed groups cannot be used for any operations.
Please note that opened tab groups are automatically closed as soon as they become empty,
e.g. when their last remaining tab is closed or moved to another group.
int SetTabgroup.IsClosed()
RETURNS
The state of the group:
0 The group is open.
1 The group is closed.
SEE ALSO
SetTabgroup.Close()
IsInMainWindow
This function is not supported in GUI-less mode.
Determines wether the group is docked to the main window or if it is floating.
int SetTabgroup.IsInMainWindow()
RETURNS
The location of the group:
0 The group is floating.
1 The group is docked to the main window.
SEE ALSO
SetTabgroup.MoveToMainWindow(), SetTabgroup.MoveToNewFloatingWindow()
MoveTab
This function is not supported in GUI-less mode.
Moves the tab at the specified index to the end of the given tab group.
None SetTabgroup.MoveTab(int tabIndex,
DataObject otherTabGroup)
ARGUMENTS
tabIndex The index of the desired tab in this group. The first tab always has index 0.
otherTabGroup
The tab group (SetTabgroup) the tab should be moved to.
436

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
MoveTabs
This function is not supported in GUI-less mode.
Moves all tabs of the group to the end of the specified group.
Please note that this group is automatically closed after all of its tabs are moved.
None SetTabgroup.MoveTabs(DataObject otherTabGroup)
ARGUMENTS
otherTabGroup
The tab group (SetTabgroup) the tabs should be moved to.
MoveTabToMainWindow
This function is not supported in GUI-less mode.
Moves the specified tab to a new group docked in the main window.
DataObject SetTabgroup.MoveTabToMainWindow(int tabIndex)
ARGUMENTS
tabIndex The index of the desired tab in the group. The first tab always has index 0.
RETURNS
The new tab group.
MoveTabToNewFloatingGroup
This function is not supported in GUI-less mode.
Moves the specified tab to a new floating group.
DataObject SetTabgroup.MoveTabToNewFloatingGroup(int tabIndex)
ARGUMENTS
tabIndex The index of the desired tab in the group. The first tab always has index 0.
RETURNS
The new tab group.
MoveToMainWindow
This function is not supported in GUI-less mode.
Docks this group to the main window.
If the group is already docked to the main window, calling this method has no effect.
None SetTabgroup.MoveToMainWindow()
437

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
SEE ALSO
SetTabgroup.IsInMainWindow(), SetTabgroup.MoveToNewFloatingWindow()
MoveToNewFloatingWindow
This function is not supported in GUI-less mode.
Moves this group to a new floating window.
If the group is already located in a floating window, calling this method has no effect.
None SetTabgroup.MoveToNewFloatingWindow()
SEE ALSO
SetTabgroup.IsInMainWindow(), SetTabgroup.MoveToMainWindow()
### 5.5.17 ### SetTboxconfig
Overview
Check
GetAvailableButtons
GetDisplayedButtons
Purge
SetDisplayedButtons
Check
Checks buttons to be displayed for invalid or duplicate ids and prints error messages.
int SetTboxconfig.Check()
RETURNS
0 No errors found.
1 Errors found.
GetAvailableButtons
Gets buttons available for selected tool bar.
str SetTboxconfig.GetAvailableButtons()
RETURNS
String ids of all buttons available for selected tool bar; ids are separated by '\n'.
GetDisplayedButtons
Gets buttons configured to be displayed in selected tool bar.
str SetTboxconfig.GetDisplayedButtons()
438

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
String ids of all buttons configured to be displayed in selected tool bar; ids are separated by
'\n'.
Purge
Purges buttons to be displayed from invalid or duplicate ids.
int SetTboxconfig.Purge()
RETURNS
0 No problems found.
1 Configuration was adapted.
SetDisplayedButtons
Sets buttons to be displayed in selected tool bar. Purges given buttons from invalid or duplicate
buttons (duplicate separators or breaks are kept).
int SetTboxconfig.SetDisplayedButtons(str buttonIds)
ARGUMENTS
buttonIds String ids of all buttons to be set as displayed buttons; ids have to be separated
by '\n'
RETURNS
0 Given buttons were stored without modification.
1 Given buttons were purged from invalid or duplicate ids.
### 5.5.18 ### SetTime
Overview
Date
GetTimeUTC
SetTime
SetTimeUTC
Time
Date
Sets date component to current system date.
None SetTime.Date()
SEE ALSO
SetTime.Time(), SetTime.SetTimeUTC()
439

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
GetTimeUTC
Gets UTC time as seconds since 01.01.1970 00:00 GMT.
int SetTime.GetTimeUTC()
RETURNS
UTC time as seconds since 01.01.1970 00:00 GMT.
SEE ALSO
SetTime.SetTimeUTC()
SetTime
Sets the time in the current year. There is no restriction to the values for H, M and S, except
for the fact that negative values are interpreted as zero. Values higher than 24 or 60 will be
processed normally by adding the hours, minutes and seconds into an absolute time, from
which a new hour-of-year, hour-of-day, minutes and seconds are calculated.
None SetTime.SetTime(float H,
[float M,]
[float S]
)
ARGUMENTS
H The hours
M (optional)
The minutes
S (optional)
The seconds
SetTimeUTC
Sets date and time to given time. The time must be given in UTC format as seconds since
01.01.1970 00:00 GMT.
None SetTime.SetTimeUTC(int time)
ARGUMENTS
time UTC time in seconds since 01.01.1970 00:00 GMT
SEE ALSO
SetTime.Date(), SetTime.Time()
Time
Sets time component to current system time.
None SetTime.Time()
440

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
SEE ALSO
SetTime.Date(), SetTime.SetTimeUTC()
### 5.5.19 ### SetUser
Overview
GetNumProcesses
GetNumProcesses
This function returns the actual number of processes for parallel computation.
int SetUser.GetNumProcesses()
RETURNS
The actual number of processes for parallel computation.
### 5.5.20 ### SetVipage
Overview
Close
DoAutoScaleX
DoAutoScaleY
GetOrInsertPlot
InsertPlot
MigratePage
SetAdaptX
SetAutoScaleX
SetResults
SetScaleX
SetStyle
SetTile
SetXVar
Show
Close
Closes the graphic page, if currently shown, and deletes it from the database.
int SetVipage.Close()
RETURNS
0 On success, no error occurred.
1 Otherwise
441

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
DoAutoScaleX
Scales the x-axes of all plots on the virtual instrument panel automatically.
None SetVipage.DoAutoScaleX()
DoAutoScaleY
Scales the y-axes of all plots on the virtual instrument panel automatically.
None SetVipage.DoAutoScaleY()
GetOrInsertPlot
Get or create a virtual instrument of the virtual instrument panel.
DataObject SetVipage.GetOrInsertPlot (str name,
[str class,]
[int create]
)
DEPRECATED NAMES
GetVI
ARGUMENTS
name Name of virtual instrument
class='VisPlot' (optional)
classname of virtual instrument.
create (optional)
Possible values:
0 do not create new virtual instrument
1 create virtual instrument if it does not exist already
RETURNS
Virtual instrument
InsertPlot
Creates a copy of the virtual instrument passed and displays the copy on this panel.
DataObject SetVipage.InsertPlot(DataObject vi)
DEPRECATED NAMES
CreateVI
ARGUMENTS
vi The virtual instrument which will be copied. Only virtual instruments are allowed
(classname 'Vis*').
442

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
RETURNS
Returns the created virtual instrument.
MigratePage
Converts this SetVipage to the new plot framework introduced in PowerFactory 2021, creating
a GrpPage:
• The original SetVipage will remain unchanged
• The created GrpPage will initially be hidden. Use GrpPage.Show() to make it visible.
None SetVipage.MigratePage()
RETURNS
The migrated plot page (GrpPage)
SetAdaptX
Sets the Adapt Scale option of the x-scale.
None SetVipage.SetAdaptX(int mode,
[float trigger]
)
ARGUMENTS
mode Possible values:
0 off
1 on
trigger (optional)
Trigger value, unused if mode is off or empty
SetAutoScaleX
Sets automatic scaling mode of the x-scale. A warning is issued if an invalid mode is passed to
the function.
None SetVipage.SetAutoScaleX(int mode)
ARGUMENTS
mode Possible values:
0 never
1 after simulation
2 during simulation
443

---

5.5. SETTINGS CHAPTER 5. OBJECT METHODS
SetResults
Sets default results object of virtual instrument panel.
None SetVipage.SetResults(DataObject res)
ARGUMENTS
res Result object to set or None to reset. Valid result object is any of class ElmRes,
IntComtrade and IntComtradeset.
SetScaleX
Sets x-axis scale. A function call without arguments sets the Auto Scale setting to On without
changing the scale itself.
None SetVipage.SetScaleX()
None SetVipage.SetScaleX(float min,
float max,
[int log]
)
ARGUMENTS
min (optional)
Minimum of x-scale.
max (optional)
Maximum of x-scale.
log (optional)
Possible values:
0 linear
1 logarithmic
SetStyle
Sets style of virtual instrument panel. A warning message is issued in the case that a style with
the given name does not exist.
None SetVipage.SetStyle(str name)
ARGUMENTS
name Style Name
SetTile
Rearranges the virtual instrument on the panel.
None SetVipage.SetTile([int tile])
444

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
tile=1 (optional) tile =0 arrange virtual instruments automatically (like tiles)
tile=1 arrange them horizontally
SetXVar
Sets x-axis variable. If The default x-axis variable (time) is set if no argument is passed.
None SetVipage.SetXVar()
None SetVipage.SetXVar(DataObject obj,
str varname
)
ARGUMENTS
obj (optional)
x-axis object
varname (optional)
variable of obj
Show
Displays the plot page in the desktop.
int SetVipage.Show()
RETURNS
0 On success, no error occurred.
1 Otherwise
## 5.6 ## Others
### 5.6.1 ### BlkDef
Overview
Check
Compile
Encrypt
GetCheckSum
Pack
PackAsMacro
ResetThirdPartyModule
SetThirdPartyModule
445

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Check
Verifies the DSL model equations.
int BlkDef.Check()
RETURNS
0 BlkDef is OK.
1 Error during parsing.
2 Compiled model, no check is possible.
Compile
Compiles the model to a DLL. Can be called on an already compiled model. A study case of a
project has to be active.
None BlkDef.Compile([string modelPath])
ARGUMENTS
modelPath (optional)
Full path to a location where the model should be stored. Leave empty to use
default.
Encrypt
Encrypts this block definition. It has to be packed as macro before.
int BlkDef.Encrypt([int removeObjectHistory])
ARGUMENTS
removeObjectHistory (optional)
H andling of unencrypted object history in database, e.g. used by project versions
or by undo:
0 Do not remove.
1 Do remove (default).
2 Show dialog and ask.
RETURNS
0 On success.
1 On error.
SEE ALSO
BlkDef.PackAsMacro()
GetCheckSum
str BlkDef.GetCheckSum()
DEPRECATED NAMES
CalculateCheckSum
446

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
The checksum of the block definition (0000-0000-0000-0000 for frames).
Pack
Copies all used macros (i.e. referenced BlkDef) to this block.
int BlkDef.Pack([int inclGlobalLib])
ARGUMENTS
inclGlobalLib (optional)
Include also objects from DIgSILENT Library (default = 1)
RETURNS
0 On success.
1 On error.
PackAsMacro
Collects all equations, stores them to this model and deletes block diagram and all macro
references.
int BlkDef.PackAsMacro()
RETURNS
0 On success.
1 On error.
SEE ALSO
BlkDef.Encrypt()
ResetThirdPartyModule
Resets the third party licence. Only possible for non-encrypted, non-compiled blocks. Requires
masterkey licence for third party module currently set.
int BlkDef.ResetThirdPartyModule()
RETURNS
0 On success.
1 On error.
SetThirdPartyModule
Sets the third party licence to a specific value. Only possible for non-encrypted, non-compiled
blocks with no third party licence set so far. Requires masterkey licence for third party module
to be set.
int BlkDef.SetThirdPartyModule(str companyCode,
str moduleCode
)
447

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
companyCode
D isplay name or numeric value of company code.
moduleCode
D isplay name or numeric value of third party module.
RETURNS
0 On success.
1 On error.
### 5.6.2 ### BlkSig
Overview
GetFromSigName
GetToSigName
GetFromSigName
str BlkSig.GetFromSigName()
RETURNS
The name of the output from which the signal is connected. In cases of no connection, an
empty string.
GetToSigName
str BlkSig.GetToSigName()
RETURNS
The name of the input to which the signal is connected. In cases of no connection, an empty
string.
### 5.6.3 ### ChaVecfile
Overview
Update
Update
Reloads the file from disk. Same behaviour like button update.
int ChaVecfile.Update([int msgOn = 0])
448

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
msgOn (optional)
Reporting of errors:
0 No error message is shown in case that the file can not be loaded
(default).
1 Emit an error message in case that the file can not be loaded.
RETURNS
The number of samples (rows) read from the file.
### 5.6.4 ### CimArchive
Overview
ConvertToBusBranch
ConvertToBusBranch
Performs the conversion of CimModels in the selected CimArchive to bus-branch model repre-
sentation.
Note that this function will work only on CGMES v2.4.15 CimArchives. Conversion of CimArchives
to bus-branch model representation for other CGMES versions is not supported.
None CimArchive.ConvertToBusBranch()
EXAMPLE
This example converts a CimArchive to a Bus-Branch model. The CimArchive is selected in
the archive variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, archive] = script.GetExternalObject("archive")
archive.ConvertToBusBranch();
449

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.5 ### CimModel
Overview
DeleteParameterAtIndex
GetAttributeEnumerationType
GetModelsReferencingThis
GetParameterCount
GetParameterNamespace
GetParameterValue
HasParameter
RemoveParameter
SetAssociationValue
SetAssociationValue
SetAttributeEnumeration
SetAttributeEnumeration
SetAttributeValue
SetAttributeValue
DeleteParameterAtIndex
Removes the parameter (attribute, or association) value at the given index.
None CimModel.DeleteParameterAtIndex(str parameter, int index)
ARGUMENTS
parameter
Full-name specifier of the attribute, or association
(e.g. "Model.profile")
index Index of the parameter
EXAMPLE
This example deletes the "Model.profile" parameter of the CimModel at index 1. The Cim-
Model is selected in the model variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, model] = script.GetExternalObject("model")
model.DeleteParameterAtIndex("Model.profile", 1)
GetAttributeEnumerationType
Returns the enumeration type of the attribute.
str CimModel.GetAttributeEnumerationType(str attribute)
ARGUMENTS
attribute Full-name specifier of the attribute (e.g. "GeneratingUnit.genControlSource")
450

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetModelsReferencingThis
Returns all CIM models (CimModel) that reference the calling model.
list CimModel.GetModelsReferencingThis()
RETURNS
CIM models that reference the calling model. The order of the set is undefined.
EXAMPLE
This example prints the profile of CIM models referencing a selected CimModel. The Cim-
Model is selected in the model variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, model] = script.GetExternalObject("model")
cimModels = model.GetModelsReferencingThis()
for cimModel in cimModels:
app.PrintInfo(cimModel.GetParameterValue("Model.profile"))
GetParameterCount
Returns the number of parameters (attribute, or association) of given type.
int CimModel.GetParameterCount(str parameter)
ARGUMENTS
parameter
Full-name specifier of the attribute, or association
(e.g. "Model.profile")
EXAMPLE
This example prints the "Model.profile" attributes for all CIM models from the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
cimModels = project.GetContents("*.CimModel", 1)
for cimModel in cimModels :
nProfiles = cimModel.GetParameterCount("Model.profile")
app.PrintInfo("Model %s has %d profiles" % (cimModel, nProfiles))
for i in range(nProfiles):
profile = cimModel.GetParameterValue("Model.profile", i)
app.PrintInfo("Profile:%d = %s" % (i, profile))
GetParameterNamespace
Returns the namesace of the parameter (attribute, or association).
str CimModel.GetParameterNamespace(str parameter)
451

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
parameter
Full-name specifier of the attribute, or association
(e.g. "Model.created")
EXAMPLE
This example prints the namespace of the "Model.created" parameter for the CimModel that
is selected in the model variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, model] = script.GetExternalObject("model")
namespace = model.GetParameterNamespace("Model.created")
app.PrintInfo(namespace)
GetParameterValue
Returns the value of the parameter (attribute, or association) at the given index if available. If the
parameter (attribute, or association) is not available, or the index is out of bounds the function
returns an empty string.
str CimModel.GetParameterValue(str parameter, [int index])
ARGUMENTS
parameter
Full-name specifier of the attribute, or association
(e.g. "Model.modelingAuthoritySet")
index Index of the parameter:
0 Default index
EXAMPLE
This example prints the "Model.modelingAuthoritySet" parameter for a CimModel. The Cim-
Model is selected in the model variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, model] = script.GetExternalObject("model")
app.PrintInfo(model.GetParameterValue("Model.modelingAuthoritySet"))
HasParameter
Checks whether the CimModel has the parameter (attribute, or association) specified.
int CimModel.HasParameter(str parameter)
452

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
parameter
Full-name specifier of the attribute, or association
(e.g. "Model.modelingAuthoritySet")
RETURNS
1 if parameter is specified
0 if parameter is not specified
EXAMPLE
This example checks if a selected CimModel contains the "Model.scenarioTime" parameter.
The CimModel is selected in the model variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, model] = script.GetExternalObject("model")
hasParameter = model.HasParameter("Model.scenarioTime")
if hasParameter == 1:
app.PrintInfo("Parameter exists.")
else:
app.PrintInfo("Parameter does not exist.")
RemoveParameter
Removes all occurrences of the parameter (attribute, or association).
None CimModel.RemoveParameter(str parameter)
ARGUMENTS
parameter
Full-name specifier of the attribute, or association
(e.g. "Model.scenarioTime")
EXAMPLE
This example removes the "Model.scenarioTime" parameter from all CIM models from the
active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
cimModels = project.GetContents("*.CimModel", 1)
for cimModel in cimModels :
cimModel.RemoveParameter("Model.scenarioTime")
453

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetAssociationValue
Adds the association if not available yet, and sets its value at the given index. If the association
is already added, the function sets a new value at the given index only.
None CimModel.SetAssociationValue(str association,
str value,
[int index])
ARGUMENTS
association
Full-name specifier of the association (e.g. "Model.DependentOn")
value Value of the association
index Index of the association:
0 Default index
EXAMPLE
This example sets the "Model.DependentOn" parameter at index 1 for a selected CimModel.
The CimModel is selected in the model variable in External Objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, model] = script.GetExternalObject("model")
dependentOnId = "21df3d4d-3f82-4998-be21-772e3d2d573f"
model.SetAssociationValue("Model.DependentOn", dependentOnId, 1)
SetAssociationValue
Adds the association if not available yet, and sets its namespace and value. If the association
is already added, the function sets its namespace and value only.
None CimModel.SetAssociationValue(str association,
str value,
str nspace)
ARGUMENTS
attribute Full-name specifier of the association (e.g. "Model.DependentOn")
value Value of the association
nspace Namespace of the association (e.g. "md")
EXAMPLE
This example sets the "Model.DependentOn" parameter for a selected CimModel. The Cim-
Model is selected in the model variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, model] = script.GetExternalObject("model")
dependentOnId = "21df3d4d-3f82-4998-be21-772e3d2d573f"
model.SetAssociationValue("Model.DependentOn", dependentOnId, "md")
454

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetAttributeEnumeration
Adds the attribute if not available yet, and sets its enumeration type and value. If the attribute is
already added, the function sets its enumeration type and value only.
None CimModel.SetAttributeEnumeration(str attribute,
str enumerationType,
str value)
ARGUMENTS
attribute Full-name specifier of the attribute (e.g. "GeneratingUnit.genControlSource")
enumerationType
Enumeration type of the attribute (e.g. "GeneratorControlSource")
value Value of the enumeration (e.g. "offAGC")
SetAttributeEnumeration
Adds the attribute if not available yet, and sets its namespace, enumeration type and value.
If the attribute is already added, the function sets its namespace, enumeration type and value
only.
None CimModel.SetAttributeEnumeration(str attribute,
str enumerationType,
str value,
str nspace)
ARGUMENTS
attribute Full-name specifier of the attribute (e.g. "GeneratingUnit.genControlSource")
enumerationType
Enumeration type of the attribute (e.g. "GeneratorControlSource")
value Value of the attribute (e.g. "offAGC")
nspace Namespace of the attribute (e.g. "cim")
SetAttributeValue
Adds the attribute if not available yet, and sets its value at the given index. If the attribute is
already added, the function sets a new value at the given index only.
None CimModel.SetAttributeValue(str attribute,
str value,
[int index])
ARGUMENTS
attribute Full-name specifier of the attribute (e.g. "Model.modelingAuthoritySet")
value Value of the attribute
index Index of the attribute:
0 Default index
455

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
EXAMPLE
This example sets the "Model.profile" parameter at index 2 for a selected CimModel. The
CimModel is selected in the equipmentModel variable in External objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, equipmentModel] = script.GetExternalObject("equipmentModel")
equipmentShortCircuit = "http://entsoe.eu/CIM/EquipmentShortCircuit/3/1"
equipmentModel.SetAttributeValue("Model.profile",
equipmentShortCircuit,
2)
SetAttributeValue
Adds the attribute if not available yet, and sets its namespace and value. If the attribute is
already added, the function sets its namespace and value only.
None CimModel.SetAttributeValue(str attribute,
str value,
str nspace)
ARGUMENTS
attribute Full-name specifier of the attribute (e.g. "Model.modelingAuthoritySet")
value Value of the attribute
nspace Namespace of the attribute (e.g. "md")
EXAMPLE
This example sets the "Model.modelingAuthoritySet" parameter for all CIM models from the
active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
cimModels = project.GetContents("*.CimModel", 1)
for cimModel in cimModels :
cimModel.SetAttributeValue("Model.modelingAuthoritySet", "mas", "md")
456

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.6 ### CimObject
Overview
DeleteParameterAtIndex
GetAttributeEnumerationType
GetObjectsReferencingThis
GetObjectsWithSameId
GetParameterCount
GetParameterNamespace
GetParameterValue
GetPfObjects
HasParameter
RemoveParameter
SetAssociationValue
SetAssociationValue
SetAttributeEnumeration
SetAttributeEnumeration
SetAttributeValue
SetAttributeValue
DeleteParameterAtIndex
Removes the parameter (attribute, or association) value at the given index.
None CimObject.DeleteParameterAtIndex(str parameter,
int index)
ARGUMENTS
parameter
Full-name of the attribute, or association
(e.g. "TopologicalIsland.TopologicalNodes")
index Index of the parameter
EXAMPLE
This example removes all "TopologicalIsland.TopologicalNodes" parameters values from all
"TopologicalIsland" CIM objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
topoNodesParameter = "TopologicalIsland.TopologicalNodes"
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
if cimObject.GetAttribute("cimClass") == "TopologicalIsland":
nNodes = cimObject.GetParameterCount(topoNodesParameter)
app.PrintInfo("TP-island %s has %d TP-nodes" % (cimObject, nNodes))
for i in range(nNodes, -1, -1):
cimObject.DeleteParameterAtIndex(topoNodesParameter, i)
457

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetAttributeEnumerationType
Returns the enumeration type of the attribute.
str CimObject.GetAttributeEnumerationType(str attribute)
ARGUMENTS
attribute Full-name of the attribute (e.g. "SynchronousMachine.shortCircuitRotorType")
EXAMPLE
This example prints the enumeration type of the "SynchronousMachine.shortCircuitRotorType"
attribute of a "SynchronousMachine" CimObject. The CimObject is selected in the cimObject
variable in External Objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, cimObject] = script.GetExternalObject("cimObject")
attributeName = "SynchronousMachine.shortCircuitRotorType"
app.PrintInfo(cimObject.GetAttributeEnumerationType(attributeName))
GetObjectsReferencingThis
Returns all CIM objects (CimObject) that reference the calling object. The set of objects returned
is also determined by the DependentOn and Supersedes references set in parent CIM model
objects. In order for a CIM object to reference another CIM object, the parent CIM model of the
former object has to hold a reference to the parent CIM model of the later object.
list CimObject.GetObjectsReferencingThis()
RETURNS
CIM objects that reference the calling object. The order of the set is undefined.
EXAMPLE
This example prints all CIM objects which reference the "SynchronousMachine" CimObject.
The SynchronousMachine is selected in the machine variable in External Objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, machine] = script.GetExternalObject("machine")
cimObjects = machine.GetObjectsReferencingThis()
for cimObject in cimObjects:
app.PrintInfo(cimObject)
GetObjectsWithSameId
Returns all CIM objects (CimObject) that have the same Resource ID as this object.
list CimObject.GetObjectsWithSameId()
458

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
CIM objects that have the same Resource ID as this object.
EXAMPLE
This example prints all CIM objects with the same CIM RDF ID as the "SynchronousMa-
chine" CimObject. The SynchronousMachine is selected in the machine variable in External
Objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, machine] = script.GetExternalObject("machine")
cimObjects = machine.GetObjectsWithSameId()
for cimObject in cimObjects:
app.PrintInfo(cimObject)
GetParameterCount
Returns the number of parameters (attribute, or association) of given type.
int CimObject.GetParameterCount(str parameter)
ARGUMENTS
parameter
Full-name of the attribute, or association
(e.g. "TopologicalIsland.TopologicalNodes")
EXAMPLE
This example prints the IDs of all "TopologicalNode" CIM objects from all "TopologicalIsland"
CIM objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
topoNodesParameter = "TopologicalIsland.TopologicalNodes"
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
if cimObject.GetAttribute("cimClass") == "TopologicalIsland":
nNodes = cimObject.GetParameterCount(topoNodesParameter)
app.PrintInfo("TP-island %s has %d TP-nodes" % (cimObject, nNodes))
for i in range(nNodes):
nodeId = cimObject.GetParameterValue(topoNodesParameter, i)
app.PrintInfo("CIM RDF ID of TP-node %d is: %s" % (i, nodeId))
GetParameterNamespace
Returns the namesace of the parameter (attribute, or association).
str CimObject.GetParameterNamespace(str parameter)
459

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
parameter
Full-name of the attribute, or association
(e.g. "IdentifiedObject.name")
EXAMPLE
This example prints the namespace of the "IdentifedObject.name" parameter of a CimObject.
The CimObject is selected in the acLineSegment variable in External Objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, acLineSegment] = script.GetExternalObject("acLineSegment")
app.PrintInfo(acLineSegment.GetParameterNamespace("IdentifiedObject.name"))
GetParameterValue
Returns the value of the parameter (attribute, or association) at the given index if available. If the
parameter (attribute, or association) is not available, or the index is out of bounds the function
returns an empty string.
str CimObject.GetParameterValue(str parameter, [int index])
ARGUMENTS
parameter
Full-name of the attribute, or association
(e.g. "IdentifiedObject.name")
index Index of the parameter:
0 Default index
EXAMPLE
This example prints the "IdentifedObject.name" parameter of a selected CimObject. The
CimObject is selected in the cimObject variable in External Objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, cimObject] = script.GetExternalObject("cimObject")
app.PrintInfo(cimObject.GetParameterValue("IdentifiedObject.name"))
GetPfObjects
Returns all PF objects that have the same Resource ID as this CIM object.
list CimObject.GetPfObjects()
RETURNS
PF objects that have the same Resource ID as this CIM object.
460

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
EXAMPLE
This example prints all PowerFactory objects with the same CIM RDF ID as the "Synchronous-
Machine" CimObject. The SynchronousMachine is selected in the machine variable in Exter-
nal objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, machine] = script.GetExternalObject("machine")
pfObjects = machine.GetPfObjects()
for pfObject in pfObjects:
app.PrintInfo(pfObject)
HasParameter
Checks whether the CimObject has the parameter (attribute, or association) specified.
int CimObject.HasParameter(str parameter)
ARGUMENTS
parameter
Full-name of the attribute, or association
(e.g. "IdentifiedObject.name")
RETURNS
1 if parameter is specified
0 if parameter is not specified
EXAMPLE
This example checks if a CimObject contains the "IdentifiedObject.name" parameter. The
CimObject is selected in the cimObject variable in External Objects.
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
[error, cimObject] = script.GetExternalObject("cimObject")
hasParameter = cimObject.HasParameter("IdentifiedObject.name")
if hasParameter == 1:
app.PrintInfo("Parameter exists.")
else:
app.PrintInfo("Parameter does not exist.")
RemoveParameter
Removes all occurrences of the parameter (attribute, or association).
None CimObject.RemoveParameter(str parameter)
ARGUMENTS
parameter
Full-name of the attribute, or association
(e.g. "SynchronousMachine.shortCircuitRotorType")
461

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
EXAMPLE
This example removes the "SynchronousMachine.shortCircuitRotorType" parameter from all
"SynchronousMachine" CIM objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
if cimObject.GetAttribute("cimClass") == "SynchronousMachine":
cimObject.RemoveParameter("SynchronousMachine.shortCircuitRotorType")
SetAssociationValue
Adds the association if not available yet, and sets its value at the given index. If the association
is already added, the function sets a new value at the given index only.
None CimObject.SetAssociationValue(str association,
str value,
[int index]
)
ARGUMENTS
association
Full-name of the association (e.g. "Equipment.EquipmentContainer")
value Value of the association
index Index of the association:
0 Default index
SetAssociationValue
Adds the association if not available yet, and sets its namespace and value. If the association
is already added, the function sets its namespace and value only.
None CimObject.SetAssociationValue(str association,
str value,
str nspace)
ARGUMENTS
attribute Full-name of the association (e.g. "NonConformLoad.LoadGroup")
value Value of the association
nspace Namespace of the association (e.g. "cim")
EXAMPLE
This example adds the missing association "NonConformLoad.LoadGroup" on "NonConform-
Load" CIM objects in the active project. The association is set to the object defined in the
loadGroup variable in External Objects.
462

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
script = app.GetCurrentScript()
[error, loadGroup] = script.GetExternalObject("loadGroup")
loadGroupId = loadGroup.GetAttribute("resID")
loadGroupParameter = "NonConformLoad.LoadGroup"
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
cimClass = cimObject.GetAttribute("cimClass")
if cimClass == "NonConformLoad":
# concrete CimObject has the about parameter set to 0
if cimObject.GetAttribute("about") == 0:
if cimObject.HasParameter(loadGroupParameter) == 0:
cimObject.SetAssociationValue(loadGroupParameter,
loadGroupId,
"cim")
SetAttributeEnumeration
Adds the attribute if not available yet, and sets its enumeration type and value. If the attribute is
already added, the function sets its enumeration type and value only.
None CimObject.SetAttributeEnumeration(str attribute,
str enumerationType,
str value)
ARGUMENTS
attribute Full-name of the attribute (e.g. "SynchronousMachine.shortCircuitRotorType")
enumerationType
Enumeration type of the attribute (e.g. "ShortCircuitRotorKind")
value Value of the enumeration (e.g. "salientPole1")
EXAMPLE
This example adds the missing attribute "SynchronousMachine.shortCircuitRotorType" on
"SyncronousMachine" CIM objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
parameter = "SynchronousMachine.shortCircuitRotorType"
type = "ShortCircuitRotorKind"
value = "salientPole1"
project = app.GetActiveProject()
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
cimClass = cimObject.GetAttribute("cimClass")
if cimClass == "SynchronousMachine":
# concrete CimObject has the about parameter set to 0
if cimObject.GetAttribute("about") == 0:
if cimObject.HasParameter(parameter) == 0:
cimObject.SetAttributeEnumeration(parameter, type, value)
463

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetAttributeEnumeration
Adds the attribute if not available yet, and sets its namespace, enumeration type and value.
If the attribute is already added, the function sets its namespace, enumeration type and value
only.
None CimObject.SetAttributeEnumeration(str attribute,
str enumerationType,
str value,
str nspace)
ARGUMENTS
attribute Full-name of the attribute (e.g. "SynchronousMachine.shortCircuitRotorType")
enumerationType
Enumeration type of the attribute (e.g. "ShortCircuitRotorKind")
value Value of the attribute (e.g. "salientPole1")
nspace Namespace of the attribute (e.g. "cim")
EXAMPLE
This example adds the missing attribute "SynchronousMachine.shortCircuitRotorType" on
"SyncronousMachine" CIM objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
parameter = "SynchronousMachine.shortCircuitRotorType"
type = "ShortCircuitRotorKind"
value = "salientPole1"
namespace = "cim"
project = app.GetActiveProject()
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
if cimObject.GetAttribute("cimClass") == "SynchronousMachine":
# concrete CimObject has the about parameter set to 0
if cimObject.GetAttribute("about") == 0:
if cimObject.HasParameter(parameter) == 0:
cimObject.SetAttributeEnumeration(parameter, type, value, namespace)
SetAttributeValue
Adds the attribute if not available yet, and sets its value at the given index. If the attribute is
already added, the function sets a new value at the given index only.
None CimObject.SetAttributeValue(str attribute,
str value,
[int index])
ARGUMENTS
attribute Full-name of the attribute (e.g. "IdentifiedObject.name")
value Value of the attribute
index Index of the attribute:
0 Default index
464

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
EXAMPLE
This example adds the prefix "Load_" to the "IdentifiedObjet.name" attribute for all concrete
"NonConformLoad" CIM objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
cimClass = cimObject.GetAttribute("cimClass")
if cimClass == "NonConformLoad":
# concrete CimObject has the about parameter set to 0
if cimObject.GetAttribute("about") == 0:
oldName = cimObject.GetParameterValue("IdentifiedObject.name")
newName = "Load_" + oldName
cimObject.SetAttributeValue("IdentifiedObject.name", newName)
SetAttributeValue
Adds the attribute if not available yet, and sets its namespace and value. If the attribute is
already added, the function sets its namespace and value only.
None CimObject.SetAttributeValue(str attribute,
str value,
str nspace)
ARGUMENTS
attribute Full-name of the attribute (e.g. "Equipment.aggregate")
value Value of the attribute
nspace Namespace of the attribute (e.g. "cim")
EXAMPLE
This example sets the "Equipment.aggregate" attribute to "false" for all concrete "NonCon-
formLoad" CIM objects in the active project.
import powerfactory
app = powerfactory.GetApplicationExt()
project = app.GetActiveProject()
cimObjects = project.GetContents("*.CimObject", 1)
for cimObject in cimObjects :
cimClass = cimObject.GetAttribute("cimClass")
if cimClass == "NonConformLoad":
# concrete CimObject has the about parameter set to 0
if cimObject.GetAttribute("about") == 0:
cimObject.SetAttributeValue("Equipment.aggregate", "false", "cim")
465

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.7 ### GrpPage
Overview
ChangeStyle
DoAutoScale
DoAutoScaleX
DoAutoScaleY
GetOrInsertCurvePlot
GetOrInsertPlot
GetPlot
RemovePage
SetAutoScaleModeX
SetAutoScaleModeY
SetLayoutMode
SetResults
SetScaleTypeX
SetScaleTypeY
SetScaleX
SetScaleY
Show
ChangeStyle
Applies the plot style identified by the given name to all plots on this page.
int GrpPage.ChangeStyle(str styleName)
ARGUMENTS
styleName
Name of the style template to apply.
RETURNS
0 On success.
1 On error.
DoAutoScale
Adapts axis ranges of all plots on the page such that they show the entire data range.
None GrpPage.DoAutoScale([int axisDimension])
ARGUMENTS
axisDimension (optional)
Limits auto-scaling to one dimension. Possible values:
0 Scale only x-axes.
1 Scale only y-axes.
466

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
DoAutoScaleX
Adapts x-axis ranges of all plots on the page such that they show the entire data range.
None GrpPage.DoAutoScaleX()
DoAutoScaleY
Adapts y-axis ranges of all plots on the page such that they show the entire data range.
None GrpPage.DoAutoScaleY()
GetOrInsertCurvePlot
Finds a curve plot by name, or creates it if not found.
This function is deprecated. Please use the more general function GrpPage.GetOrInsertPlot()
instead.
DataObject GrpPage.GetOrInsertCurvePlot(str name,
[int create = 1]
)
ARGUMENTS
name Name of plot-
create (optional)
Possible values:
0 Do not create new plot if it does not exist already.
1 Create plot if it does not exist already (default).
RETURNS
Found or created PltLinebarplot object.
GetOrInsertPlot
Finds a plot by name, or creates it if not found.
DataObject GrpPage.GetOrInsertPlot(str name,
int type,
[int create = 1]
)
ARGUMENTS
name Name of plot.
type Type of plot to create:
1 Curve plot.
2 XY plot: curve plot whose x-axis mode is set to ’XY’.
3 Discrete bar plot: curve plot whose x-axis mode is set to ’discrete’.
4 Vector plot.
6 Eigenvalue plot: scatter plot displaying modal eigenvalues.
467

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
7 Mode polar plot: vector plot displaying state vectors of an eigenmode.
8 Mode bar plot: bar plot displaying state vectors of an eigenmode.
10 Time-overcurrent plot.
12 R-X plot.
13 Relay operational limits plot.
14 Biased current differential plot.
20 Network graphic: shows a single line diagram on a plot page.
create (optional)
Possible values:
0 Do not create new plot if it does not exist already.
1 Create plot if it does not exist already (default).
RETURNS
Found or created plot object:
None No matching plot with name was found or created.
PltVectorplot Vector plot, mode polar plot.
PltNetgraphic Network graphic.
PltLinebarplot All other plot types.
GetPlot
Returns the plot on this page with the given name.
DataObject GrpPage.GetPlot(str name)
ARGUMENTS
name Name of the plot to look for.
RETURNS
Plot object if found, or None otherwise.
SEE ALSO
GrpPage.GetOrInsertPlot()
RemovePage
Closes the graphic page, if currently shown, and deletes it from the database.
None GrpPage.RemovePage()
SetAutoScaleModeX
Defines whether the x-axes on the page should automatically adapt their range on data changes.
None GrpPage.SetAutoScaleModeX(int mode)
468

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
mode Possible values:
0 Off (do not react to data changes).
1 Adapt scale after calculation has finished.
2 Adapt scale during live plotting.
SetAutoScaleModeY
Defines whether the y-axes on the page should automatically adapt their range on data changes.
None GrpPage.SetAutoScaleModeY(int mode)
ARGUMENTS
mode Possible values:
0 Off (do not react to data changes).
1 Adapt scale after calculation has finished.
2 Adapt scale during live plotting.
SetLayoutMode
Defines the automatic arrangement of plots on the page.
None GrpPage.SetLayoutMode(int mode)
ARGUMENTS
mode Possible values:
0 Off (do not arrange plots automatically).
1 Arrange plots vertically.
2 Arrange plots on grid.
SetResults
Sets the default results object of page.
None GrpPage.SetResults(DataObject res)
ARGUMENTS
res Result object to set or None to reset. Valid result object is any of class ElmRes,
IntComtrade and IntComtradeset.
SetScaleTypeX
Sets the scale type (linear, logarithmic) of all x-axes on the page.
None GrpPage.SetScaleTypeX(int scaleType)
469

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
scaleType
Possible values:
0 linear
1 logarithmic
SetScaleTypeY
Set the scale type (linear, logarithmic, dB) of all y-axes on the page.
None GrpPage.SetScaleTypeY(int scaleType)
ARGUMENTS
scaleType
Possible values:
0 linear
1 logarithmic
2 dB
SetScaleX
Sets the scale of all x-axes on the page.
None GrpPage.SetScaleX(float min,
float max
)
ARGUMENTS
min Minimum of x-scale.
max Maximum of x-scale.
SetScaleY
Sets the scale of all y-axes on the page.
None GrpPage.SetScaleY(float min,
float max
)
ARGUMENTS
min Minimum of y-scale.
max Maximum of y-scale.
Show
Displays the diagram page in the desktop.
int GrpPage.Show()
470

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success, no error occurred.
1 Otherwise.
### 5.6.8 ### IntAddonvars
Overview
AddDouble
AddDoubleMatrix
AddDoubleVector
AddInteger
AddIntegerVector
AddObject
AddObjectVector
AddString
RemoveParameter
RenameClass
RenameParameter
SetConstraint
AddDouble
Adds a new double parameter to the Data Extension configuration object.
int IntAddonvars.AddDouble(str parameterName,
str desc,
str unitText,
float initialValue
)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
unitText The unit of the new parameter
initialValue
The initial value of the new parameter
RETURNS
0 attribute was successfully added
-1 error (object cannot be modified)
-2 error (parameter name contains illegal characters)
row error (parameter with same name already exists in returned row)
471

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
AddDoubleMatrix
Adds a new double vector parameter to the Data Extension configuration object.
int IntAddonvars.AddDoubleMatrix(str parameterName,
str desc,
int initialRows,
int initialColumns,
str unitText,
float initialValue)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
initialRows
The initial number of rows for the matrix
initialColumns
The initial number of columns for the matrix
unitText The unit of the new parameter
initialValue
The initial value for the elements
RETURNS
0 attribute was successfully added
-1 error (object cannot be modified)
-2 error (parameter name contains illegal characters)
row error (parameter with same name already exists in returned row)
AddDoubleVector
Adds a new double vector parameter to the Data Extension configuration object.
int IntAddonvars.AddDoubleVector(str parameterName,
str desc,
int initialSize,
str unitText,
float initialValue
)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
initialSize The initial size of the vector
unitText The unit of the new parameter
initialValue
The initial value for the elements
472

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 attribute was successfully added
-1 error (object cannot be modified)
-2 error (parameter name contains illegal characters)
row error (parameter with same name already exists in returned row)
AddInteger
Adds a new integer parameter to the Data Extension configuration object.
int IntAddonvars.AddInteger(str parameterName,
str desc,
str unitText,
int initialValue
)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
unitText The unit of the new parameter
initialValue
The initial value of the new parameter
RETURNS
0 attribute was successfully added
-1 error (object cannot be modified)
-2 error (parameter name contains illegal characters)
row error (parameter with same name already exists in returned row)
AddIntegerVector
Adds a new integer vector parameter to the Data Extension configuration object.
int IntAddonvars.AddIntegerVector(str parameterName,
str desc,
int initialSize,
str unitText,
int initialValue)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
initialSize The initial size of the vector
unitText The unit of the new parameter
initialValue
The initial value for the elements
473

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 attribute was successfully added
-1 error (object cannot be modified)
-2 error (parameter name contains illegal characters)
row error (parameter with same name already exists in returned row)
AddObject
Adds a new string parameter to the Data Extension configuration object.
int IntAddonvars.AddObject(str parameterName,
str desc,
str classFilter
)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
classFilter
The filter for the objects which are allowed for selection
RETURNS
Zero if attribute was successfully added. One based row number if there already is a param-
eter with the same name. Returns -1 if the object cannot be modified.
AddObjectVector
Adds a new object vector parameter to the Data Extension configuration object.
int IntAddonvars.AddObjectVector(str parameterName,
str desc,
int initialSize,
str classFilter
)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
initialSize The initial size of the vector
classFilter
The filter for the objects which are allowed for selection
RETURNS
0 attribute was successfully added
-1 error (object cannot be modified)
-2 error (parameter name contains illegal characters)
row error (parameter with same name already exists in returned row)
474

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
AddString
Adds a new string parameter to the Data Extension configuration object.
int IntAddonvars.AddString(str parameterName,
str desc,
str unitText,
str initialValue
)
ARGUMENTS
parameterName
The name of the new parameter
desc The description of the new parameter
unitText The unit of the new parameter
initialValue
The initial value of the new parameter
RETURNS
0 attribute was successfully added
-1 error (object cannot be modified)
-2 error (parameter name contains illegal characters)
row error (parameter with same name already exists in returned row)
RemoveParameter
Removes the given parameter from the Data Extension configuration.
None IntAddonvars.RemoveParameter(str parameterName)
ARGUMENTS
parameterName
The name of the parameter to be removed
RenameClass
Renames the class from the Data Extension configuration.
int IntAddonvars.RenameClass(str newClassName)
ARGUMENTS
newClassName
The new name of the parameter
RETURNS
0 parameter was successfully renamed
-1 error (new class name contains illegal characters or is too long)
-2 error (current configuration object does not define a custom class)
475

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RenameParameter
Renames the given parameter from the Data Extension configuration.
int IntAddonvars.RenameParameter(str oldPparameterName,
str newPparameterName)
ARGUMENTS
oldParameterName
The old name of the parameter
newParameterName
The new name of the parameter
RETURNS
0 parameter was successfully renamed
-1 error (new parameter name contains illegal characters)
-2 error (old parameter name does not exist)
-3 error (new parameter name already exists)
SetConstraint
Adds a constraint for the parameter to the Data Extension configuration object.
The arguments passed must be convertible into the configured data type for the parameter.
Upper and lower bounds are mutually exclusive with a list of values. An empty string should be
passed when a constraint should not be used or removed.
int IntAddonvars.SetConstraint(str parameterName,
str minValue,
str maxValue,
str allowedValues
)
ARGUMENTS
parameterName
The name of the parameter to be modified
minValue The minimum value
maxValue
The maximum value
allowedValues
List of the allowed values (;-separated)
RETURNS
0 ok
-1 error (parameter does not exist)
-2 error (upper/lower bounds and list of values are mutually exclusive)
-3 error (underlying type does not support constraints)
-4 error (upper/lower bounds cannot be used for strings)
-5 error (the values passed cannot be converted into the underlying type)
476

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.9 ### IntCase
Overview
Activate
ApplyNetworkState
ApplyStudyTime
Consolidate
CreateMissingSetTrigger
Deactivate
SetStudyTime
Activate
Activates the study case. Deactivates other study cases first.
int IntCase.Activate()
RETURNS
0 on success
1 on error
ApplyNetworkState
For a study case in a combined project, copy the network state from another case.
Copies the active grids, scenarios and network variations configuration to the current case. The
data will be added to any already existing configuration.
int IntCase.ApplyNetworkState(DataObject other)
ARGUMENTS
other The source Study Case to copy data from
RETURNS
0 On success
1 Source object is not an IntCase object
2 Case where function is called on is not the active case
3 Source case is not from active project
4 Source Study Case is not from a source project in a combined project
5 Other error. Details are given in an error message
ApplyStudyTime
For a study case in a combined project, apply the study time from another study case.
int IntCase.ApplyStudyTime(DataObject other)
ARGUMENTS
other The source study case to copy study time from
477

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success
1 Source object is not an IntCase object
2 Study case where function is called on is not the active case
3 Source case is not from active project
4 Source case is not from a project part of a combined project
Consolidate
Changes that are recorded in a project’s active Variations are permanently applied to the Net-
work Data folder (like right mouse button Consolidate Network Variation)
Note: Modified scenarios are not saved!
Works only:
• For active study cases
• If a network variation is active
int IntCase.Consolidate()
RETURNS
0 On success
1 If an error has occured
SEE ALSO
IntScheme.Consolidate()
CreateMissingSetTrigger
Creates missing trigger objects (SetTrigger) in the ’Triggers’ folder for all relevant scales (Tri*
objects). The study case must be active for the function to take effect.
int IntCase.CreateMissingSetTrigger()
RETURNS
0 On success
1 Error, e.g. no active project or study case is not activated.
Deactivate
De-activates the study case.
int IntCase.Deactivate()
RETURNS
0 on success
1 on error
478

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetStudyTime
Sets the current Study Case time to seconds since 01.01.1970 00:00:00. Use IntCase:iStudyTime
for getting current Study Case time.
None IntCase.SetStudyTime(int dateTime)
ARGUMENTS
dateTime Seconds since 01.01.1970 00:00:00.
### 5.6.10 ### IntComtrade
Overview
ConvertToASCIIFormat
ConvertToBinaryFormat
FindColumn
FindMaxInColumn
FindMinInColumn
GetAnalogueDescriptions
GetColumnValues
GetDescription
GetDigitalDescriptions
GetNumberOfAnalogueSignalDescriptions
GetNumberOfColumns
GetNumberOfDigitalSignalDescriptions
GetNumberOfRows
GetObjectValue
GetSignalHeader
GetUnit
GetValue
GetVariable
Load
Release
SortAccordingToColumn
ConvertToASCIIFormat
Creates new comtrade configuration and data files in ASCII format in the file system directory of
the original files. The new configuration file is linked automatically to a new IntComtrade object
created in the same PowerFactory folder like this object. An existing IntComtrade object is
already in ASCII format when its parameter ’Binary’ is set to 0.
int IntComtrade.ConvertToASCIIFormat()
RETURNS
0 File successfully converted.
1 Error occurred, e.g. file is already in ASCII format.
479

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ConvertToBinaryFormat
Creates new comtrade configuration and data files in binary format in the file system directory of
the original files. The new configuration file is linked automatically to a new IntComtrade object
created in the same PowerFactory folder like this object. An existing IntComtrade object is
already in binary format when its parameter ’Binary’ is set to 1.
int IntComtrade.ConvertToBinaryFormat()
RETURNS
0 File successfully converted.
1 Error occurred, e.g. file is already in binary format.
FindColumn
Returns the first column matching the variable name. IntComtrade.Load() must be called before
using this function.
int IntComtrade.FindColumn(str variable,
[int startCol]
)
ARGUMENTS
variable The variable name to look for.
startCol (optional)
The index of the column at which to start the search.
RETURNS
≥ 0 The column index found.
< 0 The column with name variable was not found.
FindMaxInColumn
Find the maximum value of the variable in the given column. IntComtrade.Load() must be called
before using this function.
[int row,
float value] IntComtrade.FindMaxInColumn(int column)
ARGUMENTS
column The column index.
value (optional, out)
The maximum value found. The value is 0. in case that the maximum value was
not found.
RETURNS
< 0 The maximum value of column was not found.
≥ 0 The row with the maximum value of the column.
480

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
FindMinInColumn
Find the minimum value of the variable in the given column. IntComtrade.Load() must be called
before using this function.
[int row,
float value] IntComtrade.FindMinInColumn(int column)
ARGUMENTS
column The column index.
value (optional, out)
The minimum value found. The value is 0. in case that the minimum value was
not found.
RETURNS
< 0 The minimum value of column was not found.
≥ 0 The row with the minimum value of the column.
GetAnalogueDescriptions
Get the descriptions of the analogue channel Please note that the comtrade info file contains
proprietary data from PFM. Info files not written by DIgSILENT PFM are not supported. IntCom-
trade.Load() must be called before using this function.
str IntComtrade.GetAnalogueDescriptions(int index)
ARGUMENTS
index Digital channel index.
RETURNS
Descriptions for analogue channel in the comtrade info file.
GetColumnValues
Get complete column values. IntComtrade.Load() must be called before using this function.
int IntComtrade.GetColumnValues(DataObject dataVector,
int column)
ARGUMENTS
dataVector
IntVec which will be filled with column values.
column The column index. -1 for default (e.g. time).
RETURNS
= 0 Column values were found.
= 1 dataVector is None.
= 2 dataVector is not of class IntVec.
= 3 Column index is out of range.
481

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetDescription
Get the description of a column. IntComtrade.Load() must be called before using this function.
str IntComtrade.GetDescription([int column],
[int short]
)
ARGUMENTS
column (optional)
The column index. The description name of the default variable is returned if the
parameter is nor passed to the function.
short (optional)
0 long desc. (default)
1 short description
RETURNS
Returns the description which is empty in case that the column index is not part of the data.
GetDigitalDescriptions
Get the descriptions of the digital channel Please note that the comtrade info file contains
proprietary data from PFM. Info files not written by DIgSILENT PFM are not supported. Int-
Comtrade.Load() must be called before using this function.
str IntComtrade.GetDigitalDescriptions(int index)
ARGUMENTS
index Digital channel index
RETURNS
Descriptions for digital channel in the comtrade info file.
GetNumberOfAnalogueSignalDescriptions
Gets the number of descriptions for analogue channels in the comtrade info file. Please note that
the comtrade info file contains proprietary data from PFM. Info files not written by DIgSILENT
PFM are not supported. IntComtrade.Load() must be called before using this function.
int IntComtrade.GetNumberOfAnalogueSignalDescriptions()
RETURNS
Number of descriptions for analogue channels in the comtrade info file.
GetNumberOfColumns
Returns the number of variables (columns) in result file excluding the default variable (e.g. time
for time domain simulation). IntComtrade.Load() must be called before using this function.
int IntComtrade.GetNumberOfColumns()
482

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
Number of variables (columns) in result file.
GetNumberOfDigitalSignalDescriptions
Get the number of descriptions for digital channels in the comtrade info file. Please note that
the comtrade info file contains proprietary data from PFM. Info files not written by DIgSILENT
PFM are not supported. IntComtrade.Load() must be called before using this function.
int IntComtrade.GetNumberOfDigitalSignalDescriptions()
RETURNS
Number of descriptions for digital channels in the comtrade info file.
GetNumberOfRows
Returns the number of values per column (rows) stored in result object. IntComtrade.Load()
must be called before using this function.
int IntComtrade.GetNumberOfRows()
RETURNS
Returns the number of values per column stored in result object.
GetObjectValue
Returns a value from a result object for row iX of curve col. IntComtrade.Load() must be called
before using this function.
[int error,
DataObject o ] IntComtrade.GetObjectValue(int iX,
[int col])
ARGUMENTS
o (out) The object retrieved from the data.
iX The row.
col (optional)
The curve number, which equals the variable or column number, first column value
(time,index, etc.) is returned when omitted.
RETURNS
0 when ok
1 when iX out of bound
2 when col out of bound
3 when invalid value is returned from a sparse file. Sparse files are written e.g.
by the contingency analysis, the value is invalid in case that it was not written,
because it was below the recording limit. Result files created using DPL/Python
are always full and will not return invalid values.
483

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetSignalHeader
Get the headline of the channel section in the comtrade info file. Please note that the comtrade
info file contains proprietary data from PFM. Info files not written by DIgSILENT PFM are not
supported. IntComtrade.Load() must be called before using this function.
str IntComtrade.GetSignalHeader()
RETURNS
Headline of signal descriptions
GetUnit
Get the unit of a column. IntComtrade.Load() must be called before using this function.
str IntComtrade.GetUnit([int column])
ARGUMENTS
column (optional)
The column index. The unit of the default variable is returned if the parameter is
nor passed to the function.
RETURNS
Returns the unit which is empty in case that the column index is not part of the data.
GetValue
Returns a value from a result object for row iX of curve col. IntComtrade.Load() must be called
before using this function.
[int error,
float d ] IntComtrade.GetValue(int iX,
[int col])
ARGUMENTS
d (out) The value retrieved from the data.
iX The row.
col (optional)
The curve number, which equals the variable or column number, first column value
(time,index, etc.) is returned when omitted.
RETURNS
0 when ok
1 when iX out of bound
2 when col out of bound
3 when invalid value is returned from a sparse file. Sparse files are written e.g.
by the contingency analysis, the value is invalid in case that it was not written,
because it was below the recording limit. Result files created using DPL/Python
are always full and will not return invalid values.
484

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetVariable
Get variable name of column. IntComtrade.Load() must be called before using this function.
str IntComtrade.GetVariable([int column])
ARGUMENTS
column (optional)
The column index. The variable name of the default variable is returned if the
parameter is nor passed to the function.
RETURNS
Returns the variable name which is empty in case that the column index is not part of the
data.
Load
Loads the data of a result object (IntComtrade) in memory for reading.
None IntComtrade.Load()
Release
Releases the data loaded to memory. This function should be used whenever several result
objects are processed in a loop. Data is always released from memory automatically after
execution of the current script.
None IntComtrade.Release()
SortAccordingToColumn
Sorts all rows in the data loaded according to the given column. The IntComtrade itself remains
unchanged. IntComtrade.Load() must be called before using this function.
int IntComtrade.SortAccordingToColumn(int column)
ARGUMENTS
col The column number.
RETURNS
0 The function executed correctly, the data was sorted correctly according to the
given column.
1 The column with index column does not exist.
485

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.11 ### IntComtradeset
Overview
FindColumn
FindMaxInColumn
FindMinInColumn
GetAnalogueDescriptions
GetColumnValues
GetDescription
GetDigitalDescriptions
GetNumberOfAnalogueSignalDescriptions
GetNumberOfColumns
GetNumberOfDigitalSignalDescriptions
GetNumberOfRows
GetObjectValue
GetSignalHeader
GetUnit
GetValue
GetVariable
Load
Release
SortAccordingToColumn
FindColumn
Returns the first column matching the variable name. IntComtradeset.Load() must be called
before using this function.
int IntComtradeset.FindColumn(str variable,
[int startCol]
)
ARGUMENTS
variable The variable name to look for.
startCol (optional)
The index of the column at which to start the search.
RETURNS
≥ 0 The column index found.
< 0 The column with name variable was not found.
FindMaxInColumn
Find the maximum value of the variable in the given column. IntComtradeset.Load() must be
called before using this function.
[int row,
float value] IntComtradeset.FindMaxInColumn(int column)
486

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
column The column index.
value (optional, out)
The maximum value found. The value is 0. in case that the maximum value was
not found.
RETURNS
< 0 The maximum value of column was not found.
≥ 0 The row with the maximum value of the column.
FindMinInColumn
Find the minimum value of the variable in the given column. IntComtradeset.Load() must be
called before using this function.
[int row,
float value] IntComtradeset.FindMinInColumn(int column)
ARGUMENTS
column The column index.
value (optional, out)
The minimum value found. The value is 0. in case that the minimum value was
not found.
RETURNS
< 0 The minimum value of column was not found.
≥ 0 The row with the minimum value of the column.
GetAnalogueDescriptions
Get the descriptions of the analogue channel Please note that the comtrade info file contains
proprietary data from PFM. Info files not written by DIgSILENT PFM are not supported. IntCom-
tradeset.Load() must be called before using this function.
str IntComtradeset.GetAnalogueDescriptions(int index)
ARGUMENTS
index Digital channel index.
RETURNS
Descriptions for analogue channel in the comtrade info file.
GetColumnValues
Get complete column values. IntComtradeset.Load() must be called before using this function.
int IntComtradeset.GetColumnValues(DataObject dataVector,
int column)
487

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
dataVector
IntVec which will be filled with column values.
column The column index. -1 for default (e.g. time).
RETURNS
= 0 Column values were found.
= 1 dataVector is None.
= 2 dataVector is not of class IntVec.
= 3 Column index is out of range.
GetDescription
Get the description of a column. IntComtradeset.Load() must be called before using this func-
tion.
str IntComtradeset.GetDescription([int column],
[int short]
)
ARGUMENTS
column (optional)
The column index. The description name of the default variable is returned if the
parameter is nor passed to the function.
short (optional)
0 long desc. (default)
1 short description
RETURNS
Returns the description which is empty in case that the column index is not part of the data.
GetDigitalDescriptions
Get the descriptions of the digital channel Please note that the comtrade info file contains
proprietary data from PFM. Info files not written by DIgSILENT PFM are not supported. Int-
Comtradeset.Load() must be called before using this function.
str IntComtradeset.GetDigitalDescriptions(int index)
ARGUMENTS
index Digital channel index
RETURNS
Descriptions for digital channel in the comtrade info file.
488

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetNumberOfAnalogueSignalDescriptions
Gets the number of descriptions for analogue channels in the comtrade info file. Please note that
the comtrade info file contains proprietary data from PFM. Info files not written by DIgSILENT
PFM are not supported. IntComtradeset.Load() must be called before using this function.
int IntComtradeset.GetNumberOfAnalogueSignalDescriptions()
RETURNS
Number of descriptions for analogue channels in the comtrade info file.
GetNumberOfColumns
Returns the number of variables (columns) in result file excluding the default variable (e.g. time
for time domain simulation). IntComtradeset.Load() must be called before using this function.
int IntComtradeset.GetNumberOfColumns()
RETURNS
Number of variables (columns) in result file.
GetNumberOfDigitalSignalDescriptions
Get the number of descriptions for digital channels in the comtrade info file. Please note that
the comtrade info file contains proprietary data from PFM. Info files not written by DIgSILENT
PFM are not supported. IntComtradeset.Load() must be called before using this function.
int IntComtradeset.GetNumberOfDigitalSignalDescriptions()
RETURNS
Number of descriptions for digital channels in the comtrade info file.
GetNumberOfRows
Returns the number of values per column (rows) stored in result object. IntComtradeset.Load()
must be called before using this function.
int IntComtradeset.GetNumberOfRows()
RETURNS
Returns the number of values per column stored in result object.
GetObjectValue
Returns a value from a result object for row iX of curve col. IntComtradeset.Load() must be
called before using this function.
[int error,
DataObject o ] IntComtradeset.GetObjectValue(int iX,
[int col])
489

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
o (out) The object retrieved from the data.
iX The row.
col (optional)
The curve number, which equals the variable or column number, first column value
(time,index, etc.) is returned when omitted.
RETURNS
0 when ok
1 when iX out of bound
2 when col out of bound
3 when invalid value is returned from a sparse file. Sparse files are written e.g.
by the contingency analysis, the value is invalid in case that it was not written,
because it was below the recording limit. Result files created using DPL/Python
are always full and will not return invalid values.
GetSignalHeader
Get the headline of the channel section in the comtrade info file. Please note that the comtrade
info file contains proprietary data from PFM. Info files not written by DIgSILENT PFM are not
supported. IntComtradeset.Load() must be called before using this function.
str IntComtradeset.GetSignalHeader()
RETURNS
Headline of signal descriptions
GetUnit
Get the unit of a column. IntComtradeset.Load() must be called before using this function.
str IntComtradeset.GetUnit([int column])
ARGUMENTS
column (optional)
The column index. The unit of the default variable is returned if the parameter is
nor passed to the function.
RETURNS
Returns the unit which is empty in case that the column index is not part of the data.
GetValue
Returns a value from a result object for row iX of curve col. IntComtradeset.Load() must be
called before using this function.
[int error,
float d ] IntComtradeset.GetValue(int iX,
[int col])
490

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
d (out) The value retrieved from the data.
iX The row.
col (optional)
The curve number, which equals the variable or column number, first column value
(time,index, etc.) is returned when omitted.
RETURNS
0 when ok
1 when iX out of bound
2 when col out of bound
3 when invalid value is returned from a sparse file. Sparse files are written e.g.
by the contingency analysis, the value is invalid in case that it was not written,
because it was below the recording limit. Result files created using DPL/Python
are always full and will not return invalid values.
GetVariable
Get variable name of column. IntComtradeset.Load() must be called before using this function.
str IntComtradeset.GetVariable([int column])
ARGUMENTS
column (optional)
The column index. The variable name of the default variable is returned if the
parameter is nor passed to the function.
RETURNS
Returns the variable name which is empty in case that the column index is not part of the
data.
Load
Loads the data of a result object (IntComtradeset) in memory for reading.
None IntComtradeset.Load()
Release
Releases the data loaded to memory. This function should be used whenever several result
objects are processed in a loop. Data is always released from memory automatically after
execution of the current script.
None IntComtradeset.Release()
SortAccordingToColumn
Sorts all rows in the data loaded according to the given column. The IntComtradeset itself
remains unchanged. IntComtradeset.Load() must be called before using this function.
int IntComtradeset.SortAccordingToColumn(int column)
491

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
col The column number.
RETURNS
0 The function executed correctly, the data was sorted correctly according to the
given column.
1 The column with index column does not exist.
### 5.6.12 ### IntDataset
Overview
AddRef
All
Clear
GetAll
AddRef
Adds new reference(s) for passed object(s) as children to the dataset object. Nothing happens
if there exists already a reference for the passed object.
None IntDataset.AddRef(DataObject object)
None IntDataset.AddRef(list objects)
ARGUMENTS
obj/objects
Object(s) for which references should be created and added to the dataset object
All
Returns all children of the dataset object.
list IntDataset.All()
RETURNS
All objects contained in dataset object.
Clear
Deletes all children of the dataset object.
None IntDataset.Clear()
GetAll
Returns all children of the dataset filtered according to given class name.
list IntDataset.GetAll(str className)
492

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
className
class name filter, e.g. ElmTerm
RETURNS
All objects of given class stored in dataset object.
### 5.6.13 ### IntDocument
Overview
Export
Import
Reset
View
Export
Exports the embedded data as new file on disk. The embedded data remains unmodified. If
desired it can be removed by calling the Reset() function afterwards
int IntDocument.Export(str filename)
ARGUMENTS
filename Name of export file on disk
RETURNS
0 On success.
1 On error.
SEE ALSO
IntDocument.Import()
Import
Imports the content of selected file into the PowerFactory object. The data is afterwards em-
bedded in the PowerFactory database.
int IntDocument.Import()
RETURNS
0 On success.
1 On error.
SEE ALSO
IntDocument.Export()
493

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Reset
Resets embedded data and reference to an external file.
int IntDocument.Reset()
View
Views the file in external application. If the file is embedded, it’s extracted into a temporary file
that is opened afterwards. Please note, the action is only executed if access to given file (type)
is enabled in the 'External Access' configuration of PowerFactory (IntExtaccess).
int IntDocument.View()
RETURNS
0 Success, file was opened
1 Error, file not opened (because of invalid address or security reasons)
SEE ALSO
IntUrl.View()
### 5.6.14 ### IntDplmap
Overview
Clear
Contains
First
GetValue
Insert
Next
Remove
Size
Update
Clear
Removes all key/value pairs from the container and resets type information.
None IntDplmap.Clear()
Contains
Checks if a key/value pair with given key is contained in the container.
int IntDplmap.Contains(int|float|str|DataObject|list key)
ARGUMENTS
key Key of the associated pair in the container
494

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
1 if an entry of same key is contained, otherwise 0.
First
Outputs the first key/value pair stored in the container.
Note:
• The sequence of the returned pairs is determined by internal criteria and cannot be
changed.
• It is not allowed to modify a container while iterating over it. If doing so, the next call of the
Next command will return a value of 1.
Exception: Update() does not invalidate current position.
[int end,
int|float|str|DataObject|list key
int|float|str|DataObject|list value] IntDplmap.First()
ARGUMENTS
key (out) Key of the associated pair in the container
value (out)
Value of the associated pair in the container
RETURNS
1 if no next entry is available in the container (e.g. end is reached), otherwise 0.
GetValue
Returns the associated value for given key.
[int|float|str|DataObject|list value,
int error] IntDplmap.GetValue(int|float|str|DataObject|list key)
ARGUMENTS
key Key of the associated pair in the container to find.
error (optional, out)
1 Key was not found in container.
0 Key was found in the container.
RETURNS
The value which is associated to the given key or an undefined value if key is not associated
with any value.
495

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Insert
Inserts given key and value as an associated pair into the container.
On the first insertion, the container is (automatically) typed by given data types of key and value.
From now on, only keys and values of that types are accepted. (This type information is removed
when IntDplmap.Clear() is called.)
If given key already exists in the container, its associated value will be overwritten. (Each key
can only be contained once in a map (no multi-map support).)
Note:
• Type of key and value can be different, of course.
• Sets are always inserted by value, not by reference!
None IntDplmap.Insert(int|float|str|DataObject|list key,
int|float|str|DataObject|list value)
ARGUMENTS
key Key of the associated pair in the container.
value Value of the associated pair in the container.
Next
Outputs the next key/value pair relative to the last key/value pair in the container.
Note:
• The sequence of the returned pairs is determined by internal criteria and cannot be
changed.
• It is not allowed to modify a container while iterating over it. If doing so, the next call of the
Next command will return a value of 1.
Exception: Update() does not invalidate current position.
[int end,
int|float|str|DataObject|list key
int|float|str|DataObject|list value] IntDplmap.Next()
ARGUMENTS
key (out) Key of the associated pair in the container.
value (out)
Value of the associated pair in the container.
RETURNS
1 if no next entry is available in the container (e.g. end is reached), otherwise 0.
Remove
Removes the key/value pair for given key from the container. No error will occur, if the key is not
contained in the container.
None IntDplmap.Remove(int|float|str|DataObject|list key)
496

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
key Key of the associated pair in the container
Size
Returns the number of key/value pairs stored in the container.
int IntDplmap.Size()
RETURNS
Number of key-value pairs stored in the container.
Update
Is a special insert function that can be used for updating key/value pairs in the map. It can only
be used if the key is already contained in the map.
None IntDplmap.Update(int|float|str|DataObject|list key,
int|float|str|DataObject|list value)
ARGUMENTS
key Key of the associated pair in the container
value Value of the associated pair in the container
### 5.6.15 ### IntDplvec
Overview
Clear
Get
IndexOf
Insert
Remove
Size
Sort
Clear
Removes all elements from the container and resets the typ information.
None IntDplvec.Clear()
Get
Returns the element stored at given position in the container.
int|float|str|DataObject|list IntDplvec.Get(int position)
497

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
position Position in the container. It is zero-based and must always be lesser than the
container’s size.
RETURNS
Element stored at given position in the container.
IndexOf
Returns the position where the given element is stored in the container.
int IntDplvec.IndexOf(int|float|str|DataObject|list element,
[int startPosition]
)
ARGUMENTS
element Element for which the position will be searched.
startPosition
Start position from which the next occurrence greater or equal to this position is
searched.
RETURNS
Position of the the given element in the container. The returned position is zero-based. If no
occurrence was found, -1 is returned.
Insert
Inserts an element at given position into the container. If no position is given then the element
is appended to the back. Inserting an element to an empty container fixes the type of elements
which can be hold by itself. Clearing the container resets this type information.
None IntDplvec.Insert(int|float|str|DataObject|list element)
None IntDplvec.Insert(int position,
int|float|str|DataObject|list element
)
ARGUMENTS
element Element to be inserted.
position Position (zero-based) to insert the element at. Any old entry at that position will
be overwritten. Note: The size of the vector is automatically increased if given
position is greater than current size.
Remove
Removes the element stored at given position from the container.
None IntDplvec.Remove(int position)
498

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
position Given position (zero-based) at which the element is to be removed.
Size
Returns the number of elements stored in the container.
int IntDplvec.Size()
RETURNS
Number of elements stored in the container.
Sort
Sorts the elements of the vector depending on the type of elements stored inside the vector:
string lexically
double/int
according to value
object according to full name (path + name) or given attribute
None IntDplvec.Sort([int descending,]
[str attribute]
)
ARGUMENTS
descending (optional)
1 Descending sorting order
0 Ascending sorting order (default)
attribute (optional)
For objects only: Attribute according to which the sorting is done (default is full
name)
### 5.6.16 ### IntEvt
Overview
CreateCBEvents
RemoveSwitchEvents
CreateCBEvents
Create boundary breaker events for all shc locations which occur simultaneously in this fault
case.
None IntEvt.CreateCBEvents([int iRemoveExisting])
499

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
iRemoveExisting (optional)
-1 Query user if circuit breaker events exist.
0 Do not create circuit breaker events if circuit breaker events are already
defined events exist (default)
1 Remove existing circuit breaker events.
RemoveSwitchEvents
Remove all switch events of this fault case.
None IntEvt.RemoveSwitchEvents([int onlyContingency])
ARGUMENTS
onlyContingency (optional)
Condition to remove.
0 Remove all switch events regardless of the calculation type.
1 Remove all switch events only when this fault case is used for contin-
gency analysis.
### 5.6.17 ### IntExtaccess
Overview
CheckUrl
CheckUrl
Checks whether access to given url will be granted or not according to the security settings.
See also IntUrl.View() for accessing that url.
int IntExtaccess.CheckUrl(str url)
ARGUMENTS
url url to check
RETURNS
0 access granted
1 access denied
500

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.18 ### IntGate
Overview
AddTrigger
AddTrigger
Adds either a condition or a gate to the gate.
list IntGate.AddTrigger(DataObject newTrigger)
ARGUMENTS
newTrigger
The condition or gate that shall be added.
### 5.6.19 ### IntGrf
Overview
MoveToLayer
Orthogonalise
SnapToGrid
MoveToLayer
Moves an IntGrf object to the selected target layer, provided that the object is a valid object
for that layer. Annotation elements stored as (obsolete) IntGrf objects can be moved to any
annotation layer (IntGrflayer ) or group (IntGrfgroup).
None IntGrf.MoveToLayer(DataObject layer)
ARGUMENTS
layer Target IntGrflayer or IntGrfgroup object.
Orthogonalise
Orthogonalises this IntGrf object. Only suitable for branch elements.
Note: The parent diagram of this object needs to be the active graphic page during execution of
this function, and ’Ortho’ mode needs to be enabled.
int IntGrf.Orthogonalise()
RETURNS
0 On success.
1 An error occurred. See log file for details.
501

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SnapToGrid
Snaps this IntGrf object to grid.
Note: The parent diagram of this object needs to be the active graphic page during execution of
this function, and ’Snap’ mode needs to be enabled.
int IntGrf.SnapToGrid()
RETURNS
0 On success.
1 An error occurred. See log file for details.
### 5.6.20 ### IntGrfgroup
Overview
ClearData
Export
Import
ClearData
Removes all annotation elements from this group.
None IntGrfgroup.ClearData()
Export
Exports all objects of a group into svg-file.
None IntGrfgroup.Export(str path,
[int OpenDialog])
ARGUMENTS
path Full export file path
OpenDialog (optional)
Prompt for export path in dialog
0 Export directly and do not show any dialog (default)
1 Show dialog with path before exporting
Import
Imports svg-file into group object.
None IntGrfgroup.Import(str path)
502

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
path Path of file to be imported.
### 5.6.21 ### IntGrflayer
Overview
AdaptWidth
AddAnnotationElement
Align
ChangeFont
ChangeLayer
ChangeRefPoints
ChangeWidthVisibilityAndColour
CheckAnnotationString
ClearData
Export
ExportToVec
GetAnnotationElement
GetNumberOfAnnotationElements
Import
ImportFromVec
Mark
RemoveAnnotationElement
Reset
UpdateAnnotationElement
AdaptWidth
Resizes the specified group of text boxes regarding their maximum text length.
None IntGrflayer.AdaptWidth(int objectType,
[str symbolName])
ARGUMENTS
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
symbolName
Symbol name (only relevant if objectType == 3)
503

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
AddAnnotationElement
Adds the element specified in intDplMap to the current layer. If a batch of annotation elements
is processed, one should only enable writeToDB for the last process to increase performance.
Refer to IntGrflayer.UpdateAnnotationElement() for an example. Composite elements such as
"Polyline with arrow" are not supported.
int IntGrflayer.AddAnnotationElement(object intDplMap,
bool writeToDB
)
ARGUMENTS
intDplMap
IntDplmap object which contains the element to be added
writeToDB
True by default: If set to false, the changes only occur in memory (and the validity
of the inserted element is not verfied)
RETURNS
0 on success
1 on failure
Align
Aligns the text within a text box.
None IntGrflayer.Align(int alignPos,
int objectType,
[string symbolName])
ARGUMENTS
alignPos Alignment within bounding box
0 left
1 middle
2 right
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
symbolName
Symbol name (only relevant if objectType == 3)
504

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ChangeFont
Sets the font number for the specified group of text boxes.
None IntGrflayer.ChangeFont(str fontName,
int fontSize,
int fontStyle,
int objectType,
[str symbolName])
ARGUMENTS
fontName
Font name
fontSize Font size
fontStyle Font style
0 Regular
1 Bold
2 Italic
3 Bold and Italic
4 Underline
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
symbolName
Symbol name (only relevant if objectType == 3)
ChangeLayer
Sets the specified group of text boxes to a given layer.
None IntGrflayer.ChangeLayer(DataObject newLayer,
int objectType,
[str symbolName])
ARGUMENTS
newLayer Layer object
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
symbolName
Symbol name (only relevant if objectType == 3)
505

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ChangeRefPoints
Sets the reference points between a text box (second parameter) and its parent object (first
parameter), e.g. if the result box of a busbar shall be shown on top of a drawn bar instead of
below the bar the values change from (6,4) to (4,6). The first number specifies the reference
number of the text box. The integer values describe the position of the reference points within a
rectangle (0=centre, 1=middle right, 2=top right,..):
4 3 2
5 0 1
6 7 8
None IntGrflayer.ChangeRefPoints(int parentRef,
int textBoxRef,
int objectType,
[str symbolName])
ARGUMENTS
parentRef
Defines the reference point on the parent object (e.g. busbar)
textBoxRef
Defines the reference point on the text box
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
symbolName
Symbol name (only relevant if objectType == 3)
ChangeWidthVisibilityAndColour
Sets the visibility of the frame, the width (in number of letters), the visibility and the colour of text
boxes.
None IntGrflayer.ChangeWidthVisibilityAndColour(int objectType,
[string symbolName],
[int columns],
[int visibility],
[int colorNumber])
ARGUMENTS
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
506

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
symbolName
Symbol name (only relevant if objectType == 3)
columns Sets the width in number of letters
0..n columns
visibility Sets the visibility
0 not visible
1 visible
colorNumber
Sets the colour
0..255 colorNumber
CheckAnnotationString
Checks if the annotation string is valid. Refer to IntGrflayer.UpdateAnnotationElement() for an
example.
int IntGrflayer.CheckAnnotationString()
RETURNS
0 on success
1 on failure,outputs a list of errors in the console.
ClearData
Removes all annotation elements on this layer (keeps contained groups and annotation ele-
ments).
None IntGrflayer.ClearData()
Export
Exports all objects of a layer into svg-file or plain text (.txt), inclusive annotation objects of
contained group objects.
None IntGrflayer.Export(str path,
[int OpenDialog]
)
ARGUMENTS
path Full export file path. Supported formats: .svg and .txt.
OpenDialog (optional)
Prompt for export path in dialog
0 Export directly and do not show any dialog (default)
1 Show dialog with path before exporting
507

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ExportToVec
Fills string description of annotation elements of this layer into an IntDplvec. Clears IntDplvec
before filling it.
ARGUMENTS
intDplVec IntDplvec object to be filled.
GetAnnotationElement
Retrieves attributes of a single annotation element and writes them into an IntDplmap. Clears
IntDplmap before filling it. Refer to IntGrflayer.UpdateAnnotationElement() for an example. For
composite geometries (such as "Polyline with Arrow"), the first element will be retrieved.
int IntGrflayer.GetAnnotationElement(int index,
object intDplMap
)
ARGUMENTS
index index of the annotation element to be retrieved
intDplMap
IntDplmap) object to be filled
RETURNS
0 on success
1 on failure
GetNumberOfAnnotationElements
Returns the number of annotation elements contained by this layer. Refer to
IntGrflayer.UpdateAnnotationElement() for an example.
int IntGrflayer.GetNumberOfAnnotationElements()
RETURNS
≥ 0 number of annotation elements
-1 if internal annotation elements string is invalid
Import
Imports svg file or plain text (.txt) into layer.
None IntGrflayer.Import(str path)
ARGUMENTS
path Path of file to be imported. Supported formats: .svg and .txt.
508

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ImportFromVec
Fills this layer with the string description of annotation elements from an IntDplvec. Clears layer
before filling it.
ARGUMENTS
intDplVec IntDplvec containg description of annotation elements.
Mark
Marks the specified group of text boxes in the currently shown diagram.
None IntGrflayer.Mark(int objectType,
[string symbolName])
ARGUMENTS
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
symbolName
Symbol name (only relevant if objectType == 3)
RemoveAnnotationElement
Removes annotation element at position index of current layer. If a batch of annotation elements
is processed, one should only enable writeToDB for the last process to increase performance.
Refer to IntGrflayer.UpdateAnnotationElement() for an example.
int IntGrflayer.RemoveAnnotationElement(int index)
ARGUMENTS
index Index of the element that will be removed
writeToDB
True by default: If set to false, the changes only occur in memory
RETURNS
0 on success
1 on failure
Reset
Resets the individually modified text box settings.
None IntGrflayer.Reset(int mode,
int objectType,
[str symbolName])
509

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
iMode
0 Reset to default (changed reference points are not reset)
1 Only font
2 Shift to original layer (result boxes to layer 'Results', object names to
layer 'Labels')
objectType
Object type
0 Nodes and branches
1 Nodes
2 Branches
3 Symbol dependent
symbolName
Symbol name (only relevant if objectType == 3)
UpdateAnnotationElement
Updates the element at position index in the current layer with the information contained in
intDplMap. For composite geometries (such as "Polyline with Arrow"), the first element will be
updated.
int IntGrflayer.UpdateAnnotationElement(int index,
object intDplMap,
bool writeToDB
)
ARGUMENTS
index The index of the element that will be updated.
intDplMap
IntDplmap object which contains the updated element.
writeToDB
True by default: If set to false, the changes only occur in memory.
RETURNS
0 On success.
1 On failure.
SEE ALSO
IntGrflayer.AddAnnotationElement(), IntGrflayer.RemoveAnnotationElement(),
IntGrflayer.GetAnnotationElement()
EXAMPLE
import powerfactory
app = powerfactory.GetApplicationExt()
script = app.GetCurrentScript()
annotationLayer = script.annotationLayer
dplMap = script.dplMap
510

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
dplMap.Clear();
dplMap.Insert('type','Line');
dplMap.Insert('color','{0,255,0}');
dplMap.Insert('points','{{10,100},{30,200}}');
dplMap.Insert('thickness','1');
annotationLayer.AddAnnotationElement(dplMap);
dplMap.Clear();
dplMap.Insert('type','Polygon');
dplMap.Insert('points','{{20,20},{50,20},{50,50},{20,50}}');
dplMap.Insert('lineColor','{255,0,0}');
dplMap.Insert('lineThickness','1');
annotationLayer.AddAnnotationElement(dplMap);
dplMap.Clear();
dplMap.Insert('type','Line');
dplMap.Insert('color','{255,255,0}');
dplMap.Insert('points','{{10,100},{30,200}}');
dplMap.Insert('thickness','1');
annotationLayer.AddAnnotationElement(dplMap);
numElements = annotationLayer.GetNumberOfAnnotationElements()
app.PrintPlain(str(annotationLayer) + ': ' + str(numElements) +
'elements')
for i in range(numElements):
ret = annotationLayer.GetAnnotationElement(i,dplMap)
app.PrintPlain(
'Attributes of annotation element at index {}:'.format(i));
_,key,value = dplMap.First()
app.PrintPlain('{} -> {}'.format(key,value))
for j in range(dplMap.Size()-1):
_,key,value = dplMap.Next()
app.PrintPlain('{} -> {}'.format(key,value))
dplMap.Clear();
dplMap.Insert('type','Polygon');
dplMap.Insert('points','{{20,20},{50,20},{50,50},{20,50}}');
dplMap.Insert('lineColor','{0,255,0}');
dplMap.Insert('lineThickness','1');
annotationLayer.UpdateAnnotationElement(1,dplMap)
annotationLayer.RemoveAnnotationElement(2);
numElements = annotationLayer.GetNumberOfAnnotationElements()
app.PrintPlain(str(annotationLayer) + ': ' + str(numElements) +
' elements')
for i in range(numElements):
ret = annotationLayer.GetAnnotationElement(i,dplMap)
app.PrintPlain(
'Attributes of annotation element at index {}:'.format(i));
_,key,value = dplMap.First()
511

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
app.PrintPlain('{} -> {}'.format(key,value))
for j in range(dplMap.Size()-1):
_,key,value = dplMap.Next()
app.PrintPlain('{} -> {}'.format(key,value))
### 5.6.22 ### IntGrfnet
Overview
Close
SetFontFor
SetLayerVisibility
SetSymbolComponentVisibility
Show
Close
Closes the graphic page that displays this diagram.
int IntGrfnet.Close()
RETURNS
0 On success, no error occurred.
1 Otherwise
SetFontFor
Sets a font for a specified group of text boxes.
None IntGrfnet.SetFontFor(int labelResultOrTitle,
int nodesOrBranches,
str fontName,
int fontSize,
int fontStyle)
ARGUMENTS
labelResultOrTitle
Type of text box to be modified.
0 Labels
1 Results
2 Title and Legends
nodesOrBranches
Type of parent object
0 Nodes
1 Branches
fontName
Font name
512

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
fontSize Font size
fontStyle Font style
1 Bold
2 Italic
3 Bold and italic
4 Underline
SetLayerVisibility
Sets a layer visible or invisible.
None IntGrfnet.SetLayerVisibility(str sLayer,
int iVis)
ARGUMENTS
sLayer Layer to be modified.
iVis Visibility
0 Make layer invisible.
1 Make layer visible.
SetSymbolComponentVisibility
Determines which parts of net element symbols are shown in the diagram.
None IntGrfnet.SetSymbolComponentVisibility(int componentID,
int visible)
ARGUMENTS
componentID
Component to be modified.
5 Connection points
7 Tap positions
8 Vector groups
9 Load flow arrows
11 Phases
13 Line sections and loads
14 Connection arrows
21 Connection numbers (block diagrams only)
22 Connection names (block diagrams only)
33 Remotely controlled substation markers
38 Tie open point markers
39 Open standby switch markers
40 Normally open switch markers
visible Visibility
0 Make component invisible.
1 Make component visible.
513

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Show
Opens a diagram.
int IntGrfnet.Show()
RETURNS
0 On success, no error occurred.
1 Otherwise
### 5.6.23 ### IntIcon
Overview
Export
Import
Export
Exports current icon as a bitmap file.
int IntIcon.Export(str filename)
ARGUMENTS
filename Name of export image on disk. Extension needs to be ’.bmp’
RETURNS
0 On success.
1 On error.
SEE ALSO
IntIcon.Import()
Import
Imports icon from a bitmap file.
int IntIcon.Import(str filename)
ARGUMENTS
filename Name of bitmap file on disk. Extension and format needs to be ’.bmp’
RETURNS
0 On success.
1 On error.
SEE ALSO
IntIcon.Export()
514

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.24 ### IntLibrary
Overview
Activate
Deactivate
Activate
Activates this library. If another library is already activated it will be deactivated first.
int IntLibrary.Activate()
RETURNS
1 if successful
0 otherwise
Deactivate
Deactivates this library.
int IntLibrary.Deactivate()
RETURNS
1 if successful
0 otherwise
### 5.6.25 ### IntMat
Overview
ColLbl
Get
GetColumnLabel
GetColumnLabelIndex
GetNumberOfColumns
GetNumberOfRows
GetRowLabel
GetRowLabelIndex
Init
Invert
Multiply
Resize
RowLbl
Save
Set
SetColumnLabel
SetRowLabel
SortToColumn
515

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ColLbl
Deprecated function to get or set the label of the given column. Please use
IntMat.GetColumnLabel() or IntMat.SetColumnLabel() instead.
str IntMat.ColLbl(int column)
str IntMat.ColLbl(str label,
int column
)
Get
Returns the value at the position (row, column) of the matrix. A run-time error will occur when
'row' or 'column' is out of range.
float IntMat.Get(int row,
int column
)
ARGUMENTS
row Row in matrix: 1 ... GetNumberOfRows().
column column in matrix: 1 ... GetNumberOfColumn()
RETURNS
Value in matrix.
SEE ALSO
IntMat.Set()
GetColumnLabel
Returns the label of a column.
str IntMat.GetColumnLabel(int column)
ARGUMENTS
column Column index (first column has index 1).
RETURNS
Column label of given column.
DEPRECATED NAMES
ColLbl
SEE ALSO
IntMat.SetColumnLabel(), IntMat.GetColumnLabelIndex(), IntMat.GetRowLabel()
GetColumnLabelIndex
Gets the index of a label in all column labels.
int IntMat.GetColumnLabelIndex(str label)
516

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
label Label to search.
RETURNS
≥1 The index in the column labels, if label was found.
0 Otherwise
SEE ALSO
IntMat.GetColumnLabel()
GetNumberOfColumns
Returns the number of columns in the matrix.
int IntMat.GetNumberOfColumns()
RETURNS
The number of columns of the matrix.
DEPRECATED NAMES
NCol, SizeY
SEE ALSO
IntMat.GetNumberOfRows()
GetNumberOfRows
Returns the number of rows in the matrix.
int IntMat.GetNumberOfRows()
RETURNS
The number of rows.
DEPRECATED NAMES
NRow, SizeX
SEE ALSO
IntMat.GetNumberOfColumns()
GetRowLabel
Returns the label of a row.
str IntMat.GetRowLabel(int row)
ARGUMENTS
row Row index (first row has index 1).
RETURNS
Row label of given row.
517

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
DEPRECATED NAMES
RowLbl
SEE ALSO
IntMat.SetRowLabel(), IntMat.GetRowLabelIndex(), IntMat.GetColumnLabel()
GetRowLabelIndex
Gets the index of a label in all row labels.
int IntMat.GetRowLabelIndex(str label)
ARGUMENTS
label Label to search.
RETURNS
≥1 The index in the row labels, if it was found.
0 Otherwise
SEE ALSO
IntMat.GetRowLabel()
Init
Initializes the matrix with given size and values, regardless of the previous size and data.
This operation is performed in memory only. Use IntMat.Save() to save the modified matrix to
database.
int IntMat.Init(int numberOfRows,
int numberOfColumns,
[float initialValue = 0.0]
)
ARGUMENTS
numberOfRows
The number of rows.
numberOfColumns
The number of columns.
initialValue (optional)
Initial values: All matrix entries are initialised with this value. Matrix is initialized
with 0 if ommitted.
RETURNS
Always 1 and can be ignored.
SEE ALSO
IntMat.Resize()
518

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Invert
Inverts the matrix.
This operation is performed in memory only. Use IntMat.Save() to save the modified matrix to
database.
int IntMat.Invert()
RETURNS
0 Success, the matrix is replaced by its inversion.
1 Error, inversion not possible. Original matrix was not changed.
Multiply
Multiplies 2 matrixes and stores the result in this matrix.
This operation is performed in memory only. Use IntMat.Save() to save the modified matrix to
database.
int IntMat.Multiply(DataObject M1,
DataObject M2
)
ARGUMENTS
object M1
Matrix 1 to be multiplied.
object M2
Matrix 2 to be multiplied.
RETURNS
Always 0 and can be ignored.
Resize
Resizes the matrix to a given size. Existing values will not be changed. Added values will be
set to the optional value, otherwise to 0.
This operation is performed in memory only. Use IntMat.Save() to save the modified matrix to
database.
int IntMat.Resize(int numberOfRows,
int numberOfColumns,
[float initialValue = 0.0]
)
ARGUMENTS
numberOfRows
The number of rows.
numberOfColumns
The number of columns.
initialValue (optional)
Initial values: Additional matrix entries are initialised with this value. Additional
values are initialized with 0. if ommitted.
519

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
Always 1 and can be ignored.
SEE ALSO
IntMat.Init()
RowLbl
Deprecated function to get or set the label of the given row. Please use IntMat.GetRowLabel()
or IntMat.SetRowLabel() instead.
str IntMat.RowLbl(int row)
str IntMat.RowLbl(str label,
int row
)
Save
Saves the current state of this matrix to database.
If the matrix is calculation relevant, an optional parameter allows to control whether available
calculation results shall be reset afterwards or not.
Note: In QDSL, the calculation results are never reset and the parameter "resetCalculation" is
ignored.
None IntMat.Save()
None IntMat.Save(int resetCalculation)
ARGUMENTS
resetCalculation (optional)
1 reset calculation results (default)
0 keep calculation results
Set
Sets a value at the position (row, column) of the matrix. The matrix is resized automatically if
the given coordinates exceed the size.
This operation is performed in memory only. Use IntMat.Save() to save the modified matrix to
database.
int IntMat.Set(int row,
int column,
float value
)
ARGUMENTS
row Row index, 1 based. The first row has index 1. Invalid index (leq0) leads to
scripting error.
column Column index, 1 based. The first column has index 1. Invalid index (leq0) leads to
scripting error.
value Value to assign.
520

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
Always 1 and can be ignored.
SEE ALSO
IntMat.Get()
SetColumnLabel
Sets the label of a column.
This operation is performed in memory only. Use IntMat.Save() to save the modified matrix to
database.
None IntMat.SetColumnLabel(int column,
str label
)
ARGUMENTS
column Column index (first column has index 1).
label Label to set.
SEE ALSO
IntMat.GetColumnLabel(), IntMat.GetColumnLabelIndex(), IntMat.SetRowLabel()
SetRowLabel
Sets the label of a row.
This operation is performed in memory only. Use IntMat.Save() to save the modified matrix to
database.
str IntMat.SetRowLabel(int row,
str label
)
ARGUMENTS
row Row index (first row has index 1).
label Label to set.
SEE ALSO
IntMat.GetRowLabel(), IntMat.GetRowLabelIndex(), IntMat.SetColumnLabel()
SortToColumn
Sorts the matrix alphanumerically according to a column, which is specified by the input param-
eter. The row labels are sorted accordingly (if input parameter storeInDB is 1).
int IntMat.SortToColumn(int columnIndex,
[float epsilon = 0.0],
[int storeInDB = 1])
521

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
DEPRECATED NAMES
SortToColum
ARGUMENTS
columnIndex
The column index, 1 based. The first column has index 1.
epsilon (optional)
Accuracy for comparing equal values. Values which differ less than epsilon are
treated as being equal. Default value is 0.
storeInDb (optional)
Possible Values:
0 Non-persistent change. Values are not stored in database.
1 Values are stored in database. (default)
RETURNS
0 On success.
1 Error. Original matrix was not changed.
### 5.6.26 ### IntMon
Overview
AddVar
AddVars
ClearVars
GetVar
NVars
PrintAllVal
PrintVal
RemoveVar
AddVar
Appends the variable “name” to the list of selected variable names.
None IntMon.AddVar(str name)
ARGUMENTS
name The variable name to add.
AddVars
Appends the filtered variables to the list of selected variables.
None IntMon.AddVars(str varFilter)
522

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
varFilter The filter for variables to add. For example: ’e:*’ to add all parameters of element
to variable selection.
ClearVars
Clears the list of selected variable names.
None IntMon.ClearVars()
GetVar
Returns the variable name on the given row of the variable selection text on the second page of
the IntMon dialogue, which should contain one variable name per line.
str IntMon.GetVar(int row)
ARGUMENTS
row Given row
RETURNS
The variable name in line row.
NVars
Returns the number of selected variables or, more exact, the number of lines in the variable
selection text on the second page of the IntMon dialogue, which usually contains one variable
name per line.
int IntMon.NVars()
RETURNS
The number of variables selected.
PrintAllVal
Writes all calculation results of the object assigned in obj_id to the output window. The output
includes the variable name followed by the value, its unit and the description.
It should be noted that the variable set itself is modified by this method.
None IntMon.PrintAllVal()
PrintVal
Prints the values of the selected variables to the output window.
None IntMon.PrintVal()
523

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RemoveVar
Removes the variable “name” from the list of selected variable names.
int IntMon.RemoveVar(str name)
ARGUMENTS
name The variable name.
RETURNS
0 If variable with name was found and removed.
1 If the variable name was not found.
### 5.6.27 ### IntNndata
Overview
CheckConsistency
CheckConsistency
Checks whether the current power grid state matches the state with which the dataset was
originally generated.
int IntNndata.CheckConsistency()
RETURNS
0 The power grid state matches the state the dataset was generated with.
1 The power grid state does not match the state the dataset was generated with.
### 5.6.28 ### IntNnet
Overview
CheckConsistency
CheckConsistency
Checks whether the current power grid state matches the state with which the neural network
was originally trained.
int IntNnet.CheckConsistency()
RETURNS
0 The power grid state matches the state the neural network was trained with.
1 The power grid state does not match the state the neural network was trained
with.
524

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.29 ### IntOutage
Overview
Apply
ApplyAll
Check
CheckAll
IsInStudyTime
ResetAll
Apply
None IntOutage.Apply([int reportSwitches])
Applies the outage object. The functionality corresponds to pressing the ’Apply’ button in edit
dialog with the difference that the scripting function can also be used without an active scenario.
ARGUMENTS
reportSwitches (optional)
Flag to enable the reporting of changed switches to the output window.
0 No output (default)
1 Print switches to output window
ApplyAll
None IntOutage.ApplyAll([int reportSwitches])
Applies all currently relevant (=in study time and not out-of-service) outage objects of current
project. The functionality corresponds to pressing the ’ApplyAll’ button in edit dialog with the
difference that the scripting function can also be used without an active scenario. It applies all
relevant outages independent of the one it was called on.
ARGUMENTS
reportSwitches (optional)
Flag to enable the reporting of changed switches to the output window.
0 No output (default)
1 Print switches to output window
Check
int IntOutage.Check([int outputMessage])
This function checks if the outage is correctly reflected by the network elements.
ARGUMENTS
outputMessage (optional)
Flag to enable detailed output to the output window.
0 No output (default)
1 Detailed report of mismatch to output window
525

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 Ok, outage is correctly reflected
1 Not ok, status of network elements does not reflect outage
CheckAll
This function checks if all outages are correctly reflected by the network components for current
study time. It checks all outages independent of the one it was called on.
[list notOutaged,
list wronglyOutaged] IntOutage.CheckAll([int emitMsg,]
[DataObject gridfilter,])
ARGUMENTS
int emitMsg (optional)
whether to report inconistencies to the output window
-1 No output
0 (Default) print inconsistencies but without start / end message
1 Full output, including start / end message
gridfilter (optional)
Possibility to restrict checking for accidentally outaged elements to given object
(e.g. grid) and its children (by default, all elements for all active grids are checked).
notOutaged (optional, out)(optional)
If given, all network components that should be outaged but are not are filled into
this set.
wronglyOutaged (optional, out)(optional)
If given, all network components that should be outaged but are not are filled into
this set.
IsInStudyTime
int IntOutage.IsInStudyTime()
Checks if outage is relevant for current study time, i.e. the study time lies within the outage’s
validity period.
RETURNS
0 Outage is not relevant for current study time (outside validity period)
1 Outage is relevant for current study time (inside validity period)
DEPRECATED NAMES
IsInStudytime
526

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ResetAll
None IntOutage.ResetAll([int reportSwitches])
Resets all currently relevant (=in study time and not out-of-service) outage objects of current
project. The functionality corresponds to pressing the ’Reset’ button in all outage objects with
difference that the scripting function can also be used without an active scenario. It resets all
relevant outages independent of the one it was called on.
ARGUMENTS
reportSwitches (optional)
Flag to enable the reporting of changed switches to the output window.
0 No output (default)
1 Print switches to output window
### 5.6.30 ### IntPlannedout
Overview
SetRecurrence
SetRecurrence
Copies the settings of a Recurrence Pattern object to the planned outage object and enables
the flag Recurrent.
int IntPlannedout.SetRecurrence(DataObject recurrencePattern)
ARGUMENTS
recurrencePattern
Recurrence pattern object, classname IntRecurrence
RETURNS
0 Ok, settings copied successful
1 Failed, passed object is NULL or not of class IntRecurrence
527

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.31 ### IntPrj
Overview
Activate
AddProjectToCombined
AddProjectToRemoteDatabase
Archive
BeginDataExtensionModification
CanAddProjectToRemoteDatabase
CanSubscribeProjectReadOnly
CanSubscribeProjectReadWrite
CopyDataExtensionFrom
CopyProjectSettings
CreateVersion
Deactivate
EndDataExtensionModification
GetDerivedProjects
GetExternalReferences
GetGeoCoordinateSystem
GetLatestVersion
GetVersions
HasExternalReferences
LoadCimData
LoadData
MergeToBaseProject
NormaliseCombined
PackExternalReferences
Purge
PurgeObjectKeys
RemoveProjectFromCombined
Restore
SetGeoCoordinateSystem
SubscribeProjectReadOnly
SubscribeProjectReadWrite
TransformGeoCoordinates
TransformToGeographicCoordinateSystem
UnsubscribeProject
UpdateStatistics
UpdateToDefaultStructure
UpdateToMostRecentBaseVersion
Activate
Activates the project. If another project is already activated it will be deactivated first.
int IntPrj.Activate()
RETURNS
0 on success
1 on error
528

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
AddProjectToCombined
Adds a project to this using the Project Combination logic. The passed object must be an
IntVersion. The receiving project must be activated but not have a Study Case active, otherwise
this method will fail.
int IntPrj.AddProjectToCombined(object projectVersion)
ARGUMENTS
projectVersion
The verson of a project to add
RETURNS
0 operation was successful
1 an error occurred
AddProjectToRemoteDatabase
Adds a project to the online database if possible.
Can only be used if the database driver is set to Offline Mode.
int IntPrj.AddProjectToRemoteDatabase()
Archive
Archives the project if the functionality is configured and activated. Does nothing otherwise.
int IntPrj.Archive()
RETURNS
0 project has been archived
1 project has not been archived
BeginDataExtensionModification
Signals the start of a Data Extension modification.
Must be terminated with EndDataExtensionModification, otherwise all changes will be discarded.
Data Extensions can only be modified when the project is active.
DataObject IntPrj.BeginDataExtensionModification()
RETURNS
The SetDataext configuration object in the settings folder for further processing.
SEE ALSO
IntPrj.EndDataExtensionModification(), SetDataext.AddConfiguration(),
SetDataext.GetConfiguration(), SetDataext.GetConfigurations(),
SetDataext.RemoveAllConfigurations(), SetDataext.RemoveConfiguration()
529

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
CanAddProjectToRemoteDatabase
Checks if the project can be pushed to the remote database.
The project must be subscribable as read and write and it must be unsubscribed. Can only be
used if the database driver is set to Offline Mode.
int IntPrj.CanAddProjectToRemoteDatabase()
RETURNS
0 project cannot be added to the remote database
1 project can be added to the remote database
CanSubscribeProjectReadOnly
Checks if a project can be subscribed read-only by the user executing the script.
int IntPrj.CanSubscribeProjectReadOnly()
RETURNS
0 no permission to subscribe project
1 project can be subscribed
CanSubscribeProjectReadWrite
Checks if a project can be subscribed read-write by the user executing the script.
int IntPrj.CanSubscribeProjectReadWrite()
RETURNS
0 no permission to subscribe project
1 project can be subscribed
CopyDataExtensionFrom
Copies the Data Extension configuration from another project into this project. The configuration
is applied immediately. The target project must be active.
int IntPrj.CopyDataExtensionFrom(object other)
ARGUMENTS
other Project to copy the Data Extension configuration from.
RETURNS
0 Copied successfully
1 Target project is not active
2 Source object is not a project
3 Error during copying, see Output Window
530

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
CopyProjectSettings
Copies project settings from another project or the default project into this project. The target
project must not be active.
int IntPrj.CopyProjectSettings([object other])
ARGUMENTS
other (optional)
Project to copy the settings from. Copy settings from default project if omitted.
RETURNS
0 Copied successfully
1 Project is active
2 Source object is not a project
CreateVersion
Creates a new version of project it was called on.
Optionally allows to pass the version name, the timestamp, a bool for user notification, a bool to
enforce project approval and a description.
DataObject IntPrj.CreateVersion([str name = "",]
[int timestamp = 0,]
[int notifyUsers = 0,]
[int approvalRequired = 0,]
[str description = ""]
)
DataObject IntPrj.CreateVersion(int notifyUsersAndApprovalRequired,
[str name = "",]
[float timestamp = 0,]
[str description = ""]
)
ARGUMENTS
name Version name. The default version name e.g. ’Project Version’ is used on an
empty string. (default: empty string)
timestamp
Seconds since 01.01.1970 00:00:00. On zero the current date and time is used.
(default: 0)
notifyUsers
User notifications activated:
0 Create version and do not notify users (default).
1 Notify users.
approvalRequired
Project approval required:
0 Create version without approval (default).
1 Require approval.
notifyUsersAndApprovalRequired
Project approval required and user notifications activated:
531

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
0 Create version without approval and do not notify users (default).
1 Require approval and notify users.
description
Version description. (default: empty string)
RETURNS
DataObject Newly created IntVersion object.
None On failure e.g. missing permission rights.
Deactivate
De-activates the project if it is active. Does nothing otherwise.
int IntPrj.Deactivate()
RETURNS
0 on success
1 on error
EndDataExtensionModification
Terminates a Data Extension modification previously initiated with BeginDataExtensionModifi-
cation.
This will deactivate the Study Case if the new Data Extension configuration can be applied. In
case of errors the project will be deactivated and rolled back. Omitting the call to EndDataEx-
tensionModification and exiting from the script will discard all changes to the Data Extension
configuration.
None IntPrj.EndDataExtensionModification()
SEE ALSO
IntPrj.BeginDataExtensionModification()
GetDerivedProjects
Return a set holding all versions created in the project.
list IntPrj.GetDerivedProjects()
RETURNS
Set holding all versions of a project.
GetExternalReferences
Fills the given map with objects from this project mapping to its external references.
int IntPrj.GetExternalReferences(DataObject resultMap,
[DataObject externalReferencesSettings])
532

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
resultMap
DPL map (IntDplmap) which will contain objects mapping to its external refer-
ences. Objects without external references are not mapped.
externalReferencesSettings (optional)
External References settings object (SetExtref). Defines the properties for objects
being external references. The External References settings object from current
user is used if ommitted.
RETURNS
0 Getting external references succeeded.
1 Getting external references cancelled in dialogue or failed e.g project inactive or
not migrated.
SEE ALSO
IntPrj.HasExternalReferences(), IntPrj.PackExternalReferences()
GetGeoCoordinateSystem
Returns the EPSG code of the geographic coordinate system in which the geo coordinates of
the project’s net elements are stored.
int IntPrj.GetGeoCoordinateSystem()
RETURNS
EPSG code of the project’s geographic coordinate system, or 0 if the coordinate system is
not known.
GetLatestVersion
Returns the most recent version available in the project which has the notify users option set.
Optionally allows to consider all versions, regardless of notify users option.
DataObject IntPrj.GetLatestVersion([int onlyregular])
ARGUMENTS
onlyregular (optional)
1 consider only regular version (default)
0 consider all versions
RETURNS
Latest version of the project
GetVersions
Returns a set containing all versions of the project.
list IntPrj.GetVersions()
533

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
Set that contains all versions of the project
HasExternalReferences
Checks if any object inside the project references external non-system objects and prints a
report to the Output Window.
int IntPrj.HasExternalReferences([int considerGlobal = 1,]
[int considerRemoteVariants = 0]
)
int IntPrj.HasExternalReferences(DataObject externalReferencesSettings)
ARGUMENTS
considerGlobal (optional)
0 References to global (non-system) objects are not considered as ex-
ternal references.
1 References to global (non-system) objects are considered as external
references (default).
considerRemoteVariants (optional)
0 References to remote variants are not considered as external refer-
ences (default).
1 References to remote variants are considered as external references.
externalReferencesSettings (optional)
External References settings object (SetExtref). Defines the properties for objects
being external references.
RETURNS
0 No external reference was found.
1 An external reference was found.
SEE ALSO
IntPrj.PackExternalReferences(), IntPrj.GetExternalReferences()
LoadCimData
Efficiently loads all objects of a project’s CIM Model folder from the database.
Project activation loads everything but the CIM Model folder from the database. This function is
useful to optimise the traversal of the CIM Model folder.
None IntPrj.LoadCimData()
SEE ALSO
IntPrj.LoadData()
534

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
LoadData
Loads all objects of the project from the data base. Does nothing when called on an active
project.
This function is useful to optimise searches which would traverse deep into an inactive project.
None IntPrj.LoadData()
SEE ALSO
IntPrj.LoadCimData()
MergeToBaseProject
Merges the modifications of a derived project to the base project.
int IntPrj.MergeToBaseProject(int conflictMode)
ARGUMENTS
conflictMode
Assignment in case of modification conflict:
0 Favour none. Diff browser is shown in case of conflicts.
1 Favour base version.
2 Favour derived project.
3 Favour base project.
RETURNS
0 Merge finished sucessfully.
1 Merge failed (no further information).
2 Merge failed due to failing assignment check.
3 Merge failed due to invalid projects (e.g. no derived project).
4 Merge was canceled by user.
5 Merge completed with errors (see output window).
NormaliseCombined
Normalises a combined project so it appears to be a regular project. Allows also to partially
normalise the project. This will remove intermediate folders which were added when creating
the combined project. This might lead to naming duplications which will be resolved by the
normal logic of numbering duplicates. Passing a mapping key to the function will only normalise
that sub-project.
int IntPrj.NormaliseCombined(str mappingKey)
ARGUMENTS
mappingKey (optional)
The mapping key for the project that should be normalised
535

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 operation was successful
1 operation was cancelled because the project is active
PackExternalReferences
Packs external references of this project and prints a report to the Output Window.
int IntPrj.PackExternalReferences([DataObject externalReferencesSettings])
ARGUMENTS
externalReferencesSettings (optional)
External References settings object (SetExtref). Defines the properties for objects
being external references. The External References settings object from current
user is used if ommitted.
RETURNS
0 Packing external references succeeded.
1 Packing external references cancelled in dialogue or failed e.g project inactive or
not migrated.
SEE ALSO
IntPrj.HasExternalReferences(), IntPrj.GetExternalReferences()
Purge
Purges project storage and updates storage statistics.
Requires write access to the project; the functions does nothing when the project is locked by
another user.
None IntPrj.Purge()
PurgeObjectKeys
Purges project’s object key table.
RETURNS
Number of purged records. −1 in case of errors.
int IntPrj.PurgeObjectKeys()
RemoveProjectFromCombined
Removes a project from a combined project. For the removal the mapping key must be specified.
Mapping keys are stored in the project, parameter project_mapped. The project this method is
called on must be activated but not have a Study Case active, otherwise this method will fail.
int IntPrj.RemoveProjectFromCombined(str mappingKey)
536

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
mappingKey
The mapping key for the project that should be removed
RETURNS
0 operation was successful
1 an unknown error occurred
2 an error occurred and is documented in the output window
Restore
Restores an archived project so it can be used again. Does nothing if the project is not an
archived one.
int IntPrj.Restore()
RETURNS
0 project has not been restored
1 project has been restored
SetGeoCoordinateSystem
Defines the the geographic coordinate system in which the geo coordinates of the project’s net
elements are stored.
None IntPrj.SetGeoCoordinateSystem(int epsgCode)
ARGUMENTS
epsgCode
EPSG code of the geographic coordinate system to be used for this project. A
value of 0 denotes an unknown coordinate system.
SubscribeProjectReadOnly
Subscribes a project read only if the permission is granted.
Can only be used if the database driver is set to Offline Mode.
None IntPrj.SubscribeProjectReadOnly()
SubscribeProjectReadWrite
Subscribes a project read/write if the permission is granted.
Can only be used if the database driver is set to Offline Mode.
None IntPrj.SubscribeProjectReadWrite()
537

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
TransformGeoCoordinates
Transforms geographic coordinates from a source coordinate system to a destination coordinate
system. Geodetic coordinates (longitude/latitude) are specified in decimal degrees. Projected
coordinates are specified in meters.
[int error,
float xOut,
float yOut] IntPrj.TransformGeoCoordinates(float xIn, float yIn,
int sourceEpsg, int destEpsg
)
ARGUMENTS
xIn horizontal component of the input location: x position or longitude, resp.
yIn vertical component of the input location: y position or latitude, resp.
xOut (out)
horizontal component of the output location: x position or longitude, resp.
yOut (out)
vertical component of the output location: y position or latitude, resp.
sourceEpsg
EPSG code of the source coordinate system
destEpsg EPSG code of the destination coordinate system
RETURNS
0 operation was successful
1 an error occurred
TransformToGeographicCoordinateSystem
Transforms geographic coordinates of all net elements contained by the project to a destina-
tion coordinate system, and updates the configured project coordinate system accordingly.
Please note: The project’s geographic diagram needs to be shown when this function is called.
Otherwise, annotations will not be transformed.
[int error] IntPrj.TransformToGeographicCoordinateSystem(int destEpsg)
ARGUMENTS
destEpsg EPSG code of the destination coordinate system
RETURNS
0 operation was successful
1 an error occurred
UnsubscribeProject
Unsubscribes a project.
Can only be used if the database driver is set to Offline Mode.
None IntPrj.UnsubscribeProject()
538

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
UpdateStatistics
Updates the storage statistics for a project. The statistics are displayed on the page Storage of
a project.
Note: This function requires write access to the project otherwise the update is not executed
and an error message is printed to the output window.
None IntPrj.UpdateStatistics()
UpdateToDefaultStructure
Updates folder structure of currently active project to that of the default project (used for creation
of new projects). Existing folders will be moved to a new location within the project. Folders that
have no correspondence in the default project will remain untouched.
NB: Folders might get moved or additional ones might be created, but no folder is deleted by
this routine.
int IntPrj.UpdateToDefaultStructure(int createMissingFolders,
int updateForeignKeys
)
ARGUMENTS
createMissingFolders (optional)
0 Missing folders will not be created. Only existing ones will be moved to
new locations, if required.
1 Missing folders will be created (default).
updateForeignKeys (optional)
0 Foreign-keys of folders will not be updated.
1 Foreign-keys of folders will be updated (default).
RETURNS
0 operation was successful
1 operation was not successful, e.g. project not active
UpdateToMostRecentBaseVersion
Creates a new derived project from most recent version of the base project and (optionally)
merges the modifications from the existing derived project into it. The existing derived project is
moved to the recycle bin.
[ int errorCode,
DataObject newDerivedProject ]
IntPrj.UpdateToMostRecentBaseVersion(int versionWithNotification,
int discardOwnModifications,
[int conflictMode = 0]
)
ARGUMENTS
newDerivedProject (out)
New derived project if no error occured.
versionWithNotification
539

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
0 Update to the most recent version independent of the "Notify users"
setting.
1 Update to the most recent version with "Notify users" enabled.
discardOwnModifications
0 Merge modifications of new version and derived project.
1 Discard modifications of derived project. The Compare and Merge Tool
is not used at all.
conflictMode (optional)
Assignment in case of modification conflict (only used if not discarding derived
modifications):
0 Favour none. Diff browser is shown in case of conflicts. (default)
1 Favour new base version.
2 Favour derived project.
RETURNS
0 Merge finished sucessfully.
1 Merge failed (no further information).
2 Merge failed due to failing assignment check.
3 Merge failed due to invalid projects (e.g. no derived project).
4 Merge was canceled by user.
5 Merge completed with errors (see output window).
### 5.6.32 ### IntPrjfolder
Overview
GetProjectFolderType
IsProjectFolderType
GetProjectFolderType
Returns the type of the project folder stored in attribute “iopt_type”.
The following types are currently available (language independent):
• blk - User Defined Models
• cbrat - CB Ratings
• chars - Characteristics
• cstgen - Generator Cost Curves
• effgen - Generator Efficiency Curves
• rnd - Probabilistic Assessment
• cim - CIM Model
540

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
• common - Common Mode Failures
• demand - Demand Transfers
• dia - Diagrams
• equip - Equipment Type Library
• fault - Faults
• ras - Remedial Action Schemes
• gen - Generic
• lib - Library
• lvdata - Coincidence Definitions
• mvar - Mvar Limit Curves
• netdat - Network Data
• netmod - Network Model
• oplib - Operational Library
• outage - Outages
• qpc - QP-Curves
• qvc - QV-Curves
• ra - Running Arrangements
• report - Reports
• docs - Document Reports
• tables - Tabular Reports
• scen - Operation Scenarios
• scheme - Variations
• script - Scripts
• study - Study Cases
• sw - StationWare
• tariff - Tariffs
• templ - Templates
• therm - Thermal Ratings
• ucc - V-Control-Curves
str IntPrjfolder.GetProjectFolderType()
RETURNS
The type of the project folder as string. For possible return values see list above.
541

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SEE ALSO
Application.GetProjectFolder()
IsProjectFolderType
This function checks if a project folder is of given type.
int IntPrjfolder.IsProjectFolderType(str type)
ARGUMENTS
type Folder type; for possible type values see IntPrjfolder.GetProjectFolderType()
RETURNS
1 true, is of given type
0 false, is not of given type
SEE ALSO
Application.GetProjectFolder(), IntPrjfolder.GetProjectFolderType()
### 5.6.33 ### IntQlim
Overview
GetQlim
GetQlim
Returns either the current maximum or the minimum reactive power limit, given the specified
active power and voltage.
The active power must be given in the same units as the input mode definition of the capability
curve object (parameter "inputmod" is 0 for MW/Mvar and 1 for p.u.).
float IntQlim.GetQlim(float p,
float v,
[float minmax]
)
ARGUMENTS
p the current value of active power in MW or p.u.
v the current value of voltage in p.u.
minmax (optional)
Returns either the maximum or minimum value. Possible values are:
-1 minimum value
1 maximum value. This is the default value
542

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
Returns the minimum/maximum limit. The units might be Mvar or p.u., depending on the
input mode of the capability curve. Also, the limits are calculated for a single machine.
### 5.6.34 ### IntRas
Overview
AddEvent
AddTrigger
IsValid
AddEvent
Adds an event to the Remedial Action Scheme.
list IntRas.AddEvent(DataObject newEvent)
ARGUMENTS
newEvent
The event that shall be added.
AddTrigger
Adds either a condition or a gate to the Remedial Action Scheme.
list IntRas.AddTrigger(DataObject newTrigger)
ARGUMENTS
newTrigger
The condition or gate that shall be added.
IsValid
Checks if the Remedial Action Scheme is valid.
int IntRas.IsValid(int emitMessage = 0)
ARGUMENTS
emitMessage
Emit messages if not equal to zero.
RETURNS
0 If invalid.
1 If valid.
543

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.35 ### IntReport
Overview
AddObject
AddObjects
CreateField
CreateTable
GetFieldCount
GetFieldDataType
GetFieldName
GetObjects
GetParameterValueAsDouble
GetParameterValueAsInteger
GetParameterValueAsString
GetRowCount
GetTableCount
GetTableName
GetValueAsDouble
GetValueAsInteger
GetValueAsObject
GetValueAsString
Reset
SetDefaultValue
SetValue
AddObject
Adds the given object to the set of objects that are considered during report creation.
Typically, objects are automatically collected based on the Variable Selections in the report.
In some cases, however, it might be necessary to manually add objects to the report creation
mechanism.
The added object will be included in the return value of IntReport.GetObjects(). Moreover, if a
Variable Selection for the class of the given object exists in the report, the corresponding table
will include a row for the given object.
If the given object is already present in the set of collected objects (regardless if it was automat-
ically collected or added with a previous call of this method or IntReport.SetObjects()), it will not
be added a second time.
None IntReport.AddObject(DataObject objectToAdd)
ARGUMENTS
objectToAdd
The object to be added to the report generation mechanism. Null objects are
ignored.
SEE ALSO
IntReport.AddObjects(), IntReport.GetObjects()
544

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
AddObjects
Adds the given list of objects to the set of objects that are considered during report creation.
See IntReport.AddObject() for more details on adding objects.
None IntReport.AddObjects(list objectsToAdd)
ARGUMENTS
objectsToAdd
List of objects to be added to the report generation mechanism.
SEE ALSO
IntReport.AddObject(), IntReport.GetObjects()
CreateField
Creates a new field (i.e. a column) with the specified name and data type, appending it
to the specified table. The referenced table must have been previously created using the
IntReport.CreateTable() method.
int IntReport.CreateField(str tableName,
str fieldName,
int dataType)
ARGUMENTS
tableName
The name of a table (previously created using IntReport.CreateTable()).
fieldName
The name of the new field, which must satisfy all of the following conditions:
• The name is not empty.
• The name only includes characters of the English alphabet, digits and under-
scores.
• The name does not start with a digit or a capital (upper-case) character.
dataType An integer specifying the data type of the field. Possible values are
0 String
1 Integer
2 Floating point number (double)
3 Object
RETURNS
An error code. Possible values are
0 No error has occurred, the field has been successfully created.
1 No table with the given name has been found.
2 The given field name is empty or blank.
3 Another field with the given name was already created for the specified table.
4 The given data type has no valid value (see argument description of dataType).
545

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SEE ALSO
IntReport.GetFieldCount(), IntReport.GetFieldName(), IntReport.GetFieldDataType()
CreateTable
Creates a new table with the given name.
In order to be visible in the Report Designer, a table needs to have at least one field (i.e. a
column). Fields are created using the IntReport.CreateField() method.
Using the IntReport.SetValue() method, a table with fields can be filled with values, which are
stored in rows (containing one value per table field).
Please note that the name of the table will be shown with the prefix ’Scripted’ in the Report
Designer (e.g. a table created with the name ’MyTable’ will be shown as ’ScriptedMyTable’ in
the Report Designer). This mechanism helps to avoid name collisions with other, automatically
generated tables (e.g. tables based on Variable Selections) and allows to quickly identify tables
created by scripts in the Report Designer.
int IntReport.CreateTable(str name)
ARGUMENTS
name The name of the new table, which may only include characters of the English
alphabet, digits and underscores and must not be empty.
RETURNS
An error code. Possible values are
0 No error has occurred, the table has been successfully created.
1 The given table name is empty or blank.
2 The given table name contains invalid characters (see description of argument
name).
3 Another table with the given name was already created.
GetFieldCount
Returns the number of fields in the specified table.
int IntReport.GetFieldCount(str tableName)
ARGUMENTS
tableName
The name of the table.
RETURNS
The number of fields in the specified table or -1 if the specified table does not exist.
SEE ALSO
IntReport.CreateField(), IntReport.GetFieldName(), IntReport.GetFieldDataType()
546

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetFieldDataType
Returns the data type (encoded as integer) of the specified field in the specified table.
int IntReport.GetFieldDataType(str tableName,
str fieldName)
ARGUMENTS
tableName
The name of the table.
fieldName
The name of the field.
RETURNS
An integer specifying the data type of the field or signalling an error. Possible values are
-1 Error. The specified table or the specified field does not exist.
0 String
1 Integer
2 Floating point number (double)
3 Object
SEE ALSO
IntReport.CreateField(), IntReport.GetFieldCount(), IntReport.GetFieldName()
GetFieldName
Determines the name of the field at the given field index of the specified table.
The given field index must be a non-negative number that is smaller than the field count of the
specified table, which can be determined by calling IntReport.GetFieldCount().
[int error, str name] IntReport.GetFieldName(str tableName,
int fieldIndex)
ARGUMENTS
tableName
The name of the table.
fieldIndex The index of the field (non-negative integer that is smaller than the field count of
the specified table).
name (out)
The name of the field.
RETURNS
An error code. Possible values are:
0 No error has occurred, the field name has been successfully determined.
1 The specified table does not exist or the field index is out of bounds.
547

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SEE ALSO
IntReport.CreateField(), IntReport.GetFieldCount(), IntReport.GetFieldDataType()
GetObjects
Returns all objects that were collected by the report generation mechanism.
Besides objects that were automatically collected based the Variable Selections of a report,
this set also includes objects that were added in the AddObjects script of the report (see
IntReport.AddObject() for details).
list IntReport.GetObjects()
RETURNS
A list of all collected objects.
SEE ALSO
IntReport.AddObject(), IntReport.AddObjects()
GetParameterValueAsDouble
Returns the current value of the report parameter with the specified identifier as double.
This method is intended to be used with report parameters of data type ’Double’ only.
[int error, float value] IntReport.GetParameterValueAsDouble(str identifier)
ARGUMENTS
identifier The identifier of the report parameter.
value (out)
The current value of the report parameter.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully read.
1 No report parameter with the given identifier has been found.
2 The data type of the specified parameter is not numeric, conversion into double is
not possible.
SEE ALSO
IntReport.GetParameterValueAsString(), IntReport.GetParameterValueAsInteger()
GetParameterValueAsInteger
Returns the current value of the report parameter with the specified identifier as integer.
This method is intended to be used with report parameters of data type ’Integer’ or ’Boolean’
only.
Please note that the values of boolean report parameters are treated as integers, with 0 repre-
senting ’false’ and 1 representing ’true’.
[int error, int value] IntReport.GetParameterValueAsInteger(str identifier)
548

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
identifier The identifier of the report parameter.
value (out)
The current value of the report parameter.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully read.
1 No report parameter with the given identifier has been found.
2 The data type of the specified parameter is not numeric, conversion into integer is
not possible.
SEE ALSO
IntReport.GetParameterValueAsString(), IntReport.GetParameterValueAsDouble()
GetParameterValueAsString
Returns the current value of the report parameter with the specified identifier as string.
This method is intended to be used with report parameters of data type ’String’ only.
[int error, str value] IntReport.GetParameterValueAsString(str identifier)
ARGUMENTS
identifier The identifier of the report parameter.
value (out)
The current value of the report parameter.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully read.
1 No report parameter with the given identifier has been found.
SEE ALSO
IntReport.GetParameterValueAsInteger(), IntReport.GetParameterValueAsDouble()
GetRowCount
Returns the number of rows of the specified table.
The row count of a table is determined by the highest position, for which any of its field was
assigned a value using the method IntReport.SetValue(). As positions start with zero (i.e. the
first table row has position zero, the second table row has position one, and so on), the row
count is always the highest position plus one. If the method IntReport.SetValue() method has
not been called on any field of the table, the row count will be zero. The value returned by this
method can thus be used to determine the position for a new table row.
int IntReport.GetRowCount(str tableName)
549

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
tableName
The name of the table.
RETURNS
The number of rows in the specified table or -1 if the specified table does not exist.
SEE ALSO
IntReport.SetValue(), IntReport.GetValue()
GetTableCount
Returns the number of tables that have been created (using IntReport.CreateTable()).
int IntReport.GetTableCount()
RETURNS
The number of tables that have been created (using IntReport.CreateTable()).
SEE ALSO
IntReport.GetTableName()
GetTableName
Determines the name of the table with the given table index.
The given table index must be a non-negative number that is smaller than the current table
count, which can be determined by calling IntReport.GetTableCount().
[int error, str name] IntReport.GetTableName(int tableIndex)
ARGUMENTS
tableIndex
The index of the table (a non-negative integer that is smaller than the current table
count).
name (out)
The name of the table.
RETURNS
An error code. Possible values are:
0 No error has occurred, the table name was successfully determined.
1 The given table index is out of bounds.
SEE ALSO
IntReport.GetTableCount()
550

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetValueAsDouble
Determines the double value at the given position (row) of the specified field in the specified
table.
If the value at the given position of the specified field was not previously set (see
IntReport.SetValue()), the default value of the field is returned instead (see
IntReport.SetDefaultValue()).
This method is intended to be used with double fields only.
[int error, float value] IntReport.GetValueAsDouble(str tableName,
str fieldName,
int position)
ARGUMENTS
tableName
The name of the table.
fieldName
The name of the field.
position The position (row).
value (out)
The value at the given position (row) of the specified field in the specified table.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully read.
1 No table with the given name has been found.
2 No field with the given name has been found in the given table.
3 The data type of the given value argument does not match the data type of the
given field.
4 The given position is out of bounds (negative or equal or greater than the row
count of the table).
SEE ALSO
IntReport.SetValue(), IntReport.SetDefaultValue(), IntReport.GetValueAsString(),
IntReport.GetValueAsInteger(), IntReport.GetValueAsObject()
GetValueAsInteger
Determines the integer value at the given position (row) of the specified field in the specified
table.
If the value at the given position of the specified field was not previously set (see
IntReport.SetValue()), the default value of the field is returned instead (see
IntReport.SetDefaultValue()).
This method is intended to be used with integer fields only.
[int error, int value] IntReport.GetValueAsInteger(str tableName,
str fieldName,
int position)
551

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
tableName
The name of the table.
fieldName
The name of the field.
position The position (row).
value (out)
The value at the given position (row) of the specified field in the specified table.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully read.
1 No table with the given name has been found.
2 No field with the given name has been found in the given table.
3 The data type of the given value argument does not match the data type of the
given field.
4 The given position is out of bounds (negative or equal or greater than the row
count of the table).
SEE ALSO
IntReport.SetValue(), IntReport.SetDefaultValue(), IntReport.GetValueAsString(),
IntReport.GetValueAsDouble(), IntReport.GetValueAsObject()
GetValueAsObject
Determines the object at the given position (row) of the specified field in the specified table.
If the object at the given position of the specified field was not previously set (see IntRe-
port.SetValue()), the null object is returned instead.
This method is intended to be used with object fields only.
[int error, DataObject value] IntReport.GetValueAsObject(str tableName,
str fieldName,
int position)
ARGUMENTS
tableName
The name of the table.
fieldName
The name of the field.
position The position (row).
value (out)
The object at the given position (row) of the specified field in the specified table.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully read.
552

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
1 No table with the given name has been found.
2 No field with the given name has been found in the given table.
3 The data type of the given value argument does not match the data type of the
given field.
4 The given position is out of bounds (negative or equal or greater than the row
count of the table).
SEE ALSO
IntReport.SetValue(), IntReport.SetDefaultValue(), IntReport.GetValueAsString(),
IntReport.GetValueAsInteger(), IntReport.GetValueAsDouble()
GetValueAsString
Determines the string value at the given position (row) of the specified field in the specified table.
If the value at the given position of the specified field was not previously set (see
IntReport.SetValue()), the default value of the field is returned instead (see
IntReport.SetDefaultValue()).
This method is intended to be used with string fields only.
[int error, str value] IntReport.GetValueAsString(str tableName,
str fieldName,
int position)
ARGUMENTS
tableName
The name of the table.
fieldName
The name of the field.
position The position (row).
value (out)
The value at the given position (row) of the specified field in the specified table.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully read.
1 No table with the given name has been found.
2 No field with the given name has been found in the given table.
3 The data type of the given value argument does not match the data type of the
given field.
4 The given position is out of bounds (negative or equal or greater than the row
count of the table).
SEE ALSO
IntReport.SetValue(), IntReport.SetDefaultValue(), IntReport.GetValueAsInteger(),
IntReport.GetValueAsDouble(), IntReport.GetValueAsObject()
553

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Reset
Removes all objects and tables added by the extension script.
When an extension script is executed outside of the regular Report Generation mechanism (e.g.
by pressing the ’Execute’ button of the script), all added objects and tables remain in the memory
of the corresponding Report Template (IntReport) object even after the script was executed. By
calling this method at the beginning of the extension script, i.e. before any objects or tables
are added, users can make sure that no added objects or tables from a previous, manual script
execution are left.
When running the regular Report Generation command, this method is automatically called
before the extension script is executed.
None IntReport.Reset()
SetDefaultValue
Stores the given value as default value for the specified field of the specified table. The specified
table and field must have been previously created using IntReport.CreateTable() and IntRe-
port.CreateField(), respectively.
If the default value of a field is not explicitly set, its default value is either an empty string (for
string fields), zero (for integer and double fields) or null (for object fields).
Please note that the default value of object fields cannot be changed.
int IntReport.SetDefaultValue(str tableName,
str fieldName,
int|float|str value)
ARGUMENTS
tableName
The name of the table.
fieldName
the name of the field.
value The value that should be used as default value.
RETURNS
An error code. Possible values are
0 No error has occurred, the default value has been successfully set.
1 No table with the given name has been found.
2 No field with the given name has been found in the given table.
3 The data type of the given value does not match the data type of the given field.
4 The data type of the given value is not supported by this method.
SEE ALSO
IntReport.SetValue(), IntReport.GetValue()
554

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetValue
Stores the given value at the position in the specified field of the specified table. The specified
table and field must have been previously created using IntReport.CreateTable() and IntRe-
port.CreateField(), respectively.
If the given field is a string field, numeric values are implicitly converted into strings and if
the given field is an integer field, double values are implicitly converted into integers (and vice
versa). Trying to store a string value to a numeric (i.e. integer or double) will result in an error
(see return value). Furthermore, objects can only be stored in object fields and object fields
only accept objects.
In order to use this method effectively, it is important to understand how fields work. Each
field maps positions (non-negative integers) to values of its data type, e.g. a string field maps
positions to strings. When a field is created (see IntReport.CreateField()), it does not map any
position to a value. By calling this method (for each desired field and position), users specify
what value is stored at which position. The highest position, for which at least one field in a table
has a value set, determines the row count of the table (see IntReport.GetRowCount()).
This means that users can conveniently set the value of a field at any desired position in any
order, but need to be aware that the row count of the whole table will be the highest position
they set a value for. If a valid position of a field (i.e. a non-negative integer that is smaller than
the current row count of the table) has not been assigned a value, the field will return its default
value whenever the value at the position is to be determined (see IntReport.GetValue()). The
default value of a field can be changed by calling the method IntReport.SetDefaultValue().
int IntReport.SetValue(str tableName,
str fieldName,
int rowIndex,
int|float|str|DataObject value)
ARGUMENTS
tableName
The name of the table.
fieldName
The name of the field.
position The position (a non-negative integer; negative positions are treated as zero and
should not be used).
value The value that should be set in the given table, field and position.
RETURNS
An error code. Possible values are
0 No error has occurred, the value has been successfully set.
1 No table with the given name has been found.
2 No field with the given name has been found in the given table.
3 The data type of the given value does not match the data type of the given field.
4 The data type of the given value is not supported by this method.
SEE ALSO
IntReport.SetDefaultValue(), IntReport.GetValue(), IntReport.GetRowCount()
555

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.36 ### IntRunarrange
Overview
GetSwitchStatus
GetSwitchStatus
Determines the status of the given switch in the running arrangement, without assigning or
applying the running arrangement.
int IntRunarrange.GetSwitchStatus(DataObject switch)
ARGUMENTS
switch ElmCoup or StaSwitch from which to get the status stored in running arrange-
ment
RETURNS
Status of the switch in the running arrangement. Possible values are
-1 Switch is not part of the running arrangement
0 Switch is open
1 Switch is closed
### 5.6.37 ### IntScenario
Overview
Activate
Apply
ApplySelective
Deactivate
DiscardChanges
GetObjects
GetOperationValue
ReleaseMemory
Save
SetOperationValue
Activate
Activates a scenario. If there is currently another scenario active that one will be deactivated
automatically.
int IntScenario.Activate()
556

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 successfully activated
1 error, e.g. already activate, no project and study case active
Apply
Copies the values stored in a scenario to the corresponding network elements. The value
transfer is identical to scenario activation, however, the scenario will not be activated. In case of
having an active variation or another scenario, the values will be recorded there.
int IntScenario.Apply([int requestUserConfirmation])
int IntScenario.Apply(int requestUserConfirmation,
DataObject parentfilter
)
ARGUMENTS
requestUserConfirmation(optional)
0 silent, just apply the data without further confirmation requests
1 request a user confirmation first (default)
parentfilter (optional)
If given, scenario data is only applied for given object and all of its children (hier-
archical filter)
RETURNS
0 on success
ApplySelective
Similar to function Apply() but copies only the set of attributes listed in the given apply configu-
ration. An apply configuration is a folder consisting of variable selection objects (IntMon), one
per class. For each class the attributes to be copied can be selected.
int IntScenario.ApplySelective(DataObject configuration)
int IntScenario.ApplySelective(int requestUserConfirmation,
DataObject applyConfiguration
)
ARGUMENTS
applyConfiguration
folder containing variable selection objects
requestUserConfirmation(optional)
0 silent, just apply the data without further confirmation requests
1 request a user confirmation first (default)
RETURNS
0 on succes
557

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Deactivate
Deactivates the currently active scenario.
int IntScenario.Deactivate([int saveOrUndo])
ARGUMENTS
saveOrUndo(optional)
Determines whether changes in active scenario will be saved or discarded before
the scenario is deactivated.
0 discard changes(default)
1 save changes
2 ask the user
RETURNS
0 on success
DiscardChanges
Discards all unsaved changes made to a scenario.
int IntScenario.DiscardChanges([int resetCalculation])
ARGUMENTS
resetCalculation(optional)
Determines whether calculation results should be reset afterwards.
0 no reset, retain results
1 default, reset results
RETURNS
0 on success
1 error, scenario was not modified or not active
GetObjects
Returns a set of all objects for which operational data are stored in scenario.
list IntScenario.GetObjects()
RETURNS
Set of all objects for which operational data are stored in scenario
GetOperationValue
This function offers read access to the operation data values stored in the scenario.
[int error,
int|float|str|DataObject value]
IntScenario.GetOperationValue(DataObject obj,
str attribute,
[int fromObject])
558

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
value (out)
variable that holds the value after call
obj object for which the operation to be retrieved
attribute name of the operation data attribute
fromObject
only if current scenario is active:
0 value is taken from scenario (as stored on db)
1 (default), value is taken from object (reflects un-saved modifications)
RETURNS
0 on success
ReleaseMemory
Releases the memory used by a scenario. Any further access to the scenario will reload the
data from database. The function can be called on inactive scenarios only. Use this function
with care!
int IntScenario.ReleaseMemory()
RETURNS
0 on success
1 error, scenario is active
Save
Saves the current active value of all operational attributes for all active network elements to
database.
int IntScenario.Save()
RETURNS
0 successfully saved
1 error, scenario was not modified or not active
SetOperationValue
Offers write access to operational data stored in a scenario.
int IntScenario.SetOperationValue(int|float|str|DataObject newvalue,
DataObject obj,
str attribute,
[int toObject = 1]
)
559

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
newvalue New value to store in the scenario.
obj Object for which the operation data to store.
attribute Name of the operation data attribute.
toObject Only if current scenario is active:
0 Value is only stored to scenario on db.
1 As 0 but value is also updated on object in memory. (default)
RETURNS
0 on success, otherwise 1.
### 5.6.38 ### IntScensched
Overview
Activate
Deactivate
DeleteRow
GetScenario
GetStartEndTime
SearchScenario
Activate
Activates a scenario scheduler.
int IntScensched.Activate()
RETURNS
0 successfully activated
1 error, e.g. already activate, no project and study case active
Deactivate
Deactivates a scenario scheduler.
int IntScensched.Deactivate()
RETURNS
0 successfully deactivated
1 error, e.g. already deactivates, no project and study case active
DeleteRow
Delete row(s) of the scenario scheduler.
None IntScensched.DeleteRow(int row, [int numberOfRows])
560

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
row row number (begin with 0)
numberOfRows (optional)
number of rows to delete (default = 1)
GetScenario
Get the scenario for corresponding time 'iTime'.
DataObject IntScensched.GetScenario(int iTime)
ARGUMENTS
iTime Time (UCTE) to get the corresponding scenario.
RETURNS
None No scenario at time 'iTime'defined
IntScenario Scenario will be activated at time 'iTime'
GetStartEndTime
Get start and end time of the corresponding scenario.
[int error
int startTime,
int endTime ] IntScensched.GetStartEndTime(DataObject scenario)
ARGUMENTS
scenario A scenario (IntScenario).
startTime (out)
Start time (time when the scenario is activated)).
endTime (out)
End time (time until the scenario is still activated).
RETURNS
−1 Scenario not found (not part of scenario scheduler)
≥ 0 Vector index (index of scenario)
SearchScenario
Search at which table index (row) the corresponding scenario is defined in the scheduler.
int IntScensched.SearchScenario(DataObject scenarioObject)
ARGUMENTS
scenarioObject
scenario object
561

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
−1 Scenario not found (not part of scenario scheduler).
≥ 0 Vector index (row, index of scenario).
### 5.6.39 ### IntScheme
Overview
Activate
Consolidate
Deactivate
GetActiveScheduler
IsActive
NewStage
Activate
Activates a variation and inserts a variation reference in a 'Variation Configuration Folder'stored
in the study case.
int IntScheme.Activate()
RETURNS
0 successfully activated
1 error, e.g. already activate, no project and study case active
Consolidate
Changes that are recorded in this variation will be permanently applied to the original location.
Note: Modified scenarios are not saved.
Works only:
• for non network variation e.g. used for Mvar Limit Curves, Thermal Ratings ...
• and the variation must be activated.
int IntScheme.Consolidate()
RETURNS
0 On success.
1 If an error has occured.
Deactivate
Deactivates a variation and removes the variation reference in the 'Variation Configuration
Folder'stored in the study case.
int IntScheme.Deactivate()
562

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 successfully deactivated
1 error, e.g. already deactivated, no project and study case active
GetActiveScheduler
Returns the corresponding active variation scheduler or None if no scheduler is active for this
variation (IntScheme).
DataObject IntScheme.GetActiveScheduler()
IsActive
Checks if this variation is active.
int IntScheme.IsActive()
RETURNS
1 Variation is active.
0 Variation is not active.
NewStage
Adds a new expansion stage into the variation (name = sname).
int IntScheme.NewStage(str name,
int activationTime,
int activate
)
ARGUMENTS
name Name of the new expansion stage.
activationTime
Activation time of the new expansion stage in seconds since 01.01.1970 00:00:00.
activate
1 The actual study time is changed to the parameter iUTCtime and the
varation will be activated. If the variation is a network variation, the
new created expansion stage is used as 'recording 'expansion stage.
If the variation (this) is not active, the variation will be automatically
activated.
0 Expansion stage and/or variation will not be activated.
563

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.40 ### IntSscheduler
Overview
Activate
Deactivate
Update
Activate
Activates a variation scheduler. An already activated scheduler for same variation will be
deactivated automatically.
int IntSscheduler.Activate()
RETURNS
= 0 On success
̸= 0 If an error has occurred
Deactivate
Deactivates a variation scheduler.
int IntSscheduler.Deactivate()
RETURNS
= 0 on success
̸= 0 If an error has occurred especially if scheduler was not active (to be consistent
with scenario scheduler deactivate()).
Update
Update variation scheduler (updates internal reference stages).
int IntSscheduler.Update()
RETURNS
= 0 On success
̸= 0 If an error has occurred
564

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.41 ### IntSstage
Overview
Activate
ApplyChanges
CreateStageObject
EnableDiffMode
GetVariation
IsExcluded
PrintModifications
ReadValue
WriteValue
Activate
Activates the expansion stage and sets the 'recording' expansion stage. The study time will be
automatically set to the correponsing time of the stage.
int IntSstage.Activate([int iQueryOption])
ARGUMENTS
iQueryOption
0 (default) The user must confirm the query.
1 The “Yes” button is automatically applied.
2 The “No” button is automatically applied.
RETURNS
0 Successfully activated.
1 Error, e.g. scheme is not active.
ApplyChanges
Applies the changes of the expansion stage. Only possible when the stage is not active.
This function is equivalent to pressing the "Apply" button in the dialog, except that no confirma-
tion dialog is shown.
int IntSstage.ApplyChanges()
RETURNS
0 on success
1 on error
CreateStageObject
Creates a stage object (delta or delete object) inside corresponding IntSstage.
DataObject IntSstage.CreateStageObject(int type,
DataObject rootObject
)
565

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
type Kind of object to create
1 Delete object
2 Delta object
rootObject
(Original) object for which the stage object should be created.
RETURNS
Stage object on success.
EnableDiffMode
Enables the comparison mode for the variation management system. If the mode is enabled a
DELTA object is only created when the object is different.
None IntSstage.EnableDiffMode(int enable)
ARGUMENTS
enable
0 disables the difference/comparison mode
1 enables the difference/comparison mode
GetVariation
Returns variation of expansion stage.
DataObject IntSstage.GetVariation()
RETURNS
Variation object corresponding to stage.
DEPRECATED NAMES
GetScheme
IsExcluded
Returns if expansion stage flag 'Exclude from Activation' is switched on (return value = 1) or not
(return value = 0). The function checks also if the stage is excluded regarding the restricted
validity period of the corresponding variation and considers also the settings of an variation
scheduler when defined.
float IntSstage.IsExcluded()
RETURNS
1 if stage is excluded
0 if stage is considered
566

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
PrintModifications
Reports in the the output window the modification of the corresponding expansion stage. Works
only if the expansion stage is the active 'recording 'expansion stage.
int IntSstage.PrintModifications([int onlyNetworkData,]
[str ignoredParameter]
)
ARGUMENTS
onlyNetworkData (optional)
1 (default) Show only network data modifications. Graphical modifica-
tions are not report when the diagrams folder are recored.
0 Show all modifications
ignoredParameter (optional)
Comma separated list of parameters which are ignored for reporting.
RETURNS
0 on success
1 if the actual expansion stage is not the 'recording 'expansion stage.
ReadValue
Get the value for an attribute of an ADD or DELTA object which modifies “rootObj” (root object).
[int error,
float|str|DataObject value] IntSstage.ReadValue(DataObject rootObj,
str attributeName)
RETURNS
= 0 On success.
̸= 0 Error e.g. wrong data type.
WriteValue
Writes a value for an attribute to an ADD or DELTA object which modifies rootObj (root object).
int IntSstage.WriteValue(float|str|DataObject value,
DataObject rootObj,
str attributeName)
RETURNS
= 0 On success.
̸= 0 Error e.g. wrong data type.
567

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.42 ### IntSubset
Overview
Apply
ApplySelective
Clear
GetConfiguration
GetObjects
Apply
Copies the values stored in a scenario to the corresponding network elements. The value
transfer is identical to scenario activation, however, the scenario will not be activated. In case of
having an active variation or another scenario, the values will be recorded there.
int IntSubset.Apply([int requestUserConfirmation])
ARGUMENTS
requestUserConfirmation(optional)
0 silent, just apply the data without further confirmation requests
1 request a user confirmation first (default)
RETURNS
0 on success
ApplySelective
Similar to function Apply() but copies only the set of attributes listed in the given apply configu-
ration. An apply configuration is a folder consisting of variable selection objects (IntMon), one
per class. For each class the attributes to be copied can be selected.
int IntSubset.ApplySelective(DataObject applyConfiguration)
int IntSubset.ApplySelective(int requestUserConfirmation,
DataObject applyConfiguration
)
ARGUMENTS
applyConfiguration
folder containing variable selection objects
requestUserConfirmation(optional)
0 silent, just apply the data without further confirmation requests
1 request a user confirmation first (default)
RETURNS
0 on succes
568

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Clear
Clears all values stored in the subset.
Please note that this function can only be called on subsets of currently in-active scenarios.
int IntSubset.Clear()
RETURNS
0 On success.
1 On error, e.g. subset belongs to a currently active scenario.
GetConfiguration
Returns class and attribute configuration for the subset.
str IntSubset.GetConfiguration(str subset)
ARGUMENTS
subset
RETURNS
Returns a list of classes and attributes for which operational data are stored in subset.
GetObjects
Returns a set of all objects for which operational data are stored in the subset.
list IntSubset.GetObjects()
RETURNS
Set of all objects for which operational data are stored in the subset
### 5.6.43 ### IntSym
Overview
ConvertGeometriesToMDLString
ConvertGeometriesToMDLString
Converts the internal legacy geometry string to Modelica geometry description language intro-
duced in PowerFactory version 23.
None IntSym.ConvertGeometriesToMDLString()
569

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.44 ### IntTemplate
Overview
PackExternalReferences
PackExternalReferences
Copies all external references into the template. Equivalent to pressing the ’Pack’ button in the
dialog, except that no settings dialog is shown.
int IntTemplate.PackExternalReferences(bool includeGlobalLibrary)
ARGUMENTS
includeGlobalLibrary
Specifies whether references to types in the DIgSILENT library shall also be
included.
RETURNS
0 on success
1 on failure
### 5.6.45 ### IntThrating
Overview
GetCriticalTimePhase
GetRating
Resize
GetCriticalTimePhase
This function returns the smallest duration (time-phase) for which the power flow is beyond the
rating.
float IntThrating.GetCriticalTimePhase(float Flow,
float Loading
)
ARGUMENTS
Flow Power from the load flow calculation, in MVA.
Loading Element loading, in %.
RETURNS
>0 Smallest time-phase for which the flow is beyond the rating.
-1 In case that no rating is violated.
570

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetRating
This function returns the rating in MVA according to the thermal rating table, considering element
overloading and its duration (time-phase).
float IntThrating.GetRating(float Loading,
float Duration
)
ARGUMENTS
Loading Element loading, in %.
Duration Duration or time phase for which the loading is considered, in minutes
RETURNS
Rating in MVA or 0 if not found.
Resize
Resizes the configuration vectors like configTa,condigWind,configSolar,preload or duration
void IntThrating.Resize(int size, str name)
ARGUMENTS
size size of the referenced vector
name reference to the vector (’configTa’,’configWind’,’configSolar’, ’preload’ or ’duration’)
RETURNS
If the resize is unsuccessful the error message shall be issued.
### 5.6.46 ### IntUrl
Overview
View
View
Requests the operating system to open given URL for viewing. The performed action depends
on the default action configured in the system. For example, by default 'http://www.google.com'
would be opened in standard browser.
Please note, the action is only executed if access to given URL is enabled in the 'External
Access' configuration of PowerFactory (IntExtaccess).
int IntUrl.View()
571

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
The returned value reports the success of the operation:
0 Success, URL was opened
1 Error, URL was not opened (because of invalid address or security reasons)
### 5.6.47 ### IntUser
Overview
Purge
SetPassword
TerminateSession
Purge
Purges project storage and updates storage statistics for all projects of the user.
Requires write access to the project; the functions does nothing when the project is locked by
another user.
None IntUser.Purge()
SetPassword
Sets the password for the user the function is called on.
Note: Only the administrator user is allowed to use this function. He can (re-)set the password
for every user.
int IntUser.SetPassword(str newpassword)
ARGUMENTS
newpassword
Case sensitive user password to set
RETURNS
Returns whether or not the password has successfully been set. Possible values are:
0 error
1 password set successfully
TerminateSession
Allows the Administrator to log out another user. Prints an error if the current user is not the
Administrator.
None IntUser.TerminateSession()
572

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.48 ### IntUserman
Overview
CreateGroup
CreateUser
GetGroups
GetUsers
UpdateGroups
CreateGroup
Creates a new user group of given name. If a group with given name already exists the existing
one is returned instead.
Note: Only Administrator user is allowed to call this function.
DataObject IntUserman.CreateGroup(str name)
ARGUMENTS
name Given name of the user group
RETURNS
Created user group (IntGroup)
CreateUser
Creates a new user with given name. If the user already exists the existing one is returned
instead.
Note: Only Administrator user is allowed to call this function.
DataObject IntUserman.CreateUser(str name)
ARGUMENTS
name Given name of the user
RETURNS
Created user (IntUser)
GetGroups
Returns a container with all user groups.
Note: Only the administrator user is allowed to call this function.
list IntUserman.GetGroups()
RETURNS
Set of all available users
573

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetUsers
Returns a container with all users as they are currently visible in the Data Manager tree.
Note: Only the administrator user is allowed to call this function.
list IntUserman.GetUsers()
RETURNS
Set of all available users
UpdateGroups
Updates the Everybody group so it contains all currently existing users and cleans it of removed
users.
None IntUserman.UpdateGroups()
### 5.6.49 ### IntVec
Overview
Get
Init
Max
Mean
Min
Resize
Save
Set
Size
Sort
Get
Get the value in row index. Index is one based, therefore the index of the first entry is 1.
float IntVec.Get(int index)
ARGUMENTS
index Index in vector, one based.
SEE ALSO
IntVec.Set()
Init
Initializes the vector. Resizes the vector and initializes all values to 0.
This operation is performed in memory only. Use IntVec.Save() to save the modified vector to
database.
None IntVec.Init(int size)
574

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
size The new size of the vector.
Max
Gets the maximum value stored in the vector.
float IntVec.Max()
RETURNS
The maximum value stored in the vector. Empty vectors return 0 as maximum value.
Mean
Calculates the average value of the vector.
float IntVec.Mean()
RETURNS
The average value of the vector. A value of 0. is returned for empty vectors.
Min
Gets the minimum value stored in the vector.
float IntVec.Min()
RETURNS
The minimum value stored in the vector. Empty vectors return 0 as minimum value.
Resize
Resizes the vector. Inserted values are initialized to 0.
This operation is performed in memory only. Use IntVec.Save() to save the modified vector to
database.
None IntVec.Resize(int size)
ARGUMENTS
size The new size.
Save
Saves the current state of this vector to database.
If the matrix is calculation relevant, an optional parameter allows to control whether available
calculation results shall be reset afterwards or not.
Note: In QDSL, the calculation results are never reset and the parameter "resetCalculation" is
ignored.
575

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
None IntVec.Save()
None IntVec.Save(int resetCalculation)
ARGUMENTS
resetCalculation (optional)
1 reset calculation results (default)
0 keep calculation results
Set
Set the value in row index. Index is one based, therefore the index of the first entry is 1.
The vector is resized automatically to size index in case that the index exceeds the current
vector size. Values inserted are automatically initialized to a value of 0.
This operation is performed in memory only. Use IntVec.Save() to save the modified vector to
database.
None IntVec.Set(int index,
float value)
ARGUMENTS
index Index in vector.
value Value to assign in row index.
SEE ALSO
IntVec.Get()
Size
Returns the size of the vector.
int IntVec.Size()
RETURNS
The size of the vector.
Sort
Sorts the vector.
This operation is performed in memory only. Use IntVec.Save() to save the modified vector to
database.
None IntVec.Sort([int ascending = 0])
ARGUMENTS
ascending
Sort order:
0 Highest value first (descending, default).
1 Smallest value first (ascending).
576

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.50 ### IntVecobj
Overview
Get
Resize
Save
Search
Set
Size
Get
Get the object in row index. Index is one based, therefore the index of the first entry is 1.
DataObject IntVecobj.Get(int index)
ARGUMENTS
index Index in vector, one based.
SEE ALSO
IntVecobj.Set()
Resize
Resizes the vector. Inserted new entries are initialized to None.
This operation is performed in memory only. Use IntVecobj.Save() to save the modified vector
to database.
None IntVecobj.Resize(int size)
ARGUMENTS
size The new size.
Save
Saves the current state of this vector to database.
If the vector is calculation relevant, an optional parameter allows to control whether available
calculation results shall be reset afterwards or not.
Note: In QDSL, the calculation results are never reset and the parameter "resetCalculation" is
ignored.
None IntVecobj.Save()
None IntVecobj.Save(int resetCalculation)
ARGUMENTS
resetCalculation (optional)
1 reset calculation results (default)
0 keep calculation results
577

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Search
Search if the object (obj) is part of the vecor and returns the corresponding index of the vector
(one based).
int IntVecobj.Search(DataObject obj)
RETURNS
1 ... size object found, located at index
0 object not part of vector
Set
Set the object (obj) in row index. Index is one based, therefore the index of the first entry is 1.
The vector is resized automatically to size index in case that the index exceeds the current
vector size. Object inserted are automatically initialized to a value of None.
This operation is performed in memory only. Use IntVecobj.Save() to save the modified vector
to database.
None IntVecobj.Set(int index,
DataObject obj)
ARGUMENTS
index Index in vector.
obj Object to assign in row index.
SEE ALSO
IntVecobj.Get()
Size
Returns the size of the vector.
int IntVecobj.Size()
RETURNS
The size of the vector.
### 5.6.51 ### IntVersion
Overview
CreateDerivedProject
GetDerivedProjects
GetHistoricalProject
Rollback
578

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
CreateDerivedProject
Creates a derived project from the version.
DataObject IntVersion.CreateDerivedProject(str name,
[DataObject parent]
)
ARGUMENTS
name The name of the project which will be created.
parent(optional)
The parent of the project which will be created. Default is the current user.
RETURNS
Returns the created project.
GetDerivedProjects
list of projects derived from this version
list IntVersion.GetDerivedProjects()
RETURNS
list of derived projects
GetHistoricalProject
Returns historic project within version
DataObject IntVersion.GetHistoricalProject()
RETURNS
Returns the historic project object
Rollback
Roll backs the project to this version. No project have to be active. Furthermore no script from
the project of the version have to be running.
int IntVersion.Rollback()
RETURNS
0 on success
1 otherwise
579

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.52 ### IntViewbookmark
Overview
JumpTo
UpdateFromCurrentView
JumpTo
Opens the referenced diagram (if not already open) and sets the viewing area.
None IntViewbookmark.JumpTo()
UpdateFromCurrentView
Updates the bookmark’s diagram and view area from the current drawing window.
None IntViewbookmark.UpdateFromCurrentView()
### 5.6.53 ### PltAxis
Overview
DoAutoScale
SetFont
DoAutoScale
Adapts the axis range such that it includes the entire data range. Note: Only works if the plot
this axis belongs to is currently shown.
None PltAxis.DoAutoScale()
SetFont
Sets the font for this axis
None PltAxis.SetFont(str fontName,
int fontSize,
int fontStyle)
ARGUMENTS
fontName
Font name
fontSize Font size
fontStyle Font style
1 Bold
580

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
2 Italic
3 Bold and italic
4 Underline
### 5.6.54 ### PltBiasdiff
Overview
AddCurve
AddCurves
ClearCurves
AddCurve
Adds an element to the plot and optionally sets the drawing style.
None PltBiasdiff.AddCurve(DataObject element,
[int colour,]
[int lineStyle,]
[float lineWidth])
ARGUMENTS
element The protection device to be added.
colour (optional)
Encoded colour value to be used. See: Application.EncodeColour()
lineStyle (optional)
The line style to be used.
lineWidth (optional)
The line width to be used.
AddCurves
Adds elements to the plot.
None PltBiasdiff.AddCurves(list elements)
ARGUMENTS
elements The protection devices to be added.
ClearCurves
Removes all elements from the plot.
None PltBiasdiff.ClearCurves()
581

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.55 ### PltComplexdata
Overview
AddVector
ChangeColourPalette
ClearVectors
AddVector
Appends a vector to the plot.
None PltComplexdata.AddVector(DataObject element,
string complexVariable)
ARGUMENTS
element Element to display
complexVariable
Complex variable to display, e.g.: ’m:ur:bus1 + j * m:ui:bus1’
ChangeColourPalette
Colours the vectors according to the colour palette identified by the given name. Additionally,
the colour palette is set as the object’s default palette.
None PltComplexdata.ChangeColourPalette(str paletteName)
ARGUMENTS
paletteName
Name of the colour palette to apply
RETURNS
0 on success
1 on error
ClearVectors
Removes all vectors from the plot.
None PltComplexdata.ClearVectors()
582

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.56 ### PltDataseries
Overview
AddCurve
AddXYCurve
ChangeColourPalette
ClearCurves
GetDataSource
GetIntCalcres
RemoveCurve
AddCurve
Appends a curve to the plot.
None PltDataseries.AddCurve(DataObject element,
str varname,
[DataObject datasource]
)
ARGUMENTS
element Element to display
varname Name of the element variable to display
datasource (optional)
Data source to assign to the curve (ElmRes or IntComtrade). If not specified, the
plot’s default result file will be used for the curve.
SEE ALSO
GrpPage.GetOrInsertPlot()
AddXYCurve
Appends a curve to a XY plot.
None PltDataseries.AddXYCurve(DataObject elementX,
str varnameX,
DataObject elementY,
str varnameY,
[DataObject datasource]
)
ARGUMENTS
elementX Element to display on x-axis
varnameX
Name of the element variable to display on x-axis
elementY Element to display on y-axis
varnameY
Name of the element variable to display on y-axis
583

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
datasource (optional)
Data source to assign to the curve (ElmRes or IntComtrade). If not specified, the
plot’s default result file will be used for the curve.
ChangeColourPalette
Colours the curves according to the colour palette identified by the given name. Additionally,
the colour palette is set as the dataseries’ default palette.
None PltDataseries.ChangeColourPalette(str paletteName)
ARGUMENTS
paletteName
Name of the colour palette to apply
RETURNS
0 on success
1 on error
ClearCurves
Removes all curves from the plot.
None PltDataseries.ClearCurves()
GetDataSource
Returns the data source that is used for the curve with given index.
DataObject PltDataseries.GetDataSource(int curveIndex)
ARGUMENTS
int curveIndex
curve index in table, must be ≥ 0
RETURNS
DataObject Data source
None No data source found
GetIntCalcres
Gets all user Calculated Result objects (IntCalcres) stored inside the data series.
list PltDataseries.GetIntCalcres()
RETURNS
All Calculated Result objects (IntCalcres) stored inside the data series.
584

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RemoveCurve
Removes a single curve from the plot.
None PltDataseries.RemoveCurve(int curveIndex)
ARGUMENTS
int curveIndex
curve index in table, must be ≥ 0
### 5.6.57 ### PltImpedancerx
Overview
AddRelayCurve
AddRelayCurves
ClearRelayCurves
AddRelayCurve
Adds a relay to the plot and optionally sets the drawing style.
None PltImpedancerx.AddRelayCurve(DataObject element,
[int colour,]
[int lineStyle,]
[float lineWidth])
ARGUMENTS
element The relay to be added.
colour (optional)
Encoded colour value to be used. See: Application.EncodeColour()
lineStyle (optional)
The line style to be used.
lineWidth (optional)
The line width to be used.
AddRelayCurves
Adds relays to the plot.
None PltImpedancerx.AddRelayCurves(list elements)
ARGUMENTS
elements The relays to be added.
585

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ClearRelayCurves
Removes all relays from the plot.
None PltImpedancerx.ClearRelayCurves()
### 5.6.58 ### PltLegend
Overview
SetFont
SetFont
Sets the font for this axis
None PltAxis.SetFont(str fontName,
int fontSize,
int fontStyle)
ARGUMENTS
fontName
Font name
fontSize Font size
fontStyle Font style
1 Bold
2 Italic
3 Bold and italic
4 Underline
### 5.6.59 ### PltLinebarplot
Overview
ChangeStyle
DoAutoScale
DoAutoScaleX
DoAutoScaleY
GetAxisX
GetAxisY
GetDataSeries
GetDataSource
GetLegend
GetTitleObject
SetAutoScaleModeX
SetAutoScaleModeY
SetAxisSharingLevelX
SetAxisSharingLevelY
586

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetScaleTypeX
SetScaleTypeY
SetScaleX
SetScaleY
ChangeStyle
Applies the plot style identified by the given name to this plot.
None PltLinebarplot.ChangeStyle(str styleName)
ARGUMENTS
styleName
Name of the style template to apply
RETURNS
0 on success
1 on error
DoAutoScale
Adapts the plot’s axes ranges such that they show the entire data range.
None PltLinebarplot.DoAutoScale([int axisDimension])
ARGUMENTS
axisDimension (optional)
Limits auto-scaling to one dimension. Possible values:
0 scale only x-axes
1 scale only y-axes
DoAutoScaleX
Adapts the plot’s x-axes ranges such that they show the entire data range.
None PltLinebarplot.DoAutoScaleX()
DoAutoScaleY
Adapts the plot’s y-axes ranges such that they show the entire data range.
None PltLinebarplot.DoAutoScaleY()
GetAxisX
Returns one of the plot’s x-axes.
DataObject PltLinebarplot.GetAxisX([int axisIndex])
587

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
axisIndex=0 (optional)
Determines which x-axis should be returned:
0 main x-axis
1 second x-axis (will be created if not yet present)
RETURNS
PltAxis object
GetAxisY
Returns one of the plot’s y-axes.
DataObject PltLinebarplot.GetAxisY([int axisIndex])
ARGUMENTS
axisIndex=0 (optional)
Determines which y-axis should be returned:
0 main y-axis
1 second y-axis (will be created if not yet present)
RETURNS
PltAxis object
GetDataSeries
Returns the plot’s data series object (PltDataseries).
DataObject PltLinebarplot.GetDataSeries()
RETURNS
Data series object (PltDataseries)
GetDataSource
Returns the plot’s data source object.
DataObject PltLinebarplot.GetDataSource()
RETURNS
Data source object. Object type depends on type of the plot:
PltDataseries Curve plot
PltEigenvalues Eigenvalue plot
PltEigenmode Mode bar plot
PltOvercurrent Time-overcurrent plot
PltBiasdiff Biased current differential plot
588

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetLegend
Returns the plot’s legend object (PltLegend).
DataObject PltLinebarplot.GetLegend()
RETURNS
Legend object (PltLegend)
GetTitleObject
Returns the plot’s title object (PltTitle).
DataObject PltLinebarplot.GetTitleObject()
RETURNS
Title object (PltTitle)
SetAutoScaleModeX
Defines whether the plot should automatically adapt its main x-axis range on data changes.
None PltLinebarplot.SetAutoScaleModeX(int mode)
ARGUMENTS
mode Possible values:
0 off (do not react to data changes)
1 adapt scale after calculation has finished
2 adapt scale during live plotting
SetAutoScaleModeY
Defines whether the plot should automatically adapt its main y-axis range on data changes.
None PltLinebarplot.SetAutoScaleModeY(int mode)
ARGUMENTS
mode Possible values:
0 off (do not react to data changes)
1 adapt scale after calculation has finished
2 adapt scale during live plotting
SetAxisSharingLevelX
Defines whether the plot has its own x-axis or should share its x-axis across the page or the
entire desktop.
None PltLinebarplot.SetAxisSharingLevelX(int level)
589

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
level Possible values:
0 local (do not share x-axis)
1 use x-axis from page
2 use x-axis from desktop
SetAxisSharingLevelY
Defines whether the plot has its own y-axis or should share its y-axis across the page or the
entire desktop.
None PltLinebarplot.SetAxisSharingLevelY(int level)
ARGUMENTS
level Possible values:
0 local (do not share y-axis)
1 use y-axis from page
2 use y-axis from desktop
SetScaleTypeX
Sets the scale type of the plot’s main x-axis.
None PltLinebarplot.SetScaleTypeX(int scaleType)
ARGUMENTS
scaleType
Possible values:
0 linear
1 logarithmic
SetScaleTypeY
Set the scale type of the plot’s main y-axis.
None PltLinebarplot.SetScaleTypeY(int scaleType)
ARGUMENTS
scaleType
Possible values:
0 linear
1 logarithmic
2 dB
590

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetScaleX
Sets the scale of the plot’s main x-axis.
None PltLinebarplot.SetScaleX(float min,
float max
)
ARGUMENTS
min Minimum of x-scale.
max Maximum of x-scale.
SetScaleY
Sets the scale of the plot’s main y-axis.
None PltLinebarplot.SetScaleY(float min,
float max
)
ARGUMENTS
min Minimum of y-scale.
max Maximum of y-scale.
### 5.6.60 ### PltNetgraphic
Overview
ChangeStyle
ChangeStyle
Applies the plot style identified by the given name to this plot.
None PltNetgraphic.ChangeStyle(str styleName)
ARGUMENTS
styleName
Name of the style template to apply
RETURNS
0 on success
1 on error
591

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.61 ### PltOvercurrent
Overview
AddCurve
AddCurves
ClearCurves
IsSubCurveVisible
SetSubCurveVisible
AddCurve
Adds an element to the plot and optionally sets the drawing style.
None PltOvercurrent.AddCurve(DataObject element,
[int colour,]
[int lineStyle,]
[float lineWidth])
ARGUMENTS
element The protection device or net element to be added.
colour (optional)
Encoded colour value to be used. See: Application.EncodeColour()
lineStyle (optional)
The line style to be used.
lineWidth (optional)
The line width to be used.
AddCurves
Adds elements to the plot.
None PltOvercurrent.AddCurves(list elements)
ARGUMENTS
elements The protection devices or net elements to be added.
ClearCurves
Removes all elements from the plot.
None PltOvercurrent.ClearCurves()
IsSubCurveVisible
Returns whether a sub curve of a curve is shown.
int Application.IsSubCurveVisible(int curveIndex, int subCurveType)
592

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
curveIndex
Index of the curve to query
subCurveType
Sub curve to query. See: SetSubCurveVisible.
RETURNS
0 Sub curve is not shown.
1 Sub curve is shown.
SetSubCurveVisible
Sets the visibility of a sub curve for one or all curves in the plot.
None Application.SetSubCurveVisible(int curveIndex, int subCurveType, int visible)
ARGUMENTS
curveIndex
Index of the curve to modify. Use -1 for modifying all curves.
subCurveType
Sub curve to modify:
-1 All sub curves
1 Transformer nominal current
2 Transformer inrush current
3 Transformer cold load curve
4 Transformer damage curve (IEC)
5 Transformer damage curve (Ansi)
10 Line/cable nominal current
11 Line/cable inrush current
12 Line/cable overload curve
15 Motor damage curve
16 Motor inrush current
visible 0 Do not show sub curve.
1 Show sub curve.
### 5.6.62 ### PltPowerpq
Overview
AddRelayCurve
AddRelayCurves
ClearRelayCurves
593

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
AddRelayCurve
Adds a relay to the plot and optionally sets the drawing style.
None PltPowerpq.AddRelayCurve(DataObject element,
[int colour,]
[int lineStyle,]
[int lineWidth])
ARGUMENTS
element The relay to be added.
colour (optional)
Encoded colour value to be used. See: Application.EncodeColour()
lineStyle (optional)
The line style to be used.
lineWidth (optional)
The line width to be used.
AddRelayCurves
Adds relays to the plot.
None PltPowerpq.AddRelayCurves(list elements)
ARGUMENTS
elements The relays to be added.
ClearRelayCurves
Removes all relays from the plot.
None PltPowerpq.ClearRelayCurves()
### 5.6.63 ### PltTitle
Overview
SetFont
SetFont
Sets the font for this axis
None PltAxis.SetFont(str fontName,
int fontSize,
int fontStyle)
594

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
fontName
Font name
fontSize Font size
fontStyle Font style
1 Bold
2 Italic
3 Bold and italic
4 Underline
### 5.6.64 ### PltVectorplot
Overview
ChangeStyle
DoAutoScale
GetAxisX
GetAxisY
GetComplexData
GetLegend
GetTitleObject
SetAutoScaleModeX
SetAutoScaleModeY
SetScaleX
SetScaleY
ChangeStyle
Applies the plot style identified by the given name to this plot.
None PltVectorplot.ChangeStyle(str styleName)
ARGUMENTS
styleName
Name of the style template to apply
RETURNS
0 on success
1 on error
DoAutoScale
Adapts the plot’s axes ranges such that they show the entire data range.
None PltVectorplot.DoAutoScale()
595

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetAxisX
Returns the plot’s x-axis.
DataObject PltVectorplot.GetAxisX()
RETURNS
PltAxis object
GetAxisY
Returns the plot’s y-aies.
DataObject PltVectorplot.GetAxisY()
RETURNS
PltAxis object
GetComplexData
Returns the plot’s complex data definition object (PltComplexdata).
DataObject PltVectorplot.GetComplexData()
RETURNS
Complex data definition object (PltComplexdata)
GetLegend
Returns the plot’s legend object (PltLegend).
DataObject PltVectorplot.GetLegend()
RETURNS
Legend object (PltLegend)
GetTitleObject
Returns the plot’s title object (PltTitle).
DataObject PltVectorplot.GetTitleObject()
RETURNS
Title object (PltTitle)
SetAutoScaleModeX
Defines whether the plot should automatically adapt its main x-axis range on data changes.
None PltVectorplot.SetAutoScaleModeX(int mode)
596

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
mode Possible values:
0 off (do not react to data changes)
1 adapt scale after calculation has finished
SetAutoScaleModeY
Defines whether the plot should automatically adapt its main y-axis range on data changes.
None PltVectorplot.SetAutoScaleModeY(int mode)
ARGUMENTS
mode Possible values:
0 off (do not react to data changes)
1 adapt scale after calculation has finished
SetScaleX
Sets the scale of the plot’s x-axis.
None PltVectorplot.SetScaleX(float min,
float max
)
ARGUMENTS
min Minimum of x-scale.
max Maximum of x-scale.
SetScaleY
Sets the scale of the plot’s y-axis.
None PltVectorplot.SetScaleY(float min,
float max
)
ARGUMENTS
min Minimum of y-scale.
max Maximum of y-scale.
597

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.65 ### RelChar
Overview
SetCurve
SetCurve
Assign a tripping curve by name. The curve must be defined in the associated type object.
int RelChar.SetCurve(str name)
ARGUMENTS
name Name of the curve to assign (may contain wildcards).
RETURNS
0 The curve was found and assigned.
1 No curve with the given name is defined or multiple curves matched the name.
### 5.6.66 ### RelFuse
Overview
GetOperatedSwitches
GetOperatedSwitches
Returns the switch operated by the fuse. Explicitly modelled fuses will return themselves.
list RelFuse.GetOperatedSwitches()
RETURNS
Switches operated by this fuse.
SEE ALSO
ElmRelay.GetOperatedSwitches(),
RelLogic.GetOperatedSwitches(),
RelLogdip.GetOperatedSwitches()
598

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.67 ### RelLogdip
Overview
GetOperatedSwitches
GetOperatedSwitches
Returns the operated switches if the unit is a tripping logic, including the automaticly determined
switches.
list RelLogdip.GetOperatedSwitches()
RETURNS
Switches operated by this logic unit.
SEE ALSO
ElmRelay.GetOperatedSwitches(),
RelLogic.GetOperatedSwitches(),
RelFuse.GetOperatedSwitches()
### 5.6.68 ### RelLogic
Overview
GetOperatedSwitches
GetOperatedSwitches
Returns the operated switches if the unit is a tripping logic, including the automaticly determined
switches.
list RelLogic.GetOperatedSwitches()
RETURNS
Switches operated by this logic unit.
SEE ALSO
ElmRelay.GetOperatedSwitches(),
RelLogdip.GetOperatedSwitches(),
RelFuse.GetOperatedSwitches()
599

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.69 ### RelToc
Overview
SetCurve
SetCurve
Assign a tripping curve by name. The curve must be defined in the associated type object.
int RelToc.SetCurve(str name)
ARGUMENTS
name Name of the curve to assign (may contain wildcards).
RETURNS
0 The curve was found and assigned.
1 No curve with the given name is defined or multiple curves matched the name.
### 5.6.70 ### RelZpol
Overview
AssumeCompensationFactor
AssumeReRl
AssumeXeXl
AssumeCompensationFactor
Triggers a calculation of the complex compensation factor and stores the result.
int RelZpol.AssumeCompensationFactor()
RETURNS
0 The compensation factor was successfully calculated.
1 An error occurred (e.g. conencted branch was not found).
AssumeReRl
Triggers a calculation of the real part of the decoupled compensation factor and stores the
result.
int RelZpol.AssumeReRl()
600

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 The compensation factor was successfully calculated.
1 An error occurred (e.g. conencted branch was not found).
AssumeXeXl
Triggers a calculation of the imaginary part of the decoupled compensation factor and stores
the result.
int RelZpol.AssumeXeXl()
RETURNS
0 The compensation factor was successfully calculated.
1 An error occurred (e.g. conencted branch was not found).
### 5.6.71 ### ScnFreq
Overview
GetLimit
GetNumberOfViolations
GetValue
GetVariable
GetViolatedElement
GetViolationTime
GetLimit
Returns the limit value (in p.u.) of the i
th 
violation, given by vIdx.
float ScnFreq.GetLimit(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The limit value (in p.u.) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
GetNumberOfViolations
Returns the number of violations.
int ScnFreq.GetNumberOfViolations()
RETURNS
The number of violations.
601

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetValue
Returns the i
th 
value (in p.u.), given by vIdx, which causes the violation.
float ScnFreq.GetValue(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The i
th 
value (in p.u.), given by vIdx, which causes the violation. If vIdx is negative, zero or
greater than the number of violations, then the function returns ’nan’.
GetVariable
Returns the name of the variable of the i
th 
violation, given by vIdx.
str ScnFreq.GetVariable(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The name of the variable of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns "NoVariable".
GetViolatedElement
Returns the element of the i
th 
violation, given by vIdx.
DataObject ScnFreq.GetViolatedElement(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The element of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns None.
GetViolationTime
Returns the time (in seconds) of the i
th 
violation, given by vIdx.
float ScnFreq.GetViolationTime(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The time (in seconds) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
602

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.72 ### ScnFrt
Overview
GetLimit
GetNumberOfViolations
GetValue
GetVariable
GetViolatedElement
GetViolationTime
GetLimit
Returns the limit value of the i
th 
violation, given by vIdx.
float ScnFrt.GetLimit(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The limit value of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns ’nan’.
GetNumberOfViolations
Returns the number of violations.
int ScnFrt.GetNumberOfViolations()
RETURNS
The number of violations.
GetValue
Returns the i
th 
value, given by vIdx, which causes the violation.
float ScnFrt.GetValue(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The i
th 
value, given by vIdx, which causes the violation. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
GetVariable
Returns the name of the variable of the i
th 
violation, given by vIdx.
str ScnFrt.GetVariable(int vIdx)
603

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
vIdx vIdx > 0
RETURNS
The name of the variable of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns "NoVariable".
GetViolatedElement
Returns the element of the i
th 
violation, given by vIdx.
DataObject ScnFrt.GetViolatedElement(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The element of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns None.
GetViolationTime
Returns the time (in seconds) of the i
th 
violation, given by vIdx.
float ScnFrt.GetViolationTime(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The time (in seconds) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
### 5.6.73 ### ScnSpeed
Overview
GetLimit
GetNumberOfViolations
GetValue
GetVariable
GetViolatedElement
GetViolationTime
GetLimit
Returns the limit value (in p.u.) of the i
th 
violation, given by vIdx.
float ScnSpeed.GetLimit(int vIdx)
604

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
ARGUMENTS
vIdx vIdx > 0
RETURNS
The limit value (in p.u.) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
GetNumberOfViolations
Returns the number of violations.
int ScnSpeed.GetNumberOfViolations()
RETURNS
The number of violations.
GetValue
Returns the i
th 
value (in p.u.), given by vIdx, which causes the violation.
float ScnSpeed.GetValue(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The i
th 
value (in p.u.), given by vIdx, which causes the violation. If vIdx is negative, zero or
greater than the number of violations, then the function returns ’nan’.
GetVariable
Returns the name of the variable of the i
th 
violation, given by vIdx.
str ScnSpeed.GetVariable(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The name of the variable of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns "NoVariable".
GetViolatedElement
Returns the element of the i
th 
violation, given by vIdx.
DataObject ScnSpeed.GetViolatedElement(int vIdx)
ARGUMENTS
vIdx vIdx > 0
605

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
The element of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns None.
GetViolationTime
Returns the time (in seconds) of the i
th 
violation, given by vIdx.
float ScnSpeed.GetViolationTime(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The time (in seconds) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
### 5.6.74 ### ScnSync
Overview
GetLimit
GetNumberOfViolations
GetValue
GetVariable
GetViolatedElement
GetViolationTime
GetLimit
Returns the limit value of the i
th 
violation, given by vIdx.
float ScnSync.GetLimit(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The limit value of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns ’nan’.
GetNumberOfViolations
Returns the number of violations.
int ScnSync.GetNumberOfViolations()
606

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
The number of violations.
GetValue
Returns the i
th 
value, given by vIdx, which causes the violation.
float ScnSync.GetValue(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The i
th 
value, given by vIdx, which causes the violation. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
GetVariable
Returns the name of the variable of the i
th 
violation, given by vIdx.
str ScnSync.GetVariable(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The name of the variable of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns "NoVariable".
GetViolatedElement
Returns the element of the i
th 
violation, given by vIdx.
DataObject ScnSync.GetViolatedElement(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The element of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns None.
GetViolationTime
Returns the time (in seconds) of the i
th 
violation, given by vIdx.
float ScnSync.GetViolationTime(int vIdx)
ARGUMENTS
vIdx vIdx > 0
607

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
The time (in seconds) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
### 5.6.75 ### ScnVar
Overview
GetLimit
GetNumberOfViolations
GetValue
GetVariable
GetViolatedElement
GetViolationTime
GetLimit
Returns the limit value of the i
th 
violation, given by vIdx.
float ScnVar.GetLimit(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The limit value of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns ’nan’.
GetNumberOfViolations
Returns the number of violations.
int ScnVar.GetNumberOfViolations()
RETURNS
The number of violations.
GetValue
Returns the i
th 
value, given by vIdx, which causes the violation.
float ScnVar.GetValue(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The i
th 
value, given by vIdx, which causes the violation. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
608

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetVariable
Returns the name of the variable of the i
th 
violation, given by vIdx.
str ScnVar.GetVariable(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The name of the variable of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns "NoVariable".
GetViolatedElement
Returns the element of the i
th 
violation, given by vIdx.
DataObject ScnVar.GetViolatedElement(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The element of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns None.
GetViolationTime
Returns the time (in seconds) of the i
th 
violation, given by vIdx.
float ScnVar.GetViolationTime(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The time (in seconds) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
### 5.6.76 ### ScnVolt
Overview
GetLimit
GetNumberOfViolations
GetValue
GetVariable
GetViolatedElement
GetViolationTime
609

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetLimit
Returns the limit value (in p.u.) of the i
th 
violation, given by vIdx.
float ScnVolt.GetLimit(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The limit value (in p.u.) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
GetNumberOfViolations
Returns the number of violations.
int ScnVolt.GetNumberOfViolations()
RETURNS
The number of violations.
GetValue
Returns the i
th 
value (in p.u.), given by vIdx, which causes the violation.
float ScnVolt.GetValue(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The i
th 
value (in p.u.), given by vIdx, which causes the violation. If vIdx is negative, zero or
greater than the number of violations, then the function returns ’nan’.
GetVariable
Returns the name of the variable of the i
th 
violation, given by vIdx.
str ScnVolt.GetVariable(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The name of the variable of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns "NoVariable".
610

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
GetViolatedElement
Returns the element of the i
th 
violation, given by vIdx.
DataObject ScnVolt.GetViolatedElement(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The element of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater than the
number of violations, then the function returns None.
GetViolationTime
Returns the time (in seconds) of the i
th 
violation, given by vIdx.
float ScnVolt.GetViolationTime(int vIdx)
ARGUMENTS
vIdx vIdx > 0
RETURNS
The time (in seconds) of the i
th 
violation, given by vIdx. If vIdx is negative, zero or greater
than the number of violations, then the function returns ’nan’.
### 5.6.77 ### StoMaint
Overview
SetElms
SetElms
Sets the maintenance elements.
None StoMaint.SetElms(DataObject singleElement)
None StoMaint.SetElms(list multipleElements)
ARGUMENTS
singleElement
single Element for Maintenance
multipleElements
multiple Elements for Maintenance
611

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.78 ### TriCont
Overview
GetOrCreateTrigger
GetOrCreateTrigger
Creates a trigger object (SetTrigger) in the ’Triggers’ folder of the active study case or return the
already assigned one.
DataObject TriCont.GetOrCreateTrigger()
RETURNS
The actual trigger (SetTrigger) object
### 5.6.79 ### TriDisc
Overview
GetOrCreateTrigger
GetOrCreateTrigger
Creates a trigger object (SetTrigger) in the ’Triggers’ folder of the active study case or return the
already assigned one.
DataObject TriDisc.GetOrCreateTrigger()
RETURNS
The actual trigger (SetTrigger) object
### 5.6.80 ### TriFile
Overview
GetOrCreateTrigger
GetOrCreateTrigger
Creates a trigger object (SetTrigger) in the ’Triggers’ folder of the active study case or return the
already assigned one. If a time trigger is required, the function returns NULL. Use the study
time (SetTime) object from the study case instead.
DataObject TriFile.GetOrCreateTrigger()
612

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
The actual trigger (SetTrigger) object
### 5.6.81 ### TriVal
Overview
GetOrCreateTrigger
GetOrCreateTrigger
Creates a trigger object (SetTrigger) in the ’Triggers’ folder of the active study case or return the
already assigned one.
DataObject TriVal.GetOrCreateTrigger()
RETURNS
The actual trigger (SetTrigger) object
### 5.6.82 ### TypAsmo
Overview
CalcElParams
CalcElParams
Calculates the electrical parameters from the input data. Behaves as the calculate button on
the basic data page was pressed and the parameter estimation is executed. Shall be applied
only if the Input mode is set to ’Slip-Torque/Current Characteristic’ or ’Measurement curves’.
int TypAsmo.CalcElParams([float acceptSqError = 1.e-03],
[int solverType = 0],
[int useLinConst = 1],
[int considerEff = 1],
[float kx = 0.5],
[float kr = 1.])
ARGUMENTS
acceptSqError (optional)
If calculated squared error is bolow this value, calculation is successfull.
solverType (optional)
Solver used in the parameter estimation. Possible values are:
0 LBFGS (default).
1 Particle swarm optimisation.
2 Conjugate gradient descent.
3 Newton (old, deprecated).
613

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
useLinConst (optional)
0: Xs from type is used, 1: linear constraints used.
considerEff (optional)
If = 1, efficiency is considered in the estimation.
kx (optional)
value for kx (only if linear constraints selected).
kr (optional)
value for kr (only if linear constraints selected and efficiency not considered).
RETURNS
0 Calculation successfully (squared error less than acceptSqError).
1 Error.
### 5.6.83 ### TypCtcore
Overview
AddRatio
RemoveRatio
RemoveRatioByIndex
AddRatio
Adds the given ratio to the core. The ratio is added so that the sorting remains in ascending
order. The accuracy parameters will be copied from the previous row. If the new ratio is to be
the first ratio, the accuracy parameters will be copied from the next row instead.
int TypCtcore.AddRatio(float ratio)
ARGUMENTS
ratio New ratio to add.
RETURNS
0 New ratio was added.
1 An error occurred.
RemoveRatio
Removes the given ratio from the core. The last remaining ratio can never be removed.
int TypCtcore.RemoveRatio(float ratio)
ARGUMENTS
ratio Ratio to remove.
614

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 Ratio was removed.
1 An error occurred.
RemoveRatioByIndex
Removes the ratio with the given index from the core. The index is zero based. The last
remaining ratio can never be removed.
int TypCtcore.RemoveRatio(int index)
ARGUMENTS
index Index to remove.
RETURNS
0 Index was removed.
1 An error occurred.
### 5.6.84 ### TypLne
Overview
IsCable
IsCable
Checks if the line type is a cable type.
int TypLne.IsCable()
RETURNS
1 Type is a cable
0 Type is not a cable
### 5.6.85 ### TypMdl
Overview
Check
Compile
Pack
Check
Checks the model for errors e.g during parsing of interpreted model, during loading of compiled
model.
int TypMdl.Check()
615

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 TypMdl is OK.
1 Error during parsing of interpreted model.
2 Error during loading of compiled model.
Compile
Compile the model.
int TypMdl.Compile([const char* modelPath], [int overrideModel])
ARGUMENTS
modelPath (optional)
Full path to a location where the model should be stored. Leave empty to use
default.
overrideModel (optional)
The model will be overrided if already present at the selected location and if the
value is set to 1. (default = 0)
RETURNS
0 Compilation is Ok.
1 Compilation failled
Pack
Copies all used Modelica model types (i.e. referenced TypMdl) to a child folder ”Externals”.
int TypMdl.Pack[(int inclGlobalLib])
ARGUMENTS
inclGlobalLib (optional)
Include also objects from DIgSILENT Library (default = 1)
RETURNS
0 On success.
1 On error.
### 5.6.86 ### TypQdsl
Overview
Encrypt
IsEncrypted
ResetThirdPartyModule
SetThirdPartyModule
616

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Encrypt
Encrypts a type. An encrypted type can be used without password but decrypted only with
password. If no password is given a ’Choose Password’ dialog appears.
int TypQdsl.Encrypt([str password = ""],
[int removeObjectHistory = 1],
[int masterCode = 0])
ARGUMENTS
password (optional)
Password for decryption. If no password is given a ’Choose Password’ dialog
appears.
removeObjectHistory (optional)
Handling of unencrypted object history in database, e.g. used by project versions
or by undo:
0 Do not remove.
1 Do remove (default).
2 Show dialog and ask.
masterCode (optional)
Used for re-selling types. Third party licence codes already set in the type will be
overwritten by this value (default = 0).
RETURNS
0 On success.
1 On error.
SEE ALSO
TypQdsl.IsEncrypted()
IsEncrypted
Returns the encryption state of the type.
int TypQdsl.IsEncrypted()
RETURNS
1 Type is encrypted.
0 Type is not encrypted.
SEE ALSO
TypQdsl.Encrypt()
ResetThirdPartyModule
Resets the third party licence. Only possible for non-encrypted models. Requires masterkey
licence for third party module currently set.
int TypQdsl.ResetThirdPartyModule()
617

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
RETURNS
0 On success.
1 On error.
SetThirdPartyModule
Sets the third party licence to a specific value. Only possible for non-encrypted models with no
third party licence set so far. Requires masterkey licence for third party module to be set.
int TypQdsl.SetThirdPartyModule(str companyCode,
str moduleCode
)
ARGUMENTS
companyCode
D isplay name or numeric value of company code.
moduleCode
D isplay name or numeric value of third party module.
RETURNS
0 On success.
1 On error.
### 5.6.87 ### TypTr2
Overview
GetZeroSequenceHVLVT
GetZeroSequenceHVLVT
Returns the calculated star equivalent of the zero sequence impedances.
[int error,
float hvReal,
float hvImag,
float lvReal,
float lvImag,
float tReal ,
float tImag ] TypTr2.GetZeroSequenceHVLVT()
ARGUMENTS
hvReal (out)
Real part of the HV impedance in %.
hvImag (out)
Imaginary part of the HV impedance in %.
lvReal (out)
Real part of the LV impedance in %.
618

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
lvImag (out)
Imaginary part of the LV impedance in %.
tReal (out)
Real part of the tertiary (delta) impedance in %.
tImag (out)
Imaginary part of the tertiary (delta) impedance in %.
RETURNS
0 No error occurred.
1 An error occurred; the values are invalid.
### 5.6.88 ### VisPath
Overview
Clear
DoAutoScaleX
DoAutoScaleY
SetAdaptX
SetAdaptY
SetScaleX
SetScaleY
Clear
Removes all curves by clearing table named 'Variables' on page 'Curves'.
None VisPath.Clear()
DoAutoScaleX
Scales x-axis automatically.
int VisPath.DoAutoScaleX()
RETURNS
Always 0
DoAutoScaleY
Scales y-axis automatically.
int VisPath.DoAutoScaleY()
RETURNS
Always 0
619

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
SetAdaptX
Sets the Adapt Scale option of the x-scale.
None VisPath.SetAdaptX(int mode)
ARGUMENTS
mode Possible values:
0 off
1 on
SetAdaptY
Sets the Adapt Scale option of the x-scale.
None VisPath.SetAdaptY(int mode)
ARGUMENTS
mode Possible values:
0 off
1 on
SetScaleX
Sets x-axis scale.
None VisPath.SetScaleX(float min,
float max
)
ARGUMENTS
min Minimum of x-scale.
max Maximum of x-scale.
SetScaleY
Sets y-axis scale limits.
None VisPath.SetScaleY(float min,
float max,
[int log]
)
ARGUMENTS
min Minimum of y-scale.
max Maximum of y-scale.
log (optional)
Possible values:
620

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
0 linear
1 logarithmic
### 5.6.89 ### VisPcompdiffplt
Overview
AddRelay
AddRelays
CentreOrigin
Clear
DoAutoScaleX
DoAutoScaleY
AddRelay
Adds a relay to the plot and optionally sets the drawing style.
None VisPcompdiffplt.AddRelay(DataObject relay,
[float colour,]
[float style,]
[float width])
ARGUMENTS
relay The protection device to be added.
colour (optional)
The colour to be used.
style (optional)
The line style to be used.
width (optional)
The line width to be used.
AddRelays
Adds relays to the plot.
None VisPcompdiffplt.AddRelays(list relays)
ARGUMENTS
relays The protection devices (ElmRelay or RelFuse) to be added.
CentreOrigin
Centre the origin of the plot
None VisPcompdiffplt.CentreOrigin()
621

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
Clear
Removes all protection devices from the plot.
None VisPcompdiffplt.Clear()
DoAutoScaleX
Scales the x-axis of the plot automatically. The function works for local x-scales only. If the
x-scale is not local a warning is shown in the output window and 1 is returned by the function.
int VisPcompdiffplt.DoAutoScaleX()
RETURNS
0 Automatic scaling was executed.
1 An Error occurred.
DoAutoScaleY
Scales the y-axis of the plot automatically. The function works for local y-scales only. If the
x-scale is not local a warning is shown in the output window and 1 is returned by the function.
int VisPcompdiffplt.DoAutoScaleY()
RETURNS
0 Automatic scaling was executed.
1 An Error occurred.
### 5.6.90 ### VisPlottz
Overview
AddRelay
AddRelays
Clear
DoAutoScaleX
DoAutoScaleY
AddRelay
Adds a relay to the plot and optionally sets the drawing style.
None VisPlottz.AddRelay(DataObject relay,
[float colour,]
[float style,]
[float width])
ARGUMENTS
relay The protection device to be added.
colour (optional)
The colour to be used.
622

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
style (optional)
The line style to be used.
width (optional)
The line width to be used.
AddRelays
Adds relays to the plot.
None VisPlottz.AddRelays(list relays)
ARGUMENTS
relays The protection devices (ElmRelay or RelFuse) to be added.
Clear
Removes all protection devices from the plot.
None VisPlottz.Clear()
DoAutoScaleX
Scales the x-axis of the plot automatically. The function works for local x-scales only. If the
x-scale is not local a warning is shown in the output window and 1 is returned by the function.
int VisPlottz.DoAutoScaleX()
RETURNS
0 Automatic scaling was executed.
1 An Error occurred.
DoAutoScaleY
Scales the y-axis of the plot automatically. The function works for local y-scales only. If the
x-scale is not local a warning is shown in the output window and 1 is returned by the function.
int VisPlottz.DoAutoScaleY()
RETURNS
0 Automatic scaling was executed.
1 An Error occurred.
623

---

5.6. OTHERS CHAPTER 5. OBJECT METHODS
### 5.6.91 ### VisValue
Overview
SetUserDefined
SetUserDefined
Converts an auto-generated label (impedance marker, result legend) into a user-defined one.
None VisValue.SetUserDefined()
624

---

# Index
__version__
Module Functions, 2
Activate
ElmNet, 128
IntCase, 477
IntLibrary, 515
IntPrj, 528
IntScenario, 556
IntScensched, 560
IntScheme, 562
IntSscheduler, 564
IntSstage, 565
SetTabgroup, 432
ActivateProject
Application Methods, 6
AdaptWidth
IntGrflayer, 503
SetLevelvis, 420
AddAnnotationElement
IntGrflayer, 504
AddCalcRelevantCoincidenceDefinitions
SetLvscale, 423
AddCntcy
ComSimoutage, 375
AddConfiguration
SetDataext, 407
AddContingencies
ComSimoutage, 376
AddCopy
General Object Methods, 65
AddCubicle
ElmBoundary, 104
AddCurve
PltBiasdiff, 581
PltDataseries, 583
PltOvercurrent, 592
AddCurves
PltBiasdiff, 581
PltOvercurrent, 592
AddDouble
IntAddonvars, 471
AddDoubleMatrix
IntAddonvars, 472
AddDoubleVector
IntAddonvars, 472
AddEvent
IntRas, 543
AddInteger
IntAddonvars, 473
AddIntegerVector
IntAddonvars, 473
AddObject
IntAddonvars, 474
IntReport, 544
AddObjects
IntReport, 545
AddObjectVector
IntAddonvars, 474
AddPage
SetDesktop, 410
AddProjectToCombined
IntPrj, 529
AddProjectToRemoteDatabase
IntPrj, 529
AddRas
ComSimoutage, 376
AddRatio
TypCtcore, 614
AddRef
ComNmink, 351
IntDataset, 492
SetSelect, 429
AddRelay
VisPcompdiffplt, 621
VisPlottz, 622
AddRelayCurve
PltImpedancerx, 585
PltPowerpq, 594
AddRelayCurves
PltImpedancerx, 585
PltPowerpq, 594
AddRelays
VisPcompdiffplt, 621
VisPlottz, 623
AddString
IntAddonvars, 475
AddToUpdatePages
ComProtgraphic, 357
AddTrigger
625

---

INDEX INDEX
IntGate, 501
IntRas, 543
AddVar
IntMon, 522
AddVariable
ElmRes, 140
AddVars
ElmRes, 140
IntMon, 522
AddVector
PltComplexdata, 582
AddXYCurve
PltDataseries, 583
Align
IntGrflayer, 504
SetLevelvis, 420
All
IntDataset, 492
SetSelect, 430
AllAsm
SetSelect, 430
AllBars
SetSelect, 430
AllBreakers
SetPath, 424
SetSelect, 430
AllClosedBreakers
SetPath, 424
SetSelect, 430
AllElm
SetSelect, 430
AllLines
SetSelect, 431
AllLoads
SetSelect, 431
AllOpenBreakers
SetPath, 425
SetSelect, 431
AllProtectionDevices
SetPath, 425
AllSym
SetSelect, 431
AllTypLne
SetSelect, 431
AnalyseElmRes
ComRel3, 362
AppendCommand
ComTasks, 384
AppendMessage
ComCimtogrid, 292
ComGridtocim, 332
AppendStudyCase
ComTasks, 384
ComTececocmp, 391
Application Methods, 4
ActivateProject, 6
ClearRecycleBin, 6
CommitTransaction, 6
ConvertGeometryStringToMDL, 6
CreateFaultCase, 7
CreateProject, 7
DecodeColour, 8
DefineTransferAttributes, 8
DeleteUntouchedObjects, 9
EncodeColour, 9
ExecuteCmd, 9
GetActiveCalculationStr, 10
GetActiveNetworkVariations, 10
GetActiveProject, 10
GetActiveScenario, 10
GetActiveScenarioScheduler, 10
GetActiveStages, 11
GetActiveStudyCase, 11
GetAllUsers, 11
GetAttributeDescription, 11
GetAttributeUnit, 12
GetAvailableAttributes, 12
GetAvailableAttributesAsJson, 13
GetBorderCubicles, 17
GetBrowserSelection, 17
GetCalcRelevantObjects, 18
GetCalculationBalancedMode, 18
GetCalculationDescription, 19
GetCalculations, 19
GetCalculationsAsJson, 21
GetClassDescription, 22
GetClassId, 22
GetCurrentDiagram, 22
GetCurrentScript, 22
GetCurrentSelection, 23
GetCurrentUser, 23
GetCurrentZoomScaleLevel, 23
GetDataFolder, 23
GetDesktop, 24
GetDiagramSelection, 24
GetFlowOrientation, 24
GetFromStudyCase, 25
GetGlobalLibrary, 25
GetInterfaceVersion, 25
GetLanguage, 26
GetLocalLibrary, 26
GetMem, 26
GetObjectByDbObjectKey, 27
GetProjectFolder, 27
GetRecordingStage, 27
GetSettings, 28
GetSummaryGrid, 28
GetTouchedObjects, 28
GetTouchingExpansionStages, 29
GetTouchingStageObjects, 29
GetTouchingVariations, 29
GetUnitPrefixFactor, 30
626

---

INDEX INDEX
GetUserManager, 30
GetUserSettings, 30
Hide, 30
ImportDz, 31
ImportSnapshot, 31
IsAttributeModeInternal, 31
IsLdfValid, 32
IsNAN, 32
IsRmsValid, 32
IsScenarioAttribute, 32
IsShcValid, 33
IsSimValid, 33
IsWriteCacheEnabled, 33
LicenceHasModule, 33
LoadProfile, 35
MarkInGraphics, 35
MigrateAllProjects, 36
OutputFlexibleData, 36
PostCommand, 36
PrepForUntouchedDelete, 37
Rebuild, 37
ReloadProfile, 37
ResetCalculation, 37
ResGetData, 37
ResGetDescription, 38
ResGetFirstValidObject, 38
ResGetFirstValidObjectVariable, 38
ResGetFirstValidVariable, 38
ResGetIndex, 38
ResGetMax, 39
ResGetMin, 39
ResGetNextValidObject, 39
ResGetNextValidObjectVariable, 39
ResGetNextValidVariable, 39
ResGetObject, 39
ResGetUnit, 40
ResGetValueCount, 40
ResGetVariable, 40
ResGetVariableCount, 40
ResLoadData, 40
ResReleaseData, 40
ResSortToVariable, 40
SaveAsScenario, 41
SearchObjectByForeignKey, 41
SearchObjectsByCimId, 41
SelectToolbox, 42
SetAttributeInRootAndStageObjects, 42
SetAttributeModeInternal, 42
SetInterfaceVersion, 43
SetShowAllUsers, 43
SetWriteCacheEnabled, 44
Show, 44
SplitLine, 44
StatFileGetXrange, 45
StatFileResetXrange, 45
StatFileSetXrange, 45
WriteChangesToDb, 46
Apply
ElmBmu, 103
IntOutage, 525
IntScenario, 557
IntSubset, 568
ApplyAll
IntOutage, 525
ApplyAndResetRA
ElmSubstat, 156
ApplyChanges
IntSstage, 565
ApplyNetworkState
IntCase, 477
ApplySelective
IntScenario, 557
IntSubset, 568
ApplyStudyTime
IntCase, 477
Archive
IntPrj, 529
AreDistParamsPossible
ElmLne, 120
AssignCimRdfIds
ComGridtocim, 332
AssumeCompensationFactor
RelZpol, 600
AssumeReRl
RelZpol, 600
AssumeXeXl
RelZpol, 601
BeginDataExtensionModification
IntPrj, 529
BeginTabGroup
SetDesktop, 411
BlkDef, 445
CalculateCheckSum, 446
Check, 446
Compile, 446
Encrypt, 446
GetCheckSum, 446
Pack, 447
PackAsMacro, 447
ResetThirdPartyModule, 447
SetThirdPartyModule, 447
BlkSig, 448
GetFromSigName, 448
GetToSigName, 448
BlockSwitch
ComShctrace, 370
BuildNodeNames
ComUcteexp, 395
CalcAggrVarsInRadFeed
ElmFeeder, 111
627

---

INDEX INDEX
CalcCluster
SetCluster, 399
SetDistrstate, 419
CalcContributions
ComRelpost, 364
CalcDiscountedEstimatedPaybackPeriod
ComTececocmp, 392
CalcEfficiency
ElmAsm, 96
ElmGenstat, 115
ElmPvsys, 130
ElmSym, 161
ElmXnet, 195
CalcElParams
TypAsmo, 613
CalcEstimatedPaybackPeriod
ComTececocmp, 392
CalcInternalRateOfReturn
ComTececocmp, 393
CalcMaxHostedPower
ComHostcap, 337
CalcShiftedReversedBoundary
ElmBoundary, 104
CalculateCheckSum
BlkDef, 446
CalculateInterchangeTo
ElmArea, 94
ElmNet, 128
ElmZone, 197
CalculateMaxFaultCurrents
ElmRelay, 134
CalculateVoltageLevel
ElmArea, 94
ElmNet, 129
ElmZone, 197
CalculateVoltInterVolt
ElmArea, 94
ElmNet, 129
ElmZone, 198
CanAddProjectToRemoteDatabase
IntPrj, 530
CanSubscribeProjectReadOnly
IntPrj, 530
CanSubscribeProjectReadWrite
IntPrj, 530
CentreOrigin
VisPcompdiffplt, 621
ChangeColourPalette
PltComplexdata, 582
PltDataseries, 584
ChangeFont
IntGrflayer, 505
SetLevelvis, 421
ChangeLayer
IntGrflayer, 505
SetLevelvis, 421
ChangeRefPoints
IntGrflayer, 506
SetLevelvis, 421
ChangeStyle
GrpPage, 466
PltLinebarplot, 587
PltNetgraphic, 591
PltVectorplot, 595
ChangeWidthVisibilityAndColour
IntGrflayer, 506
SetLevelvis, 422
ChaVecfile, 448
Update, 448
Check
BlkDef, 446
ComAuditlog, 287
ElmMdl, 126
IntOutage, 525
SetScenario, 428
SetTboxconfig, 438
TypMdl, 615
CheckAll
IntOutage, 526
CheckAnnotationString
IntGrflayer, 507
CheckAssignments
ComMerge, 344
CheckBbPath
ElmBbone, 101
CheckConsistency
IntNndata, 524
IntNnet, 524
CheckControllers
ComLdf, 340
CheckRanges
ElmRelay, 134
CheckSyntax
ComDpl, 325
CheckUrl
IntExtaccess, 500
CimArchive, 449
ConvertToBusBranch, 449
CimModel, 450
DeleteParameterAtIndex, 450
GetAttributeEnumerationType, 450
GetModelsReferencingThis, 451
GetParameterCount, 451
GetParameterNamespace, 451
GetParameterValue, 452
HasParameter, 452
RemoveParameter, 453
SetAssociationValue, 454
SetAttributeEnumeration, 455
SetAttributeValue, 455, 456
CimObject, 457
DeleteParameterAtIndex, 457
628

---

INDEX INDEX
GetAttributeEnumerationType, 458
GetObjectsReferencingThis, 458
GetObjectsWithSameId, 458
GetParameterCount, 459
GetParameterNamespace, 459
GetParameterValue, 460
GetPfObjects, 460
HasParameter, 461
RemoveParameter, 461
SetAssociationValue, 462
SetAttributeEnumeration, 463, 464
SetAttributeValue, 464, 465
Clear
ComNmink, 351
ElmBoundary, 105
ElmRes, 140
IntDataset, 492
IntDplmap, 494
IntDplvec, 497
IntSubset, 569
Output Window Methods, 62
SetSelect, 432
VisPath, 619
VisPcompdiffplt, 622
VisPlottz, 623
ClearCont
ComSimoutage, 376
ClearCurves
PltBiasdiff, 581
PltDataseries, 584
PltOvercurrent, 592
ClearData
IntGrfgroup, 502
IntGrflayer, 507
ClearOutputWindow
Output Window Functions, 60
ClearRecycleBin
Application Methods, 6
ClearRelayCurves
PltImpedancerx, 586
PltPowerpq, 594
ClearUpdatePages
ComProtgraphic, 357
ClearVars
IntMon, 523
ClearVectors
PltComplexdata, 582
Close
ElmCoup, 108
ElmGndswt, 118
ElmRes, 144
IntGrfnet, 512
SetDeskpage, 409
SetDesktop, 411
SetTabgroup, 433
SetVipage, 441
StaSwitch, 271
CloseAllTemporaryTabs
SetDesktop, 411
CloseTab
SetTabgroup, 433
CloseTableReports
Dialogue Boxes Functions, 48
ColLbl
IntMat, 516
ComAddlabel, 273
Execute, 273
ComAddon, 273
CreateModule, 274
DefineDouble, 274
DefineDoubleMatrix, 275
DefineDoublePerConnection, 275
DefineDoubleVector, 276
DefineDoubleVectorPerConnection, 277
DefineInteger, 277
DefineIntegerPerConnection, 278
DefineIntegerVector, 279
DefineIntegerVectorPerConnection, 279
DefineObject, 280
DefineObjectPerConnection, 281
DefineObjectVector, 281
DefineObjectVectorPerConnection, 282
DefineString, 282
DefineStringPerConnection, 283
DeleteModule, 284
FinaliseModule, 284
GetActiveModule, 284
ModuleExists, 284
SetActiveModule, 285
ComAmpacity, 285
ExecuteAmpacityCalc, 285
ComArcreport, 285
GetLocationsToReport, 285
GetUnitFor, 286
GetValueFor, 286
IsDguv, 286
IsEpri, 287
ComAuditlog, 287
Check, 287
ComBoundary, 287
GetCreatedBoundaries, 287
ComCapo, 288
ConnectShuntToBus, 288
LossCostAtBusTech, 288
TotalLossCost, 289
ComCimdbexp, 289
Execute, 289
ComCimdbimp, 290
Execute, 290
ImportAndConvert, 291
ComCimtogrid, 292
AppendMessage, 292
629

---

INDEX INDEX
GetMessageDescription, 292
GetMessageObject, 293
GetMessageSeverity, 293
GetNumberOfMessages, 294
ComCimvalidate, 295
Execute, 295
GetClassType, 296
GetDescriptionText, 296
GetInputObject, 297
GetModel, 297
GetModelId, 297
GetNumberOfValidationMessages, 298
GetObject, 298
GetObjectId, 299
GetProfile, 299
GetSeverity, 300
GetType, 300
ComConreq, 300
Execute, 300
ComContingency, 301
ContinueTrace, 301
CreateRecoveryInformation, 301
GetGeneratorEvent, 302
GetInterruptedPowerAndCustomersForStage,
302
GetInterruptedPowerAndCustomersForTimeStep,
303
GetLoadEvent, 303
GetNumberOfGeneratorEventsForTimeStep,
304
GetNumberOfLoadEventsForTimeStep, 304
GetNumberOfSwitchEventsForTimeStep, 304
GetNumberOfTimeSteps, 305
GetObj, 305
GetSwitchEvent, 305
GetTimeOfStepInSeconds, 305
GetTotalInterruptedPower, 306
JumpToLastStep, 306
RemoveEvents, 306
StartTrace, 306
StopTrace, 307
ComCoordreport, 307
DevicesToReport, 308
HasResultsForDirectionalBackup, 308
HasResultsForFuse, 308
HasResultsForInstantaneous, 308
HasResultsForNonDirectionalBackup, 309
HasResultsForOverload, 309
HasResultsForOverreach, 309
HasResultsForShortCircuit, 310
HasResultsForZone, 310
MaxZoneNumberFor, 311
ResultForDirectionalBackupVariable, 311
ResultForFuseVariable, 311
ResultForInstantaneousVariable, 312
ResultForMaxCurrent, 313
ResultForNonDirectionalBackupVariable, 313
ResultForOverloadVariable, 314
ResultForOverreachVariable, 315
ResultForShortCircuitVariable, 315
ResultForZoneVariable, 316
TopologyForDirectionalBackupVariable, 317
TopologyForFuseVariable, 317
TopologyForInstantaneousVariable, 318
TopologyForMaxCurrent, 318
TopologyForNonDirectionalBackupVariable,
318
TopologyForOverloadVariable, 319
TopologyForOverreachVariable, 319
TopologyForShortCircuitVariable, 320
TopologyForZoneVariable, 320
TransferDirectionalBackupResultsTo, 321
TransferNonDirectionalBackupResultsTo, 321
TransferOverreachResultsTo, 322
TransferResultsTo, 323
TransferZoneResultsTo, 323
ComCosim, 324
PartitionNetwork, 324
ComDllmanager, 324
Report, 324
ComDpl, 325
CheckSyntax, 325
Encrypt, 325
Execute, 326
GetExternalObject, 326
GetInputParameterDouble, 327
GetInputParameterInt, 327
GetInputParameterString, 328
IsEncrypted, 328
ResetThirdPartyModule, 328
SetExternalObject, 328
SetInputParameterDouble, 329
SetInputParameterInt, 329
SetInputParameterString, 330
SetThirdPartyModule, 330
ComFlickermeter, 331
Execute, 331
ComGenrelinc, 331
GetCurrentIteration, 331
GetMaxNumIterations, 331
ComGridtocim, 332
AppendMessage, 332
AssignCimRdfIds, 332
ConvertAndExport, 333
GetMessageDescription, 334
GetMessageObject, 334
GetMessageSeverity, 335
GetNumberOfMessages, 335
SetAuthorityUri, 335
SetBoundaries, 336
SetGridsToExport, 336
ComHostcap, 337
630

---

INDEX INDEX
CalcMaxHostedPower, 337
ComImport, 338
GetCreatedObjects, 338
GetModifiedObjects, 338
ComInc, 338
CompileDynamicModelTypes, 338
ZeroDerivative, 339
ComLdf, 340
CheckControllers, 340
DoNotResetCalc, 340
EstimateOutage, 340
Execute, 341
IsAC, 341
IsBalanced, 341
IsDC, 341
PrintCheckResults, 342
SetOldDistributeLoadMode, 342
ComLink, 342
LoadMicroSCADAFile, 342
ReceiveData, 343
SendData, 343
SentDataStatus, 343
SetOPCReceiveQuality, 343
SetSwitchShcEventMode, 344
Commands Methods, 272
Execute, 272
ComMerge, 344
CheckAssignments, 344
Compare, 345
CompareActive, 345
CompareRecording, 345
ExecuteRecording, 346
ExecuteWithActiveProject, 346
GetCorrespondingObject, 346
GetModification, 346
GetModificationResult, 347
GetModifiedObjects, 347
Merge, 348
PrintComparisonReport, 348
PrintModifications, 348
Reset, 349
SetAutoAssignmentForAll, 349
SetObjectsToCompare, 349
ShowBrowser, 349
WereModificationsFound, 349
CommitTransaction
Application Methods, 6
ComMot, 350
GetMotorConnections, 350
GetMotorSwitch, 350
GetMotorTerminal, 350
ComNmink, 351
AddRef, 351
Clear, 351
GenerateContingenciesForAnalysis, 351
GetAll, 351
ComOmr, 352
GetFeeders, 352
GetOMR, 352
GetRegionCount, 352
ComOpc, 353
GetCertificatePath, 353
ReceiveData, 353
SendData, 354
ComOutage, 354
ContinueTrace, 354
ExecuteTime, 354
GetObject, 355
RemoveEvents, 355
SetObjs, 355
StartTrace, 355
StopTrace, 356
Compare
ComMerge, 345
CompareActive
ComMerge, 345
CompareRecording
ComMerge, 345
ComPfdimport, 356
GetImportedObjects, 356
Compile
BlkDef, 446
TypMdl, 616
CompileDynamicModelTypes
ComInc, 338
ComPrjconnector, 356
GetSuccesfullyConnectedItems, 357
GetUnsuccesfullyConnectedItems, 357
ComProtgraphic, 357
AddToUpdatePages, 357
ClearUpdatePages, 357
ComPvcurves, 357
FindCriticalBus, 357
ComPython, 358
GetExternalObject, 358
GetInputParameterDouble, 358
GetInputParameterInt, 359
GetInputParameterString, 359
SetExternalObject, 359
SetInputParameterDouble, 360
SetInputParameterInt, 360
SetInputParameterString, 361
ComRed, 361
LdfEquivalentVerification, 361
ReductionInMemory, 362
ResetReductionInMemory, 362
SimEquivalentVerification, 362
ComRel3, 362
AnalyseElmRes, 362
ExeEvt, 363
OvlAlleviate, 363
RemoveEvents, 363
631

---

INDEX INDEX
RemoveOutages, 363
ValidateConstraints, 364
ComRelpost, 364
CalcContributions, 364
GetContributionOfComponent, 364
ComRelreport, 365
GetContingencies, 365
GetContributionOfComponent, 365
ComReltabreport, 365
GetContingencies, 366
GetContributionOfComponent, 366
ComReport, 366
ExecuteWithCustomSelection, 366
SetParameter, 367
ComRes, 367
ExportFullRange, 367
FileNmResNm, 367
ComShc, 368
ExecuteRXSweep, 368
GetFaultType, 368
GetOverLoadedBranches, 369
GetOverLoadedBuses, 369
ComShctrace, 370
BlockSwitch, 370
ExecuteAllSteps, 370
ExecuteInitialStep, 370
ExecuteNextStep, 371
GetBlockedSwitches, 371
GetCurrentTimeStep, 371
GetDeviceSwitches, 371
GetDeviceTime, 372
GetNonStartedDevices, 372
GetStartedDevices, 372
GetSwitchTime, 372
GetTrippedDevices, 372
NextStepAvailable, 373
ComSim, 373
GetSimulationTime, 373
GetTotalWarnA, 373
GetTotalWarnB, 373
GetTotalWarnC, 374
GetViolatedScanModules, 374
LoadSimulationState, 374
LoadSnapshot, 374
SaveSimulationState, 374
SaveSnapshot, 374
ComSimoutage, 375
AddCntcy, 375
AddContingencies, 376
AddRas, 376
ClearCont, 376
CreateFaultCase, 376
Execute, 377
ExecuteAndCheck, 377
GetNTopLoadedElms, 378
MarkRegions, 379
RemoveAllRas, 379
RemoveContingencies, 379
RemoveRas, 379
Reset, 379
SetLimits, 380
Update, 380
ComStationware, 380
Connect, 380
Disconnect, 381
GetAuthenticationTicket, 381
IsConnected, 381
ComSvgexport, 381
SetFileName, 381
SetObject, 381
SetObjects, 382
ComSvgimport, 382
SetFileName, 382
SetObject, 382
ComTablereport, 382
ExportToExcel, 383
ExportToHTML, 383
ComTasks, 383
AppendCommand, 384
AppendStudyCase, 384
GetCommandsForStudyCase, 384
GetNumberOfCommandsForStudyCase, 385
GetNumberOfStudyCases, 385
GetStudyCases, 385
IsAdditionalResultsFlagSetForCommand, 386
IsCommandIgnored, 386
IsStudyCaseIgnored, 387
RemoveCmdsForStudyCaseRow, 387
RemoveCommand, 387
RemoveStudyCase, 388
RemoveStudyCases, 388
SetAdditionalResultsFlagForCommand, 389
SetIgnoreFlagForCommand, 389
SetIgnoreFlagForStudyCase, 390
SetResultsFolder, 390
ComTececo, 391
UpdateTablesByCalcPeriod, 391
ComTececocmp, 391
AppendStudyCase, 391
CalcDiscountedEstimatedPaybackPeriod, 392
CalcEstimatedPaybackPeriod, 392
CalcInternalRateOfReturn, 393
RemoveStudyCases, 393
ComTransfer, 393
GetTransferCalcData, 393
IsLastIterationFeasible, 394
ComUcte, 394
SetBatchMode, 394
ComUcteexp, 395
BuildNodeNames, 395
DeleteCompleteQuickAccess, 395
ExportAndInitQuickAccess, 395
632

---

INDEX INDEX
GetConnectedBranches, 396
GetFromToNodeNames, 396
GetOrderCode, 396
GetUcteNodeName, 397
InitQuickAccess, 397
QuickAccessAvailable, 397
ResetQuickAccess, 397
SetGridSelection, 398
ComWr, 398
ExportGraphicTab, 398
Connect
ComStationware, 380
ConnectShuntToBus
ComCapo, 288
Consolidate
IntCase, 478
IntScheme, 562
Contains
IntDplmap, 494
ContinueTrace
ComContingency, 301
ComOutage, 354
ConvertAndExport
ComGridtocim, 333
ConvertGeometriesToMDLString
IntSym, 569
ConvertGeometryStringToMDL
Application Methods, 6
ConvertToASCIIFormat
IntComtrade, 479
ConvertToBinaryFormat
IntComtrade, 480
ConvertToBusBranch
CimArchive, 449
CopyData
General Object Methods, 66
CopyDataExtensionFrom
IntPrj, 530
CopyExtMeaStatusToStatusTmp
StaExtbrkmea, 204
StaExtcmdmea, 209
StaExtdatmea, 214
StaExtfmea, 219
StaExtfuelmea, 224
StaExtimea, 229
StaExtpfmea, 235
StaExtpmea, 240
StaExtqmea, 245
StaExtsmea, 251
StaExttapmea, 255
StaExtv3mea, 261
StaExtvmea, 266
CopyProjectSettings
IntPrj, 531
Create
SetPath, 425
CreateCBEvents
IntEvt, 499
CreateDerivedProject
IntVersion, 579
CreateEvent
ElmTr2, 173
ElmTr3, 177
ElmTr4, 181
ElmTrmult, 189
ElmVoltreg, 193
StaExtdatmea, 214
CreateFaultCase
Application Methods, 7
ComSimoutage, 376
CreateFeederWithRoutes
ElmLne, 121
CreateField
IntReport, 545
CreateGroup
IntUserman, 573
CreateLayer
SetLevelvis, 422
CreateMissingSetTrigger
IntCase, 478
CreateModule
ComAddon, 274
CreateObject
General Object Methods, 67
CreateProject
Application Methods, 7
CreateRecoveryInformation
ComContingency, 301
CreateStageObject
IntSstage, 565
CreateTable
IntReport, 546
CreateTimeOvercurrentPlot
SetPath, 425
CreateUser
IntUserman, 573
CreateVersion
IntPrj, 531
CreateVI
SetVipage, 442
Date/Time Functions, 47
GetStudyTimeObject, 47
Date
SetTime, 439
Deactivate
ElmNet, 130
IntCase, 478
IntLibrary, 515
IntPrj, 532
IntScenario, 558
IntScensched, 560
633

---

INDEX INDEX
IntScheme, 562
IntSscheduler, 564
DecodeColour
Application Methods, 8
Default
SetScenario, 429
DefineBoundary
ElmArea, 95
ElmNet, 130
ElmZone, 198
DefineDouble
ComAddon, 274
DefineDoubleMatrix
ComAddon, 275
DefineDoublePerConnection
ComAddon, 275
DefineDoubleVector
ComAddon, 276
DefineDoubleVectorPerConnection
ComAddon, 277
DefineInteger
ComAddon, 277
DefineIntegerPerConnection
ComAddon, 278
DefineIntegerVector
ComAddon, 279
DefineIntegerVectorPerConnection
ComAddon, 279
DefineObject
ComAddon, 280
DefineObjectPerConnection
ComAddon, 281
DefineObjectVector
ComAddon, 281
DefineObjectVectorPerConnection
ComAddon, 282
DefineString
ComAddon, 282
DefineStringPerConnection
ComAddon, 283
DefineTransferAttributes
Application Methods, 8
Delete
General Object Methods, 67
DeleteCompleteQuickAccess
ComUcteexp, 395
DeleteModule
ComAddon, 284
DeleteParameterAtIndex
CimModel, 450
CimObject, 457
DeleteRow
IntScensched, 560
DeleteUntouchedObjects
Application Methods, 9
Derate
ElmGenstat, 116
ElmPvsys, 131
ElmSym, 161
DevicesToReport
ComCoordreport, 308
Dialogue Boxes Functions, 48
CloseTableReports, 48
GetTableReports, 48
ShowModalBrowser, 48
ShowModalSelectBrowser, 49
ShowModelessBrowser, 49
UpdateTableReports, 50
DiscardChanges
IntScenario, 558
Disconnect
ComStationware, 381
ElmGenstat, 116
ElmPvsys, 131
ElmSym, 161
ElmXnet, 195
DoAutoScale
GrpPage, 466
PltAxis, 580
PltLinebarplot, 587
PltVectorplot, 595
DoAutoScaleX
GrpPage, 467
PltLinebarplot, 587
SetDesktop, 412
SetVipage, 442
VisPath, 619
VisPcompdiffplt, 622
VisPlottz, 623
DoAutoScaleY
GrpPage, 467
PltLinebarplot, 587
SetVipage, 442
VisPath, 619
VisPcompdiffplt, 622
VisPlottz, 623
DoNotResetCalc
ComLdf, 340
EchoOff
Environment Functions, 50
EchoOn
Environment Functions, 50
ElmArea, 93
CalculateInterchangeTo, 94
CalculateVoltageLevel, 94
CalculateVoltInterVolt, 94
DefineBoundary, 95
GetAll, 95
GetBranches, 95
GetBuses, 95
GetObjs, 96
634

---

INDEX INDEX
ElmAsm, 96
CalcEfficiency, 96
GetAvailableGenPower, 96
GetElecTorque, 97
GetGroundingImpedance, 97
GetMechTorque, 98
GetMotorStartingFlag, 98
GetStepupTransformer, 98
IsPQ, 99
ElmAsmsc, 99
GetAvailableGenPower, 99
GetGroundingImpedance, 100
GetStepupTransformer, 100
ElmBbone, 101
CheckBbPath, 101
GetBbOrder, 101
GetCompleteBbPath, 102
GetFOR, 102
GetMeanCs, 102
GetMinCs, 102
GetTieOpenPoint, 103
GetTotLength, 103
HasGnrlMod, 103
ElmBmu, 103
Apply, 103
Update, 104
ElmBoundary, 104
AddCubicle, 104
CalcShiftedReversedBoundary, 104
Clear, 105
GetInterior, 105
IsSplitting, 105
Resize, 105
Update, 106
ElmBranch, 106
Update, 106
ElmCabsys, 106
FitParams, 106
GetLineCable, 107
Update, 107
ElmComp, 107
slotupd, 107
SlotUpdate, 107
ElmCoup, 108
Close, 108
GetRemoteBreakers, 108
IsBreaker, 109
IsClosed, 109
IsOpen, 109
Open, 109
ElmDcu, 110
GetGroundingImpedance, 110
ElmDsl, 110
ExportToClipboard, 110
ExportToFile, 111
ElmFeeder, 111
CalcAggrVarsInRadFeed, 111
GetAll, 112
GetBranches, 112
GetBuses, 113
GetNodesBranches, 113
GetObjs, 113
ElmFile, 114
LoadFile, 114
SaveFile, 114
ElmFilter, 114
GetGroundingImpedance, 115
ElmGenstat, 115
CalcEfficiency, 115
Derate, 116
Disconnect, 116
GetAvailableGenPower, 116
GetGroundingImpedance, 117
GetStepupTransformer, 117
IsConnected, 117
Reconnect, 118
ResetDerating, 118
ElmGndswt, 118
Close, 118
GetGroundingImpedance, 119
IsClosed, 119
IsOpen, 119
Open, 119
ElmLne, 120
AreDistParamsPossible, 120
CreateFeederWithRoutes, 121
FitParams, 121
GetIthr, 122
GetType, 122
GetY0m, 122
GetY1m, 122
GetZ0m, 123
GetZ1m, 123
GetZmatDist, 124
HasRoutes, 124
HasRoutesOrSec, 124
IsCable, 125
IsNetCoupling, 125
MeasureLength, 125
SetDetailed, 125
ElmLnesec, 126
IsCable, 126
ElmMdl, 126
Check, 126
ExportToClipboard, 126
ExportToFile, 127
ElmNec, 127
GetGroundingImpedance, 127
ElmNet, 128
Activate, 128
CalculateInterchangeTo, 128
CalculateVoltageLevel, 129
635

---

INDEX INDEX
CalculateVoltInterVolt, 129
Deactivate, 130
DefineBoundary, 130
ElmPvsys, 130
CalcEfficiency, 130
Derate, 131
Disconnect, 131
GetAvailableGenPower, 131
GetGroundingImpedance, 132
IsConnected, 132
Reconnect, 132
ResetDerating, 133
ElmRecmono, 133
GetGroundingImpedance, 133
ElmRelay, 133
CalculateMaxFaultCurrents, 134
CheckRanges, 134
GetCalcRX, 134
GetMaxFdetectCalcI, 135
GetOperatedSwitches, 135
GetSlot, 135
GetUnom, 136
IsStarted, 136
SetImpedance, 136
SetMaxI, 137
SetMaxIearth, 137
SetMinI, 137
SetMinIearth, 137
SetOutOfService, 138
SetTime, 138
slotupd, 139
SlotUpdate, 139
ElmRes, 139
AddVariable, 140
AddVars, 140
Clear, 140
Close, 144
ExecuteLoadingCommand, 140
FindColumn, 141
FindMaxInColumn, 141
FindMaxOfVariableInRow, 142
FindMaxRowsInColumns, 142
FindMinInColumn, 142
FindMinOfVariableInRow, 143
FindMinRowsInColumns, 143
FinishWriting, 144
Flush, 144
GetColumnValues, 144
GetDescription, 144
GetFirstValidObject, 145
GetFirstValidObjectVariable, 146
GetFirstValidVariable, 146
GetNextValidObject, 147
GetNextValidObjectVariable, 148
GetNextValidVariable, 148
GetNumberOfColumns, 148
GetNumberOfRows, 149
GetObj, 149
GetObject, 149
GetObjectValue, 149
GetRelCase, 150
GetSubElmRes, 150
GetUnit, 150
GetValue, 151
GetVariable, 151
Init, 151
InitialiseWriting, 151
Load, 152
NCol, 148
NRow, 149
Release, 152
SetAsDefault, 152
SetObj, 152
SetSubElmResKey, 153
SizeX, 149
SizeY, 148
SortAccordingToColumn, 153
Write, 153
WriteDraw, 154
ElmShnt, 154
GetGroundingImpedance, 154
ElmStactrl, 154
GetControlledHVNode, 155
GetControlledLVNode, 155
GetStepupTransformer, 155
Info, 156
ElmSubstat, 156
ApplyAndResetRA, 156
GetSplit, 156
GetSplitCal, 157
GetSplitIndex, 158
GetSuppliedElements, 158
OverwriteRA, 159
ResetRA, 159
SaveAsRA, 159
SetRA, 160
ElmSvs, 160
GetStepupTransformer, 160
ElmSym, 161
CalcEfficiency, 161
Derate, 161
Disconnect, 161
GetAvailableGenPower, 162
GetGroundingImpedance, 162
GetMotorStartingFlag, 163
GetStepupTransformer, 163
IsConnected, 163
Reconnect, 163
ResetDerating, 164
ElmTerm, 164
GetBusType, 164
GetCalcRelevantCubicles, 165
636

---

INDEX INDEX
GetConnectedBrkCubicles, 165
GetConnectedCubicles, 165
GetConnectedMainBuses, 165
GetConnectionInfo, 166
GetEquivalentTerminals, 166
GetMinDistance, 167
GetNextHVBus, 167
GetNodeName, 168
GetSepStationAreas, 168
GetShortestPath, 168
GetShortestPathWithIndex, 169
HasCreatedCalBus, 170
InitAllShortestPaths, 170
IsElectrEquivalent, 171
IsEquivalent, 171
IsInternalNodeInStation, 172
UpdateSubstationTerminals, 172
ElmTow, 172
Update, 172
ElmTr2, 173
CreateEvent, 173
GetGroundingImpedance, 173
GetSuppliedElements, 174
GetTapPhi, 174
GetTapRatio, 175
GetZ0pu, 175
GetZpu, 176
IsQuadBooster, 176
NTap, 176
ElmTr3, 176
CreateEvent, 177
GetGroundingImpedance, 177
GetSuppliedElements, 177
GetTapPhi, 178
GetTapRatio, 178
GetTapZDependentSide, 179
GetZ0pu, 179
GetZpu, 180
IsQuadBooster, 180
NTap, 180
ElmTr4, 181
CreateEvent, 181
GetGroundingImpedance, 181
GetSuppliedElements, 182
GetTapPhi, 182
GetTapRatio, 183
GetTapZDependentSide, 183
GetZ0pu, 183
GetZpu, 184
IsQuadBooster, 185
NTap, 185
ElmTrain, 185
SetPosition, 185
ElmTrb, 185
GetGroundingImpedance, 186
ElmTrfstat, 186
GetSplit, 186
GetSplitCal, 187
GetSplitIndex, 188
GetSuppliedElements, 188
ElmTrmult, 189
CreateEvent, 189
GetGroundingImpedance, 189
GetSuppliedElements, 190
GetTapPhi, 190
GetTapRatio, 191
GetZpu, 191
IsQuadBooster, 191
NTap, 192
ElmVac, 192
GetGroundingImpedance, 192
ElmVoltreg, 193
CreateEvent, 193
GetGroundingImpedance, 193
GetZpu, 193
NTap, 194
ElmVscmono, 194
GetGroundingImpedance, 194
ElmXnet, 195
CalcEfficiency, 195
Disconnect, 195
GetGroundingImpedance, 195
GetStepupTransformer, 196
Reconnect, 196
ElmZone, 197
CalculateInterchangeTo, 197
CalculateVoltageLevel, 197
CalculateVoltInterVolt, 198
DefineBoundary, 198
GetAll, 198
GetBranches, 199
GetBuses, 199
GetObjs, 199
SetLoadScaleAbsolute, 199
EmptyCache
SetDatabase, 407
EnableDiffMode
IntSstage, 566
EncodeColour
Application Methods, 9
Encrypt
BlkDef, 446
ComDpl, 325
TypQdsl, 617
EndDataExtensionModification
IntPrj, 532
EndTabGroup
SetDesktop, 412
Energize
General Object Methods, 67
Environment Functions, 50
EchoOff, 50
637

---

INDEX INDEX
EchoOn, 50
GetApplicationColourScheme, 51
IsAutomaticCalculationResetEnabled, 51
IsFinalEchoOnEnabled, 51
SetAutomaticCalculationResetEnabled, 51
SetEnableUserBreak, 53
SetFinalEchoOnEnabled, 52
SetGraphicUpdate, 52
SetGuiUpdateEnabled, 52
SetProgressBarUpdatesEnabled, 53
SetRescheduleFlag, 52
SetUserBreakEnabled, 53
EstimateOutage
ComLdf, 340
Execute
ComAddlabel, 273
ComCimdbexp, 289
ComCimdbimp, 290
ComCimvalidate, 295
ComConreq, 300
ComDpl, 326
ComFlickermeter, 331
ComLdf, 341
Commands Methods, 272
ComSimoutage, 377
ExecuteAllSteps
ComShctrace, 370
ExecuteAmpacityCalc
ComAmpacity, 285
ExecuteAndCheck
ComSimoutage, 377
ExecuteCmd
Application Methods, 9
ExecuteInitialStep
ComShctrace, 370
ExecuteLoadingCommand
ElmRes, 140
ExecuteNextStep
ComShctrace, 371
ExecuteRecording
ComMerge, 346
ExecuteRXSweep
ComShc, 368
ExecuteTime
ComOutage, 354
ExecuteWithActiveProject
ComMerge, 346
ExecuteWithCustomSelection
ComReport, 366
ExeEvt
ComRel3, 363
Export
IntDocument, 493
IntGrfgroup, 502
IntGrflayer, 507
IntIcon, 514
ExportAllReportDocuments
SetTabgroup, 433
ExportAllTableReports
SetTabgroup, 434
ExportAndInitQuickAccess
ComUcteexp, 395
ExportFullRange
ComRes, 367
ExportGraphicTab
ComWr, 398
ExportToClipboard
ElmDsl, 110
ElmMdl, 126
ExportToExcel
ComTablereport, 383
ExportToFile
ElmDsl, 111
ElmMdl, 127
ExportToHTML
ComTablereport, 383
ExportToVec
IntGrflayer, 508
File System Functions, 46
GetInstallationDirectory, 46
GetInstallDir, 46
GetTempDir, 46
GetTemporaryDirectory, 46
GetWorkingDir, 47
GetWorkspaceDirectory, 47
FileNmResNm
ComRes, 367
FinaliseModule
ComAddon, 284
FindColumn
ElmRes, 141
IntComtrade, 480
IntComtradeset, 486
FindCriticalBus
ComPvcurves, 357
FindMaxInColumn
ElmRes, 141
IntComtrade, 480
IntComtradeset, 486
FindMaxOfVariableInRow
ElmRes, 142
FindMaxRowsInColumns
ElmRes, 142
FindMinInColumn
ElmRes, 142
IntComtrade, 481
IntComtradeset, 487
FindMinOfVariableInRow
ElmRes, 143
FindMinRowsInColumns
ElmRes, 143
638

---

INDEX INDEX
FinishWriting
ElmRes, 144
First
IntDplmap, 495
FitParams
ElmCabsys, 106
ElmLne, 121
Flush
ElmRes, 144
Output Window Methods, 62
FlushOutputWindow
Output Window Functions, 60
Freeze
SetDesktop, 412
General Description, 1
General Object Methods, 64
AddCopy, 65
CopyData, 66
CreateObject, 67
Delete, 67
Energize, 67
GetAttribute, 68
GetAttributeDescription, 68
GetAttributeLength, 69
GetAttributes, 69
GetAttributeShape, 69
GetAttributeType, 70
GetAttributeUnit, 70
GetAttributeUnitPrefix, 70
GetAttributeUnitPrefixFactor, 71
GetChildren, 71
GetClassName, 72
GetCombinedProjectSource, 72
GetConnectedElements, 72
GetConnectionCount, 73
GetContents, 73
GetControlledNode, 74
GetCubicle, 74
GetDbObjectId, 74
GetDbObjectKey, 75
GetDbProjectId, 75
GetFullName, 75
GetImpedance, 76
GetInom, 76
GetNode, 77
GetOperator, 77
GetOwner, 78
GetParent, 78
GetReferences, 78
GetRegion, 79
GetSupplyingSubstations, 79
GetSupplyingTransformers, 79
GetSupplyingTrfstations, 80
GetSystemGrounding, 80
GetUnom, 80
GetZeroImpedance, 80
HasAttribute, 81
HasReferences, 81
HasResults, 82
IsCalcRelevant, 82
IsDeleted, 82
IsEarthed, 83
IsEnergized, 83
IsHidden, 83
IsInFeeder, 83
IsNetworkDataFolder, 84
IsNode, 84
IsObjectActive, 85
IsObjectModifiedByVariation, 85
Isolate, 86
IsOutOfService, 86
IsReducible, 86
IsShortCircuited, 87
MarkInGraphics, 87
Move, 87
PasteCopy, 88
PurgeUnusedObjects, 89
ReportUnusedObjects, 89
SearchObject, 89
SetAttribute, 89
SetAttributeInRootAndStageObjects, 90
SetAttributeLength, 90
SetAttributes, 90
SetAttributeShape, 91
ShowEditDialog, 91
ShowModalSelectTree, 91
SwitchOff, 92
SwitchOn, 92
WriteChangesToDb, 93
GenerateContingenciesForAnalysis
ComNmink, 351
Get
IntDplvec, 497
IntMat, 516
IntVec, 574
IntVecobj, 577
SetFilt, 420
GetActiveCalculationStr
Application Methods, 10
GetActiveModule
ComAddon, 284
GetActiveNetworkVariations
Application Methods, 10
GetActivePage
SetDesktop, 412
GetActiveProject
Application Methods, 10
GetActiveScenario
Application Methods, 10
GetActiveScenarioScheduler
Application Methods, 10
639

---

INDEX INDEX
GetActiveScheduler
IntScheme, 563
GetActiveStages
Application Methods, 11
GetActiveStudyCase
Application Methods, 11
GetAlarmColouringMode
SetColscheme, 400
GetAll
ComNmink, 351
ElmArea, 95
ElmFeeder, 112
ElmZone, 198
IntDataset, 492
SetPath, 426
SetSelect, 432
StaCubic, 200
GetAllUsers
Application Methods, 11
GetAnalogueDescriptions
IntComtrade, 481
IntComtradeset, 487
GetAnnotationElement
IntGrflayer, 508
GetApplication
Module Functions, 2
GetApplicationColourScheme
Environment Functions, 51
GetApplicationExt
Module Functions, 3
GetAttribute
General Object Methods, 68
GetAttributeDescription
Application Methods, 11
General Object Methods, 68
GetAttributeEnumerationType
CimModel, 450
CimObject, 458
GetAttributeLength
General Object Methods, 69
GetAttributes
General Object Methods, 69
GetAttributeShape
General Object Methods, 69
GetAttributeType
General Object Methods, 70
GetAttributeUnit
Application Methods, 12
General Object Methods, 70
GetAttributeUnitPrefix
General Object Methods, 70
GetAttributeUnitPrefixFactor
General Object Methods, 71
GetAuthenticationTicket
ComStationware, 381
GetAvailableAttributes
Application Methods, 12
GetAvailableAttributesAsJson
Application Methods, 13
GetAvailableButtons
SetTboxconfig, 438
GetAvailableGenPower
ElmAsm, 96
ElmAsmsc, 99
ElmGenstat, 116
ElmPvsys, 131
ElmSym, 162
GetAxisX
PltLinebarplot, 587
PltVectorplot, 596
GetAxisY
PltLinebarplot, 588
PltVectorplot, 596
GetBbOrder
ElmBbone, 101
GetBlockedSwitches
ComShctrace, 371
GetBorderCubicles
Application Methods, 17
GetBranch
StaCubic, 201
GetBranches
ElmArea, 95
ElmFeeder, 112
ElmZone, 199
SetPath, 426
GetBrowserSelection
Application Methods, 17
GetBuses
ElmArea, 95
ElmFeeder, 113
ElmZone, 199
SetPath, 426
GetBusType
ElmTerm, 164
GetCalcRelevantCubicles
ElmTerm, 165
GetCalcRelevantObjects
Application Methods, 18
GetCalcRX
ElmRelay, 134
GetCalculationBalancedMode
Application Methods, 18
GetCalculationDescription
Application Methods, 19
GetCalculations
Application Methods, 19
GetCalculationsAsJson
Application Methods, 21
GetCanvasSize
SetDesktop, 412
GetCertificatePath
640

---

INDEX INDEX
ComOpc, 353
GetCheckSum
BlkDef, 446
GetChildren
General Object Methods, 71
GetClassDescription
Application Methods, 22
GetClassId
Application Methods, 22
GetClassName
General Object Methods, 72
GetClassType
ComCimvalidate, 296
GetColouringMode
SetColscheme, 400
GetColumnLabel
IntMat, 516
GetColumnLabelIndex
IntMat, 516
GetColumnValues
ElmRes, 144
IntComtrade, 481
IntComtradeset, 487
GetCombinedProjectSource
General Object Methods, 72
GetCommandsForStudyCase
ComTasks, 384
GetCompleteBbPath
ElmBbone, 102
GetComplexData
PltVectorplot, 596
GetConfiguration
IntSubset, 569
SetDataext, 408
GetConfigurations
SetDataext, 408
GetConnectedBranches
ComUcteexp, 396
GetConnectedBrkCubicles
ElmTerm, 165
GetConnectedCubicles
ElmTerm, 165
GetConnectedElements
General Object Methods, 72
GetConnectedMainBuses
ElmTerm, 165
GetConnectedMajorNodes
StaCubic, 201
GetConnectionCount
General Object Methods, 73
GetConnectionInfo
ElmTerm, 166
GetConnections
StaCubic, 201
GetContent
Output Window Methods, 62
GetContents
General Object Methods, 73
GetContingencies
ComRelreport, 365
ComReltabreport, 366
GetContributionOfComponent
ComRelpost, 364
ComRelreport, 365
ComReltabreport, 366
GetControlledHVNode
ElmStactrl, 155
GetControlledLVNode
ElmStactrl, 155
GetControlledNode
General Object Methods, 74
GetCorrespondingObject
ComMerge, 346
GetCreatedBoundaries
ComBoundary, 287
GetCreatedObjects
ComImport, 338
GetCriticalTimePhase
IntThrating, 570
GetCubicle
General Object Methods, 74
GetCurrentDiagram
Application Methods, 22
GetCurrentIteration
ComGenrelinc, 331
GetCurrentScript
Application Methods, 22
GetCurrentSelection
Application Methods, 23
GetCurrentTimeStep
ComShctrace, 371
GetCurrentUser
Application Methods, 23
GetCurrentZoomScaleLevel
Application Methods, 23
GetDataFolder
Application Methods, 23
GetDataSeries
PltLinebarplot, 588
GetDataSource
PltDataseries, 584
PltLinebarplot, 588
GetDbObjectId
General Object Methods, 74
GetDbObjectKey
General Object Methods, 75
GetDbProjectId
General Object Methods, 75
GetDerivedProjects
IntPrj, 532
IntVersion, 579
GetDescription
641

---

INDEX INDEX
ElmRes, 144
IntComtrade, 482
IntComtradeset, 488
GetDescriptionText
ComCimvalidate, 296
GetDesktop
Application Methods, 24
GetDeviceSwitches
ComShctrace, 371
GetDeviceTime
ComShctrace, 372
GetDiagramSelection
Application Methods, 24
GetDigitalDescriptions
IntComtrade, 482
IntComtradeset, 488
GetDisplayedButtons
SetTboxconfig, 438
GetElecTorque
ElmAsm, 97
GetEnergisingColouringMode
SetColscheme, 400
GetEquivalentTerminals
ElmTerm, 166
GetExternalObject
ComDpl, 326
ComPython, 358
GetExternalReferences
IntPrj, 532
GetFaultType
ComShc, 368
GetFeeders
ComOmr, 352
GetFieldCount
IntReport, 546
GetFieldDataType
IntReport, 547
GetFieldName
IntReport, 547
GetFirstValidObject
ElmRes, 145
GetFirstValidObjectVariable
ElmRes, 146
GetFirstValidVariable
ElmRes, 146
GetFlowOrientation
Application Methods, 24
GetFontID
SetPrj, 427
GetFOR
ElmBbone, 102
GetFromSigName
BlkSig, 448
GetFromStudyCase
Application Methods, 25
GetFromToNodeNames
ComUcteexp, 396
GetFullName
General Object Methods, 75
GetGeneratorEvent
ComContingency, 302
GetGeoCoordinateSystem
IntPrj, 533
GetGlobalLibrary
Application Methods, 25
GetGroundingImpedance
ElmAsm, 97
ElmAsmsc, 100
ElmDcu, 110
ElmFilter, 115
ElmGenstat, 117
ElmGndswt, 119
ElmNec, 127
ElmPvsys, 132
ElmRecmono, 133
ElmShnt, 154
ElmSym, 162
ElmTr2, 173
ElmTr3, 177
ElmTr4, 181
ElmTrb, 186
ElmTrmult, 189
ElmVac, 192
ElmVoltreg, 193
ElmVscmono, 194
ElmXnet, 195
GetGroups
IntUserman, 573
GetHistoricalProject
IntVersion, 579
GetImpedance
General Object Methods, 76
GetImportedObjects
ComPfdimport, 356
GetInom
General Object Methods, 76
GetInputObject
ComCimvalidate, 297
GetInputParameterDouble
ComDpl, 327
ComPython, 358
GetInputParameterInt
ComDpl, 327
ComPython, 359
GetInputParameterString
ComDpl, 328
ComPython, 359
GetInstallationDirectory
File System Functions, 46
GetInstallDir
File System Functions, 46
GetIntCalcres
642

---

INDEX INDEX
PltDataseries, 584
GetInterfaceVersion
Application Methods, 25
GetInterior
ElmBoundary, 105
GetInterruptedPowerAndCustomersForStage
ComContingency, 302
GetInterruptedPowerAndCustomersForTimeStep
ComContingency, 303
GetIthr
ElmLne, 122
GetLanguage
Application Methods, 26
GetLatestVersion
IntPrj, 533
GetLegend
PltLinebarplot, 589
PltVectorplot, 596
GetLimit
ScnFreq, 601
ScnFrt, 603
ScnSpeed, 604
ScnSync, 606
ScnVar, 608
ScnVolt, 610
GetLineCable
ElmCabsys, 107
GetLoadEvent
ComContingency, 303
GetLocalLibrary
Application Methods, 26
GetLocationsToReport
ComArcreport, 285
GetMaxFdetectCalcI
ElmRelay, 135
GetMaxNumIterations
ComGenrelinc, 331
GetMeanCs
ElmBbone, 102
GetMeaValue
StaExtbrkmea, 204
StaExtcmdmea, 209
StaExtdatmea, 214
StaExtfmea, 219
StaExtfuelmea, 224
StaExtimea, 229
StaExtpfmea, 235
StaExtpmea, 240
StaExtqmea, 245
StaExttapmea, 255
StaExtv3mea, 261
StaExtvmea, 266
GetMechTorque
ElmAsm, 98
GetMem
Application Methods, 26
GetMessageDescription
ComCimtogrid, 292
ComGridtocim, 334
GetMessageObject
ComCimtogrid, 293
ComGridtocim, 334
GetMessageSeverity
ComCimtogrid, 293
ComGridtocim, 335
GetMinCs
ElmBbone, 102
GetMinDistance
ElmTerm, 167
GetModel
ComCimvalidate, 297
GetModelId
ComCimvalidate, 297
GetModelsReferencingThis
CimModel, 451
GetModification
ComMerge, 346
GetModificationResult
ComMerge, 347
GetModifiedObjects
ComImport, 338
ComMerge, 347
GetMotorConnections
ComMot, 350
GetMotorStartingFlag
ElmAsm, 98
ElmSym, 163
GetMotorSwitch
ComMot, 350
GetMotorTerminal
ComMot, 350
GetNearestBusbars
StaCubic, 202
GetNextHVBus
ElmTerm, 167
GetNextValidObject
ElmRes, 147
GetNextValidObjectVariable
ElmRes, 148
GetNextValidVariable
ElmRes, 148
GetNode
General Object Methods, 77
GetNodeName
ElmTerm, 168
GetNodesBranches
ElmFeeder, 113
GetNonStartedDevices
ComShctrace, 372
GetNTopLoadedElms
ComSimoutage, 378
643

---

INDEX INDEX
GetNumberOfAnalogueSignalDescriptions
IntComtrade, 482
IntComtradeset, 489
GetNumberOfAnnotationElements
IntGrflayer, 508
GetNumberOfClusters
SetCluster, 399
GetNumberOfColumns
ElmRes, 148
IntComtrade, 482
IntComtradeset, 489
IntMat, 517
GetNumberOfCommandsForStudyCase
ComTasks, 385
GetNumberOfDigitalSignalDescriptions
IntComtrade, 483
IntComtradeset, 489
GetNumberOfGeneratorEventsForTimeStep
ComContingency, 304
GetNumberOfLoadEventsForTimeStep
ComContingency, 304
GetNumberOfMessages
ComCimtogrid, 294
ComGridtocim, 335
GetNumberOfRows
ElmRes, 149
IntComtrade, 483
IntComtradeset, 489
IntMat, 517
GetNumberOfStudyCases
ComTasks, 385
GetNumberOfSwitchEventsForTimeStep
ComContingency, 304
GetNumberOfTimeSteps
ComContingency, 305
GetNumberOfValidationMessages
ComCimvalidate, 298
GetNumberOfViolations
ScnFreq, 601
ScnFrt, 603
ScnSpeed, 605
ScnSync, 606
ScnVar, 608
ScnVolt, 610
GetNumProcesses
SetUser, 441
GetNumSlave
SetParalman, 423
GetObj
ComContingency, 305
ElmRes, 149
GetObject
ComCimvalidate, 298
ComOutage, 355
ElmRes, 149
GetObjectByDbObjectKey
Application Methods, 27
GetObjectId
ComCimvalidate, 299
GetObjects
IntReport, 548
IntScenario, 558
IntSubset, 569
GetObjectsReferencingThis
CimObject, 458
GetObjectsWithSameId
CimObject, 458
GetObjectValue
ElmRes, 149
IntComtrade, 483
IntComtradeset, 489
GetObjs
ElmArea, 96
ElmFeeder, 113
ElmZone, 199
GetOMR
ComOmr, 352
GetOperatedSwitches
ElmRelay, 135
RelFuse, 598
RelLogdip, 599
RelLogic, 599
GetOperationValue
IntScenario, 558
GetOperator
General Object Methods, 77
GetOrCreateTrigger
TriCont, 612
TriDisc, 612
TriFile, 612
TriVal, 613
GetOrderCode
ComUcteexp, 396
GetOrInsertCurvePlot
GrpPage, 467
GetOrInsertPlot
GrpPage, 467
SetVipage, 442
GetOutputWindow
Output Window Functions, 60
GetOverLoadedBranches
ComShc, 369
GetOverLoadedBuses
ComShc, 369
GetOwner
General Object Methods, 78
GetPage
SetDesktop, 413
GetParameterCount
CimModel, 451
CimObject, 459
GetParameterNamespace
644

---

INDEX INDEX
CimModel, 451
CimObject, 459
GetParameterValue
CimModel, 452
CimObject, 460
GetParameterValueAsDouble
IntReport, 548
GetParameterValueAsInteger
IntReport, 548
GetParameterValueAsString
IntReport, 549
GetParent
General Object Methods, 78
GetPathFolder
SetPath, 426
GetPathToNearestBusbar
StaCubic, 202
GetPfObjects
CimObject, 460
GetPlot
GrpPage, 468
GetProfile
ComCimvalidate, 299
GetProjectFolder
Application Methods, 27
GetProjectFolderType
IntPrjfolder, 540
GetQlim
IntQlim, 542
GetRandomNumber
Mathematical Functions, 54
GetRandomNumberEx
Mathematical Functions, 55
GetRating
IntThrating, 571
GetRecordingStage
Application Methods, 27
GetReferences
General Object Methods, 78
GetRegion
General Object Methods, 79
GetRegionCount
ComOmr, 352
GetRelCase
ElmRes, 150
GetRemoteBreakers
ElmCoup, 108
GetRowCount
IntReport, 549
GetRowLabel
IntMat, 517
GetRowLabelIndex
IntMat, 518
GetScenario
IntScensched, 561
GetScheme
IntSstage, 566
GetSepStationAreas
ElmTerm, 168
GetSettings
Application Methods, 28
GetSeverity
ComCimvalidate, 300
GetShortestPath
ElmTerm, 168
GetShortestPathWithIndex
ElmTerm, 169
GetSignalHeader
IntComtrade, 484
IntComtradeset, 490
GetSimulationTime
ComSim, 373
GetSlot
ElmRelay, 135
GetSplit
ElmSubstat, 156
ElmTrfstat, 186
GetSplitCal
ElmSubstat, 157
ElmTrfstat, 187
GetSplitIndex
ElmSubstat, 158
ElmTrfstat, 188
GetSplitOrientation
SetDesktop, 413
GetStartedDevices
ComShctrace, 372
GetStartEndTime
IntScensched, 561
GetStatus
StaExtbrkmea, 204
StaExtcmdmea, 209
StaExtdatmea, 215
StaExtfmea, 220
StaExtfuelmea, 225
StaExtimea, 230
StaExtpfmea, 235
StaExtpmea, 240
StaExtqmea, 246
StaExtsmea, 251
StaExttapmea, 256
StaExtv3mea, 261
StaExtvmea, 267
GetStatusTmp
StaExtbrkmea, 205
StaExtcmdmea, 210
StaExtdatmea, 215
StaExtfmea, 220
StaExtfuelmea, 225
StaExtimea, 230
StaExtpfmea, 235
StaExtpmea, 241
645

---

INDEX INDEX
StaExtqmea, 246
StaExtsmea, 251
StaExttapmea, 256
StaExtv3mea, 261
StaExtvmea, 267
GetStepupTransformer
ElmAsm, 98
ElmAsmsc, 100
ElmGenstat, 117
ElmStactrl, 155
ElmSvs, 160
ElmSym, 163
ElmXnet, 196
GetStudyCases
ComTasks, 385
GetStudyTimeObject
Date/Time Functions, 47
GetSubElmRes
ElmRes, 150
GetSuccesfullyConnectedItems
ComPrjconnector, 357
GetSummaryGrid
Application Methods, 28
GetSuppliedElements
ElmSubstat, 158
ElmTr2, 174
ElmTr3, 177
ElmTr4, 182
ElmTrfstat, 188
ElmTrmult, 190
GetSupplyingSubstations
General Object Methods, 79
GetSupplyingTransformers
General Object Methods, 79
GetSupplyingTrfstations
General Object Methods, 80
GetSwitchEvent
ComContingency, 305
GetSwitchStatus
IntRunarrange, 556
GetSwitchTime
ComShctrace, 372
GetSystemGrounding
General Object Methods, 80
GetTabCount
SetTabgroup, 434
GetTabGroups
SetDesktop, 414
GetTableCount
IntReport, 550
GetTableName
IntReport, 550
GetTableReports
Dialogue Boxes Functions, 48
GetTabObject
SetTabgroup, 434
GetTabTitle
SetTabgroup, 435
GetTabType
SetTabgroup, 435
GetTapPhi
ElmTr2, 174
ElmTr3, 178
ElmTr4, 182
ElmTrmult, 190
GetTapRatio
ElmTr2, 175
ElmTr3, 178
ElmTr4, 183
ElmTrmult, 191
GetTapZDependentSide
ElmTr3, 179
ElmTr4, 183
GetTempDir
File System Functions, 46
GetTemporaryDirectory
File System Functions, 46
GetTieOpenPoint
ElmBbone, 103
GetTimeOfStepInSeconds
ComContingency, 305
GetTimeUTC
SetTime, 440
GetTitleObject
PltLinebarplot, 589
PltVectorplot, 596
GetToSigName
BlkSig, 448
GetTotalInterruptedPower
ComContingency, 306
GetTotalWarnA
ComSim, 373
GetTotalWarnB
ComSim, 373
GetTotalWarnC
ComSim, 374
GetTotLength
ElmBbone, 103
GetTouchedObjects
Application Methods, 28
GetTouchingExpansionStages
Application Methods, 29
GetTouchingStageObjects
Application Methods, 29
GetTouchingVariations
Application Methods, 29
GetTransferCalcData
ComTransfer, 393
GetTrippedDevices
ComShctrace, 372
GetType
ComCimvalidate, 300
646

---

INDEX INDEX
ElmLne, 122
GetUcteNodeName
ComUcteexp, 397
GetUnit
ElmRes, 150
IntComtrade, 484
IntComtradeset, 490
GetUnitFor
ComArcreport, 286
GetUnitPrefixFactor
Application Methods, 30
GetUnom
ElmRelay, 136
General Object Methods, 80
GetUnsuccesfullyConnectedItems
ComPrjconnector, 357
GetUserManager
Application Methods, 30
GetUsers
IntUserman, 574
GetUserSettings
Application Methods, 30
GetValue
ElmRes, 151
IntComtrade, 484
IntComtradeset, 490
IntDplmap, 495
ScnFreq, 602
ScnFrt, 603
ScnSpeed, 605
ScnSync, 607
ScnVar, 608
ScnVolt, 610
GetValueAsDouble
IntReport, 551
GetValueAsInteger
IntReport, 551
GetValueAsObject
IntReport, 552
GetValueAsString
IntReport, 553
GetValueFor
ComArcreport, 286
GetVar
IntMon, 523
GetVariable
ElmRes, 151
IntComtrade, 485
IntComtradeset, 491
ScnFreq, 602
ScnFrt, 603
ScnSpeed, 605
ScnSync, 607
ScnVar, 609
ScnVolt, 610
GetVariation
IntSstage, 566
GetVersions
IntPrj, 533
GetViolatedElement
ScnFreq, 602
ScnFrt, 604
ScnSpeed, 605
ScnSync, 607
ScnVar, 609
ScnVolt, 611
GetViolatedScanModules
ComSim, 374
GetViolationTime
ScnFreq, 602
ScnFrt, 604
ScnSpeed, 606
ScnSync, 607
ScnVar, 609
ScnVolt, 611
GetWorkingDir
File System Functions, 47
GetWorkspaceDirectory
File System Functions, 47
GetY0m
ElmLne, 122
GetY1m
ElmLne, 122
GetZ0m
ElmLne, 123
GetZ0pu
ElmTr2, 175
ElmTr3, 179
ElmTr4, 183
GetZ1m
ElmLne, 123
GetZeroImpedance
General Object Methods, 80
GetZeroSequenceHVLVT
TypTr2, 618
GetZmatDist
ElmLne, 124
GetZpu
ElmTr2, 176
ElmTr3, 180
ElmTr4, 184
ElmTrmult, 191
ElmVoltreg, 193
GrpPage, 466
ChangeStyle, 466
DoAutoScale, 466
DoAutoScaleX, 467
DoAutoScaleY, 467
GetOrInsertCurvePlot, 467
GetOrInsertPlot, 467
GetPlot, 468
RemovePage, 468
647

---

INDEX INDEX
SetAutoScaleModeX, 468
SetAutoScaleModeY, 469
SetLayoutMode, 469
SetResults, 469
SetScaleTypeX, 469
SetScaleTypeY, 470
SetScaleX, 470
SetScaleY, 470
Show, 470
HasAttribute
General Object Methods, 81
HasCreatedCalBus
ElmTerm, 170
HasExternalReferences
IntPrj, 534
HasGnrlMod
ElmBbone, 103
HasParameter
CimModel, 452
CimObject, 461
HasReferences
General Object Methods, 81
HasResults
General Object Methods, 82
HasResultsForDirectionalBackup
ComCoordreport, 308
HasResultsForFuse
ComCoordreport, 308
HasResultsForInstantaneous
ComCoordreport, 308
HasResultsForNonDirectionalBackup
ComCoordreport, 309
HasResultsForOverload
ComCoordreport, 309
HasResultsForOverreach
ComCoordreport, 309
HasResultsForShortCircuit
ComCoordreport, 310
HasResultsForZone
ComCoordreport, 310
HasRoutes
ElmLne, 124
HasRoutesOrSec
ElmLne, 124
Hide
Application Methods, 30
Import
IntDocument, 493
IntGrfgroup, 502
IntGrflayer, 508
IntIcon, 514
ImportAndConvert
ComCimdbimp, 291
ImportDz
Application Methods, 31
ImportFromVec
IntGrflayer, 509
ImportSnapshot
Application Methods, 31
IndexOf
IntDplvec, 498
Info
ElmStactrl, 156
Init
ElmRes, 151
IntMat, 518
IntVec, 574
InitAllShortestPaths
ElmTerm, 170
InitialiseWriting
ElmRes, 151
InitQuickAccess
ComUcteexp, 397
InitTmp
StaExtbrkmea, 205
StaExtcmdmea, 210
StaExtdatmea, 215
StaExtfmea, 220
StaExtfuelmea, 225
StaExtimea, 230
StaExtpfmea, 236
StaExtpmea, 241
StaExtqmea, 246
StaExtsmea, 251
StaExttapmea, 256
StaExtv3mea, 262
StaExtvmea, 267
Insert
IntDplmap, 496
IntDplvec, 498
InsertPlot
SetVipage, 442
IntAddonvars, 471
AddDouble, 471
AddDoubleMatrix, 472
AddDoubleVector, 472
AddInteger, 473
AddIntegerVector, 473
AddObject, 474
AddObjectVector, 474
AddString, 475
RemoveParameter, 475
RenameClass, 475
RenameParameter, 476
SetConstraint, 476
IntCase, 477
Activate, 477
ApplyNetworkState, 477
ApplyStudyTime, 477
Consolidate, 478
648

---

INDEX INDEX
CreateMissingSetTrigger, 478
Deactivate, 478
SetStudyTime, 479
IntComtrade, 479
ConvertToASCIIFormat, 479
ConvertToBinaryFormat, 480
FindColumn, 480
FindMaxInColumn, 480
FindMinInColumn, 481
GetAnalogueDescriptions, 481
GetColumnValues, 481
GetDescription, 482
GetDigitalDescriptions, 482
GetNumberOfAnalogueSignalDescriptions,
482
GetNumberOfColumns, 482
GetNumberOfDigitalSignalDescriptions, 483
GetNumberOfRows, 483
GetObjectValue, 483
GetSignalHeader, 484
GetUnit, 484
GetValue, 484
GetVariable, 485
Load, 485
NCol, 482
NRow, 483
Release, 485
SizeX, 483
SizeY, 482
SortAccordingToColumn, 485
IntComtradeset, 486
FindColumn, 486
FindMaxInColumn, 486
FindMinInColumn, 487
GetAnalogueDescriptions, 487
GetColumnValues, 487
GetDescription, 488
GetDigitalDescriptions, 488
GetNumberOfAnalogueSignalDescriptions,
489
GetNumberOfColumns, 489
GetNumberOfDigitalSignalDescriptions, 489
GetNumberOfRows, 489
GetObjectValue, 489
GetSignalHeader, 490
GetUnit, 490
GetValue, 490
GetVariable, 491
Load, 491
NCol, 489
NRow, 489
Release, 491
SizeX, 489
SizeY, 489
SortAccordingToColumn, 491
IntDataset, 492
AddRef, 492
All, 492
Clear, 492
GetAll, 492
IntDocument, 493
Export, 493
Import, 493
Reset, 494
View, 494
IntDplmap, 494
Clear, 494
Contains, 494
First, 495
GetValue, 495
Insert, 496
Next, 496
Remove, 496
Size, 497
Update, 497
IntDplvec, 497
Clear, 497
Get, 497
IndexOf, 498
Insert, 498
Remove, 498
Size, 499
Sort, 499
IntEvt, 499
CreateCBEvents, 499
RemoveSwitchEvents, 500
IntExtaccess, 500
CheckUrl, 500
IntGate, 501
AddTrigger, 501
IntGrf, 501
MoveToLayer, 501
Orthogonalise, 501
SnapToGrid, 502
IntGrfgroup, 502
ClearData, 502
Export, 502
Import, 502
IntGrflayer, 503
AdaptWidth, 503
AddAnnotationElement, 504
Align, 504
ChangeFont, 505
ChangeLayer, 505
ChangeRefPoints, 506
ChangeWidthVisibilityAndColour, 506
CheckAnnotationString, 507
ClearData, 507
Export, 507
ExportToVec, 508
GetAnnotationElement, 508
GetNumberOfAnnotationElements, 508
649

---

INDEX INDEX
Import, 508
ImportFromVec, 509
Mark, 509
RemoveAnnotationElement, 509
Reset, 509
UpdateAnnotationElement, 510
IntGrfnet, 512
Close, 512
SetFontFor, 512
SetLayerVisibility, 513
SetSymbolComponentVisibility, 513
Show, 514
IntIcon, 514
Export, 514
Import, 514
IntLibrary, 515
Activate, 515
Deactivate, 515
IntMat, 515
ColLbl, 516
Get, 516
GetColumnLabel, 516
GetColumnLabelIndex, 516
GetNumberOfColumns, 517
GetNumberOfRows, 517
GetRowLabel, 517
GetRowLabelIndex, 518
Init, 518
Invert, 519
Multiply, 519
NCol, 517
NRow, 517
Resize, 519
RowLbl, 517, 520
Save, 520
Set, 520
SetColumnLabel, 521
SetRowLabel, 521
SizeX, 517
SizeY, 517
SortToColum, 521
SortToColumn, 521
IntMon, 522
AddVar, 522
AddVars, 522
ClearVars, 523
GetVar, 523
NVars, 523
PrintAllVal, 523
PrintVal, 523
RemoveVar, 524
IntNndata, 524
CheckConsistency, 524
IntNnet, 524
CheckConsistency, 524
IntOutage, 525
Apply, 525
ApplyAll, 525
Check, 525
CheckAll, 526
IsInStudyTime, 526
IsInStudytime, 526
ResetAll, 527
IntPlannedout, 527
SetRecurrence, 527
IntPrj, 528
Activate, 528
AddProjectToCombined, 529
AddProjectToRemoteDatabase, 529
Archive, 529
BeginDataExtensionModification, 529
CanAddProjectToRemoteDatabase, 530
CanSubscribeProjectReadOnly, 530
CanSubscribeProjectReadWrite, 530
CopyDataExtensionFrom, 530
CopyProjectSettings, 531
CreateVersion, 531
Deactivate, 532
EndDataExtensionModification, 532
GetDerivedProjects, 532
GetExternalReferences, 532
GetGeoCoordinateSystem, 533
GetLatestVersion, 533
GetVersions, 533
HasExternalReferences, 534
LoadCimData, 534
LoadData, 535
MergeToBaseProject, 535
NormaliseCombined, 535
PackExternalReferences, 536
Purge, 536
PurgeObjectKeys, 536
RemoveProjectFromCombined, 536
Restore, 537
SetGeoCoordinateSystem, 537
SubscribeProjectReadOnly, 537
SubscribeProjectReadWrite, 537
TransformGeoCoordinates, 538
TransformToGeographicCoordinateSystem,
538
UnsubscribeProject, 538
UpdateStatistics, 539
UpdateToDefaultStructure, 539
UpdateToMostRecentBaseVersion, 539
IntPrjfolder, 540
GetProjectFolderType, 540
IsProjectFolderType, 542
IntQlim, 542
GetQlim, 542
IntRas, 543
AddEvent, 543
AddTrigger, 543
650

---

INDEX INDEX
IsValid, 543
IntReport, 544
AddObject, 544
AddObjects, 545
CreateField, 545
CreateTable, 546
GetFieldCount, 546
GetFieldDataType, 547
GetFieldName, 547
GetObjects, 548
GetParameterValueAsDouble, 548
GetParameterValueAsInteger, 548
GetParameterValueAsString, 549
GetRowCount, 549
GetTableCount, 550
GetTableName, 550
GetValueAsDouble, 551
GetValueAsInteger, 551
GetValueAsObject, 552
GetValueAsString, 553
Reset, 554
SetDefaultValue, 554
SetValue, 555
IntRunarrange, 556
GetSwitchStatus, 556
IntScenario, 556
Activate, 556
Apply, 557
ApplySelective, 557
Deactivate, 558
DiscardChanges, 558
GetObjects, 558
GetOperationValue, 558
ReleaseMemory, 559
Save, 559
SetOperationValue, 559
IntScensched, 560
Activate, 560
Deactivate, 560
DeleteRow, 560
GetScenario, 561
GetStartEndTime, 561
SearchScenario, 561
IntScheme, 562
Activate, 562
Consolidate, 562
Deactivate, 562
GetActiveScheduler, 563
IsActive, 563
NewStage, 563
IntSscheduler, 564
Activate, 564
Deactivate, 564
Update, 564
IntSstage, 565
Activate, 565
ApplyChanges, 565
CreateStageObject, 565
EnableDiffMode, 566
GetScheme, 566
GetVariation, 566
IsExcluded, 566
PrintModifications, 567
ReadValue, 567
WriteValue, 567
IntSubset, 568
Apply, 568
ApplySelective, 568
Clear, 569
GetConfiguration, 569
GetObjects, 569
IntSym, 569
ConvertGeometriesToMDLString, 569
IntTemplate, 570
PackExternalReferences, 570
IntThrating, 570
GetCriticalTimePhase, 570
GetRating, 571
Resize, 571
IntUrl, 571
View, 571
IntUser, 572
Purge, 572
SetPassword, 572
TerminateSession, 572
IntUserman, 573
CreateGroup, 573
CreateUser, 573
GetGroups, 573
GetUsers, 574
UpdateGroups, 574
IntVec, 574
Get, 574
Init, 574
Max, 575
Mean, 575
Min, 575
Resize, 575
Save, 575
Set, 576
Size, 576
Sort, 576
IntVecobj, 577
Get, 577
Resize, 577
Save, 577
Search, 578
Set, 578
Size, 578
IntVersion, 578
CreateDerivedProject, 579
GetDerivedProjects, 579
651

---

INDEX INDEX
GetHistoricalProject, 579
Rollback, 579
IntViewbookmark, 580
JumpTo, 580
UpdateFromCurrentView, 580
Invert
IntMat, 519
InvertMatrix
Mathematical Functions, 55
IsAC
ComLdf, 341
IsActive
IntScheme, 563
IsAdditionalResultsFlagSetForCommand
ComTasks, 386
IsAttributeModeInternal
Application Methods, 31
IsAutomaticCalculationResetEnabled
Environment Functions, 51
IsBalanced
ComLdf, 341
IsBreaker
ElmCoup, 109
IsCable
ElmLne, 125
ElmLnesec, 126
TypLne, 615
IsCalcRelevant
General Object Methods, 82
IsClosed
ElmCoup, 109
ElmGndswt, 119
SetTabgroup, 436
StaCubic, 203
StaSwitch, 271
IsCommandIgnored
ComTasks, 386
IsConnected
ComStationware, 381
ElmGenstat, 117
ElmPvsys, 132
ElmSym, 163
StaCubic, 203
IsDC
ComLdf, 341
IsDeleted
General Object Methods, 82
IsDguv
ComArcreport, 286
IsEarthed
General Object Methods, 83
IsElectrEquivalent
ElmTerm, 171
IsEncrypted
ComDpl, 328
TypQdsl, 617
IsEnergized
General Object Methods, 83
IsEpri
ComArcreport, 287
IsEquivalent
ElmTerm, 171
IsExcluded
IntSstage, 566
IsFinalEchoOnEnabled
Environment Functions, 51
IsFrozen
SetDesktop, 414
IsHidden
General Object Methods, 83
IsInFeeder
General Object Methods, 83
IsInMainWindow
SetTabgroup, 436
IsInStudyTime
IntOutage, 526
IsInStudytime
IntOutage, 526
IsInternalNodeInStation
ElmTerm, 172
IsLastIterationFeasible
ComTransfer, 394
IsLdfValid
Application Methods, 32
IsNAN
Application Methods, 32
IsNetCoupling
ElmLne, 125
IsNetworkDataFolder
General Object Methods, 84
IsNode
General Object Methods, 84
IsObjectActive
General Object Methods, 85
IsObjectModifiedByVariation
General Object Methods, 85
Isolate
General Object Methods, 86
IsOpen
ElmCoup, 109
ElmGndswt, 119
StaSwitch, 272
IsOpened
SetDesktop, 414
IsOutOfService
General Object Methods, 86
IsPQ
ElmAsm, 99
IsProjectFolderType
IntPrjfolder, 542
IsQuadBooster
ElmTr2, 176
652

---

INDEX INDEX
ElmTr3, 180
ElmTr4, 185
ElmTrmult, 191
IsReducible
General Object Methods, 86
IsRmsValid
Application Methods, 32
IsScenarioAttribute
Application Methods, 32
IsShcValid
Application Methods, 33
IsShortCircuited
General Object Methods, 87
IsSimValid
Application Methods, 33
IsSplitting
ElmBoundary, 105
IsStarted
ElmRelay, 136
IsStatusBitSet
StaExtbrkmea, 205
StaExtcmdmea, 210
StaExtdatmea, 215
StaExtfmea, 220
StaExtfuelmea, 225
StaExtimea, 230
StaExtpfmea, 236
StaExtpmea, 241
StaExtqmea, 246
StaExtsmea, 251
StaExttapmea, 256
StaExtv3mea, 262
StaExtvmea, 267
IsStatusBitSetTmp
StaExtbrkmea, 205
StaExtcmdmea, 210
StaExtdatmea, 216
StaExtfmea, 220
StaExtfuelmea, 226
StaExtimea, 231
StaExtpfmea, 236
StaExtpmea, 241
StaExtqmea, 247
StaExtsmea, 252
StaExttapmea, 257
StaExtv3mea, 262
StaExtvmea, 268
IsStudyCaseIgnored
ComTasks, 387
IsSubCurveVisible
PltOvercurrent, 592
IsValid
IntRas, 543
IsWriteCacheEnabled
Application Methods, 33
JumpTo
IntViewbookmark, 580
JumpToLastStep
ComContingency, 306
LdfEquivalentVerification
ComRed, 361
LicenceHasModule
Application Methods, 33
Load
ElmRes, 152
IntComtrade, 485
IntComtradeset, 491
LoadCimData
IntPrj, 534
LoadData
IntPrj, 535
LoadFile
ElmFile, 114
LoadMicroSCADAFile
ComLink, 342
LoadProfile
Application Methods, 35
LoadSimulationState
ComSim, 374
LoadSnapshot
ComSim, 374
LossCostAtBusTech
ComCapo, 288
Mark
IntGrflayer, 509
SetLevelvis, 422
MarkInGraphics
Application Methods, 35
General Object Methods, 87
MarkRegions
ComSimoutage, 379
Mathematical Functions, 54
GetRandomNumber, 54
GetRandomNumberEx, 55
InvertMatrix, 55
RndExp, 56
RndGetMethod, 56
RndGetSeed, 57
RndNormal, 57
RndSetup, 57
RndUnifInt, 58
RndUnifReal, 59
RndWeibull, 59
SetRandomSeed, 59
Max
IntVec, 575
MaxZoneNumberFor
ComCoordreport, 311
Mean
653

---

INDEX INDEX
IntVec, 575
MeasureLength
ElmLne, 125
Merge
ComMerge, 348
MergeToBaseProject
IntPrj, 535
MigrateAllProjects
Application Methods, 36
MigratePage
SetVipage, 443
Min
IntVec, 575
Module Functions, 2
__version__, 2
GetApplication, 2
GetApplicationExt, 3
ModuleExists
ComAddon, 284
Move
General Object Methods, 87
MoveTab
SetTabgroup, 436
MoveTabs
SetTabgroup, 437
MoveTabToMainWindow
SetTabgroup, 437
MoveTabToNewFloatingGroup
SetTabgroup, 437
MoveToLayer
IntGrf, 501
MoveToMainWindow
SetTabgroup, 437
MoveToNewFloatingWindow
SetTabgroup, 438
Multiply
IntMat, 519
NCol
ElmRes, 148
IntComtrade, 482
IntComtradeset, 489
IntMat, 517
Network Elements Methods, 93
NewStage
IntScheme, 563
Next
IntDplmap, 496
NextStepAvailable
ComShctrace, 373
NormaliseCombined
IntPrj, 535
NRow
ElmRes, 149
IntComtrade, 483
IntComtradeset, 489
IntMat, 517
NTap
ElmTr2, 176
ElmTr3, 180
ElmTr4, 185
ElmTrmult, 192
ElmVoltreg, 194
NVars
IntMon, 523
Object Methods, 64
Open
ElmCoup, 109
ElmGndswt, 119
StaSwitch, 272
OpenScriptInTab
SetDesktop, 414
OpenTextFileInTab
SetDesktop, 415
Orthogonalise
IntGrf, 501
Other Objects Methods, 445
Output Window Functions, 60
ClearOutputWindow, 60
FlushOutputWindow, 60
GetOutputWindow, 60
PrintError, 61
PrintInfo, 61
PrintPlain, 61
PrintWarn, 61
SetOutputWindowState, 61
Output Window Methods, 62
Clear, 62
Flush, 62
GetContent, 62
Print, 63
Save, 63
SetState, 63
OutputFlexibleData
Application Methods, 36
OverwriteRA
ElmSubstat, 159
OvlAlleviate
ComRel3, 363
Pack
BlkDef, 447
TypMdl, 616
PackAsMacro
BlkDef, 447
PackExternalReferences
IntPrj, 536
IntTemplate, 570
PartitionNetwork
ComCosim, 324
PasteCopy
654

---

INDEX INDEX
General Object Methods, 88
PltAxis, 580
DoAutoScale, 580
SetFont, 580
PltBiasdiff, 581
AddCurve, 581
AddCurves, 581
ClearCurves, 581
PltComplexdata, 582
AddVector, 582
ChangeColourPalette, 582
ClearVectors, 582
PltDataseries, 583
AddCurve, 583
AddXYCurve, 583
ChangeColourPalette, 584
ClearCurves, 584
GetDataSource, 584
GetIntCalcres, 584
RemoveCurve, 585
PltImpedancerx, 585
AddRelayCurve, 585
AddRelayCurves, 585
ClearRelayCurves, 586
PltLegend, 586
SetFont, 586
PltLinebarplot, 586
ChangeStyle, 587
DoAutoScale, 587
DoAutoScaleX, 587
DoAutoScaleY, 587
GetAxisX, 587
GetAxisY, 588
GetDataSeries, 588
GetDataSource, 588
GetLegend, 589
GetTitleObject, 589
SetAutoScaleModeX, 589
SetAutoScaleModeY, 589
SetAxisSharingLevelX, 589
SetAxisSharingLevelY, 590
SetScaleTypeX, 590
SetScaleTypeY, 590
SetScaleX, 591
SetScaleY, 591
PltNetgraphic, 591
ChangeStyle, 591
PltOvercurrent, 592
AddCurve, 592
AddCurves, 592
ClearCurves, 592
IsSubCurveVisible, 592
SetSubCurveVisible, 593
PltPowerpq, 593
AddRelayCurve, 594
AddRelayCurves, 594
ClearRelayCurves, 594
PltTitle, 594
SetFont, 594
PltVectorplot, 595
ChangeStyle, 595
DoAutoScale, 595
GetAxisX, 596
GetAxisY, 596
GetComplexData, 596
GetLegend, 596
GetTitleObject, 596
SetAutoScaleModeX, 596
SetAutoScaleModeY, 597
SetScaleX, 597
SetScaleY, 597
PostCommand
Application Methods, 36
PrepForUntouchedDelete
Application Methods, 37
Print
Output Window Methods, 63
SetScenario, 429
PrintAllVal
IntMon, 523
PrintCheckResults
ComLdf, 342
PrintComparisonReport
ComMerge, 348
PrintError
Output Window Functions, 61
PrintInfo
Output Window Functions, 61
PrintModifications
ComMerge, 348
IntSstage, 567
PrintPlain
Output Window Functions, 61
PrintVal
IntMon, 523
PrintWarn
Output Window Functions, 61
Purge
IntPrj, 536
IntUser, 572
SetTboxconfig, 439
PurgeObjectKeys
IntPrj, 536
PurgeUnusedObjects
General Object Methods, 89
QuickAccessAvailable
ComUcteexp, 397
ReadValue
IntSstage, 567
Rebuild
655

---

INDEX INDEX
Application Methods, 37
ReceiveData
ComLink, 343
ComOpc, 353
Reconnect
ElmGenstat, 118
ElmPvsys, 132
ElmSym, 163
ElmXnet, 196
ReductionInMemory
ComRed, 362
RelChar, 598
SetCurve, 598
Release
ElmRes, 152
IntComtrade, 485
IntComtradeset, 491
ReleaseMemory
IntScenario, 559
RelFuse, 598
GetOperatedSwitches, 598
RelLogdip, 599
GetOperatedSwitches, 599
RelLogic, 599
GetOperatedSwitches, 599
ReloadProfile
Application Methods, 37
RelToc, 600
SetCurve, 600
RelZpol, 600
AssumeCompensationFactor, 600
AssumeReRl, 600
AssumeXeXl, 601
Remove
IntDplmap, 496
IntDplvec, 498
RemoveAllConfigurations
SetDataext, 408
RemoveAllRas
ComSimoutage, 379
RemoveAnnotationElement
IntGrflayer, 509
RemoveCmdsForStudyCaseRow
ComTasks, 387
RemoveCommand
ComTasks, 387
RemoveConfiguration
SetDataext, 409
RemoveContingencies
ComSimoutage, 379
RemoveCurve
PltDataseries, 585
RemoveEvents
ComContingency, 306
ComOutage, 355
ComRel3, 363
RemoveOutages
ComRel3, 363
RemovePage
GrpPage, 468
SetDesktop, 415
RemoveParameter
CimModel, 453
CimObject, 461
IntAddonvars, 475
RemoveProjectFromCombined
IntPrj, 536
RemoveRas
ComSimoutage, 379
RemoveRatio
TypCtcore, 614
RemoveRatioByIndex
TypCtcore, 615
RemoveStudyCase
ComTasks, 388
RemoveStudyCases
ComTasks, 388
ComTececocmp, 393
RemoveSwitchEvents
IntEvt, 500
RemoveVar
IntMon, 524
RenameClass
IntAddonvars, 475
RenameParameter
IntAddonvars, 476
Report
ComDllmanager, 324
ReportUnusedObjects
General Object Methods, 89
Reset
ComMerge, 349
ComSimoutage, 379
IntDocument, 494
IntGrflayer, 509
IntReport, 554
SetLevelvis, 422
ResetAll
IntOutage, 527
ResetCalculation
Application Methods, 37
ResetDerating
ElmGenstat, 118
ElmPvsys, 133
ElmSym, 164
ResetQuickAccess
ComUcteexp, 397
ResetRA
ElmSubstat, 159
ResetReductionInMemory
ComRed, 362
ResetStatusBit
656

---

INDEX INDEX
StaExtbrkmea, 206
StaExtcmdmea, 210
StaExtdatmea, 216
StaExtfmea, 221
StaExtfuelmea, 226
StaExtimea, 231
StaExtpfmea, 236
StaExtpmea, 241
StaExtqmea, 247
StaExtsmea, 252
StaExttapmea, 257
StaExtv3mea, 262
StaExtvmea, 268
ResetStatusBitTmp
StaExtbrkmea, 206
StaExtcmdmea, 211
StaExtdatmea, 216
StaExtfmea, 221
StaExtfuelmea, 226
StaExtimea, 231
StaExtpfmea, 237
StaExtpmea, 242
StaExtqmea, 247
StaExtsmea, 252
StaExttapmea, 257
StaExtv3mea, 263
StaExtvmea, 268
ResetThirdPartyModule
BlkDef, 447
ComDpl, 328
TypQdsl, 617
ResGetData
Application Methods, 37
ResGetDescription
Application Methods, 38
ResGetFirstValidObject
Application Methods, 38
ResGetFirstValidObjectVariable
Application Methods, 38
ResGetFirstValidVariable
Application Methods, 38
ResGetIndex
Application Methods, 38
ResGetMax
Application Methods, 39
ResGetMin
Application Methods, 39
ResGetNextValidObject
Application Methods, 39
ResGetNextValidObjectVariable
Application Methods, 39
ResGetNextValidVariable
Application Methods, 39
ResGetObject
Application Methods, 39
ResGetUnit
Application Methods, 40
ResGetValueCount
Application Methods, 40
ResGetVariable
Application Methods, 40
ResGetVariableCount
Application Methods, 40
Resize
ElmBoundary, 105
IntMat, 519
IntThrating, 571
IntVec, 575
IntVecobj, 577
ResLoadData
Application Methods, 40
ResReleaseData
Application Methods, 40
ResSortToVariable
Application Methods, 40
Restore
IntPrj, 537
ResultForDirectionalBackupVariable
ComCoordreport, 311
ResultForFuseVariable
ComCoordreport, 311
ResultForInstantaneousVariable
ComCoordreport, 312
ResultForMaxCurrent
ComCoordreport, 313
ResultForNonDirectionalBackupVariable
ComCoordreport, 313
ResultForOverloadVariable
ComCoordreport, 314
ResultForOverreachVariable
ComCoordreport, 315
ResultForShortCircuitVariable
ComCoordreport, 315
ResultForZoneVariable
ComCoordreport, 316
RndExp
Mathematical Functions, 56
RndGetMethod
Mathematical Functions, 56
RndGetSeed
Mathematical Functions, 57
RndNormal
Mathematical Functions, 57
RndSetup
Mathematical Functions, 57
RndUnifInt
Mathematical Functions, 58
RndUnifReal
Mathematical Functions, 59
RndWeibull
Mathematical Functions, 59
Rollback
657

---

INDEX INDEX
IntVersion, 579
RowLbl
IntMat, 517, 520
Save
IntMat, 520
IntScenario, 559
IntVec, 575
IntVecobj, 577
Output Window Methods, 63
SaveAsRA
ElmSubstat, 159
SaveAsScenario
Application Methods, 41
SaveFile
ElmFile, 114
SaveSimulationState
ComSim, 374
SaveSnapshot
ComSim, 374
ScnFreq, 601
GetLimit, 601
GetNumberOfViolations, 601
GetValue, 602
GetVariable, 602
GetViolatedElement, 602
GetViolationTime, 602
ScnFrt, 603
GetLimit, 603
GetNumberOfViolations, 603
GetValue, 603
GetVariable, 603
GetViolatedElement, 604
GetViolationTime, 604
ScnSpeed, 604
GetLimit, 604
GetNumberOfViolations, 605
GetValue, 605
GetVariable, 605
GetViolatedElement, 605
GetViolationTime, 606
ScnSync, 606
GetLimit, 606
GetNumberOfViolations, 606
GetValue, 607
GetVariable, 607
GetViolatedElement, 607
GetViolationTime, 607
ScnVar, 608
GetLimit, 608
GetNumberOfViolations, 608
GetValue, 608
GetVariable, 609
GetViolatedElement, 609
GetViolationTime, 609
ScnVolt, 609
GetLimit, 610
GetNumberOfViolations, 610
GetValue, 610
GetVariable, 610
GetViolatedElement, 611
GetViolationTime, 611
Search
IntVecobj, 578
SearchObject
General Object Methods, 89
SearchObjectByForeignKey
Application Methods, 41
SearchObjectsByCimId
Application Methods, 41
SearchScenario
IntScensched, 561
SelectToolbox
Application Methods, 42
SendData
ComLink, 343
ComOpc, 354
SentDataStatus
ComLink, 343
Set
IntMat, 520
IntVec, 576
IntVecobj, 578
SetActiveModule
ComAddon, 285
SetAdaptX
SetDesktop, 416
SetVipage, 443
VisPath, 620
SetAdaptY
VisPath, 620
SetAdditionalResultsFlagForCommand
ComTasks, 389
SetAsDefault
ElmRes, 152
SetAssociationValue
CimModel, 454
CimObject, 462
SetAttribute
General Object Methods, 89
SetAttributeEnumeration
CimModel, 455
CimObject, 463, 464
SetAttributeInRootAndStageObjects
Application Methods, 42
General Object Methods, 90
SetAttributeLength
General Object Methods, 90
SetAttributeModeInternal
Application Methods, 42
SetAttributes
General Object Methods, 90
658

---

INDEX INDEX
SetAttributeShape
General Object Methods, 91
SetAttributeValue
CimModel, 455, 456
CimObject, 464, 465
SetAuthorityUri
ComGridtocim, 335
SetAutoAssignmentForAll
ComMerge, 349
SetAutomaticCalculationResetEnabled
Environment Functions, 51
SetAutoScaleModeX
GrpPage, 468
PltLinebarplot, 589
PltVectorplot, 596
SetAutoScaleModeY
GrpPage, 469
PltLinebarplot, 589
PltVectorplot, 597
SetAutoScaleX
SetDesktop, 416
SetVipage, 443
SetAxisSharingLevelX
PltLinebarplot, 589
SetAxisSharingLevelY
PltLinebarplot, 590
SetBatchMode
ComUcte, 394
SetBoundaries
ComGridtocim, 336
SetCluster, 399
CalcCluster, 399
GetNumberOfClusters, 399
SetColouring
SetColscheme, 401
SetColscheme, 400
GetAlarmColouringMode, 400
GetColouringMode, 400
GetEnergisingColouringMode, 400
SetColouring, 401
SetFilter, 405
SetColumnLabel
IntMat, 521
SetConstraint
IntAddonvars, 476
SetCurve
RelChar, 598
RelToc, 600
SetDatabase, 407
EmptyCache, 407
SetDataext, 407
AddConfiguration, 407
GetConfiguration, 408
GetConfigurations, 408
RemoveAllConfigurations, 408
RemoveConfiguration, 409
SetDefaultValue
IntReport, 554
SetDeskpage, 409
Close, 409
Show, 409
SetDesktop, 410
AddPage, 410
BeginTabGroup, 411
Close, 411
CloseAllTemporaryTabs, 411
DoAutoScaleX, 412
EndTabGroup, 412
Freeze, 412
GetActivePage, 412
GetCanvasSize, 412
GetPage, 413
GetSplitOrientation, 413
GetTabGroups, 414
IsFrozen, 414
IsOpened, 414
OpenScriptInTab, 414
OpenTextFileInTab, 415
RemovePage, 415
SetAdaptX, 416
SetAutoScaleX, 416
SetResults, 416
SetScaleX, 417
SetSplitOrientation, 417
SetViewArea, 417
SetXVar, 418
Show, 418
Unfreeze, 418
WriteWMF, 419
ZoomAll, 419
SetDetailed
ElmLne, 125
SetDisplayedButtons
SetTboxconfig, 439
SetDistrstate, 419
CalcCluster, 419
SetElms
StoMaint, 611
SetEnableUserBreak
Environment Functions, 53
SetExternalObject
ComDpl, 328
ComPython, 359
SetFileName
ComSvgexport, 381
ComSvgimport, 382
SetFilt, 420
Get, 420
SetFilter
SetColscheme, 405
SetFinalEchoOnEnabled
Environment Functions, 52
659

---

INDEX INDEX
SetFont
PltAxis, 580
PltLegend, 586
PltTitle, 594
SetFontFor
IntGrfnet, 512
SetPrj, 427
SetGeoCoordinateSystem
IntPrj, 537
SetGraphicUpdate
Environment Functions, 52
SetGridSelection
ComUcteexp, 398
SetGridsToExport
ComGridtocim, 336
SetGuiUpdateEnabled
Environment Functions, 52
SetIgnoreFlagForCommand
ComTasks, 389
SetIgnoreFlagForStudyCase
ComTasks, 390
SetImpedance
ElmRelay, 136
SetInputParameterDouble
ComDpl, 329
ComPython, 360
SetInputParameterInt
ComDpl, 329
ComPython, 360
SetInputParameterString
ComDpl, 330
ComPython, 361
SetInterfaceVersion
Application Methods, 43
SetLayerVisibility
IntGrfnet, 513
SetLayoutMode
GrpPage, 469
SetLevelvis, 420
AdaptWidth, 420
Align, 420
ChangeFont, 421
ChangeLayer, 421
ChangeRefPoints, 421
ChangeWidthVisibilityAndColour, 422
CreateLayer, 422
Mark, 422
Reset, 422
SetLimits
ComSimoutage, 380
SetLoadScaleAbsolute
ElmZone, 199
SetLvscale, 423
AddCalcRelevantCoincidenceDefinitions, 423
SetMaxI
ElmRelay, 137
SetMaxIearth
ElmRelay, 137
SetMeaValue
StaExtbrkmea, 206
StaExtcmdmea, 211
StaExtdatmea, 216
StaExtfmea, 221
StaExtfuelmea, 226
StaExtimea, 231
StaExtpfmea, 237
StaExtpmea, 242
StaExtqmea, 247
StaExttapmea, 257
StaExtv3mea, 263
StaExtvmea, 268
SetMinI
ElmRelay, 137
SetMinIearth
ElmRelay, 137
SetNumSlave
SetParalman, 423
SetObj
ElmRes, 152
SetObject
ComSvgexport, 381
ComSvgimport, 382
SetObjects
ComSvgexport, 382
SetObjectsToCompare
ComMerge, 349
SetObjs
ComOutage, 355
SetOldDistributeLoadMode
ComLdf, 342
SetOPCReceiveQuality
ComLink, 343
SetOperationValue
IntScenario, 559
SetOutOfService
ElmRelay, 138
SetOutputWindowState
Output Window Functions, 61
SetParalman, 423
GetNumSlave, 423
SetNumSlave, 423
SetTransfType, 424
SetParameter
ComReport, 367
SetPassword
IntUser, 572
SetPath, 424
AllBreakers, 424
AllClosedBreakers, 424
AllOpenBreakers, 425
AllProtectionDevices, 425
Create, 425
660

---

INDEX INDEX
CreateTimeOvercurrentPlot, 425
GetAll, 426
GetBranches, 426
GetBuses, 426
GetPathFolder, 426
SetPosition
ElmTrain, 185
SetPrimaryTap
StaCt, 200
SetPrj, 427
GetFontID, 427
SetFontFor, 427
SetProgressBarUpdatesEnabled
Environment Functions, 53
SetRA
ElmSubstat, 160
SetRandomSeed
Mathematical Functions, 59
SetRecurrence
IntPlannedout, 527
SetRescheduleFlag
Environment Functions, 52
SetResults
GrpPage, 469
SetDesktop, 416
SetVipage, 444
SetResultsFolder
ComTasks, 390
SetRowLabel
IntMat, 521
SetScaleTypeX
GrpPage, 469
PltLinebarplot, 590
SetScaleTypeY
GrpPage, 470
PltLinebarplot, 590
SetScaleX
GrpPage, 470
PltLinebarplot, 591
PltVectorplot, 597
SetDesktop, 417
SetVipage, 444
VisPath, 620
SetScaleY
GrpPage, 470
PltLinebarplot, 591
PltVectorplot, 597
VisPath, 620
SetScenario, 428
Check, 428
Default, 429
Print, 429
SetSelect, 429
AddRef, 429
All, 430
AllAsm, 430
AllBars, 430
AllBreakers, 430
AllClosedBreakers, 430
AllElm, 430
AllLines, 431
AllLoads, 431
AllOpenBreakers, 431
AllSym, 431
AllTypLne, 431
Clear, 432
GetAll, 432
SetShowAllUsers
Application Methods, 43
SetSplitOrientation
SetDesktop, 417
SetState
Output Window Methods, 63
SetStatus
StaExtbrkmea, 206
StaExtcmdmea, 211
StaExtdatmea, 217
StaExtfmea, 221
StaExtfuelmea, 227
StaExtimea, 232
StaExtpfmea, 237
StaExtpmea, 243
StaExtqmea, 248
StaExtsmea, 252
StaExttapmea, 258
StaExtv3mea, 263
StaExtvmea, 269
SetStatusBit
StaExtbrkmea, 207
StaExtcmdmea, 212
StaExtdatmea, 217
StaExtfmea, 222
StaExtfuelmea, 227
StaExtimea, 233
StaExtpfmea, 238
StaExtpmea, 243
StaExtqmea, 249
StaExtsmea, 253
StaExttapmea, 259
StaExtv3mea, 264
StaExtvmea, 270
SetStatusBitTmp
StaExtbrkmea, 207
StaExtcmdmea, 212
StaExtdatmea, 218
StaExtfmea, 222
StaExtfuelmea, 228
StaExtimea, 233
StaExtpfmea, 238
StaExtpmea, 244
StaExtqmea, 249
StaExtsmea, 253
661

---

INDEX INDEX
StaExttapmea, 259
StaExtv3mea, 264
StaExtvmea, 270
SetStatusTmp
StaExtbrkmea, 208
StaExtcmdmea, 212
StaExtdatmea, 218
StaExtfmea, 223
StaExtfuelmea, 228
StaExtimea, 233
StaExtpfmea, 238
StaExtpmea, 244
StaExtqmea, 249
StaExtsmea, 254
StaExttapmea, 259
StaExtv3mea, 264
StaExtvmea, 270
SetStudyTime
IntCase, 479
SetStyle
SetVipage, 444
SetSubCurveVisible
PltOvercurrent, 593
SetSubElmResKey
ElmRes, 153
SetSwitchShcEventMode
ComLink, 344
SetSymbolComponentVisibility
IntGrfnet, 513
SetTabgroup, 432
Activate, 432
Close, 433
CloseTab, 433
ExportAllReportDocuments, 433
ExportAllTableReports, 434
GetTabCount, 434
GetTabObject, 434
GetTabTitle, 435
GetTabType, 435
IsClosed, 436
IsInMainWindow, 436
MoveTab, 436
MoveTabs, 437
MoveTabToMainWindow, 437
MoveTabToNewFloatingGroup, 437
MoveToMainWindow, 437
MoveToNewFloatingWindow, 438
SetTboxconfig, 438
Check, 438
GetAvailableButtons, 438
GetDisplayedButtons, 438
Purge, 439
SetDisplayedButtons, 439
SetThirdPartyModule
BlkDef, 447
ComDpl, 330
TypQdsl, 618
SetTile
SetVipage, 444
SetTime, 439
Date, 439
GetTimeUTC, 440
SetTime, 440
SetTimeUTC, 440
Time, 440
SetTime
ElmRelay, 138
SetTime, 440
SetTimeUTC
SetTime, 440
Settings Methods, 399
SetTransfType
SetParalman, 424
SetUser, 441
GetNumProcesses, 441
SetUserBreakEnabled
Environment Functions, 53
SetUserDefined
VisValue, 624
SetValue
IntReport, 555
SetViewArea
SetDesktop, 417
SetVipage, 441
Close, 441
CreateVI, 442
DoAutoScaleX, 442
DoAutoScaleY, 442
GetOrInsertPlot, 442
InsertPlot, 442
MigratePage, 443
SetAdaptX, 443
SetAutoScaleX, 443
SetResults, 444
SetScaleX, 444
SetStyle, 444
SetTile, 444
SetXVar, 445
Show, 445
SetWriteCacheEnabled
Application Methods, 44
SetXVar
SetDesktop, 418
SetVipage, 445
Show
Application Methods, 44
GrpPage, 470
IntGrfnet, 514
SetDeskpage, 409
SetDesktop, 418
SetVipage, 445
ShowBrowser
662

---

INDEX INDEX
ComMerge, 349
ShowEditDialog
General Object Methods, 91
ShowModalBrowser
Dialogue Boxes Functions, 48
ShowModalSelectBrowser
Dialogue Boxes Functions, 49
ShowModalSelectTree
General Object Methods, 91
ShowModelessBrowser
Dialogue Boxes Functions, 49
SimEquivalentVerification
ComRed, 362
Size
IntDplmap, 497
IntDplvec, 499
IntVec, 576
IntVecobj, 578
SizeX
ElmRes, 149
IntComtrade, 483
IntComtradeset, 489
IntMat, 517
SizeY
ElmRes, 148
IntComtrade, 482
IntComtradeset, 489
IntMat, 517
slotupd
ElmComp, 107
ElmRelay, 139
SlotUpdate
ElmComp, 107
ElmRelay, 139
SnapToGrid
IntGrf, 502
Sort
IntDplvec, 499
IntVec, 576
SortAccordingToColumn
ElmRes, 153
IntComtrade, 485
IntComtradeset, 491
SortToColum
IntMat, 521
SortToColumn
IntMat, 521
SplitLine
Application Methods, 44
StaCt, 200
SetPrimaryTap, 200
StaCubic, 200
GetAll, 200
GetBranch, 201
GetConnectedMajorNodes, 201
GetConnections, 201
GetNearestBusbars, 202
GetPathToNearestBusbar, 202
IsClosed, 203
IsConnected, 203
StaExtbrkmea, 204
CopyExtMeaStatusToStatusTmp, 204
GetMeaValue, 204
GetStatus, 204
GetStatusTmp, 205
InitTmp, 205
IsStatusBitSet, 205
IsStatusBitSetTmp, 205
ResetStatusBit, 206
ResetStatusBitTmp, 206
SetMeaValue, 206
SetStatus, 206
SetStatusBit, 207
SetStatusBitTmp, 207
SetStatusTmp, 208
UpdateControl, 208
UpdateCtrl, 208
StaExtcmdmea, 209
CopyExtMeaStatusToStatusTmp, 209
GetMeaValue, 209
GetStatus, 209
GetStatusTmp, 210
InitTmp, 210
IsStatusBitSet, 210
IsStatusBitSetTmp, 210
ResetStatusBit, 210
ResetStatusBitTmp, 211
SetMeaValue, 211
SetStatus, 211
SetStatusBit, 212
SetStatusBitTmp, 212
SetStatusTmp, 212
UpdateControl, 213
UpdateCtrl, 213
StaExtdatmea, 214
CopyExtMeaStatusToStatusTmp, 214
CreateEvent, 214
GetMeaValue, 214
GetStatus, 215
GetStatusTmp, 215
InitTmp, 215
IsStatusBitSet, 215
IsStatusBitSetTmp, 216
ResetStatusBit, 216
ResetStatusBitTmp, 216
SetMeaValue, 216
SetStatus, 217
SetStatusBit, 217
SetStatusBitTmp, 218
SetStatusTmp, 218
UpdateControl, 218
UpdateCtrl, 218
663

---

INDEX INDEX
StaExtfmea, 219
CopyExtMeaStatusToStatusTmp, 219
GetMeaValue, 219
GetStatus, 220
GetStatusTmp, 220
InitTmp, 220
IsStatusBitSet, 220
IsStatusBitSetTmp, 220
ResetStatusBit, 221
ResetStatusBitTmp, 221
SetMeaValue, 221
SetStatus, 221
SetStatusBit, 222
SetStatusBitTmp, 222
SetStatusTmp, 223
UpdateControl, 223
UpdateCtrl, 223
StaExtfuelmea, 224
CopyExtMeaStatusToStatusTmp, 224
GetMeaValue, 224
GetStatus, 225
GetStatusTmp, 225
InitTmp, 225
IsStatusBitSet, 225
IsStatusBitSetTmp, 226
ResetStatusBit, 226
ResetStatusBitTmp, 226
SetMeaValue, 226
SetStatus, 227
SetStatusBit, 227
SetStatusBitTmp, 228
SetStatusTmp, 228
UpdateControl, 228
UpdateCtrl, 228
StaExtimea, 229
CopyExtMeaStatusToStatusTmp, 229
GetMeaValue, 229
GetStatus, 230
GetStatusTmp, 230
InitTmp, 230
IsStatusBitSet, 230
IsStatusBitSetTmp, 231
ResetStatusBit, 231
ResetStatusBitTmp, 231
SetMeaValue, 231
SetStatus, 232
SetStatusBit, 233
SetStatusBitTmp, 233
SetStatusTmp, 233
UpdateControl, 233
UpdateCtrl, 234
StaExtpfmea, 234
CopyExtMeaStatusToStatusTmp, 235
GetMeaValue, 235
GetStatus, 235
GetStatusTmp, 235
InitTmp, 236
IsStatusBitSet, 236
IsStatusBitSetTmp, 236
ResetStatusBit, 236
ResetStatusBitTmp, 237
SetMeaValue, 237
SetStatus, 237
SetStatusBit, 238
SetStatusBitTmp, 238
SetStatusTmp, 238
UpdateControl, 239
UpdateCtrl, 239
StaExtpmea, 239
CopyExtMeaStatusToStatusTmp, 240
GetMeaValue, 240
GetStatus, 240
GetStatusTmp, 241
InitTmp, 241
IsStatusBitSet, 241
IsStatusBitSetTmp, 241
ResetStatusBit, 241
ResetStatusBitTmp, 242
SetMeaValue, 242
SetStatus, 243
SetStatusBit, 243
SetStatusBitTmp, 244
SetStatusTmp, 244
UpdateControl, 244
UpdateCtrl, 244
StaExtqmea, 245
CopyExtMeaStatusToStatusTmp, 245
GetMeaValue, 245
GetStatus, 246
GetStatusTmp, 246
InitTmp, 246
IsStatusBitSet, 246
IsStatusBitSetTmp, 247
ResetStatusBit, 247
ResetStatusBitTmp, 247
SetMeaValue, 247
SetStatus, 248
SetStatusBit, 249
SetStatusBitTmp, 249
SetStatusTmp, 249
UpdateControl, 250
UpdateCtrl, 250
StaExtsmea, 250
CopyExtMeaStatusToStatusTmp, 251
GetStatus, 251
GetStatusTmp, 251
InitTmp, 251
IsStatusBitSet, 251
IsStatusBitSetTmp, 252
ResetStatusBit, 252
ResetStatusBitTmp, 252
SetStatus, 252
664

---

INDEX INDEX
SetStatusBit, 253
SetStatusBitTmp, 253
SetStatusTmp, 254
UpdateControl, 254
UpdateCtrl, 254
StaExttapmea, 255
CopyExtMeaStatusToStatusTmp, 255
GetMeaValue, 255
GetStatus, 256
GetStatusTmp, 256
InitTmp, 256
IsStatusBitSet, 256
IsStatusBitSetTmp, 257
ResetStatusBit, 257
ResetStatusBitTmp, 257
SetMeaValue, 257
SetStatus, 258
SetStatusBit, 259
SetStatusBitTmp, 259
SetStatusTmp, 259
UpdateControl, 260
UpdateCtrl, 260
StaExtv3mea, 260
CopyExtMeaStatusToStatusTmp, 261
GetMeaValue, 261
GetStatus, 261
GetStatusTmp, 261
InitTmp, 262
IsStatusBitSet, 262
IsStatusBitSetTmp, 262
ResetStatusBit, 262
ResetStatusBitTmp, 263
SetMeaValue, 263
SetStatus, 263
SetStatusBit, 264
SetStatusBitTmp, 264
SetStatusTmp, 264
UpdateControl, 265
UpdateCtrl, 265
StaExtvmea, 266
CopyExtMeaStatusToStatusTmp, 266
GetMeaValue, 266
GetStatus, 267
GetStatusTmp, 267
InitTmp, 267
IsStatusBitSet, 267
IsStatusBitSetTmp, 268
ResetStatusBit, 268
ResetStatusBitTmp, 268
SetMeaValue, 268
SetStatus, 269
SetStatusBit, 270
SetStatusBitTmp, 270
SetStatusTmp, 270
UpdateControl, 270
UpdateCtrl, 271
StartTrace
ComContingency, 306
ComOutage, 355
StaSwitch, 271
Close, 271
IsClosed, 271
IsOpen, 272
Open, 272
StatFileGetXrange
Application Methods, 45
StatFileResetXrange
Application Methods, 45
StatFileSetXrange
Application Methods, 45
Station Elements Methods, 200
StoMaint, 611
SetElms, 611
StopTrace
ComContingency, 307
ComOutage, 356
SubscribeProjectReadOnly
IntPrj, 537
SubscribeProjectReadWrite
IntPrj, 537
SwitchOff
General Object Methods, 92
SwitchOn
General Object Methods, 92
TerminateSession
IntUser, 572
Time
SetTime, 440
TopologyForDirectionalBackupVariable
ComCoordreport, 317
TopologyForFuseVariable
ComCoordreport, 317
TopologyForInstantaneousVariable
ComCoordreport, 318
TopologyForMaxCurrent
ComCoordreport, 318
TopologyForNonDirectionalBackupVariable
ComCoordreport, 318
TopologyForOverloadVariable
ComCoordreport, 319
TopologyForOverreachVariable
ComCoordreport, 319
TopologyForShortCircuitVariable
ComCoordreport, 320
TopologyForZoneVariable
ComCoordreport, 320
TotalLossCost
ComCapo, 289
TransferDirectionalBackupResultsTo
ComCoordreport, 321
TransferNonDirectionalBackupResultsTo
665

---

INDEX INDEX
ComCoordreport, 321
TransferOverreachResultsTo
ComCoordreport, 322
TransferResultsTo
ComCoordreport, 323
TransferZoneResultsTo
ComCoordreport, 323
TransformGeoCoordinates
IntPrj, 538
TransformToGeographicCoordinateSystem
IntPrj, 538
TriCont, 612
GetOrCreateTrigger, 612
TriDisc, 612
GetOrCreateTrigger, 612
TriFile, 612
GetOrCreateTrigger, 612
TriVal, 613
GetOrCreateTrigger, 613
TypAsmo, 613
CalcElParams, 613
TypCtcore, 614
AddRatio, 614
RemoveRatio, 614
RemoveRatioByIndex, 615
TypLne, 615
IsCable, 615
TypMdl, 615
Check, 615
Compile, 616
Pack, 616
TypQdsl, 616
Encrypt, 617
IsEncrypted, 617
ResetThirdPartyModule, 617
SetThirdPartyModule, 618
TypTr2, 618
GetZeroSequenceHVLVT, 618
Unfreeze
SetDesktop, 418
UnsubscribeProject
IntPrj, 538
Update
ChaVecfile, 448
ComSimoutage, 380
ElmBmu, 104
ElmBoundary, 106
ElmBranch, 106
ElmCabsys, 107
ElmTow, 172
IntDplmap, 497
IntSscheduler, 564
UpdateAnnotationElement
IntGrflayer, 510
UpdateControl
StaExtbrkmea, 208
StaExtcmdmea, 213
StaExtdatmea, 218
StaExtfmea, 223
StaExtfuelmea, 228
StaExtimea, 233
StaExtpfmea, 239
StaExtpmea, 244
StaExtqmea, 250
StaExtsmea, 254
StaExttapmea, 260
StaExtv3mea, 265
StaExtvmea, 270
UpdateCtrl
StaExtbrkmea, 208
StaExtcmdmea, 213
StaExtdatmea, 218
StaExtfmea, 223
StaExtfuelmea, 228
StaExtimea, 234
StaExtpfmea, 239
StaExtpmea, 244
StaExtqmea, 250
StaExtsmea, 254
StaExttapmea, 260
StaExtv3mea, 265
StaExtvmea, 271
UpdateFromCurrentView
IntViewbookmark, 580
UpdateGroups
IntUserman, 574
UpdateStatistics
IntPrj, 539
UpdateSubstationTerminals
ElmTerm, 172
UpdateTableReports
Dialogue Boxes Functions, 50
UpdateTablesByCalcPeriod
ComTececo, 391
UpdateToDefaultStructure
IntPrj, 539
UpdateToMostRecentBaseVersion
IntPrj, 539
ValidateConstraints
ComRel3, 364
View
IntDocument, 494
IntUrl, 571
VisPath, 619
Clear, 619
DoAutoScaleX, 619
DoAutoScaleY, 619
SetAdaptX, 620
SetAdaptY, 620
SetScaleX, 620
666

---

INDEX INDEX
SetScaleY, 620
VisPcompdiffplt, 621
AddRelay, 621
AddRelays, 621
CentreOrigin, 621
Clear, 622
DoAutoScaleX, 622
DoAutoScaleY, 622
VisPlottz, 622
AddRelay, 622
AddRelays, 623
Clear, 623
DoAutoScaleX, 623
DoAutoScaleY, 623
VisValue, 624
SetUserDefined, 624
WereModificationsFound
ComMerge, 349
Write
ElmRes, 153
WriteChangesToDb
Application Methods, 46
General Object Methods, 93
WriteDraw
ElmRes, 154
WriteValue
IntSstage, 567
WriteWMF
SetDesktop, 419
ZeroDerivative
ComInc, 339
ZoomAll
SetDesktop, 419
667