Power system operation and control center with world map and data dashboards on monitors

# C2 Power system operation and control

# Power system restoration accounting for a rapidly changing power system and generation mix

cigre logo
**TECHNICAL BROCHURES**
August 2023 - Reference 911

TECHNICAL BROCHURE

# Power system restoration accounting for a rapidly changing power system and generation mix

## WG C2.26

### Members

<table>
  <tbody>
    <tr>
        <td>B. BADRZADEH, Convenor</td>
        <td>AU</td>
    </tr>
    <tr>
        <td>D. SPOOR</td>
        <td>AU</td>
    </tr>
    <tr>
        <td>P. VAN MEIRHAEGHE</td>
        <td>BE</td>
    </tr>
    <tr>
        <td>R. GUNASEKARA</td>
        <td>CA</td>
    </tr>
    <tr>
        <td>R. LIU</td>
        <td>CN</td>
    </tr>
    <tr>
        <td>R. KREBS</td>
        <td>DE</td>
    </tr>
    <tr>
        <td>M. AGUADO</td>
        <td>FR</td>
    </tr>
    <tr>
        <td>D. GUTSCHOW</td>
        <td>GB</td>
    </tr>
    <tr>
        <td>P. MUKHERJEE</td>
        <td>IN</td>
    </tr>
    <tr>
        <td>H. PUSTJENS</td>
        <td>NL</td>
    </tr>
    <tr>
        <td>M. BULUT</td>
        <td>TR</td>
    </tr>
    <tr>
        <td>M. HIGGINSON</td>
        <td>US</td>
    </tr>
    <tr>
        <td>V. SINGHVI</td>
        <td>US</td>
    </tr>
  </tbody>
</table>
<table>
  <tbody>
    <tr>
        <td>C. NORONHA</td>
        <td>AU</td>
    </tr>
    <tr>
        <td>S. ZABIHI</td>
        <td>AU</td>
    </tr>
    <tr>
        <td>A. GUARINI</td>
        <td>BR</td>
    </tr>
    <tr>
        <td>L. KOTHALAWALA</td>
        <td>CA</td>
    </tr>
    <tr>
        <td>P. HINKEL</td>
        <td>DE</td>
    </tr>
    <tr>
        <td>A.-J. NIKKILÄ</td>
        <td>FI</td>
    </tr>
    <tr>
        <td>D. AUTY</td>
        <td>GB</td>
    </tr>
    <tr>
        <td>S. MCGUINNESS</td>
        <td>IE</td>
    </tr>
    <tr>
        <td>R. PORWAL</td>
        <td>IN</td>
    </tr>
    <tr>
        <td>I. HANST</td>
        <td>NL</td>
    </tr>
    <tr>
        <td>N. NZUZA</td>
        <td>SA</td>
    </tr>
    <tr>
        <td>C-C. LIU</td>
        <td>US</td>
    </tr>
  </tbody>
</table>

decorative green and blue wave graphic

**Copyright © 2023**

“All rights to this Technical Brochure are retained by CIGRE. It is strictly prohibited to reproduce or provide this publication in any form or by any means to any third party. No part of this publication may be reproduced or utilized without permission from CIGRE”.

**Disclaimer notice**

“CIGRE gives no warranty or assurance about the contents of this publication, nor does it accept any responsibility, as to the accuracy or exhaustiveness of the information. All implied warranties and conditions are excluded to the maximum extent permitted by law”.

CIGRE logo

ISBN : 978-2-85873-616-4

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# Executive summary

Many power systems around the world are experiencing a rapid uptake of inverter-based resources (IBR), both in the form of large-scale generation and distributed energy resources (DER). This often coincides with a reduction in the number of online synchronous generators. IBRs and synchronous generators have different performance characteristics from several perspectives including the dynamic performance, and most notably the black start performance.

Interactions between various power system components, both the primary and secondary (protection systems), pertaining to system restoration are generally more complex than those occurring during day-to-day operation and system intact conditions. These interactions are becoming more complex as the IBR share increases in the power system due to their use of more sophisticated and flexible control systems.

The complexity of the interactions due to changes in generation mix is compounded by the impact of the extensive role played by power electronics and the adoption of a broad range of sensors across the power delivery system and information technologies for real time management. As the relationship between the physical grid and IT systems becomes intertwined. This, in turn, means the increasing importance of accounting for cyberattacks from the standpoints of system restoration planning and operation.

Black start capability is provided by generators with the capability to start, or remain in service, without electricity being provided from the grid. These generators must then energise sections of the transmission and distribution networks, and restart other large generators. Not all synchronous generators have this capability, and the vast majority of currently installed IBRs do not have this capability. While rare, the extent of the impact of blackout events is such that acquiring a specific quantity and quality of black start sources is essential as it enables timely restoration of supply following a major supply disruption including a black system event. Furthermore, the frequency and severity of such events have been increasing in recent times due to the impact of climate change and aging infrastructure among other factors. The continued security of the power system, at the lowest cost to consumers, is possible only if sufficient black start sources are in place. Without such a capability there is no guarantee that the power system can fully recover even within days after a major supply disruption. Whilst enhancements in system resilience reduces the likelihood of a blackout, it cannot eliminate the risk of a blackout and its consequences. The provision of black start capability therefore remains an essential part of ensuring the overall system resilience during the energy transition because of the impact of IBRs.

System operators develop plans, procedures, and resources available to restore the power system following a partial or total shutdown. Successful power system restoration requires the use of a wide range of complementary analytical tools. These range from determining power system restoration in a planning horizon of several years ahead, to reliable implementation of restoration plans in the event of an actual blackout, and the ability to deal with situations where the actual system undergoing restoration is not identical to those used for developing restoration plans. A rigorous way of identifying and assessing potential interactions between power system equipment is to undertake detailed computer modelling and analysis encompassing all generators and sections of network involved during the restoration. A higher level of details is required for this modelling compared to planning, generator connections and operational planning studies. The complexities of generation mix and IT point towards a need for planning, including data and modelling, training, and system-wide exercises and implementation of flexible system restoration. New tools and techniques for offline simulation and control room applications and training in using them has never been as important as now.

The Working Group C2.26 was formed to identify and document emerging risks on system restoration, investigate opportunities for increased utilisation of new and emerging technologies during system restoration, and enable system operators and network owners to continue executing a successful system restart as required in an environment of rapidly changing generation mix. Key considerations in this WG are lessons learned and actions taken from recent blackout events, the role of grid-following and grid-forming inverters in system restoration (either as a black starter or to support system restoration), positive and negative impacts of distributed energy resources, physical testing of black start capability at the system level, the impact of cyberattacks on system restoration, and tools and techniques for analysing system restoration including modelling and simulation of black start capability.

cigre logo <page_number>3</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

The Technical Brochure is organised as follows:

*   **Chapter 1** provides an overview of system restoration objectives and strategies, and recent considerations due to the increased uptake of large-scale IBR and DER. It also presents lessons learned and actions taken from blackout events in Australia, Brazil, India and Türkiye. Lastly, this chapter discusses relevant ongoing and concluded CIGRE activities.

*   **Chapter 2** highlights the use of various generation technologies during system restoration both as a black starter (initiating the restoration) and restoration support. The technologies considered include synchronous generators, grid-following and grid-forming inverters, and voltage source converter (VSC) and line commutated converter (LCC) HVDC links. High-level functional requirements and the information generally sought by system operators from various technologies for providing a black start or restoration support capability is also presented.

*   **Chapter 3** presents an overview of different types of loads and DER with focus on system restoration. Challenges, mitigation measures and opportunities associated with each of the loads and DER are then discussed. Specific aspects of each of the synchronous and IBR-based DER are highlighted. Cold load pick up (CLPU) is also covered in detail.

*   **Chapter 4** outlines general system restoration considerations from the network perspective. Restoration from both the transmission and distribution (including microgrids), their differences and added complexities associated with distribution restoration are overviewed. Several examples of physical black start testing involving the wider network, issues encountered and remediations applied are also presented. These includes tests done in Belgium, Finland, France, India, Netherlands, and the UK. A wide range of blackstart sources including synchronous generators, VSC HVDC, and grid-forming battery energy storage systems (BESS) and wind farms are presented in these tests.

*   **Chapter 5** focuses on communications and cybersecurity aspects of system restoration. The communication aspects include communication protocols and communication system resilience. Impact of cyberattacks during system restoration including the diagnosis, containment and restoration stages are outlined, and current gaps and further works required are highlighted

*   **Chapter 6** starts with a summary of different types of modelling tools to study system restoration, and additional details required for modelling various components such as synchronous generators, IBR, lines, and transformers. Examples of complex power system phenomena occurred historically worldwide during system restoration are shown using detailed electromagnetic transient (EMT) simulation. The chapter then discusses several simulation case studies from practical power systems worldwide discussing the potential maloperation of protective relays, the use of grid-forming inverters as a black starter, and synchronous generator self-excitation. Current and emerging tools for use in the Control Centres are then overviewed. Lastly the chapter discusses investment decision making and optimisation tools for system restoration.

cigre logo <page_number>4</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# Contents

_Toc140840116

**Figures and Illustrations** 8

**Acronyms and abbreviations** 11

**1. Background** 13
**1.1 Objectives of system restoration: present and moving forward** 13
**1.1 Functional requirements** 14
1.1.1 Black start generators 14
1.1.2 Overall power system 14
1.1.3 Substations 15
**1.2 Overview of restoration strategies** 16
1.2.1 Restoration from transmission network 16
1.2.2 Top–down 16
1.2.3 Hybrid 16
1.2.4 Example of restoration strategy in Brazilian Interconnected Power System (BIPS) 17
1.2.5 Restoration from distribution network 18
**1.3 Lessons learned and actions taken from recent international experiences** 21
**1.4 Relevant international activities** 25
1.4.1 CIGRE WG C2.23 25
1.4.2 CIGRE WG C2.25 26
1.4.3 Pacific Northwest National Laboratory 26
1.4.4 IEEE Power and Energy Society (PES) 26

**2. The use of different grid-scale generation technologies in system restoration** 27
**2.1 Black start vs restoration support** 27
**2.2 The use of synchronous machines during system restoration** 28
**2.3 The use of IBR during system restoration** 28
2.3.1 Background 28
2.3.2 The use of grid-following inverters during system restoration 29
2.3.3 The use of grid-forming inverters for system restoration 34
**2.4 The use of HVDC links** 37
2.4.1 Line commutated converter (LCC) HVDC links 37
2.4.2 Voltage Source Converters (VSC) HVDC 39
**2.5 Requirements for different generation technologies – Australian example** 40
2.5.1 Background 40
2.5.2 IBRs to provide support during restoration 41
2.5.3 IBRs to provide black start capability 41
**2.6 Information required from different generation technologies** 41
2.6.1 Generator shutdown and restart process 42
2.6.2 Communication facilities 44
2.6.3 Other technical information applicable to all generation technologies 44
2.6.4 Synchronous generators 45
2.6.5 IBRs 46

**3. Distributed energy resources and loads** 49
**3.1 Load types and challenges during system restoration** 49
3.1.1 Load block selection and prioritisation 49
3.1.2 Cold load pick-up 49
**3.2 DER types** 50
3.2.1 Synchronous generators 50
3.2.2 IBRs 51

CIGRE logo <page_number>5</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

**3.3 DER challenges during system restoration** [..........................................................................................] **51**
- 3.3.1 Synchronous DER challenges [................................................................................................] 51
- 3.3.2 Inverter-based DER challenges [.............................................................................................] 53
- 3.3.3 Mitigation measures [................................................................................................................] 55

**3.4 Positive contribution of DER during system restoration** [................................................................] **56**
- 3.4.1 Synchronous DER [..................................................................................................................] 56
- 3.4.2 Inverter-based DER [...............................................................................................................] 56

## 4. Networks [..........................................................................................................................] 57

**4.1 General considerations** [....................................................................................................................] **57**
- 4.1.1 Network synchronisation during system restoration [...............................................................] 57
- 4.1.2 Soft energisation versus hard energisation during system restoration [....................................] 57
- 4.1.3 Possible network modifications to support changing power system and generation mix [..........] 59

**4.2 Physical testing of black start capability with cranking from transmission network** [..................] **61**
- 4.2.1 Black start tests involving soft energisation in Netherlands [....................................................] 61
- 4.2.2 Ferroresonance conditions during a trial system restoration in Finnish power system [............] 68
- 4.2.3 Black start testing in Indian power system [.............................................................................] 70
- 4.2.4 Black start tests using a BESS for wind farm energisation [.....................................................] 75
- 4.2.5 Black start tests using a wind farm in Scotland [.......................................................................] 77

**4.3 Restoration from distribution networks and microgrids** [................................................................] **77**
- 4.3.1 Wide-area distributed networks [.............................................................................................] 77
- 4.3.2 Microgrids [..............................................................................................................................] 82

**4.4 Physical testing of black start capability with cranking path from distribution network** [............] **86**
- 4.4.1 Differences when restarting from the distribution network [......................................................] 86

## 5. Communications and cybersecurity [..............................................................................] 90

**5.1 Communication protocols including transmission and distribution network interactions** [...........] **90**

**5.2 Communication system resilience** [..................................................................................................] **90**
- 5.2.1 Communication resilience when using DER for restart [............................................................] 91

**5.3 System restoration under cyber attacks** [........................................................................................] **92**
- 5.3.1 Background [............................................................................................................................] 92
- 5.3.2 Cyber physical systems [..........................................................................................................] 92
- 5.3.3 Cyber attacks [.........................................................................................................................] 93
- 5.3.4 Impact of cyberattacks on system restoration [........................................................................] 93
- 5.3.5 Current gaps [..........................................................................................................................] 94
- 5.3.6 Diagnosis and containment [....................................................................................................] 94
- 5.3.7 Restoration [............................................................................................................................] 95
- 5.3.8 Further works required [...........................................................................................................] 95

## 6. Data, models and tools [..................................................................................................] 97

**6.1 Background** [......................................................................................................................................] **97**

**6.2 Power system modelling and simulation tools** [..............................................................................] **98**
- 6.2.1 Off-line EMT [...........................................................................................................................] 98
- 6.2.2 Real-time EMT simulation (RTS) [..........................................................................................] 100
- 6.2.3 Phasor-domain simulation [....................................................................................................] 105

**6.3 Level of modelling details for each power system component for restoration studies** [............] **106**
- 6.3.1 Synchronous generator [........................................................................................................] 106
- 6.3.2 IBR [.......................................................................................................................................] 107
- 6.3.3 Generating unit transformer [..................................................................................................] 107
- 6.3.4 Overhead transmission line [..................................................................................................] 108
- 6.3.5 Surge arrester [.......................................................................................................................] 109

**6.4 Examples of phenomena uncovered by power system simulation** [............................................] **109**
- 6.4.1 Transformer energisation study [............................................................................................] 109
- 6.4.2 Transmission line and cable energisation study [....................................................................] 112
- 6.4.3 Parallel line resonance [..........................................................................................................] 114
- 6.4.4 IBR reactive current injection [................................................................................................] 114
- 6.4.5 Load pick-up [.........................................................................................................................] 115
- 6.4.6 Other studies [.........................................................................................................................] 116
- 6.4.7 Protection concerns [..............................................................................................................] 117

cigre logo <page_number>6</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

**6.5 Case studies** 118
- 6.5.1 EMT studies on relay responses during restoration in the Australian NEM 118
- 6.5.2 The use of grid-forming inverters for system restoration 124
- 6.5.3 Synchronous generator self-excitation due to unexpected disconnection of inductive shunt compensation during soft-energisation 126

**6.6 Tools used in Control Centres** 127
- 6.6.1 Background 127
- 6.6.2 Operators' training 130

**6.7 Restoration process documentation tools used for planning and investment decision makings.** 132
- 6.7.1 Investment decision making 132
- 6.7.2 Optimisation 132

# 7. Conclusion 134

# 8. References 137

cigre logo <page_number>7</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# Figures and Illustrations

Figure 1-1 BIPS and its regions 17
Figure 1-2 - Total load pick-up of BIPS Regions during fluent restoration 18
Figure 1-3: Primary substation restoration Option A 19
Figure 1-4: Wider restoration strategies schematic 21
Figure 2-1 - Fluent restoration areas at Brazil’s Northeastern region 32
Figure 2-2 - Minimum configuration after the parallel and closing loop of Luiz Gonzaga and Xingó Areas 33
Figure 2-3 Controlled BESS bus voltage time profiles during black start procedure 35
Figure 2-4 The capacitive line sources 13 Mvar reactive power at the start of energisation process at no load, which decays to zero once the line is delivering real power 36
Figure 2-5 schematic diagram of Dalrymple BESS in South Australia 37
Figure 2-6 - Brazilian HVDC LCC links in operation 38
Figure 3-1 Generic CLPU model definition 50
Figure 3-2 : Models of non-controllable and controllable DER 54
Figure 3-3 – Percentage of sites disconnecting during voltage disturbances, grouped by distance from the event (figure sourced from AEMO’s ‘Behaviour of distributed resources during power system disturbances‘ report [B23]) 55
Figure 4-1 : Physical connection of Nemolink interconnector 64
Figure 4-2: Geographic overview of the test network 66
Figure 4-3: Simplified single line diagram of test network 67
Figure 4-4 : Active power consumption by Coo 3 and frequency of the test network 68
Figure 4-5 : Frequency of the test network, active power production by Coo 4 and flow on ALEGrO 68
Figure 4-6: Path of load pick-up during T1 black start 71
Figure 4-7: T1 island generation and frequency behaviour during the black start 71
Figure 4-8: Island formation for the case of providing SSP hydro power to Wanakbori thermal power station 72
Figure 4-9: Grid and island frequency as a function of time with SSP active power 72
Figure 4-10: Schematic diagram for joint black start of two gas turbine units with house load scheme of Jhanor 73
Figure 4-11: Kawas and Jhanor island and grid frequency as a function of time 73
Figure 4-12: Frequency of PS1 island during the build-up operation 74
Figure 4-13: The synchronisation of the islands. 74
Figure 4-14 – Circuit diagram of the Ringo Black-start test 76
Figure 4-15- Flow chart of dynamic studies for the RINGO black-start test 76
Figure 4-16- Onsite measurements of BESS for TEST2 and TEST3 77
Figure 4-17 Field test campus microgrid 83
Figure 4-18 Frequency responses of planned scenario 85
Figure 4-19 Real power responses of planned scenario 85
Figure 4-20 AusNet GESS installed in Melbourne 85
Figure 4-21 GESS Island Mode Operation. Upstream feeder power (Net1PAct), downstream feeder power (Fed1PAct), generator power (Gen1PAct), BESS power (Ps1PAct) and power system protection group (Fed1ProtRlyGrPAct) during transition from grid connection to islanded microgrid, microgrid system shutdown, microgrid initialisation and reconnection to the network 86
Figure 6-1: R-L circuit 98
Figure 6-2: R-C circuit 98
Figure 6-3 The architecture of real-time hardware-in-the-loop simulation with RTS 100
Figure 6-4 System restoration cranking path studied 101
Figure 6-5 System dynamic response after load energisation 101
Figure 6-6 Test case for software-based simulated relay and real hardware relay 102
Figure 6-7 Software-based simulated relay response. (a) Three phase voltage magnitude (b) Three phase current magnitude (c) Relay tripping signal 102
Figure 6-8 Real Hardware relay response. (a) Three phase voltage magnitude (b) Three phase current magnitude (c) Relay tripping signal 103
Figure 6-9 Voltage and frequency response before, at, and after the synchronisation moment in Case 1 104
Figure 6-10 Voltage and frequency response before, at, and after the synchronisation moment in Case 2 105
Figure 6-11 Example of a surge arrester V-I curve 109
Figure 6-12 Voltage dip and inrush current decay during transformer energisation 110

cigre logo <page_number>8</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Figure 6-13 Typical sustained voltage resonance................................................................................ 111
Figure 6-14 Example of conditions resulting in sympathetic inrush currents ..................................... 111
Figure 6-15 Inrush current (transformer being energised) ................................................................. 112
Figure 6-16 Example circuit displaying switching one end of a long line .......................................... 112
Figure 6-17 Typical switching transient waveform ............................................................................. 113
Figure 6-18 Voltage and reactive power showing a line charging (Ferranti) example ....................... 113
Figure 6-19 Example circuit................................................................................................................ 114
Figure 6-20 Induced voltage in an out of service line equipped with line reactors.............................. 114
Figure 6-21 Reactive power injected by the IBR during the fault ....................................................... 115
Figure 6-22 Induction motor terminal voltage and current during startup .......................................... 115
Figure 6-23 Transformer terminal voltages of the stuck phase .......................................................... 116
Figure 6-24: An example of a circuit with a generator and a cable. ................................................... 116
Figure 6-25: Generator zero missing current ..................................................................................... 116
Figure 6-26: Voltage waveforms during a single line ground fault ..................................................... 117
Figure 6-27 Simplified single line diagram of a trip-to-house-load black start unit energising larger
generating unit transformers .............................................................................................................. 118
Figure 6-28 Black start generator field voltage, field current, terminal voltage and reactive power
response during energisation of 460 MVA transformer...................................................................... 119
Figure 6-29 Black start generator transformer primary and secondary rms currents ........................ 119
Figure 6-30 The ratio of second harmonic current seen by the differential relay................................ 120
Figure 6-31 Simplified single line diagram of black start unit energising long sections of transmission
network .............................................................................................................................................. 120
Figure 6-32 Black start generator dynamic response during line energisation .................................. 121
Figure 6-33 UEL response during line energisation ........................................................................... 121
Figure 6-34 Impedance trajectory ($\Omega$) during line energisation superimposed on the dual circle mho
LOE relay ........................................................................................................................................... 122
Figure 6-35 LOE relay response during line energisation.................................................................. 122
Figure 6-36 Simplified single line diagram of a trip-to-house-load black start unit energising large
generating unit transformers .............................................................................................................. 123
Figure 6-37 Negative sequence current seen by the negative sequence relay ................................. 123
Figure 6-38 Simplified single line diagram of black start unit energising long sections of transmission
network and a large network auto-transformer................................................................................... 124
Figure 6-39 Harmonic impedance plots at the generator and auto-transformer ends ........................ 124
Figure 6-40 Negative sequence current seen by the negative sequence relay ................................. 124
Figure 6-41 Test network to assess the black start capability of the grid-forming IBR ....................... 124
Figure 6-42 Voltage, current, active and reactive power along the energisation path with 25 MVA
inverter................................................................................................................................................ 125
Figure 6-43 The test grid used in the restoration field-tests by the Finnish TSO reported in [B57] .... 126
Figure 6-44: Schematic view of the DDM in control room.................................................................. 129
Figure 6-45: System restoration using DDM ...................................................................................... 130
Figure 6-46: Components of operational realistic simulation ............................................................. 131
Figure 6-47: Phenomena of interest for OTS view ............................................................................. 131
Figure 6-48: models and data used for OTS design .......................................................................... 131
Figure 6-49: Sample simulation to identify optimal black start size at a given location ..................... 133

# Tables

Table 1-1 Lessons learned, and actions taken from recent international experiences ....................... 21
Table 2-1 Specific issues related to integrating IBR into system restoration ..................................... 30
Table 2-2- DC power to be transmitted by the Xingu converter station from the 500 kV Estreito
Substation........................................................................................................................................... 39
Table 2-3 Generator shutdown information ....................................................................................... 43
Table 2-4 Generator restart information ............................................................................................ 43
Table 3-1 – Load block prioritisation .................................................................................................. 49
Table 4-1 The major activities followed during the mock drills in India. ............................................. 70
Table 4-2: Issues register – Distribution island technical considerations........................................... 79
Table 4-3: Issues register - distribution island - Operational considerations and automation ............. 82
Table 5-1 Categories of communication............................................................................................ 90
Table 5-2 Examples of remediation requirements for different types of communication links ............ 92

cigre logo <page_number>9</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# Equations

Equation 2-1 – Effective Short Circuit Ratio 38
Equation 6-1: Circuit Equations for an R-L circuit 98
Equation 6-2 Circuit Equations for an R-C circuit 98

cigre logo

<page_number>10</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# Acronyms and abbreviations

<table>
  <thead>
    <tr>
      <th>Acronym</th>
      <th>Phrase</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>AGC</td>
      <td>Automatic generation control</td>
    </tr>
    <tr>
      <td>ATC</td>
      <td>Available transfer capability</td>
    </tr>
    <tr>
      <td>AVR</td>
      <td>Automatic voltage regulator</td>
    </tr>
    <tr>
      <td>BESS</td>
      <td>Battery energy storage system</td>
    </tr>
    <tr>
      <td>BLPU</td>
      <td>Block load pick-up</td>
    </tr>
    <tr>
      <td>CLPU</td>
      <td>Cold load pick-up</td>
    </tr>
    <tr>
      <td>CPS</td>
      <td>Cyber-physical system</td>
    </tr>
    <tr>
      <td>CT</td>
      <td>Current transformer</td>
    </tr>
    <tr>
      <td>DDM</td>
      <td>Dynamic digital mirror</td>
    </tr>
    <tr>
      <td>DER</td>
      <td>Distributed energy resources</td>
    </tr>
    <tr>
      <td>DPV</td>
      <td>Distributed photovoltaics</td>
    </tr>
    <tr>
      <td>DSA</td>
      <td>Dynamic security assessment</td>
    </tr>
    <tr>
      <td>DSO</td>
      <td>Distribution system operator</td>
    </tr>
    <tr>
      <td>DT</td>
      <td>Digital twin</td>
    </tr>
    <tr>
      <td>EHV</td>
      <td>Extra high voltage</td>
    </tr>
    <tr>
      <td>EMF</td>
      <td>Electromagnetic force</td>
    </tr>
    <tr>
      <td>EMS</td>
      <td>Energy management system</td>
    </tr>
    <tr>
      <td>EMT</td>
      <td>Electromagnetic transients</td>
    </tr>
    <tr>
      <td>EV</td>
      <td>Electric vehicles</td>
    </tr>
    <tr>
      <td>ESCR</td>
      <td>Effective short-circuit ratio</td>
    </tr>
    <tr>
      <td>FACTS</td>
      <td>Flexible AC transmission system</td>
    </tr>
    <tr>
      <td>FGMO</td>
      <td>Free governor mode of operation</td>
    </tr>
    <tr>
      <td>FSM</td>
      <td>Frequency sensitive mode</td>
    </tr>
    <tr>
      <td>FSNL</td>
      <td>Full-speed-no-load</td>
    </tr>
    <tr>
      <td>GMD</td>
      <td>Geomagnetic disturbance</td>
    </tr>
    <tr>
      <td>GOOSE</td>
      <td>Generic object oriented substation event</td>
    </tr>
    <tr>
      <td>HILP</td>
      <td>High impact low probability</td>
    </tr>
    <tr>
      <td>HP</td>
      <td>Heat pumps</td>
    </tr>
    <tr>
      <td>HVDC</td>
      <td>High voltage direct current</td>
    </tr>
    <tr>
      <td>IEGC</td>
      <td>Indian electricity grid code</td>
    </tr>
    <tr>
      <td>IBR</td>
      <td>Inverter based resource</td>
    </tr>
    <tr>
      <td>IED</td>
      <td>Intelligent electronic device</td>
    </tr>
    <tr>
      <td>ISO</td>
      <td>Independent system operator</td>
    </tr>
    <tr>
      <td>LBSP</td>
      <td>Local black system procedure</td>
    </tr>
    <tr>
      <td>LCC</td>
      <td>Line commutated converter</td>
    </tr>
    <tr>
      <td>LDC</td>
      <td>Load dispatch centre</td>
    </tr>
    <tr>
      <td>LFC</td>
      <td>Load frequency control</td>
    </tr>
    <tr>
      <td>LFSM</td>
      <td>Limited frequency sensitive mode</td>
    </tr>
    <tr>
      <td>LOE</td>
      <td>Loss of excitation</td>
    </tr>
    <tr>
      <td>MCB</td>
      <td>Main circuit breaker</td>
    </tr>
    <tr>
      <td>NASPI</td>
      <td>North American synchro phasor initiative</td>
    </tr>
    <tr>
      <td>NEM</td>
      <td>National electricity market</td>
    </tr>
    <tr>
      <td>OBC</td>
      <td>Optimal black start capability</td>
    </tr>
    <tr>
      <td>OEL</td>
      <td>Over excitation limiter</td>
    </tr>
    <tr>
      <td>OPF</td>
      <td>Optimal power flow</td>
    </tr>
    <tr>
      <td>OOS</td>
      <td>Out-of-step</td>
    </tr>
    <tr>
      <td>OTN</td>
      <td>Operational telephone network</td>
    </tr>
    <tr>
      <td>OTS</td>
      <td>Operator training simulator</td>
    </tr>
    <tr>
      <td>PCC</td>
      <td>Point of common coupling</td>
    </tr>
    <tr>
      <td>PDT</td>
      <td>Phasor domain transients</td>
    </tr>
    <tr>
      <td>PLL</td>
      <td>Phase locked loop</td>
    </tr>
    <tr>
      <td>PMU</td>
      <td>Phasor measurement unit</td>
    </tr>
    <tr>
      <td>PSS</td>
      <td>Power system stabiliser</td>
    </tr>
    <tr>
      <td>PV</td>
      <td>Photovoltaic</td>
    </tr>
    <tr>
      <td>PSTN</td>
      <td>Public switched telephone networks</td>
    </tr>
  </tbody>
</table>

cigre logo

<page_number>11</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
      <th>RMS</th>
      <th>Root mean square</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>RoCoF</td>
      <td>Rate of change of frequency</td>
    </tr>
    <tr>
      <td>RTS</td>
      <td>Real time simulation</td>
    </tr>
    <tr>
      <td>SAIDI</td>
      <td>System average interruption duration index</td>
    </tr>
    <tr>
      <td>SC</td>
      <td>Synchronous condenser</td>
    </tr>
    <tr>
      <td>SCADA</td>
      <td>Supervisory control and data acquisition</td>
    </tr>
    <tr>
      <td>SCR</td>
      <td>Short circuit ratio</td>
    </tr>
    <tr>
      <td>SO</td>
      <td>System operator</td>
    </tr>
    <tr>
      <td>SOV</td>
      <td>Switching over voltage</td>
    </tr>
    <tr>
      <td>SRAS</td>
      <td>System restart ancillary services</td>
    </tr>
    <tr>
      <td>SRN</td>
      <td>System restoration navigator</td>
    </tr>
    <tr>
      <td>SPS</td>
      <td>Special protection schemes</td>
    </tr>
    <tr>
      <td>STATCOM</td>
      <td>Static compensator</td>
    </tr>
    <tr>
      <td>SVC</td>
      <td>Static Var compensator</td>
    </tr>
    <tr>
      <td>TB</td>
      <td>Technical brochure</td>
    </tr>
    <tr>
      <td>TCL</td>
      <td>thermostatically controlled loads</td>
    </tr>
    <tr>
      <td>TSO</td>
      <td>Transmission system operator</td>
    </tr>
    <tr>
      <td>TTHL</td>
      <td>Trip-to-house-load</td>
    </tr>
    <tr>
      <td>TOV</td>
      <td>Temporary over voltage</td>
    </tr>
    <tr>
      <td>UEL</td>
      <td>Under excitation limiter</td>
    </tr>
    <tr>
      <td>UFLS</td>
      <td>Under frequency load shedding</td>
    </tr>
    <tr>
      <td>UFR</td>
      <td>Under frequency relay</td>
    </tr>
    <tr>
      <td>VSC</td>
      <td>Voltage source converter</td>
    </tr>
    <tr>
      <td>VSG</td>
      <td>Virtual synchronous generator</td>
    </tr>
    <tr>
      <td>VSM</td>
      <td>Virtual synchronous machine</td>
    </tr>
    <tr>
      <td>WAMS</td>
      <td>Wide area monitoring system</td>
    </tr>
    <tr>
      <td>WG</td>
      <td>Working group</td>
    </tr>
  </tbody>
</table>

cigre logo <page_number>12</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 1. Background

## 1.1 Objectives of system restoration: present and moving forward

Power system restoration is the process of returning generators and power system elements to service and restoring load following a major supply disruption such as a blackout. Around the world, restoration is treated as a critical aspect of power system operation and planning. Authorised entities have put in place mandatory standards and grid codes that encompass the development of restoration plans to periodic testing/revision of these plans and their implementation after a blackout. Compliance is monitored by the authorised entities through reviews of submitted restoration plan materials and onsite audits.

Although the granularity of the restoration process and its steps varies among different entities and countries, the overall process can be summarised in the following four steps [B1]:

* **Step 1: System status assessment**

  An immediate assessment of system conditions, including the available transmission and generation resources, is an essential first step.

* **Step 2: Determine and implement a restoration strategy**

  Based on Step 1, the restoration strategy needs to be revisited and revised by the system operator to take into consideration the existing system conditions and availability of key transmission, generation facilities. This can help in coming up with a high-level restoration sequence.

* **Step 3: Implement restoration procedures**

  The Transmission system operator (TSO) or Independent System Operator (ISO)<sup>1</sup> may start restoring the generation, transmission and load facilities, while maintaining satisfactory voltage and frequency performance. This step also includes synchronising islands after they have been stabilised. For this implementation step, the SOs can use the guidelines documented in its restoration plan.

* **Step 4: Interconnection with Other SOs**

  When appropriate, using tie lines to connect with neighboring SOs can expedite the restoration process at the interconnection level. Aiding a neighboring SOs is recommended as long as it does not cause an adverse impact to the restoration process.

System restoration typically involves the following:

* Use designated black start sources to initiate the required sequence of actions. Strategically placed black start generators are the key for efficiently restoring a power system. The periodic testing of those resources is required to ensure their continued effectiveness.

* Progressively energise transmission network (and distribution network if required) such that other key generation, sometimes referred to as restoration support sources, can be restarted.

* Use those restored generators (black start and non-blackstart sources) to assist further network energisation, generator restart and reconnection and further load pick up which cannot be supported by initial black starter alone. Also, providing safe shutdown (offsite) power to nuclear plants is of high priority.

* Pick up transmission or distributed connected loads as required to supply the minimum stabilising loads for generation restored.

* Reconnect and re-synchronise restored islands including interconnection to neighboring networks. After stabilisation of a subsystem, supplying start-up power to a neighboring system is of higher priority than supplying additional load within the subsystem or island.

* Re-supply additional load lost.

<sup>1</sup> Some countries have both an ISO and one or more TSOs. In this case both the ISO and TSO(s) are involved during the restoration with the ISO being the main coordinator. In other countries where there is no ISO, all responsibilities are handled by the TSO. The term system operator (SO) has therefore been used in this TB to collectively apply to both ISOs and TSOs.

cigre logo <page_number>13</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 1.1 Functional requirements

## 1.1.1 Black start generators

The following is generally sought from a black start generator:

* Facilities to ensure that all generating units within the black start source can be safely shutdown without the need for external supplies and can be maintained in a state of readiness for subsequent start-ups.

* The ability to start up independent of external supplies and without drawing power from the network.

* The ability to energise part of the transmission network (which is de-energised and has no voltage).

* The capability to accept instantaneous loading of demand blocks (often a pre-set maximum load block, e.g., 20 MW, is applied).

* Operate stably with its auxiliary supply, at low loading levels or with other network loads in a power island.

* Provide steady-state and dynamic voltage and frequency control. For early stages of restoration this may include providing all the reactive power needed for energising transmission lines, reactors (if applicable), transformers and starting load (such as auxiliary motors of other non-black start generators).

* The ability to switch over from system intact control modes to those required during black start conditions, e.g., switchover from droop to the isochronous control or vice versa for frequency control.

* The ability to maintain contracted level of supply black start service for a minimum time as agreed with system operator. In particular, the energy for supplying the initial loads, that includes other generator auxiliaries, must be kept available. (e.g. storage of water reserves at hydroelectric power plants).

* High availability: typically, at least 90%.

* Redundancy of main and auxiliary equipment without any single point of failures

## 1.1.2 Overall power system

In the restorative state the focus changes to restoring supply to customers whilst maintaining voltage and frequency control. In the analysis and preparation phase the dimension of the outage is identified by the SO. All market related activities will cease.

The SO coordinates and performs the restoration process in its control area. The coordination of actions from multiple Control Centres will become crucial. Control Centres for transmission system(s), the underlying distribution systems and Control Centres for conventional generation will interact in a coordinated way. All parties involved including neighbouring system operators both at the transmission and distribution level, dispatch centres and operators of conventional generation are informed about the blackout. Each party prepares for restoration and executes agreed communication plans.

The SO collects cross border information for strategy development (if applicable). Actions in the preparation phase can be performed simultaneously. Other switching actions such as the preparation of black start paths will depend on the strategy chosen.

In some cases, the DSO may perform a part of the overall black start as well, for example when midsize hydro pump storage units are connected to the distribution network. In that case the bottom-up strategy (when no external support is available to the system operator) is performed (this will be discussed in more details in this section). Operational tasks are similar to those when the SO performs the black start. Voltage control is less critical due to the lower amount of reactive power involved in comparison to the transmission system.

Cigre logo <page_number>14</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

In the first restoration phase the focus is on:

* Evaluating the post-disturbance system status.

* Defining the "target system" for restoration and a strategy for rebuilding the transmission network.

* Resupply of house load (substations and generators).

* Creating a stable system (from the standpoint of dynamic voltage and frequency control).

* Resupply of critical infrastructure.

* Define preferential load pick up.

In the second restoration phase:

* The overall goal is to extend the system restored and to re-integrate the bulk power system such that load restoration can be achieved at the third stage.

* The restored system is extended, including synchronisation of different sub-systems where possible.

* Additional customers are supplied.

* Additional generators are restarted.

* Larger, base-load units are prepared for restart.

* Unit commitments are organized depending on primary energy sources (e.g., coordination of pump storage and conventional generation).

In the final restoration phase:

* The system is meshed to avoid overloads.

* Re-synchronisation with neighbouring regions is performed.

* Load Frequency Control (LFC) is returned to operation.

* Minimise unserved load as far as possible.

In all cases the system operator will continuously monitor the critical operational values and take the corrective actions required.

## 1.1.3 Substations

TSOs/DSOs need to prepare their substations before the energisation. This will be conducted following the instruction from the ISO (if applicable). Several factors including the following will be considered:

* How long was the substation AC supply off for?

* Status of DC supply at the substation

Following a blackout, small grid portions or single substations are generally disconnected before the first energisation. Steps applied include:

* Opening transmission breakers to avoid unintentional load pick-up.

* Opening transformer HV and MV breakers to reduce ferroresonance impact.

* SO will instruct the DSO to prepare load blocks for restoration.

* DSO will then open all MV/LV load breakers.

In addition, a DC battery conservation protocol is usually developed to ensure that there will be sufficient DC battery supplies once instruction is provided to close breakers for network energisation as per the restoration plan. This would typically apply to stations with no standby generators. Operators would typically switch of main circuit breakers (MCB's) supplying feeder bays, transformer bays, bus sections and bus couplers. This DC supplies preservation will also consider supervisory control and data acquisition (SCADA), protection and tele-protection equipment to ensure protection integrity, communication and SCADA visibility during system restoration.

Cigre logo <page_number>15</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 1.2 Overview of restoration strategies

## 1.2.1 Restoration from transmission network

### 1.2.1.1 Bottom-up

When no external support is available, the system operator, or nominated party, performs the first steps of network energisation using black start capable generators including those islanded on their house load.

All imbalances between the generation and load will directly influence the frequency. As such frequency control is the key consideration rather than the coordination of power exchange with neighbouring systems.

For the DSOs the strategy used is still top-down (see Section 1.2.2). However, step sizes by which loads are picked up must be carefully selected. Furthermore, the available reactive power is limited, dependent on the size and location of restored generation which are typically upstream with relatively large electrical distances in between.

In general, the bottom-up strategy can experience challenges when there is a high share of distributed energy resources (DER). These challenges include the mismatch between the load and generation in the restored system, and the risk of the black start generator tripping due to picking up too high a load or generation inadvertently. These challenges will be discussed in more details in Chapter 3.

### 1.2.2 Top–down

Key distinction in the top-down strategy is the use of external voltage sources. In coordination with a neighboring SO or an electrical area, which remained secure and stable following the major supply disruption, isolated areas of the power system can be re-energised step by step. The top-down strategy uses HV back-bones from bordering healthy systems to expedite system restoration. If the HV path is very long, static or dynamic reactive support plant can be used for voltage control.

An example of using a top-down strategy is when a neighboring SO can provide support. This Top-down restoration via AC interconnector remains an attractive option when available. This is because it provides the short circuit power, frequency control and inertia support from the supporting SO.

In this strategy the neighboring SO provides voltage and frequency control. The SOs involved will then agree on a band of power exchange. This enables the supporting SO to provide sufficient power for frequency control. The grid is then progressively energised. In this strategy voltage control can be challenging as unloaded or lightly loaded lines can experience excessive over-voltages (Ferranti-effect). This can be addressed by reactors, dynamic reactive support plant such as static var compensators (SVCs) or the reactive power absorption capability of online generators.

Generating units will then need to be loaded such that active and reactive power can be provided to the distribution networks, where customers can be resupplied. The coordination of power exchange, both active and reactive is also an important consideration. The amount of power exchange provided to each DSO is dependent on power exchange available from the supporting SO and the available conventional generation. The restoration process is unique to each control area.

For this strategy, the potential adverse impact of the DER is less prominent since the delicate, "isolated" effect of generation-load balance can be duly addressed by the much stronger source at the pick-up end of the interconnected system.

### 1.2.3 Hybrid

This generally refers to the simultaneous use of top-down and bottom-up approaches. This means that system restoration will proceed concurrently with the use of designated black start sources in the region under restoration, as well as the use of interconnectors (primarily AC interconnectors) to supplement restoration from adjacent healthy networks. Often, operators utilise this hybrid approach to complement differing characteristics in various parts of their systems.

Irrespective of the approach, a restoration plan typically calls for the creation of multiple islands that are synchronised together after being stabilised independently. This incremental approach has the following advantages:

* Parallel and simultaneous restoration of different transmission/ generation/load facilities.

* Avoiding problems in one island affecting another island.

Cigre logo

<page_number>16</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 1.2.4 Example of restoration strategy in Brazilian Interconnected Power System (BIPS)

The BIPS covers most of the national territory supplying more than 99% of Brazil’s total load (583 TWh in 2018) with a peak demand of 90.5 GW (as of January 2019). The BIPS is divided in five regions: North, Northeast, Southeast, Midwest and South. In the description below Southeastern and Midwestern areas are grouped as only one region and the peak demand records of those regions were:

* North (N): 7,349 MW (August 2021)

* Northeast (NE): 13,811 MW (September 2021)

* Southeast / Midwest (SE/MW): 53,143 MW (January 2019)

* South (S): 18,883 MW (January 2019)

In the BIPS, the hydro generation is dominant, and this power source was about 62.7% of the total installed capacity in 2022. The thermal generation is produced with diversity of fuels (nuclear, coal, natural gas, oil, diesel, biomass) and its total installed capacity was about 22.4% in 2022. The share of IBR including wind and solar was about 14.4% of Brazil’s total installed capacity in 2022.

Map of the Brazilian Interconnected Power System (BIPS) showing transmission lines and regional divisions
Map of BIPS highlighting the five regions: North (N), Northeast (NE), Southeast (SE), and South (S)

Figure 1-1 BIPS and its regions

The BIPS’ restoration philosophy is based on a two-stage process: (i) fluent and (ii) coordinated restoration. The main objective is to restore all 230 kV and above transmission lines within 2 to 3 hours [B1].

### 1.2.4.1 Fluent restoration phase

* The restoration process is divided into several “islands”, each one independent from each other, comprising a geo-electrical area called restoration area.

* Geo-electrical areas are minimum grid configurations containing one or more hydropower plant (thermal power plants are usually considered last in the coordinated restoration phase, due to frequency variations during load pick up) with black start capability energising a preferential transmission path, using a minimum set of reactors and transformers, allowing the priority loads to be picked up in a safe and fast manner, keeping a good load-generation balance.

* This phase allows the restoration of important load centers simultaneously and independently of other areas, without Brazilian System Operator (ONS) involvement, minimising coordination work and ensuring process agility.

* The fluent restoration can move to the coordinated phase if unforeseen difficulties appear, such as the unavailability of some equipment.

cigre logo

<page_number>17</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 1.2.4.2 Coordinated restoration phase

* The coordinated restoration begins only after the utilities operators communicate to the ONS’ regional Control Centers the conclusion of the fluent restoration of their areas. In this phase, utilities operators’ actions are coordinated by the ONS’ regionals and national Control Centers.

* The coordinated phase can only be started after the following requirements have been met:

    - Absence of equipment overload.

    - Stable frequency.

    - Voltage profile compatible with the minimum network configuration and the level of restored load in the restoration area.

    - The stability of restoration area

* The coordinated restoration occurs after the completion of the fluent restoration procedures, when the interconnection between the areas is needed to obtain a more robust network, permitting the safe restoration of the loads that were not attended in the fluent phase.

* ONS’ Control Centers coordinate additional load pick up, energisation of parallel circuits and paralleling between restored geo-electrical areas as well as the transmission loop closures.

## 1.2.4.3 BIPS restoration summary

Brazilian System Operator (ONS) is the only operator at BIPS, and it has five Control Centers, four regional and a national Control Centre.

<table>
  <thead>
    <tr>
        <th>Region</th>
        <th>Fluent Restoration Areas</th>
        <th>Load pick-up during fluent restoration</th>
        <th>% of total load region</th>
        <th>Total load region</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Southern Region</td>
        <td>10</td>
        <td>4,127 MW</td>
        <td>30%</td>
        <td>13,957 MW</td>
    </tr>
    <tr>
        <td>Southeastern Region</td>
        <td>17</td>
        <td>7,022 MW</td>
        <td>17%</td>
        <td>41,915 MW</td>
    </tr>
    <tr>
        <td>Mid Western Region</td>
        <td>4</td>
        <td>1,341 MW</td>
        <td>27%</td>
        <td>4,934 MW</td>
    </tr>
    <tr>
        <td>Northeastern Region</td>
        <td>6</td>
        <td>2,867 MW</td>
        <td>23%</td>
        <td>12,394 MW</td>
    </tr>
    <tr>
        <td>Northern Region</td>
        <td>7</td>
        <td>1,839 MW</td>
        <td>30%</td>
        <td>6,154 MW</td>
    </tr>
  </tbody>
</table>

\* Obs: In this value is not computed load pickup in restoration corridors out of Bulk Power System

Figure 1-2 - Total load pick-up of BIPS Regions during fluent restoration

The restoration process implemented includes 44 fluent restoration areas distributed among regions. Considering current fluent restoration paths, it is possible to restore 17,156 MW corresponding to 22.4% of the 79,355 MW BIPS’ total load (March 2018).

## 1.2.5 Restoration from distribution network

### 1.2.5.1 General approaches

Due to their size and limited generation resources, distribution power islands have different electrical characteristics compared to a large power grid. Additional challenges compared to restoration from transmission network often include:

* Low fault level.

* More limited sources of voltage control

* High variability of load and generation.

These differences will result in several operational challenges such as voltage control, protection adequacy and frequency stability.

The restored network can be expanded with one or more of the following strategies:

* Synchronising with/or creating an adjacent distribution power island through distribution interconnection.

cigre logo

<page_number>18</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Back energising a sub-transmission transformer and connecting additional generation at the sub-transmission level.

* Energising an adjacent sub-transmission substation using top-down strategy.

* Energising the transmission network.

## 1.2.5.2 Distribution system restoration strategies in the UK

### 1.2.5.2.1 Power island initiation strategies

There are several considerations when deciding on the initial energisation strategies for the power island including:

* A typical primary 33/11 kV substation in the distribution network in Great Britain consists of a single 11 kV busbar with a bus section breaker, with each section supplied by a 33/11 kV primary transformer. Up to seven different strategies were identified to energise the primary substation using a DER. Through power system studies that considered the block load pickup, the potential voltage rise at the LV level, and the minimum number of switching operations, the best energisation strategy was found to be one where the primary substation is energised on full load, i.e., all 11 kV circuit breakers closed, using only one primary transformer. This is shown in Figure 1-3 as Restoration Option A, where the restoration is achieved by closing the circuit breaker indicated in Step 1.

Primary Substation Restoration Option A engineering diagram

Figure 1-3: Primary substation restoration Option A

* The advantage of this strategy is that only one switching operation is needed, and that power supply to the 33/11 kV transformer tap changer is restored quickly, enabling regulation of the 11 kV voltage. Potential downsides include a large block load pickup and the potential for some slight voltage rise at the 11 kV busbar until the tap changer can regulate the voltage.

* In cases where the anchor generator (the main black start generator) has a small block load pickup capability, it may be necessary to switch demand in very small steps, in other words switching individual 11 kV feeders or in groups, rather than all at once as shown. However, a restoration strategy that involves switching multiple 11 kV CBs could be time-consuming with the risk of switching errors.

* A potential for high voltage exists when the primary transformer is energised and until the tap changer has operated (up to 30 seconds for the initial tap). This may occur if the ‘black start demand’ is less than the demand on the transformer just prior to the blackout. The latter will have determined the tap position the transformer has been left on, and any reduction in load will result in the voltage rising. In most scenarios the voltage would only be high by a few percent and within acceptable limits.

* Where a primary substation has two transformers, but only one was in service before the blackout, the transformer will most likely be in a high tap position. This could result in high 11 kV voltage when the demand is energised, until such time that supply to the tap change motor

cigre logo <page_number>19</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

can be restored and it can tap to the correct position. In such scenarios the restoration of the primary substation should be inhibited.

* If back energisation of a 132/33kV transformer is required, it would be best to do this initially in a way that minimises the inrush current as this is likely to exceed the capability of the 33 kV anchor generator. This can be done by energising the transformer with a voltage less than 33 kV (achieved by tapping the generator transformer or adjusting the generator terminal voltage). A reduction to 0.7 per unit (pu), at the appropriate location, may result in a significant enough reduction to the inrush current (transient studies will be carried out in the design stage to confirm). Alternatively, the excitation of the anchor generator can be switched on and increased with the transformer and associated network in service, resulting in the voltage being ramped up and negligible inrush current (soft start). Both these scenarios require that the 132/33 kV transformer is energised before any customers are connected to avoid the impact of the non-standard voltage.

* If there are any inverter-based resources (IBR) such as wind or solar farms on the power island required for restoration services, and no auxiliary power has been installed then energisation of the 33 kV supply should be priority to provide auxiliary supply for the heating of gear box oil (where applicable) and prevention of condensation, so that the IBR can be available when called upon during the restoration process to provide active and reactive power support

Based on the above and other factors, a black start restoration plan should be developed for each 33 kV power island network in order that the desired network and/or customers can be restored in a timely and effective manner, without exceeding voltage limits and the capability of the anchor generator and other generators involved.

## 1.2.5.2.2 Power island expansion strategies

Once a 33 kV power island has been established, there are several alternative strategies to expand the power island. A number of these are described below based on the case study network presented in Figure 1-4.

* Option 1: Do nothing else – maintain a 33 kV power island (with the maximum stable load reconnected) and wait until the associated grid transformers (132/33 kV or 275/33 kV) have been energised from the transmission grid and synchronise the power island to the transmission network.

* Option 2: Expand the 33 kV power island into an adjacent 33 kV grid network, via 33 kV interconnecting circuits, to utilise the power island to connect additional demand and/or non synchronous generation. In this scenario the transfer capacity of the 33 kV interconnectors (around 20 MW) will be a limiting factor.

* Option 3: Synchronise the 33 kV power island with an adjacent 33 kV power island, through 33 kV interconnecting circuits, to establish a larger 33 kV power island and combine all resources. The 20 MW transfer capacity will be a limiting factor,

* Expand from the 33 kV power island to a 132 kV grid substation via a 33/132 kV grid transformer. From there the options could be:

    - Option 4a: Energise a 132 kV circuit and an adjacent 132/33 kV grid substation from the ‘top down’ to establish a second 33 kV power island and connect more demand and/or generation at the distribution level.

    - Option 4b: Energise a 132 kV circuit to connect additional generation directly connected to the 132 kV network. This would expand the power island to effectively become a virtual power station.

* Option 5: Expand from the 132 kV network to energise the transmission network.

The expansion options will vary from network to network, and the viability of different expansion options will depend on the size and characteristics of the anchor generator and other distributed connection generators in combination with the characteristics of network transformers, circuits and demand. Power system studies will be required to determine the technical feasibility of the different options and whether mitigation actions such as energising the network at a reduced voltage, would ensure stability of the power island during the restoration.

cigre logo

<page_number>20</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Wider restoration strategies schematic diagram showing power islands, interconnectors, and various restoration options between Dumfries, Chapelcross, Gretna, and Harker substations.

Figure 1-4: Wider restoration strategies schematic

# 1.3 Lessons learned and actions taken from recent international experiences

This section summarises lessons learned, and actions taken by SOs following major black system events worldwide. The objective is to provide insights and lessons of relevance to other countries rather than presenting the exact specifics of the causation chain, and system restoration steps. This is because the latter aspects may be more relevant to Engineers with intimate knowledge of the power system under consideration.

Table 1-1 Lessons learned, and actions taken from recent international experiences

<table>
  <thead>
    <tr>
        <th>Secondary</th>
        <th>lead-up events to the blackout</th>
        <th>Issues during the black start</th>
        <th>Lessons learned</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Indian blackout on 30 July 2012 and 31 July 2012 [B3]</td>
        <td>* Weakened Inter-regional corridor around Northern region due to forced and planned outages.<br/>* Heavy import by Northern region and heavy export by Western region.<br/>* Regional links between the Western and Northern regions were heavily loaded with one link in particular.<br/>* Tripping of this heavily loaded link contributed to the tripping of other heavily loaded 400 kV and 220 kV lines due to load encroachment, power swing on zone 3 distance protection and on over-load protection.</td>
        <td>* Hybrid strategy was followed during the restoration on both days, however, reliance on the bottom-up strategy was more on 31July as the inter-regional power assistance was less and the areas affected were more.<br/>* Tripping of a few 400 kV lines on overvoltage during supply extension supply to thermal units<br/>* Collapse of some restored islands due to generation-load imbalance. Collapse of some unplanned islands formed during the restoration was also observed.<br/>* Secondary disturbance in a power station in Western region caused</td>
        <td>* Need for secure and reliable outage management procedures.<br/>* Updating the distance relay settings to correctly distinguish between power swings, out-of-step conditions, load encroachment and faults.<br/>* Implementing special protection schemes (SPS) for critical transmission corridors.<br/>* Requirements for black start tests at regular intervals and formation of islands during these tests.<br/>* Implementation, review and regular audit of under-frequency load shedding (UFLS) schemes.<br/>* Tightening the frequency bands, rationalisation of exchange deviation settlement mechanism, and</td>
    </tr>
  </tbody>
</table>

cigre logo

<page_number>21</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Secondary</th>
        <th>lead-up events to the blackout</th>
        <th>Issues during the black start</th>
        <th>Lessons learned</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td> </td>
        <td>* High angular separation at inter-regional boundaries leading to undamped or negatively damped oscillations resulting in subsequent cascade tripping and system collapse.<br/>* Absence of adequate primary frequency response from generators<br/>* Failure of under frequency relay and df/dt relay load shedding schemes in Northern region upon system separation.<br/>* Loss of generation unit on under-frequency and loss of synchronism protection, blocking of High voltage direct current (HVDC) links on under-voltage protection due to AC feed loss along with AC line tripping leading to the blackout.</td>
        <td>delays in the start-up assistance to Northern region on 30 July.<br/>* A gas turbine generator tripped on reverse power protection on 31 July.<br/>* A hydro unit in Eastern region tripped on over-voltage on 31 July.</td>
        <td>introduction of ancillary services.<br/>* Review of congestion regulations, revision in mechanism of available transfer capability (ATC) and introduction of Automatic generation control (AGC).<br/>* Need for measurement of frequency response of control areas by load dispatch centres (LDC) and primary response testing of the generators.<br/>* Thorough intra-state transmission planning and ring fencing of LDCs.<br/>* Need for tuning of HVDCs, Flexible AC Transmission Systems (FACTS), Power System Stabiliser (PSS) of synchronous generators to maximise their contribution during oscillations. Review of proper placement of fixed reactors and static compensator (STATCOM) devices for voltage control. Large scale installations of Phasor Measurement Units (PMU) for greater visibility and developing analytics applications.<br/>* Need for improvement of communication and telemetry<br/>* Need for improving state estimation and setting up of Dynamic security assessment.</td>
    </tr>
    <tr>
        <td>Türkiye blackout 2015 [B4]</td>
        <td>* Four major lines and 16 capacitors banks were out of service.<br/>* Tripping of a heavily loaded 400 kV transmission line by overcurrent protection initiated cascaded tripping.<br/>* Premature tripping of generators (tripped before grid frequency reached 47.5 Hz).</td>
        <td>* Disconnection of Türkiye -Bulgaria interconnection due to overload tripping of the SPS.<br/>* Tripping of several 400 kV lines due to SPS being taken out of service during system restoration.<br/>* Failure of automatic UFLS following loss of</td>
        <td>* The long transmission distances in Türkiye and the location of its power system in the Eastern tail of the Continental European system, put Türkiye in a more critical condition than those experienced by other national systems of the Continental Europe.<br/>* Whilst the East to West transmission system has multiple redundancies, the operation prior to blackout</td>
    </tr>
  </tbody>
</table>

cigre logo <page_number>22</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Secondary</th>
        <th>lead-up events to the blackout</th>
        <th>Issues during the black start</th>
        <th>Lessons learned</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td> </td>
        <td>* Protection tripping due to line over-loading and power swings.</td>
        <td>generation in one of the restoration islands.</td>
        <td>with four long critical lines and all capacitor banks out of service was an exceptional severe multiple contingency which cannot be covered in system planning.<br/>* The restoration can be faster if the disconnected thermoelectric generating units were to remain in service supplying their auxiliary loads (load rejection capability).<br/>* To tackle high rate-of-change-of-frequency (RoCoF) conditions, it is appropriate to introduce one or two additional steps in the conventional UFLS, e.g., one step with a pick-up of approximately 0.4 – 0.5 Hz/s if concurrently the frequency drops below 49.7 Hz.</td>
    </tr>
    <tr>
        <td>South Australia Blackout, 2016 [B5], [B6]</td>
        <td>* Transmission line towers collapsing due to high winds.<br/>* Wind turbine protection tripped due to multiple successive voltage dips.<br/>* Loss-of-synchronism protection on the only AC interconnector between South Australia and the rest of the interconnected system operated correctly, resulting in a momentary islanding and subsequent blackout.</td>
        <td>* Two black start units had been successfully tested a few months earlier, however, under slightly different network assumptions which were not fulfilled during the actual event.<br/>* For the other black start generator, the stator earth fault caused emergency diesel generator to trip which meant that the main black starter could not be restarted.</td>
        <td>* The requirement to ride-through multiple voltage disturbances in quick succession were since then included in technical performance requirements for all generating systems.<br/>* More comprehensive testing of black start generators and the need to include redundancies in the black start generator and part of network to be used during system restoration.<br/>* Implementing an SPS on the interconnector to act before the UFLS where the frequency is still within the necessary bands.<br/>* Significance of maintaining a sufficient system number of synchronous machines to manage system strength and inertia.</td>
    </tr>
    <tr>
        <td>Brazil blackout 2018 [B7]</td>
        <td>* The inverse time overcurrent protection relay associated with the circuit breaker installed in the 500 kV</td>
        <td>* Voltage oscillations during restoration caused appreciable loss of generation. This, in turn, caused high</td>
        <td>* The need for more frequent testing of circuit breakers and SPS.<br/>* Consideration for tuning Northeastern area hydro</td>
    </tr>
  </tbody>
</table>

cigre logo

<page_number>23</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Secondary</th>
        <th>lead-up events to the blackout</th>
        <th>Issues during the black start</th>
        <th>Lessons learned</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td> </td>
        <td>Xingu HVDC busbar substation was set to a pickup value of 4,000 A, which was less than the rated capacity of the circuit breaker.<br/>* Inappropriate application of a protection function (the overload trip action on a circuit breaker).<br/>* The Logic 3<sup>2</sup> of the SPS did not disconnect six generating units at the Belo Monte HPP which should have happened by design to maintain dynamic stability post fault. Power oscillations were experienced between the (Northern + Northeastern) system, with a surplus of 4,000 MW, and (Southern + Southeastern) system, with a total of 4,000 MW power deficit. This caused the disconnection of the interconnection between these two areas and, in turn, leading to the separation between the Northern and Northeastern areas.<br/>* The areas separation resulted in an underfrequency in the Southern + Southeastern system, causing the Regional Load Shedding Scheme (ERAC) to operate.<br/>* The Northern system, after its islanding, operated in over frequency, and the subsystem frequency reached 71.6 Hz. This</td>
        <td>voltages at several substations resulting in additional equipment to trip.<br/>* In the Northeastern area, after the frequency was restored to nearly 60 Hz, there was an additional loss of hydro generation units due to voltage oscillations.<br/>* The restart time for some of the hydropower plants in Northeastern region was not compliant with the requirement set out in ONS Grid Procedures (30 minutes) and those observed in regular black start tests conducted on those units previously.<br/>* There were difficulties during the remote energisation of the 500/230 kV autotransformer at Paulo Afonso IV substation and of the 230/69 kV (T2) transformer at Abaixadora substation. Both events delayed the fluent restoration of Paulo Afonso IV Area.<br/>* Unsuccessful attempts to close the parallel and loop paths were experienced as the criteria for angle, voltage and frequency profiles for synchronisation was not achieved.<br/>* Misunderstanding between the transmission and distribution system operators, resulted in a load pickup in excess of the values defined in</td>
        <td>units to provide higher steady-state and in particular dynamic reactive power.<br/>* The need to improve the restart time and performance of hydropower plants in Northeastern region.<br/>* The need to re-evaluate the studies that defined the conditions for closing parallels and closing loops during the partial or total restoration process of the Northeastern subsystem.<br/>* Maintaining load pick-up at the distribution system level at or below the values defined in operational instructions.<br/>* ONS needs to study the inclusion of wind power generation during the restoration.</td>
    </tr>
  </tbody>
</table>

<sup>2</sup> Logic 3: Loss of Bipole or loss of the last pole. This Logic acts disconnecting some generating units at the Belo Monte Hydroelectric Power Plant (HPP) for the configuration mentioned.

cigre logo <page_number>24</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Secondary</th>
        <th>lead-up events to the blackout</th>
        <th>Issues during the black start</th>
        <th>Lessons learned</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td> </td>
        <td>caused a shutdown of several generating units in the region.<br/>\* Severe oscillations were observed for approximately 2 minutes with a dominant frequency of 9 Hz at the remaining Northern subsystem. These oscillations were damped out after the shutdown of the generating units at Tucuruí and Estreito HPP.</td>
        <td>operational instructions for some areas. This excess load pickup caused load rejection and automatic shutdown of the substation due to overvoltage protection.</td>
        <td> </td>
    </tr>
  </tbody>
</table>

# 1.4 Relevant international activities

## 1.4.1 CIGRE WG C2.23

The Technical Brochure 712 presents findings of the C2.23 WG on the general procedure and practices adopted by 18 transmission SOs over 5 continents [B8]. It also presents major challenges encountered and the key lessons learnt during restoration of the disrupted power grids in recent major disturbances. From these findings, a set of recommendations for follow-up work was made many of which explicitly considered in developing WG C2.26. These include:

\* Providing advanced analytical tools to assess system performance prior to conducting switching operations.

\* Providing predictive monitoring of black start source performance when developing restart plan.

\* Monitoring of the DER and defining rules during the restoration strategies to avoid reconnection until the frequency in the path is stable.

\* Improving the effectiveness in voltage control by adopting a combination of means including pre-determined tolerances, dispatching reactive resources including shunt devices, and operator training.

\* Explore ways to identify the capabilities of alternative and/or additional resource such as wind power, solar electric, small hydro, biomass, etc. to aid system restoration

\* Utilise the functionalities of HVDC links (voltage source converters (VSC) or line commutated converter (LCC)) to aid the system restoration including providing active and reactive support during black start and building of the cranking path.

\* Enhance awareness and restoration process with the use of phasor monitoring units (PMU) and other advanced technologies.

To date this TB is the most relevant work to the scope of WG C2.26. One of the key common areas between the two WGs is the summary of major blackouts occurred worldwide and lessons learned. To avoid any duplications, WG C2.26 only considered events which have either occurred after the publication of TB 712 or were not given in depth coverage in that TB, e.g., South Australian black system event in 2016.

Furthermore, TB 712 predominantly focuses on conventional power systems, and a changing power system, generation mix, consumer behaviour and IT infrastructure were not considered there. Also practical examples of physical testing of black start capability and simulation studies are were not covered in TB 712 nor the application of advanced and emerging tools and techniques for assessing and planning for system restoration.

cigre logo <page_number>25</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 1.4.2 CIGRE WG C2.25

The WG C2.25 Technical Brochure “Operating strategies and preparedness for system operational resilience” was published in 2021 covering the following aspects [B9]:

* How operational resilience can support the power system

* Establishing a common understanding of system operational resilience (incl. relevant regulations, and operational resilience steps description)

* Relations of system operational resilience and reliability

* Relevant events to be considered for operational resilience

* Areas of enhancement or improvement to strengthen operational resilience

As such this WG can be considered as a complementary reading along with WG C2.26, however, little overlap exists between the two.

## 1.4.3 Pacific Northwest National Laboratory

This report [B10] documents the study of the expected future state of the grid that will have an impact on blackstart restoration readiness and recommends actions that can be taken to increase grid resiliency, improve system modeling, perform more extensive studies, enhance training activities, and perform industry outreach to enhance power system blackstart capabilities. These recommendations include increasing overall grid resiliency, improving system modeling, performing more extensive technical studies, improving coordination of emergency response with the natural gas industry, enhancing training activities, performing outreach with affected stakeholders, and capturing and sharing industry best practices.

## 1.4.4 IEEE Power and Energy Society (PES)

Volume 21, Issue 3 of the IEEE PES Power and Energy Magazine (PEM) discusses various aspects associated with Blackouts and their root causes and lessons learned.

One of the articles of relevance to the work conducted by WG C2.26 is [B11] which presents a foundation of why blackouts occur and a few international examples of blackouts that illustrate different examples of system aspects and key considerations. There is also a significant treatment of changing grid conditions, such as the increasing prevalence of inverter-based resources, and the implications that these trends will have on the future system reliability. Another relevant article from this issue is [B12] which aims to answer the question that as electricity networks are undergoing profound changes in the resource mix, will the propensity for large-scale blackouts get better or worse? The article provides an in-depth treatment on classifying root causes and discusses principles of security and resilience.

Other topics discussed in this issue discuss operational perspective to blackout avoidance [B13], the role of real-time grid management [B14] and effective operator training [B15].

CIGRE logo

<page_number>26</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 2. The use of different grid-scale generation technologies in system restoration

## 2.1 Black start vs restoration support

Black start capability with the attributes described in Section 1.1.1 has been traditionally provided by synchronous generators such as gas turbines, hydro plants, coal-fired power stations with trip-to-house-load (TTHL) feature or using AC or DC interconnectors to nearby grids.

Increased penetration of IBRs is causing a reduction in the number of online synchronous generators in several countries worldwide, and this situation is expected to accelerate moving forward. This reduction in the number of online synchronous generators under system normal conditions, will also impact power system restoration capability regardless of what percentage of these synchronous generators are black start capable. It is therefore a need to consider how to deploy IBRs to initiate or at least to assist the restoration. At the time of writing this document, IBRs have not been widely used as black start sources. This Chapter discusses the contribution that can be sought from different generation technologies and how IBRs can be more widely used during system restoration either as a black starter or to support the restoration process when energised by the black start generator.

Restoration support is becoming increasingly important as the majority of IBRs are not expected to have the black start capability, however, they can provide useful contribution to expedite the restoration. It is important to note that the remaining synchronous generators can also provide the restoration support.

Some typical attributes that would be useful for restoration support resources are listed below.

* Can assist in providing voltage/reactive power control during energisation of the cranking path. The support is provided in conjunction with other black start services and other restored non black-start sources (such as other generators or FACTS controllers).

* Can assist in providing frequency control during restoration in conjunction with other black start services and other non-blackstart sources (such as other restored generators).

* Can assist in provision of fault current in conjunction with other black start services or other non-blackstart sources (such as other restored generators)

* Can provide stabilising load to black start services or other large generators that have minimum loading requirements. This type of support could be provided in the form of a battery or another load.

* A support resource, as compared with black start sources, may not need to startup or continue operating without external supply and may require external supply to restart generating units and associated plant following a blackout. Furthermore, a support resource does not necessarily need to restart other generators or the transmission network on its own.

For instance, some uses for restoration support include where:

* Small black start generators have limited reactive power capability which restricts the cumulative length of transmission line and transformers they can energise. The reactive power from the restoration support resources may be beneficial for regulating steady-state voltage, thus making additional restoration paths viable.

* The stability of black start generators may be challenged by the large starting current of thermal generator pumps, fans, and motors. The additional dynamic reactive power from the restoration support resources may help stabilising the grid during thermal generator startup.

Changing power system conditions and generation mix may also mean that restoration support in conjunction with black start resources is becoming increasingly important. For instance, where:

* Retirement or withdrawal of non-blackstart resources inhibits or unreasonably delays the restoration. This could include retirement of either synchronous generators or dynamic reactive power support plant.

* Changes in generation dispatch patterns could reduce the availability of generation with the inherent capability to assist restoration within acceptable timeframes. For example, if there is greater probability to restart major coal fired generators from cold, the timeframe and risk of successful restoration would increase substantially. It is understood that the time to restart

cigre logo <page_number>27</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

major coal fired generators will increase by a factor of 2-4 times if restarted cold as opposed to hot Restart where the generator was online before the blackout.

* An abundance of IBR in some parts of the network, which previously has not been considered to assist with restoration.

The distinction between black start capability and restoration support is recognised in some jurisdictions already, for example, in the European Union and Australia. The current European network code distinguish restoration services to be provided for the specific category of power units (connected at more than 110 kV or rated power higher than a threshold determined by the SO). The Australian regulation for restoration support is discussed in Section 2.5.

These requirements are technology agnostic and provide opportunities for both synchronous generators and IBR to participate.

## 2.2 The use of synchronous machines during system restoration

Synchronous generators have been traditionally used for two key objectives during system restoration: 1) black start capability and 2) restoration support (non-blackstart).

In general, synchronous generators require auxiliary equipment to operate the main turbines and generators, which require an energy supply. Normally, this energy is supplied from the transmission or distribution system to which the synchronous generator is connected. In emergencies such as a blackout, synchronous generators with black-start capability may have emergency generators with the capacity to meet their internal auxiliary supply needs. Other synchronous generators, such as hydro, may not require emergency supplies and are able to restart turbines and generator provided sufficient fuel source is available (e.g., water level for hydro plants).

Synchronous generators with the capability to supply their own auxiliaries and therefore restart without external supply, can in turn restart other power plants that do not have these capabilities by providing supply to their auxiliaries.

Restoration support sources have traditionally been provided by synchronous generators, that assist further network energisation, generator restart and load pickup which cannot be supported by a black starter alone.

## 2.3 The use of IBR during system restoration

### 2.3.1 Background

Most inverters used for solar photovoltaic (PV), wind, and a battery energy storage system (BESS) operate in a grid-following control mode. In this mode phase-locked-loops (PLL) or similar control systems monitor terminal voltage and automatically adapt inverter switching to ensure output power remains in synchronism with the grid.

Emerging IBR technologies referred to as grid-forming inverters have been proposed in the past 2-3 years. Grid-forming IBR essentially emulates the response of synchronous generators as close as possible despite still being an IBR where the inverters actively control their output power-frequency.

Grid-following IBRs have been around for 2 or 3 decades. Unlike synchronous generators they need a sufficient number of nearby synchronous machines to operate stably. However, the strength of the power system and the number of nearby synchronous machines and interconnecting lines is not the only factor that determines stability. Design and tuning of IBR control systems have an equally important role to play as will be detailed in this chapter. Another difference between synchronous generators and IBR is a more tightly controlled, sophisticated and non-linear response in the latter.

A synchronous machine provides approximately two-three times higher a contribution to fault currents when compared to an IBR. The reason for this difference is that the contribution of synchronous machine is inherent and non-limited whereas an IBR is designed to limit the fault current to protect the semiconducting devices used in the inverters. It is worthwhile noting that IBR can be designed to provide higher fault currents and there are practical examples of some IBR providing more than 2 pu fault current contribution. However, this comes at a cost and it is not common practice.

cigre logo <page_number>28</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 2.3.2 The use of grid-following inverters during system restoration

### 2.3.2.1 General considerations

SOs develop system restart plans which are well understood and for which operations and field staff receive regular training. While black starting from IBR could significantly impact these established plans, integrating grid-following inverters (or even grid-forming inverters when not used as a black starter) into existing plans may not require substantial changes to the existing ones. If the IBR resources are available, they can be leveraged, but if they are not available, the restoration proceeds as normal.

Most system restart plans rely on synchronous black start generators which can be started without an external source of power. These units are typically used to energise transmission paths to re-supply the auxiliary load of larger power stations so they too can be brought online. If these black start generators could also energise nearby wind, solar power plant or BESS, these additional resources could provide static and dynamic active and reactive power, thus potentially accelerating system restoration. The black start unit could provide sufficient inertia and short circuit current for stable operation of IBR and allow protective relays to detect faults.

Where and when grid-following IBR are connected during system restoration depends on their location and how best they can support timely load restoration. For example, it may be beneficial to utilise some wind farms early in the restoration process due to their proximity to the restoration path. Whilst it may be more beneficial to utilise other wind farms to assist with load pickup after power has been restored to large conventional units and during the time these conventional units are going through their startup sequence. Others may be too far away or too small to be of value during the early stages of restoration. The high short circuit ratio requirement may mean that many grid-following IBR cannot be energised until after a number of conventional generators are brought online providing sufficient grid strength.

The inclusion of IBR early in the restoration path could help maximising the primary operating reserve provided by the black start unit, while also minimising black start unit energy usage (e.g., reduce energy usage from pumped-storage power plants). This could be achieved by allowing the black start unit to provide the power to pick up a load; then dispatching IBR’s active power (assuming available energy resource) to meet that new load. The reserve avail able from the black start unit will thus be preserved at each step.

In addition, solar and wind power plants have been deployed on grids around the world to provide controllable reactive power down to as low as zero active power export. This feature could enable IBR to provide reactive power support, enabling black start generators to energise much longer paths to large conventional generators and load.

To provide a restoration support service a grid-following IBR could require settings or firmware changes (for existing resources) or catering for this service in the design stage. For existing IBR there is a potential to provide support, such as voltage control, using different control modes of operation. An example which could be applied is the automatic gain reduction (a control mode) which has been utilised in SVCs for several years and applied for system restoration to enable the SVC to be deployed under extreme operating conditions with lower system strength.

Present IBR (including both the grid-following and grid-forming) also have capability to provide primary frequency response and therefore this capability could also be used during system restart conditions.

Table 2-1 summarises key questions that need to be answered by power system modelling and analysis when using IBR to provide support during system restoration. Electromagnetic transient (EMT) studies are required to answer some of these questions; in particular, the potential susceptibility of IBR controls under low system strength conditions, and the inability of phasor-domain transients (PDT), or as commonly known root mean square (RMS), tools to assess such instabilities.

Cigre logo

<page_number>29</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Table 2-1 Specific issues related to integrating IBR into system restoration

<table>
  <thead>
    <tr>
        <th>Issue</th>
        <th>Details</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Changes to existing system restart paths</td>
        <td>* Is IBR nearby an existing restart path?<br/>* Does it require many switching steps to get to reach the resource?<br/>* Are there any potential adverse interaction issues with the surrounding network that require alteration of existing system restart paths? (See specific issues under item "Impact on system stability".)</td>
    </tr>
    <tr>
        <td>IBR's active and reactive power controllability</td>
        <td>* Does it follow a fixed power factor or is reactive power remotely controllable?<br/>* Does it provide dynamic reactive power support?<br/>* Does it provide primary frequency response?<br/>* Do other substations need to be energised to ensure all communications links in the SCADA communications chain are operational?</td>
    </tr>
    <tr>
        <td>Dependency on black start source</td>
        <td>* Will the black start generator be required to provide primary operating reserve to cover the loss of an IBR?<br/>* Can the black start unit provide sufficient operating reserve to stabilise the frequency in the event of the loss of the resource during system restoration?</td>
    </tr>
    <tr>
        <td>Impact on system stability</td>
        <td>The following would need to be specifically confirmed by EMT studies (unless otherwise indicated):<br/>* Synchronous generator and inverter transient stability during faults, transformer energisation, and load pickup<br/>* Frequency stability in response to generator or load tripping (typically phasor-domain studies looking at the wider restored network)<br/>* Meeting inverters' minimum short circuit ratio requirements to prevent instability<br/>* Minimum inertia requirements in the black start island (this is to determine the minimum physical inertia or the combination of physical inertia, emulated inertia provided by grid-forming inverters and fast frequency response by grid-forming or grid-following inverters)<br/>* Risk of harmonic resonance issues and/or inverter controller harmonic instability<br/>* Specific studies such as ferroresonance and subsynchronous oscillations if identified as potential risks</td>
    </tr>
  </tbody>
</table>

cigre logo

<page_number>30</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <tbody>
    <tr>
        <td>Power system protection<br/>security and reliability</td>
        <td>* Will there be sufficient fault current for main and backup protection to detect the faults that might be experienced during system restoration?<br/>* Will directional elements be affected if inverters do not provide negative sequence current?<br/>* Will inverter post-fault active power recovery result in relay maloperation?<br/>* Will inverters ride through any voltage sags during faults or load pickup?</td>
    </tr>
  </tbody>
</table>

## 2.3.2.2 Inverter short circuit ratio requirements

Grid-following inverters have minimum short circuit ratio requirements. This is often defined by the ratio of the short circuit current magnitude at the inverter terminal or high side of grid transformer to the total rated current of the IBR.

If the short circuit ratio is not met and the inverters energised and export power, then the inverter may not remain stable in response to grid disturbances. This instability usually manifests as failure to recover from faults and other disturbances or sustained oscillations [B16],[B17],[B18], but other known characteristics include the following:

* Voltage instability

Inverters under low short circuit ratio conditions may have high sensitivity of voltage to power resulting in high voltages or voltage oscillations. Unless under or over-voltage persists long enough for voltage protection to operate, other protection devices may not detect the situation. Operator action may be required to manually disconnect the IBR.

* Control instability

Voltage fluctuations on the grid due to load pickup or faults could cause the inverter control to switch in and out of fault ride-through mode due to changes in real and reactive power output. Unless the voltage is pushed low enough to trigger undervoltage protection to trip or a protection function internal to the inverter trips, then the inverter could continue to operate in an erratic or oscillatory manner.

* Control interaction between neighbouring inverters

* PLL instability and loss of synchronism

This occurs where the voltage phase angle changes significantly during faults or where voltage becomes significantly distorted. It could result in inverter AC output current frequency rising and the inverter losing synchronism with the grid. If the PLL quickly locks back into synchronism, this can cause power swings and protection maloperation. If the frequency falls outside of frequency ride-through curve then the inverter may trip, but if it continues to operate it may impact on impedance phasor calculation and directional polarisation.

Short circuit ratio requirements could restrict the number of individual IBR units with grid-following inverters, which can be brought online early during system restoration. For this reason, it may be necessary to delay their connection until more synchronous generators or condensers have been brought online or the black start island has been synchronised to a larger grid.

One benefit of the use of short circuit ratio is that it can largely ensure that there is sufficient fault current for protection to isolate faults on the path to the inverter. There are several methods for calculating short circuit ratio and a full discussion is beyond the scope of this TB, but as a simplified example, consider a 50 MW wind power park consisting of Type IV full converter wind turbine generators with a current limit of 1.2 pu (typically in the range of 1.2-1.5 pu) connected to a 20 kV collector network. The positive sequence current limit of the combined inverters equates to approximately 1732 A. With a short circuit ratio requirement of 5, this would require a positive sequence short-circuit current magnitude of at least 8660 A from the grid to the 20 kV busbar. With this 20 kV fault current there would be approximately 1574 A flowing on the 110 kV side of the grid transformer. For current and impedance-based line and transformer protection relays configured with minimum operating currents in the range of 10-20% of current transformer continuous rating and typical 110 kV transmission grid current transformers (CT) ratings in the range of 600-1600 A, most low-impedance faults should be detectable once the short circuit ratio requirement is met.

cigre logo

<page_number>31</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

However, during the early stages of system restoration, operating conditions change frequently. Therefore, keeping track of fault current requirements would be challenging, including the number of grid-following IBR that can be synchronised.

## 2.3.2.3 The use of wind farms during system restoration - BIPS experience

There are 5 geoelectric fluent restoration areas implemented at Brazil’s Northeastern Region, as shown in Figure 2-1.

Geographical map of Brazil's Northeastern region showing 5 fluent restoration areas with load data: Xingó Area (799 MW), Paulo Afonso IV Area (759 MW), Luiz Gonzaga - North Area (585 MW), Sobradinho - South-west Area (215 MW), Sobradinho - West Area (280 MW), and Itapebi Area (229 MW). Total load restored is 2867 MW.

Figure 2-1 - Fluent restoration areas at Brazil’s Northeastern region

This region has significant wind power penetration, with almost 8 GW of installed capacity and its capacity factor reached 46% in December of 2019. This capacity should be explored to reduce the restoration time and improve the overall restoration process.

The following basic assumptions must be considered as an input for using wind farms in the BIPS’ restoration process:

* Definition of a minimum restoration area which may interconnect the wind farm to the AC substation at the point of common coupling (PCC).

* Determining the short circuit power of the grid’s AC substation at the PCC where the wind farms are connected.

* Determining the equivalent inertia of the minimum restoration area where the wind farm is connected.

* Evaluating the need for installing synchronous condensers (SC).

### 2.3.2.3.1 Definition of a minimum configuration to ensure the participation of an intermittent source in the restoration process

Studies and analysis presented in [B19] considered a minimum network configuration required for earlier connection of wind farms in the in Brazil’s Northeastern region restoration process:

* There are wind farm connections at the 500 kV João Câmara III and the 230 kV João Câmara II substations, with the total wind generation capacity installed approximately 1,400 MW and 670 MW, respectively.

* To connect these wind farms, a minimum configuration was identified as shown in Figure 2-2 representing the network after restoring Luiz Gonzaga and Xingó Areas, the parallel closure of these two areas at the 500 kV Angelim II substation and their loop closure at the 230 kV Campina Grande II substation.

cigre logo

<page_number>32</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Diagram showing the minimum configuration of the restoration area for Luiz Gonzaga and Xingó, including wind power farms, substations, and load connections.

Figure 2-2 - Minimum configuration after the parallel and closing loop of Luiz Gonzaga and Xingó Areas

## 2.3.2.3.2 Determining the short circuit power of the AC substation at the PCC

The evaluation of short circuit power (Scc) in MVA will help analysing and defining grid robustness for restoration. As noted previously, to connect wind farms at the 500 kV João Câmara III and/or at the 230 kV João Câmara II substations the minimum network configuration needed requires parallel closure and closed loop configuration of Luiz Gonzaga and Xingó Areas. The associated Scc for these areas are:

* Scc = 1,090 MVA at the 230 kV João Câmara II substation (Luiz Gonzaga HPP with 4 units and Xingó HPP with 3 units).

* Scc = 1,222 MVA at the 500 kV João Câmara III substation (Luiz Gonzaga HPP with 4 units and Xingó HPP with 3 units).

## 2.3.2.3.3 Determining the equivalent inertia of the restoration area where the wind farm is connected

Another study goal was to define the inertia of each minimum grid configuration considered for earlier connection of wind farms in the restoration process.

The Luiz Gonzaga HPP has 6 generation units (GUs), where units 1, 2 and 3 have inertia of 3.85 [s] each and the other three (4, 5 and 6) have inertia of 4.06 [s] each. All GUs have 274 MVA of rated apparent power. With a minimum of 3 GUs, Luiz Gonzaga fluent restoration area re-establishes 585 MW of load.

The Xingó HPP has 6 GUs, where all units have inertia of 4.5 [s] and 520 MVA of rated apparent power. The Xingó fluent restoration area re-establishes 799 MW with a minimum of 3 GUs synchronised. For this minimum configuration with 4 units at Luiz Gonzaga Area, 3 units at Xingó Area, and after parallel closure and closed loop configuration of both areas discussed previously and wind farm connections there is:

* $\sum$ Loads = 585 MW + 799 MW + 315 MW additional load = 1,699 MW

* $\sum$kinetic energy at rated speed = 2(3.85x274) +2(4.06x274) +3(4.5x520) = 11,354.68 MW

* Equivalent inertia normalized by the load (Heq) = 11,354.68 / 1,699 = 6.7 [s]

## 2.3.2.3.4 Dynamic studies to evaluate wind farms response

Dynamic studies were used to evaluate wind farms responses for:

* Additional load pick-up followed by the same amount of load rejection (110 MW at Natal region, the main city of Rio Grande do Norte state) and

cigre logo

<page_number>33</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Subsequent loss of one GU at Luiz Gonzaga HPP (LG HPP) after the same additional load pick up.

The voltage and reactive power after each step of the restoration path were validated with steady-state analysis.

Based on the results and analysis presented in [B19], the minimum grid configuration presented was the most robust for earlier wind farm connections, displaying the best dynamic behavior, better short circuit power and equivalent inertia level to ensure system security.

## 2.3.3 The use of grid-forming inverters for system restoration

### 2.3.3.1 General considerations

Whilst grid-following IBRs have short circuit requirements that could restrict or limit their ability to participate in restoration (refer to Section 2.3.2), grid-forming IBRs have the potential to assist in the early restoration stages where short circuit current is low. Grid-forming inverters do not rely on mechanisms, such as a PLL, to stay synchronised to the fundamental component of the voltage waveform as they can generate their own voltage waveform. Grid-forming IBRs can also contribute to the system strength.

Even with these benefits the location of grid-forming IBRs would still determine how best they can support the speedy system and load restoration. Consideration of the types of restoration services grid-forming IBRs need to provide would also be required. For example, if primary frequency response is required, or where the grid-forming IBR will act as a black starter then the need for energy storage is important (such as a battery, or battery with solar/wind sources).

There are several different grid-forming control schemes for inverters. The most well-known mechanisms are droop-based voltage and frequency regulatory platform, and virtual synchronous machines (VSM) or virtual synchronous generators (VSG). VSM/VSG can include one or all of virtual inertia, damper windings, synthetic inductance, and flux/excitation models (alternator systems) on top of droop voltage and frequency controls. IBRs incorporating VSM/VSG functionality synthesise the function of kinetic energy, meaning that there is no real difference when compared to mechanical (rotating mass) systems. In essence, a VSM or VSG creates its own internal voltage, equivalent to the EMF of a synchronous machine. Power flow is defined by the fundamental principles applicable to power exchange between to voltage sources.

### 2.3.3.2 Grid-forming inverters as a cranking generator

Emergency backup systems for black start generators without inherent built-in capability has been traditionally provided by small diesel generators, or a smaller fossil fuel-powered turbine compared to the much larger units interfacing with the transmission and distribution grids. As such these smaller units are not directly connected to the transmission and distribution grids to provide black start capability. If BESS are used to provide the same "cranking" capability, they can be sized accordingly requiring a fraction of MW/MWh size of much larger grid-scale BESS projects. This would be a particular advantage for grid-forming BESS if they are used as a cranking generator rather than as the main black starter. This is because most commercial BESS projects are based on lithium ion with its known MWh limitations, limiting their capability to provide black start services for extended period. The following applications currently exists worldwide where a BESS is used as a cranking generator to provide the black start capability for a synchronous generator.

* The first known application is the use of a 33 MW / 20 MWh BESS to restart a 44 MW combined cycle natural gas turbine in 2017. The BESS is located at El Centro Generating Station in Imperial Valley, California.

* More recently, in mid-2020 FlexGen, a US system integrator, deployed a 12 MW / 5.4 MWh BESS to black start one of the two 77 MW gas turbine generators including a 112 MW step-up transformer for a utility in Indiana.

* A 7 MW / 5.48 MWh BESS will be installed at the 720 MW Marsh Landing Generating Station, comprising four gas turbine generators. The black start capability provided by the BESS can support up to three attempts to restart two of the Marsh Landing gas turbine units within one hour. It is noted that the ratio of BESS MVA to the MVA size of the synchronous generator to be restarted by the BESS has been decreasing significantly since the first application.

cigre logo <page_number>34</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 2.3.3.3 Grid-forming inverters as a direct black start source

### 2.3.3.3.1 Additional considerations

Besides their use as a cranking generator for the main black starter, grid-forming inverters can also independently black start the system. This requires additional capabilities and considerations as highlighted below.

To provide the black start capability, considerations need to be applied on whether the normal overload and fault current capability of the inverters is sufficient to ensure a successful system restoration or deliberate uprating of semiconducting switching devices may be required. Note that commercially available inverters in the market offer a range of 1.2 to 2 pu overload capability. This is approximately twice lower than that provided by a synchronous machine.

The two main elements within power systems to be considered for a system restoration are the transformers and transmission lines, as large inrush currents are associated with their energisation. For transformers the inrush current can be up to 10 times their nominal current. Transmission lines can have either capacitive or inductive characteristics, and their energisation should also be considered. The inrush current when energising key power system elements (transformers and lines) can therefore be used as a reference when determining the inverter’s overload capability. However, this could make the solution commercially non-viable. Therefore, to utilise grid-forming inverters as stand-alone black start assets, a soft energistaion (or soft start) mechanism is required within inverter controls to allow for gradual voltage increment (ramp up), where the inrush current can be limited.

Figure 2-3 shows a simulation example of the soft start process for a grid-forming BESS in a microgrid. In this example with the VSG platform bypassed, and black-start mode voltage magnitude and angle reference signals sent to the inverter inner control loops (voltage/current control loop), the inverter terminal voltage ramps from zero to its nominal value.

As can be seen in Figure 2-3, the three-phase voltages at the controlled node of the microgrid perfectly follow the ramp reference signal V<sub>ref</sub>. The zoomed box highlights the correct dynamic behaviour when the VSG control channel is activated with switching the voltage magnitude and angle references from black start mode into the VSG mode, and with the reset of the VSG control integrators.

<table>
  <thead>
    <tr>
        <th>time [s]</th>
        <th>V_ref [V]</th>
        <th>v_An^BESS [V]</th>
        <th>v_Bn^BESS [V]</th>
        <th>v_Cn^BESS [V]</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.2</td>
        <td>75</td>
        <td>75</td>
        <td>-75</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.4</td>
        <td>150</td>
        <td>150</td>
        <td>-150</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.6</td>
        <td>225</td>
        <td>225</td>
        <td>-225</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.8</td>
        <td>300</td>
        <td>300</td>
        <td>-300</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.0</td>
        <td>315</td>
        <td>315</td>
        <td>-315</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.2</td>
        <td>325</td>
        <td>325</td>
        <td>-325</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.4</td>
        <td>325</td>
        <td>325</td>
        <td>-325</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.6</td>
        <td>325</td>
        <td>325</td>
        <td>-325</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.8</td>
        <td>325</td>
        <td>325</td>
        <td>-325</td>
        <td>0</td>
    </tr>
    <tr>
        <td>2.0</td>
        <td>325</td>
        <td>325</td>
        <td>-325</td>
        <td>0</td>
    </tr>
  </tbody>
</table>

Figure 2-3 Controlled BESS bus voltage time profiles during black start procedure

There are still other concerns to be addressed before grid-forming inverters can be used as the stand alone black start assets when utilising transformer soft start techniques. The two main concerns are as follows:

* Undervoltage protection issue

Several feeders might drop out when the voltage is below certain thresholds, so there will be a need for a customised protection settings for the duration of start-up. An energisation

cigre logo

<page_number>35</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

protection group with special settings aims to relax the tight thresholds designed for normal operation for period black start period. For example, a directional relay might be needed to be deactivated for the start up.

*   Inverters getting out of synchronisation

When starting with zero voltage, parallel inverters cannot remain synchronized. There are number of techniques that can be used for this purpose. Some of these techniques are addressed in the test case presented below.

### 2.3.3.3.2 Off-grid mining operation at Newman Power Station, West Australia

Roy Hill Iron Ore mining operation is in a highly remote area which is more than 1,300 kilometres away from the state capital Perth in Western Australia. The mining operation is supplied by Newman power plant via 120 km 220 kV transmission lines. The existing four gas turbines in this plant provide the required power to the mine. Of the four gas turbines, two needed to be always online even though the mine loading level could be supported by one unit. The second generator was used to provide spinning reserve support. An 8 MWh battery interfaced through 32 MW grid-forming inverters now provides the spinning reserve capability for the power plant and allows the extra gas turbine to go off-line during normal operation.

The grid-forming BESS also provides the black start capability. The 32 MW BESS is designed to energise a 100 MVA transformer and a capacitive 120 km of 220 kV transmission line. However, there were synchronisation challenges to be rectified before this can happen.

Diagram of Newman Power Station and Roy Hill mine power system showing gas turbines, 100 MVA transformer, 120 km 220 kV transmission line, and mine loads.

Figure 2-4 The capacitive line sources 13 Mvar reactive power at the start of energisation process at no load, which decays to zero once the line is delivering real power

When starting with zero voltage, parallel inverters cannot remain synchronised. One solution is to energise one set of inverters running by themselves. For this application, this was proven challenging. This is because although one inverter can energise the 100 MVA transformer, it cannot provide the cable charging of unloaded transmission lines which is in the order of 13 Mvar. Alternatively, all inverters could be brought online together at 10% voltage (such that they remain synchronised to each other) and then start ramping from 10% instead of from 0%. However, a 100 MVA transformer still requires 100 MVA to start which could not be managed by a 32 MVA BESS even with 2 pu overload capability that these specific grid-forming inverters have been designed with (32 x 2 = 64 < 100 MVA). Another solution was to have a separate device to energise the transformers. A 2-module inverter (200 kVA) was enough to energise a 100 MVA transformer, and then synchronise the transformer to the rest of the system.

### 2.3.3.3.3 Dalrymple BESS, South Australia

The 25 MW grid-forming Dalrymple BESS in South Australia can black start the local 33 kV distribution network as shown below. This is achieved through a soft energisation of BESS coupling transformers (6 x 6 MVA) and one of the substation transformers (25 MVA) with the subsequent energisation of the two 33 kV distribution feeders.

cigre logo <page_number>36</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
      <th colspan="4">132 kV
<br/>
33 kV</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td colspan="4"></td>
    </tr>
    <tr>
      <td colspan="4"></td>
    </tr>
  </tbody>
</table>

Figure 2-5 schematic diagram of Dalrymple BESS in South Australia

## 2.3.3.3.4 Other applications

A brief description of two other known applications is presented below with more details provided about both in Chapter 4 which discusses physical testing of black start capability of the grid-forming inverters in conjunction with the wider power system.

* The first known application of using onshore wind farms for system black start is the 69 MW Dersalloch wind farm in Scotland. It is noted that the wind farm was commissioned several years ago as grid-following wind turbines, but its control system software was upgraded to provide the black start capability based on the so-called VSM.

* Recently a 12 MW / 24 MWh BESS was used in France to restart a 10 MW wind farm. This application differs from others discussed so far as the BESS and wind farm are not located within the same connection point, and black starting the wind farm required energising parts of the network in between, and the need for multi-party involvements. Further details are provided in Chapter 4.

## 2.4 The use of HVDC links

### 2.4.1 Line commutated converter (LCC) HVDC links

The very first commercial HVDC link between Sweden and the island Gotland provided black start capability. Since the HVDC link used was an LCC, a synchronous condenser was required to start-up the DC link on the Gotland side. In general, LCC HVDC technology can be used in a bottom-up restoration strategy to provide fast active power regulation (primary frequency regulation). Key concerns with this technology are the need for a sufficient short circuit ratio (SCR), implying the need for a sufficient number of synchronous generators/condensers in the system, and high likelihood of commutation failure. This sub-section discusses the use of LCC HVDC links in BIPS during system restoration.

### 2.4.1.1 LCC HVDC links in BIPS

BIPS has 6 LCC HVDC Links connecting large hydro power plants to load centres of Southeastern region involving long distances as shown in Figure 2-6 [B1].

cigre logo

<page_number>37</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Map of Brazilian HVDC LCC links in operation showing projects like Belo Monte 1 & 2, Madeira, and Itaipu with their respective voltage and power specifications.

Figure 2-6 - Brazilian HVDC LCC links in operation

## 2.4.1.1.1 Basic Assumptions to Use HVDC Links during system restoration

The Brazilian Grid Code defines the minimum SCR requirement to ensure secure operation of the HVDC link during system restoration. In general, systems with SCR above 3 are considered robust (strong), while systems with SCR less than 2 are considered weak. The ideal situation is to increase the short circuit power at the converter substation by about 1,000 MVA, which can be achieved by installing one 300 Mvar synchronous condensers (SC) in the AC substation of the HVDC link converter station.

The minimum conditions for deblocking converter stations are based on the effective (equivalent) short circuit ratio (ESCR) as indicated Equation 2-1:

Equation 2-1 – Effective Short Circuit Ratio

$$ \text{ESCR: Effective (Equivalent) Short Circuit Ratio} $$

$$ \text{ESCR} = \frac{S_{cc} - Q_f}{P_{dc}} $$

This equation allows determining when to reconnect a HVDC link operating as an inverter, to speed up the restoration and to facilitate full reestablishment of the Southeastern Region load.

The use of Itaipu LCC HVDC link and the Belo Monte Bipoles 1 and 2 LCC HVDC links in the BIPS restoration process is already implemented in operational instructions. The use of Madeira Bipoles 1 and 2 LCC HVDC links will be evaluated in the future, because recently three -180/300 Mvar SCs were installed at Araraquara 2 AC substation, where the converter stations of both inverter terminals are located. These SCs will increase the fault level at inverter terminals, permitting the Madeira LCC HVDC link to enter the restoration process and reducing the risk of commutation failure. It is also worth noting that during the restoration process the requirements of harmonic performance and reactive power as well as the response and recovery times of DC Links can be relaxed.

## 2.4.1.1.2 Procedures for energising pole converter transformers for Belo Monte Bipole 1

To energise the pole 1 converter transformer, it is important to increase the voltage at the AC side of the converter station (550 kV), through network adjustments, to minimise the overvoltages, overcurrent and energy absorbed by the lightning conductor. Energising with and without the pre-insertion resistor or synchroniser is also required to ensure that the energisation can be performed at the required voltage.

Once an appropriate voltage is determined, pole 1 can be deblocked and the minimum AC filters can be connected for the minimum DC power. Once pole 1 is deblocked, energisation of the pole 2 converter transformer and changing the controller mode to bipolar operation can occur. Finally, the other pole can be deblocked with the first pole having minimum DC power for both poles and adjusting the number of AC filters for this DC power.

cigre logo

<page_number>38</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 2.4.1.1.3 Procedure for deblocking poles of converter station terminal for Belo Monte Bipole 1

To consider the effect of reactive power on the impedance seen by the converter station and to provide an estimate of system's robustness, the ESCR index is used. Once the short-circuit power and the minimum AC filters are known, it is possible to determine the available converter terminal DC power to ensure an ESCR of 3. For instance, Table 2-2 shows the DC power to be transmitted by the Estreito Converter Substation (500 kV) based on short circuit power and AC filters for the minimum grid configuration to ensure an ESCR = 3.

Table 2-2- DC power to be transmitted by the Xingu converter station from the 500 kV Estreito Substation

<table>
  <thead>
    <tr><th rowspan="3">Grid Configurations</th><th colspan="2">500 kV Estreito Substation</th></tr>
    <tr>
        <th colspan="2">Synchronous Condenser – SC</th>
        <th rowspan="2">Short-Circuit Power (MVA)</th>
        <th rowspan="2">Effective Short-Circuit Ratio (ESCR)</th>
        <th rowspan="2">Number of AC Filters (*)</th>
        <th rowspan="2">Qf (Mvar)</th>
        <th rowspan="2">DC power to be transmitted by the Bipole (MW)</th>
    </tr>
    <tr>
        <th>Numbers</th>
        <th>Mvar</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td rowspan="3">Grid</td>
        <td rowspan="3">0</td>
        <td rowspan="3">-</td>
        <td rowspan="3">5,182</td>
        <td rowspan="3">3</td>
        <td>2</td>
        <td>400</td>
        <td>1,594</td>
    </tr>
    <tr>
        <td>3</td>
        <td>620</td>
        <td>1,521</td>
    </tr>
    <tr>
        <td>4</td>
        <td>800</td>
        <td>1.461</td>
    </tr>
  </tbody>
</table>

(\*) AC filter configuration at 500 kV Estreito Converter Station:

* Three (3) sub-banks of 220 Mvar Type A of 3°/11°/50° triple tuning harmonics.

* Three (3) sub-banks of 180 Mvar Type B of 13°/24°/36° triple tuning harmonics.

* Six (6) sub-banks of 275 Mvar of capacitor banks.

Table 2-2 shows how much can be gained by restoring loads in the Eastern, Metropolitan and Mantiqueira Regions of the Minas Gerais’ State located in the Southeastern Region, from the 500 kV Estreito Substation.

Note that despite inclusion of LCC HVDC links to assist the restoration process (Itaipu LCC HVDC link in 2016, Belo Monte LCC HVDC Bipole 1 in 2018 and Belo Monte LCC HVDC Bipole 2 in 2019), the links have not yet been used in practice as there has not been a total or partial disturbance in the Southeastern Region.

## 2.4.2 Voltage Source Converters (VSC) HVDC

An VSC HVDC can be a valuable black start resource. With VSC there is no risks of a commutation failure and it does not require a high short circuit power for stable operation. The inherent controllability of a VSC means that the HVDC control can be operated in an island mode and provide a stiff voltage and frequency on the AC side requiring black start. During early stages of restoration when much active power flow may not be required, the VSC has the capability to act as a STATCOM providing reactive support to the restoring grid expediting circuit re-energisation and subsequent voltage containment. Later in the restoration, the VSC HVDC can provide a higher active power output to support load pickup and synchronisation to other islands whilst continuing to regulate the voltage and frequency of the power island which is in the process of growing progressively.

The VSC HVDC can be used in the following situations:

* When the HVDC joins two networks, one in black out and the other one operational. In this case, the VSC can provide active and reactive power support.

* By using nearby hydro or gas turbine generation plant or, alternatively, by using internal source (i.e., diesel generator properly sized) the VSC can provide active and reactive power for primary regulation of voltage and frequency.

Two different ways of re-energising the blacked-out network can be provided:

* The step re-energisation: the passive network is suddenly supplied at about 0.9 pu voltage.

* The ramp re-energisation: the converter control starts a “soft re-energisation” of the blacked-out network ramping the voltage from 0 to around 0.9 pu in several seconds

Once energised at approximately 0.9 pu voltage the set-point for the AC voltage and frequency can be adjusted by the HVDC operator. Loads can also be connected stepwise.

cigre logo

<page_number>39</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

The passive network supplied by the HVDC link shall allow additional generators to synchronise and the HVDC shall then contribute to balancing this separate network with primary frequency and voltage regulations and finally to allow synchronising with the stronger network (if applicable).

Voltage source converters have simplified the black start sequence offered by the HVDC technology. A VSC HVDC is self-commutated meaning that it can operate at zero power transfer and with the appropriate control, have the capability to energise the AC grid. After the US Northeastern blackout of 2003 there was practical experience of utilising HVDC to restore a system post blackout. The Cross-Sound Cable, a VSC HVDC interconnector between New England and Long Island was used to energise portions of the Long Island grid [B20].

When black starting using the existing VSC HVDC technologies, there is no inertia present at the beginning and limited inertia during early stages of restoration. Frequency management via rapid ramping controls maintain the power island, however, given the lack of inertia voltage angles within the power island may move dynamically as this is occurring. During a black start the AC system is also reliant on the black start resources of the VSC HVDC to provide enough fault current to maintain a stable restored grid. The short circuit current of a VSC HVDC is limited by its control system and overload limits of semiconducting switching devices. These limitations may adversely impact the dynamic characteristics of the grid during the energisation of an AC grid from a VSC HVDC link, and the protection performance at both the transmission and distribution levels.

There have been several black start tests using HVDC as the primary source, particularly using interconnectors between asynchronous areas, where the likelihood of both sides of the HVDC being blacked out is reduced. Black start tests on East – West Interconnector (EWIC) between UK and Ireland and Skagerrak 4 between Denmark and Norway have been well documented [B21] and [B22]. These tests have determined several unique issues with both protection and operation of HVDC while restoring the AC grid. Chapter 4 presents several physical tests using VSC HVDC as a black starter for recent installations including Nemolink between Belgium and UK, ALEGro between Belgium and Germany, and discusses issues observed, how they were tackled and lessons learned.

## 2.5 Requirements for different generation technologies – Australian example

### 2.5.1 Background

In the Australian National Electricity Market (NEM), system restart ancillary services (SRAS) have been traditionally acquired from synchronous generators with black start facilities which can also energise the transmission network to be able restore a certain level of supply.

Recent NEM regulation changes (in 2020) were introduced to account for fewer traditional black start resources and increasing levels of IBR. The regulatory changes also aimed to ensure the NEM would have sufficient restart capability in future, considering a decline in non-blackstart synchronous generators availability which still support restoration, e.g., through provision of voltage and frequency support.

The NEM ISO, the Australian Energy Market Operator (AEMO), undertook investigations indicating that historically-procured black start sources may no longer be able to contribute significantly to restoration, resulting in fewer or different viable restart paths that can be used while maintaining a stable system. The most important contributors to this change in the NEM are:

* High penetration of inverter-based, intermittent grid-connected generation with no black start capability and, at the time of writing this brochure, with less understood and utilised capability to support grid reliability and security during restoration.

* Synchronous generation traditionally provided both the energy (MW) and the system support needed to continue the restoration process after initial restart.

* Synchronous generators historically assumed to be available during restoration are becoming less reliable as they age, with some indefinitely mothballed or retiring.

* Many of the synchronous generators that remain in service are increasingly offline for commercial reasons during normal operation. At best this would mean a cold start, adding several hours to the restoration process. At worst, there may be insufficient fuel supply or available staff for the generator to provide any support at all.

* Fewer static loads (i.e., not connected via power electronic inverters) available for grid stabilisation, combined with a very high DER uptake (such as rooftop PV), making it increasingly difficult to restore supply in a stable manner.

cigre logo

<page_number>40</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

The new regulatory requirements aimed to incentivise the procurement of IBRs or other technology as either ‘black start’ services or a new ‘restoration support’ service, for progressive NEM restoration.

## 2.5.2 IBRs to provide support during restoration

To procure a NEM restoration support service, from any type of technology (synchronous or IBR), the plant needs to provide one or more of the below capabilities. These restoration support services would be considered in conjunction with other black start services in the area.

* Self-start capability (this capability would only be considered in conjunction with one or more of the other capabilities).
    

    - Energise up to its PCC with a predetermined level of external supply (via the restored power system) or internal supply (such as batteries/UPS/diesel generator) to its auxiliaries to enable independent start-up of the generator.

* Voltage or reactive power control capability
    

    - Provide steady-state and dynamic voltage or reactive power at its PCC or another location (in the power system or within the plant). The service should also allow the voltage or reactive power setpoint to be controllable in a specific range with pre-determined level of accuracy and damping requirements.
    

    - If controlling voltage, the service should also be able to operate within a 90% to 110% nominal voltage range. If providing reactive power control, it should help support the network voltage and energisation during restoration.

* Frequency control capability
    

    - Provide steady-state and dynamic frequency control to assist with frequency variations during restoration to within a specific frequency range (not exceeding a certain threshold) and with an agreed droop/dead band setting.
    

    - Frequency control can be provided to increase/decrease its active power in response to a change in power system frequency and/or via an active power setpoint change sent by AEMO.

* Stabilising load
    

    - Provide stabilising load to support other black start services or other large restored generators.

* Fault current capability
    

    - Provide sufficient fault current for correct protection system operation in combination with black start services or other online generators. This could be determined based on cranking path needs, other procured black start services and restoration procedures.

## 2.5.3 IBRs to provide black start capability

Recent NEM regulatory changes incorporate further flexibility in acquiring black start sources to different types of facilities or combination of facilities. This allows, for instance, IBR in combination with other sources (such as a synchronous condenser) to provide a black start capability. For example, a black start service could be provided by a hybrid battery and solar plant, or combination of synchronous machines and IBR, where they do not share the same PCC.

## 2.6 Information required from different generation technologies

As mentioned previously, to restore the power system following a major disturbance, SO control center staff utilise a set of system restoration plans, operating procedures and guidelines that document a strategy and steps to restore the system. These system restoration plans are an important aspect of operator preparedness and increasing the likelihood of successful and expeditious power system restoration.

cigre logo 

 <page_number>41</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

To develop restoration plans, information on generator capabilities and limitations following a full or partial blackout event is paramount. This information is important even if the generator is not black start capable or capable of actively supporting the restoration process. Information from generators and how SOs should interact with generators during restoration assists in:

* Improving co-ordination when restarting supply in the power system

* SOs effective use of plant during restoration

* Early identification of issues that can delay the restoration

* Improving the overall restoration time.

Therefore, sufficient information from generators will help coordinating the safe implementation of restoration plants. For example, in the Australian NEM, generator capabilities during emergencies or following a blackout is obtained through a mandatory survey prior to their connection. These surveys are called Local Black System Procedures (LBSP). In the NEM network owners/operators are also required to provide information on use and operation of their network during system restart.

The below provides brief examples of how information from generators and network owners can be important for system restoration.

* Generator loading level requirements. Understanding a generator’s minimum stable load level requirements, will assist SOs co-ordinate feeder restoration with sufficient load secured ahead of the generator restart.

  Without this information, SOs may not be prepared to make available sufficient load for those generators when needed. This could delay or impact restarting non-blackstart generators and potentially delay the overall restoration process.

* Generator limitations, such as rough running bands, to avoid when restarting or specific ramp rates that the generating units can tolerate when restarting. This information will assist SOs co-ordinate with these generators during their restart and helps mitigate inadvertent tripping or damage to equipment if these limitations are not planned for in advance.

* Restart process of the generation technology including timeframes to reach a certain capacity and the required assistance from the grid to restart, for example grid supply to energise generator transformers and cables to the generating unit terminals.

Example information from SOs to help co-ordinate effective energisation of the network to generators and loads could be.

* Locations of synchronising points in the network.

* Availability of communication.

* TSO/DSO Staffing arrangements, including day/night arrangements.

Where the generation technology has multiple modes of operation, information when the technology is operating in the different modes is also important to obtain. For example, a battery that can generate or consume power or a hydro plant that can generate or act like a synchronous condenser. Specifically, this is important where these different modes have differences that could impact on restoration (such as in their restart process or capabilities once restarted).

## 2.6.1 Generator shutdown and restart process

Generator operators have processes and procedures to safely shutdown and restart their equipment (including a full shutdown and startup as required during a blackout and subsequent restart). For SOs it is important to understand key information on generator shutdown and startup processes, to best co-ordinate and be prepared to re-supply various generators on the network.

The types of key shutdown and restart information that is important to obtain from operational generation are provided in Table 2-3 and Table 2-4.

cigre logo

<page_number>42</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Table 2-3 Generator shutdown information

<table>
  <thead>
    <tr>
        <th>Key information from generators</th>
        <th>Importance for SOs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Generator restart procedure and fuel supply required to restart</td>
        <td>Including order of restart and time to prepare for synchronisation.<br/>This assists SOs understand what units/plant be synchronised with the network as the generator restarts, including initial capacity. Additionally, this assists understanding what MW levels can be supported for load restoration as the network is re-energised.</td>
    </tr>
    <tr>
        <td>Switching arrangements to receive supply from the grid, and whether this is different to normal operation</td>
        <td>Certain generators could have specific network connection or switching arrangements and interlocks. For example, where their restart and re-connection to the power system require co-ordination with the network operator. In these cases, it is important to understand the special switching arrangements, if they vary from normal operation and to ensure that this process is understood at all levels (SO, network operators and generator) to safely co-ordinate the restart of that generator following a blackout.</td>
    </tr>
  </tbody>
</table>

Table 2-4 Generator restart information

<table>
  <thead>
    <tr>
        <th>Key information from generators</th>
        <th>Importance for SOs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Where the generation technology needs to receive external supply to restart</td>
        <td>This is the location where the generator needs to receive external grid supply to restart, which is typically at the grid side.</td>
    </tr>
    <tr>
        <td>Restart timeframes, specifically from various states pre-shutdown.</td>
        <td>Restart timeframes are important to understand depending on generation technology.<br/>For instance, a coal fired generator may restart from a cold state (where they were not online for some time before the blackout), warm state (recently shutdown) or hot state (operating prior to the blackout).<br/><br/>For other types of generators consideration of whether they are restarting from standstill (or not online for some time prior to the blackout) and whether this has any impact on their restart times is also important.<br/>This information is pivotal, as it could not only impact on restart times of that generator but the overall power system restoration time. Understanding how long a generator takes to restart from different state, means that SOs can plan in advance for these conditions. For instance, accounting for an alternative cranking paths, or restarting other generators, if a generator’s restart time is significantly long.</td>
    </tr>
    <tr>
        <td>Length of time without external supply without impact on restart when supply becomes available</td>
        <td>There may be emergency supply located at generator sites that provide auxiliary support. It is important for SOs to understand whether their restart timeframes, or arrangements are impacted if these emergency supplies run out of fuel or charge (e.g., battery/UPS or diesel generator).</td>
    </tr>
    <tr>
        <td>Minimum loading requirements for stable operation load steps and ramp rates</td>
        <td>Generator minimum loading levels are important to understand, so that SO’s can prepare and make load available once the generator has restarted. For example, minimum load levels may be required to ensure that the generator operates stably.<br/>These loading requirements can be specifically accounted for in restoration plans and be coordinated with DSOs to ensure sufficient load is made available.</td>
    </tr>
  </tbody>
</table>

cigre logo 

 <page_number>43</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Key information from generators</th>
        <th>Importance for SOs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Islanding capabilities</td>
        <td>Some generators may have capabilities to island with an isolated load or with another generator and isolated load. By knowing which generators have islanding capabilities, SOs can proactively contact these generators to enable supply to a local township following a blackout and can be considered ahead of a blackout.<br/>Additionally, SOs would need to understand if these islanding capabilities are activated and under what conditions, to co-ordinate the re-synchronisation with this smaller island. Tests to ensure correct transfer between the grid-connected and islanded mode are generally sought by SOs on a yearly basis.</td>
    </tr>
    <tr>
        <td>Capabilities to energise transformers or a dead bus</td>
        <td>Generators may have the capability to energise their own step-up transformer or even larger transformers (such as on the network). In this case, if a generator can energise its PCC this would assist in the early stages of restoration by relieving the burden of other restored or black start generators.<br/>Having this information available means that SOs can plan ahead or contact the relevant generators to utilise this capability during restoration.</td>
    </tr>
    <tr>
        <td>Special startup capabilities, such as TTHL.</td>
        <td>Certain generators may have special startup capabilities that could be enabled. This could include transition to TTHL scheme, where the generating units do not shutdown, but remain operating, disconnected from the power system and supplying their own house load.<br/>In this example SOs need to understand how many units are capable of TTHL, what factors could impact on successful TTHL and how long they can operate stably on house load.<br/>This type of information is especially important if the generator provides a black start service. However, even if they are not a black starter, SOs need to know how to best co-ordinate re-synchronisation of these generators with the rest of the network.</td>
    </tr>
  </tbody>
</table>

## 2.6.2 Communication facilities

Availability of adequate communication facilities during a restoration is critical in coordinating restoration. SOs would be in regular communication with various parties to co-ordinate the restart process. Understanding what generator communication facilities are available (e.g., landline, mobile, satellite phone, other telecommunication devices) is therefore important, as well as dependencies of communications on other critical infrastructure that could also be affected by the blackout. Obtaining this information in advance (such as timeframes of communication availability and where these are located – local vs remote) will assist in planning and better preparedness for restoration. Availability of telemetry (SCADA and wide area monitoring system (WAMS)) is also required during system restoration.

## 2.6.3 Other technical information applicable to all generation technologies

There are also other aspects of generator behavior during restoration that would be useful for SOs to know in advance. These include:

* Protection settings such as over or under voltage/frequency and under-excitation settings. This will enable SOs plan and mitigate issues particularly in the early stages of restart in weaker grid conditions, with more voltage and frequency transients during line/transformer energisation and load restoration.

* Voltage and frequency control capabilities of generators during emergency and restoration conditions. This relates to the ability of a generator to provide steady-state and/or dynamic voltage or frequency control during the restoration process, particularly where the grid is weaker and more likely to have voltage (e.g., Temporary Overvoltages (TOV)) and frequency transients compared to normal system operation. This information will help the SOs better understand and utilise these generator capabilities to assist restoration, potentially helping

cigre logo

<page_number>44</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

reduce the overall restoration timeframe. Without this information, the burden of voltage and frequency control could remain with a few generators that have those known capabilities or via the black start sources.

* Fault current that can be provided during restoration. Similarly, to voltage and frequency control capability information, understanding the level of fault current that can be provided during restoration and how long it can be sustained can help plan and co-ordinate utilising these generators, particularly during early stages of restoration to assist with correct protection operation.

## 2.6.4 Synchronous generators

### 2.6.4.1 Black start

In addition to the information listed in section 2.6.1, there are other key information useful to understand about black start capable synchronous generators. Some of this information may also be relevant to synchronous generators that do not have a "black start" capability but will be involved later on in the cranking path.

* The process by which the synchronous generator can independently restart without external supply.

* Relevant emergency generators capable of enabling at least one unit to operate and availability of their fuel source, such as diesel generator set or bleed water turbines.

* Specific transformer energisation process

This could include energising both the step-up generator transformer and network transformers, and whether any special process, e.g., soft energisation, can be utilised.

* Synchronous generator auxiliaries

Synchronous generator auxiliaries (e.g., pumps, drives, motors) may also have specific withstand capabilities that would be important to understand or make explicit provision for in restoration procedures. This includes upper and lower values of frequency tolerance at different generating unit outputs.

* Information regarding special generator startup procedures (e.g., TTHL)

As mentioned in Section 2.6.1, information on special generator startup/restart processes for black start is critically important for SOs. For example, a TTHL process, which is not necessarily a startup process, but a specific setup of some generators that enable them to remain online even when disconnected from the power system, supplying only their own house load. This means that the timeframe to reconnect their generating units is reduced compared to restarting the units when offline (even when in a hot state).

* Black start service timeframes

Those synchronous generators that will be providing black start services will also have specific time frames to restart after receiving instructions from the relevant SO.

* Contingency plans and multiple restart capability

To account for problems arising during restoration, which may cause the black start generator to trip or disconnect, the generator may have the ability to attempt another restart. The requirements on how many restart attempts are required will vary depending on SO, jurisdiction and capabilities of the black start generator. For example, the requirements could be three restart attempts in two hours, where the emergency generator can provide this.

Black start service may have contingency plans if the generator fails during restoration. Information on these contingency plans would enable SOs better co-ordinate with the restored network and when best to re-synchronise with the black start generator once restarted (where the restored island is maintained following the generator trip).

* Speed control (isochronous) operation

Until the transmission system becomes interconnected again, the black start generator must ensure that the restored island is stable, that may include other non-blackstart capable generators and loads. For synchronous generators, the frequency can be maintained within the limits specified by the jurisdiction through specific governor control capability. This capability needs to be understood ahead of a blackout.

cigre logo <page_number>45</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Maximum size of block load (sudden load change)

During restoration re-energisation of feeders, loads are expected to be restored in stages or blocks. In this case, if the load block is kept to a maximum value of say 10-20 MW , the synchronous generator is expected to keep frequency and voltage within values specified by the SO or according to network regulation.

* Availability

Availably of a black start generator relates to the percentage of availability of its equipment over a particular period. Availability information can be based on historical or forecasted data, depending on whether the black start service is newly installed or has been operational for some time. Historical availability includes periods where the generator was operational and capable of providing the black start service but excluding periods of maintenance or outages .

* Reliability and historical testing of black start capability (typically done annually or bi-annually)

Reliability information for a black start generator refers to all components of its equipment being able to provide black start without failure. This could be based on

- Historical tests of the black start service (as described further below)

- Historical use of the service where blackout has occurred

- Age and conditions of the equipment

Reliability and availability information provides SOs with useful information prior to procuring the black start service, as it relates to suitability of the generator as a black starter.

* Operation at minimum load

During early stages of restoration, a black start generator may be supplying only its auxiliaries or their minimum loading requirements. In this stage, it is important to understand what the black start unit minimum loading level is (this could be different to normal operation) and impacts on generator’s capabilities at these lower loading levels. For example, whether their reactive power capability is impacted compared to the normal operation.

## 2.6.5 IBRs

This information helps SOs better utilise IBR during restoration (for black start or restoration support), or at the very least gain a better understanding of when they could be re-synchronised and used during the restoration sequence. The types of information that would be important to obtain from IBR are covered in the following sections.

### 2.6.5.1 Black start

In addition to the information described in Sections 2.6.1 to 2.6.3, the below information specific to black start capable IBRs would also be useful to obtain:

* The supply source for the local auxiliaries

* Length of time that the IBR can maintain a certain level of MW. For intermittent resources (wind and solar) this would depend on having adequate energy source available for a period of time. However, for BESS this can be explicitly stated.

* Inverter control system changes required to provide black start capabilities

- Different control modes, particularly where this is different to normal operation. For instance, grid-forming, islanding or other modes and their capabilities to provide black start service.

- Control parameter changes from normal operation, such as automatic gain reduction, and whether this impacts on the generator capability during restoration.

* The process to switchover control modes or parameters.

- Where switchover of control modes or parameters are necessary to provide black start, information on whether the switchover process is automatic or requires manual intervention (e.g., is enabled by an operator remotely or on site), will need to be accounted for in restoration plans.

This also provides indication on IBR readiness timeframes, such as staffing availability (where operator control is needed) and what impacts remote operation

cigre logo

<page_number>46</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

may have on utilising the resource. For instance, where remote operation is needed (e.g., overseas) possible impact on readiness to switchover at any time of the day.

* Restart process without external supply

    - This information includes the supplies utilised for various stages of the generator restart process, where this is different to the primary fuel source, for example the use of a diesel/gas generator or battery/UPS system.

    - Additionally, for better preparedness to co-ordinate with the black start IBR, information should capture steps required where the black start service consists of a combination of plant. For example, where the black start service consists of a combination of IBR and a synchronous condenser, which are connected at different PCCs.

* Fault current contribution capabilities

* Availability and Reliability

    - Similar to the information for availability and reliability as needed for synchronous generators, however, taking into account the intermittency of IBR sources such as wind and solar.

* Contingency plan

    - Similar to that described for a black start synchronous generator. Information on IBR black start capable contingency plans to restart following a failure/trip during restoration will assist SOs co-ordinate the restoration process and when best to re-synchronise the IBR black start source once restarted.

* Specific transformer energisation process

    - As per the information for a black start capable synchronous generator, including soft energisation capability.

### 2.6.5.2 Non-blackstart

The below information is also important to understand for non-blackstart capable IBR.

* Inverter control system changes that could be utilised to operate under weaker system conditions

* The process to switchover of control modes or parameters

* Restart and re-syncrhonisation process

* Fault current contribution capabilities

Further to the above, the following information would be useful to obtain for non-blackstart IBR to help co-ordinate restart of these resources.

* Loading requirements for its auxiliaries including the point where external supply is required (e.g., at the unit terminals).

* SCR and X/R limitations on capabilities, such as impacts on reactive power capabilities.

    - Certain inverters, particularly grid-following inverters have minimum SCR requirements. In addition, if the inverter capabilities differ at lower SCR compared to normal operation of the inverter when the system is intact, such as their reactive power capability then understanding this difference in advance can better aid SOs plan for use of these IBRs in conjunction with other resources on the network (including other generation technologies).

    - IBRs may also have other limitations during weak system conditions, such as X/R ratio. Understanding what impacts this may have on IBR capabilities will help SOs plan for the best time to restart the resource and utilise them during restoration.

* Voltage and frequency withstand capabilities

    - Obtaining details on IBR voltage and frequency withstand capabilities is important, so that SOs can plan and mitigate issues when reconnecting the IBR. Voltage and frequency fluctuations will occur during restoration such as during load pickup or faults during restoration, including tripping of network equipment or generators. These

cigre logo <page_number>47</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

voltage and frequency fluctuations may be outside variations seen during normal system operation. Therefore, understanding which IBRs have limited withstand capabilities will inform SOs which IBRs should be restarted at a later stage where the restored island is sufficient to support the needs of these IBRs (e.g., system strength).

cigre logo <page_number>48</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 3. Distributed energy resources and loads

## 3.1 Load types and challenges during system restoration

### 3.1.1 Load block selection and prioritisation

The quantity and load type during different stages of restoration differ vastly with the preferred load being resistive real power load. Most of this type of load is from the residential sector. Load restoration is then divided into three priority levels as shown in Table 3-1 and the classification is to ensure power system stability as restoration progresses. Note that minor differences can apply from one country to another.

Table 3-1 – Load block prioritisation

<table>
  <thead>
    <tr>
        <th>Priority levels</th>
        <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td><strong>Priority 1 (System restoration)</strong><br/>Classification is done based on the initial requirements for operation and information systems that support the response and recovery activities in the extended interruption of supply</td>
        <td>* Stabilising loads for synchronous generators<br/>* Stabilising loads for the power system, e.g., to avoid high temporary over-voltages<br/>* Loads associated with business-critical systems.<br/>* Other critical loads<br/>* Loads with small amounts of DER associated (if it is to achieve one of the above purposes)</td>
    </tr>
    <tr>
        <td><strong>Priority 2 (Load restoration)</strong><br/>Classification is done based on support services to enable and facilitate the load restoration and recovery effort.</td>
        <td>* Other utility loads.<br/>* Agricultural load and commercial load (Government structures, disaster management centres, etc.).</td>
    </tr>
    <tr>
        <td><strong>Priority 3 (Load recovery)</strong><br/>Classification is done based on operational and normal business operations.</td>
        <td>* Large industry loads and top customers.<br/>* Synchronise IBR<br/>* Loads with higher amounts of DER associated with</td>
    </tr>
  </tbody>
</table>

All restoration and load block pickup by distribution Control Centres is often under direct instruction by transmission system operator to ensure overall system integrity and not to compromise system stability with established islands.

### 3.1.2 Cold load pick-up

During power system restoration, system loads may become significantly higher than those observed prior to the outage and during normal operation. The reason for that is the cold load pick-up (CLPU) effect. During normal operation, there is stochastic behavior of the end users, which creates load diversity (i.e., not all loads are running at all times). CLPU is higher than normal load because of the loss of load diversity, the inherent behavior of electrical devices after re-energisation and especially the change in the thermal energy demand of the living environments during the power system interruption. Especially thermostatically controlled loads (TCL) increase the CLPU-effect since their power consumption is statistically distributed in normal operation, but they lose their diversity during long-lasting power interruptions [B23]. Consequently, the active power of such loads reaches values

cigre logo

<page_number>49</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

several times higher than in normal operation at the instant of re-energisation. Due to the massive installation of heat pumps (HP) and growing uptake of electric vehicles (EV), this effect is becoming more pronounced, since the installed power of these devices is high compared to other household loads. For HPs, the CLPU is also dependent on the outside temperature. Due to the low inertia in the beginning of the restoration process, the frequency stability is of particular attention. Thus, a coordinated load pickup with small load packages considering the CLPU phenomena is necessary. The re-supply of too large loads may result in frequency instability or overload conditions, potentially losing everything restored before then. Therefore, the CLPU should be considered conservatively.

<table>
  <thead>
    <tr>
        <th>Part</th>
        <th>Time Interval</th>
        <th>αHH Value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Part 1</td>
        <td>t &lt; ti</td>
        <td>1</td>
    </tr>
    <tr>
        <td>Part 2</td>
        <td>ti ≤ t &lt; te</td>
        <td>0</td>
    </tr>
    <tr>
        <td>Part 3</td>
        <td>te ≤ t &lt; tdec</td>
        <td>αpeak</td>
    </tr>
    <tr>
        <td>Part 4</td>
        <td>tdec ≤ t &lt; tend</td>
        <td>Decaying from αpeak to 1 (5γ)</td>
    </tr>
    <tr>
        <td>Part 5</td>
        <td>t ≥ tend</td>
        <td>1</td>
    </tr>
  </tbody>
</table>

Figure 3-1 Generic CLPU model definition

The time dependent peak power ratio for household loads α<sub>HH</sub> consists of five parts. α<sub>HH</sub> is equal to 1 in Part 1 and describes the operation before the blackout. In Part 2 α<sub>HH</sub> is equal to 0 and describes the time between the interruption instant t<sub>i</sub> of the blackout and the load re-energisation at t<sub>e</sub>. The peak power ratio α<sub>peak</sub> during part 3 describes the increased power consumption due to the loss of load diversity. t<sub>dec</sub>-t<sub>e</sub> is the peak power duration. Part 4 describes the process when load is diversified again after the decaying instant t<sub>dec</sub>. For this diversification process, an exponential function is used with γ as the decaying time constant. Afterwards, at t<sub>end</sub>, full diversity is reached. In part 5 α<sub>HH</sub> is equal to 1 again. The generic CLPU model requires three parameters: α<sub>peak</sub>, t<sub>dec</sub>-t<sub>e</sub> and γ, which can simply describe any CLPU phenomena of households as well as industrial loads. Since most industrial loads are started manually after a re-supply, α<sub>peak</sub> is smaller than 1. The CLPU model parameters for households can be identified by dynamic simulation studies or actual measurements. They can be stored in a look-up table to save computation time for the online applications.

## 3.2 DER types

DER can be either synchronous generators or IBR. IBR can include BESS, electric vehicles, hydrogen electrolyser, wind turbines, or solar photovoltaic resources interfaced to the power system using inverters. Some of these resources are controllable, while others are not. Typically, DER are set to require healthy system voltage and frequency for some period, which can delay output in a system restoration condition.

### 3.2.1 Synchronous generators

A synchronous generator is an established and simpler technology relative to the IBR. Furthermore, almost all the capabilities such as inertia, damping and fault level are provided as an inherently bundled package. As such there are not many variations with regard to the capabilities provided during system restoration. However, smaller embedded synchronous generators are sometimes designed with power factor control as opposed to the standard voltage control for large synchronous generators.

Furthermore, some synchronous generators are not black start capable. However, for the technologies such as gas turbines and reciprocating engines which are most widely used as DER, the level of modifications required is generally significantly less compared to those required of a large thermal plant where modifications can become expensive, particularly when retrofitting.

In a distribution network synchronous DER typically larger than 1 MW could play a part in energising and subsequently establishing a distribution power island. One of the options to establish and maintain a feasible power island is for one of the synchronous generators to be designated and operate as an "anchor" resource. Such an anchor generator can establish its own voltage source and operate in an isochronous or droop control mode to establish the independent voltage and frequency source for the power island.

cigre logo <page_number>50</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 3.2.2 IBRs

### 3.2.2.1 Non-controllable Inverter-based DER

Many inverter-based DER cannot be readily controlled. Smaller installations, such as many rooftop solar photovoltaic systems, are not interconnected with local utility dispatch systems for dispatch to avoid the cost of communication system connection.

Furthermore, many intermittent inverter-based DER cannot follow active power dispatch because of their intermittent power supply. These resources cannot supply more power than available from the supplying resource. For example, a solar PV system output can be curtailed, and the maximum power can be limited, but a specific power level cannot be commanded because its power output may be reduced by reduced solar irradiation (e.g., cloud cover).

Some DER can output commanded reactive power when the DER is online. Note that some DER cannot receive reactive power commands unless there is a minimum level of the supplying resource, e.g., some DPV inverters cannot output reactive power unless there is sufficient solar irradiation.

Non-controllable IBR have been connected over many years, and as such exhibit very different level of network support. Indeed, many of the legacy DER, in particular kW range installations connected to the LV level, have been designed with practically no voltage or frequency control capability. Introduction of relevant standards such as IEEE Std 1547 [B24] has meant that more modern DER are designed to provide some level of voltage and frequency control. It often occurs that MW range DER connected to MV/HV levels are required to provide better voltage and frequency control compared to their smaller and more embedded counterparts.

### 3.2.2.2 Controllable Inverter-based DER

Some inverter-based DER can be readily controlled and dispatched to support system black start. For an IBR to be controllable, it needs to have communications with a dispatch system to receive a command and power available to match the dispatch command. For example, if a BESS is included in the dispatch system, it may be capable of operating as a controllable resource. These DER can often provide controllable active and reactive power, as limited by energy supply (e.g., battery state of charge) and inverter total kVA.

Controllable IBR can often, but not always, provide some level of network support in terms of voltage and frequency control. As such their potential adverse impact during system restoration can be more readily managed and utilised compared to non-controllable DER.

## 3.3 DER challenges during system restoration

### 3.3.1 Synchronous DER challenges

#### 3.3.1.1 Operational limitations

When restarting from the distribution network the black start generator will start with the aid of a small auxiliary supply when it receives a start signal from the SO, however, it may face several operational challenges, described in this chapter.

Depending on the prime mover technology, the generator will require a minimum demand to start safely and avoid overheating the boiler or cavitation of the turbine blades. It is unlikely that this demand could be provided by the network due to the uncertainty of the demand connected, and the likelihood of the demand exceeding the generator load pick-up capability. The most reliable option would be to start the generator with the aid of a load bank or BESS.

The block load pickup (BLPU) capability of a DER is the maximum demand which can be simultaneously supplied while ensuring the frequency remains within an acceptable range. This is typically between 10-25 per cent of a generator’s active power rating and depends on factors such as the turbine technology. As a result of the BLPU limitations , the black start generator may require additional resources e.g., BESS to extend its BLPU capability to several distribution feeders and loads simultaneously.

Power islands typically have low system inertia. Any generation – load imbalance will cause larger and faster frequency changes compared to when the network is grid connected. The larger and faster frequency changes will result in a more severe test of the generator’s governor control compared to normal grid connected operation.

Small islanded systems may have more load variability because of reduced diversity with a smaller number of loads. Additionally, wind and solar generation can change rapidly. Therefore, it may be

Cigre logo

<page_number>51</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

difficult for the black start generator to maintain a stable frequency in the power island due to the high variability in net power demand. This may require active management of the DERs within the power island by means of automation system that could predict generation and demand and curtail IBR when generation exceeds demand. To provide satisfactory frequency regulation and to factor in the uncertainty in the CLPU characteristics of the demand, it is recommended that the black start generator is operated with capacity to accept additional load (e.g., not loaded more than 80% of its operational MW rating).

Another possible limitation of the black start generator is that it may not have sufficient reactive power capability to sustain the growth of the power island and to maintain voltages within acceptable limits, especially when higher voltage circuits are energised to connect the power island to the transmission system. As a result, the generator would need to be operated with sufficient headroom capacity. Furthermore, reactive power support from other DER or reactive power compensation devices may be required to support the black start generator.

Both grid-forming and grid-following synchronous DER may be constrained by their fuel store in terms of providing power to the distribution island for a period extending several days if not sized correctly for black start requirements. Furthermore, in countries with strict emission limits, generators utilising a combustion process need to always remain within strict emission limits. If environmental limits are not relaxed for black start conditions, then these generators could be prevented from operating continuously for an extended period to during system restoration.

## 3.3.1.2 Technical limitations

### 3.3.1.2.1 Frequency control capability

Larger DER are often subject to the same requirements as transmission connected synchronous generators. These requirements encompass frequency sensitive mode (FSM) and limited frequency sensitive mode (LFSM). However, smaller DER are not generally subject to these requirements and there may be no requirement to provide frequency control. A DER still requires governor control, but this typically operates in base load (MW) control.

Moreover, a DER which is subject to these regulations is unlikely to be operating with their continuously acting frequency control mode enabled and would likely provide limited frequency control mode, e.g., when frequency limits are exceeded.

As a power island would require independent means of frequency control it follows that frequency control systems may have to be installed or altered retrospectively on selected DER, or an alternative means of controlling the power island frequency developed. An alternative to FSM may be isochronous control whilst there is only a single generator controlling the frequency. Isochronous control aims to maintain a set speed of rotation with loads accepted or rejected as the generators MW capability allows. This is only suitable for a single generator because it does not facilitate load sharing and would cause instability during parallel operation but may be beneficial during power island initiation.

Larger generators, e.g., greater than 10 MW, are typically required to contribute to frequency control and would need a fast-acting frequency control device. Smaller DER are generally required to have the capability to respond to low and high frequencies, i.e., LFSM. This means structuring the enduring solution to meet these new regulations will prevent significant changes being needed on new plant but may require retrofit to existing DER.

### 3.3.1.2.2 Voltage control capability

A generator can operate in one of the following voltage control modes:

* Constant Voltage control

* Slope (droop) Voltage control

* Mvar control

* Power Factor control

In some countries a synchronous DER is required to operate in constant voltage control (i.e., adjusting reactive power to maintain a constant voltage) at its generator terminals. A DER may also be required to operate in droop voltage control, which adjusts reactive power output based on measured voltage. Either of these modes would be required where DER is controlling the voltage in island operation.

However, in some other countries power factor control is usually stipulated (typically a generator is requested to operate near unity power factor). This could be for various reasons for example because

cigre logo

<page_number>52</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

adjacent circuits may have been designed on this basis such that operating at a wider voltage range might result in violation of the voltage limits or thermal ratings of the network. Thus, the feasible operating range of any DER may depend on network limitations as well as the DER itself.

## 3.3.2 Inverter-based DER challenges

### 3.3.2.1 Inverter stability

Issues pertaining to inverter-based DER are the same as those discussed for large-scale IBR in Sections 2.3.2.1 and 2.3.2.2 with the key note that in a distribution power island with lower fault levels and lower inertia, network voltages could vary more, hence a higher likelihood of experiencing these instabilities.

### 3.3.2.2 Adverse impact on load pick-up

DER can cause two significant challenges during load pickup including both CLPU and subsequent load pick-ups in later stages of system restoration.

* Reducing the load required for stable operation of large synchronous generators, especially coal fired stations.

* De-stabilising impact of non-controllable DER on synchronous generators during CLPU such that a synchronous generator could suddenly pick up a much larger DER size than the load connected to the same feeder.

Passive and uncontrolled DER may interfere with the system restoration process by reducing the availability of stable load. A stable source of load near the black start unit is required, to allow operation above minimum loading levels. During system restoration, stable load is required along re-energisation pathways to form a larger stable island. With significant penetration of distributed PV (DPV), certain restoration pathways may not be possible, and restart may eventually become impossible during daylight hours unless mitigation measures are implemented. However, it is also not certain what impacts DER will have on system restoration and currently the only option is to avoid energisation of feeders with high DER connections. This could severely impact system restoration in countries with a significant increased forecast of installation of DPV. The current mechanism of restoring load could make system restart during daylight hours untenable.

Second, excessive DER output can cause disconnection of synchronous generators. If DER offsets significant load, generators could be turned off to appropriately match the current net load conditions. In severe cases, feeders or substations with uncontrolled DER significantly exceeding load could cause reverse power conditions leading to synchronous generator tripping.

### 3.3.2.3 Controllability

To address the challenges discussed above, remote control may be used to adapt the active power feed-in for IBR. However, there is great uncertainty whether in restoration the remote control is working according to specifications [B25]. Especially remote-control using radio communication is critical since these loads may be not re-energised yet.

As discussed above, areas with high DER penetration should not be energised in the beginning of the restoration. However, DER connected at higher voltage levels shall have the remote-control capability. Then these units can be actively used during the restoration process if they are either fully controllable or that their re-synchronisation and infeed behavior is known with sufficient accuracy.

Three models for DER depending on their controllability are considered as shown in the Figure 3-2 based on German grid connection guidelines (in the figure RES has the same meaning as DER). Similar to the CLPU generic model, the DER model uses the active power infeed in normal operation as the base. The expected DER infeed then can be calculated by multiplying with the RES forecast. The time dependent peak power ratio $\alpha_{RES}$ consists of five parts. Part 1 is the operation before the blackout, where no remote control is assumed in this example and $\alpha_{RES}$ is equal to 1. Part 2 is the blackout duration between the interruption instant $t_i$ and the re-supply instant $t_e$ where $\alpha_{RES}$ is equal to 0. After the re-supply the synchronisation conditions are checked in Part 3 and if they are fulfilled the synchronisation process is finished at instant $t_{syn}$. $\alpha_{RES}$ is still equal to 0. Afterwards the active power infeed is increased linearly with 10 % of the installed capacity per minute in Part 4 and thus $\alpha_{RES}$ has a linear characteristic as well. Depending on the controllability, Part 4 differs between the three models. Model 1 represents the RES which are not controllable by SOs and ramp up to the available power. Models 2 and 3 are controllable by SOs and the active power set points are given in percentage values of the maximum installed capacity of the generation unit. Model 2 has set points of 0, 30, 60 and 100% of the installed capacity and model 3 has active power set points between 0% to


<page_number>53</page_number>

cigre logo 53

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

100% of the installed capacity with 10% increments. The duration of the start-up process (part 4) depends on the available power and the active power set point. At the instant t<sub>RES,max</sub> the maximum available power or active power set point is reached and Part 5 starts. If the available power is smaller than the installed capacity, a high active power set point may not change the infeed, as shown in model 3. In the example shown in Figure 3-2 around 78 % of the installed power is available. Thus, only a reduction to less than 80 % will decrease the RES infeed and active power set points to 80 % or 90 % do not result in an infeed reduction. In part 5 $\alpha$<sub>RES</sub> depends on the controllability, the active power set point and the available active power.

Models of non-controllable and controllable DER showing PSR RES model 1, model 2, and model 3 with different active power set points and available power levels.

Figure 3-2 : Models of non-controllable and controllable DER

### 3.3.2.4 Reduced reactive power support

Restoration from DER rather than the traditional top-down approach poses several challenges to control and feasibility of not only energy (MW) but also on the reactive support necessary to sustain the voltages within the network (Mvar).

In general, the reactive power support provided by DER is not as strong as that provided by larger, transmission connected generating systems. Although some DER often has static compensation equipment associated with it, this is usually to provide compensation for Mvar gain in the steady-state. When building up networks, some dynamic Mvar compensation is required to maintain island voltage particularly during block loading in the initial stages of restoration. Such capabilities may be provided in the larger DER.

### 3.3.2.5 DER disconnection during disturbances

Consideration of DER behavior once reconnected during restoration is also important, particularly for LV connected DPV installed on residential or commercial premises. If a fault or disturbance occurs during restoration this not only impacts the restored generation and load on the HV and MV side but would also affect LV connected DER and exacerbate the initial contingency in the restored island.

In Australia, at the time of writing this Technical Brochure, during normal operation of the power system DPV behavior has been observed to disconnect even for power system transmission faults, which increases the contingency size [B26]. During normal power system operation, AEMO analysed several transmission network fault events, as well as laboratory bench testing for a range of inverter manufacturers and observed disconnection scales depending on the severity of the voltage disturbance as shown in the figure below. The withstand capability of these type of DER during voltage disturbances during normal grid operation could expose the system to broad scale loss of supply for significant transmission-based events and which could also have severe impacts during restoration.

cigre logo

<page_number>54</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Maximum change in voltage (pu)</th>
        <th>Zone 1 (&lt;50 km) (%)</th>
        <th>Zone 2 (50 - 150 km) (%)</th>
        <th>Zone 3 (150 - 250 km) (%)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.1</td>
        <td>~3</td>
        <td>~2</td>
        <td>~1</td>
    </tr>
    <tr>
        <td>0.2</td>
        <td>~8</td>
        <td>~5</td>
        <td>~3</td>
    </tr>
    <tr>
        <td>0.3</td>
        <td>~14</td>
        <td>~9</td>
        <td>~5</td>
    </tr>
    <tr>
        <td>0.4</td>
        <td>~20</td>
        <td>~13</td>
        <td>~7</td>
    </tr>
    <tr>
        <td>0.5</td>
        <td>~26</td>
        <td>~17</td>
        <td>~9</td>
    </tr>
    <tr>
        <td>0.6</td>
        <td>~32</td>
        <td>~21</td>
        <td>~11</td>
    </tr>
    <tr>
        <td>0.7</td>
        <td>~38</td>
        <td>~25</td>
        <td>~13</td>
    </tr>
    <tr>
        <td>0.8</td>
        <td>~44</td>
        <td>~29</td>
        <td>~15</td>
    </tr>
    <tr>
        <td>0.9</td>
        <td>~50</td>
        <td>~33</td>
        <td>~17</td>
    </tr>
    <tr>
        <td colspan="4">1.0</td>
    </tr>
  </tbody>
</table>

<sup>A.</sup> 3 March 2017, SA, fault at Torrens Island 275 kV switchyard.

<sup>B.</sup> 25 August 2018, NSW, fault at Dumaresq substation near Armidale.

<sup>C.</sup> 26 November 2019, QLD, fault on 275 kV line at the South Pine substation (change in positive sequence voltage shown because single phase voltage data was not available).

Figure 3-3 – Percentage of sites disconnecting during voltage disturbances, grouped by distance from the event (figure sourced from AEMO’s ‘Behaviour of distributed resources during power system disturbances‘ report [B26])

## 3.3.2.6 DSO/TSO Interaction and Coordination during restoration with DER

The following has been recommended in CIGRE TB 733 for system restoration with high DER penetration [B27]:

* TSO/DSO coordination to ensure power exchange management (TSO and DSO can agree on a band of exchange of active and reactive power)

* Exchange of data prior to and during any restoration process to ensure successful coordination

* DSO tasks to manage voltage and congestion across the restoration process in the restored distribution network.

## 3.3.3 Mitigation measures

### 3.3.3.1 The use of controllable loads

Relying on DER aggregators could be an option where the quantity of stabilising load necessary may not be reliably available, either from nearby large industrial loads or from distribution feeders, typically during daylight hours when load is reduced by DPV.

This could be considered if the aggregator can control the amount of energy exported to the grid from many residential and commercial DPV sources in an area of the distribution network that routinely has reverse feeder flows. These normally net-generating assets can be controlled during system restart to only allow the underlying, native demand to be connected to the grid for as long as required. For example, the aggregator may have facilities to curtail all DPV under their control to zero or turn off all or a large portion of DPV. Collectively, the typical amount of underlying, native demand connected to the aggregator’s DPV facilities can meet a large proportion of a nearby black start source’s minimum load requirements should this area of the distribution network be re-energised (via the transmission

cigre logo <page_number>55</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

network). In some scenarios this could substantially improve the stability of restoration during daylight hours.

In this case, the aggregator would need to consider:

*   Modifying its fleet in the area such that the controlled DPV does not provide any active power infeed to the grid during a system restart (i.e., only the underlying, native demand is connected).

*   Establishing the reliability of its communications systems, capable of controlling and monitoring DPV response during system restart.

*   Demonstrating that upon grid restoration, and by default, these assets can be configured to prevent the export of energy to the grid prior to receipt of authorisation from the SO.

## 3.3.3.2 Requirements on disconnection and reconnection of the DER

At present many SOs currently do not have control over reconnection of LV connected non-controllable DER during system restoration. This means that those DER can reconnect when the conditions meeting their reconnection criteria (e.g., voltage level and in accordance with current standards). This is a concern during restoration as SOs cannot control or coordinate reconnection of significant amount of DER potentially exceeding the size of load to be picked up.

Adverse impact of the DER during load pick-up can be minimised if certain criteria are applied on when the DER is permitted to reconnect following a supply disruption. Either time-based or topology-based criteria can be applied.

## 3.4 Positive contribution of DER during system restoration

DERs can contribute positively to the restoration of the system in some applications. Grid-forming DER can be used to support an independent islanded power system. DERs also can increase islanded system capacity, which can enable expansion of the island to energise part of the transmission system to connect other generators or synchronise with other distribution power islands.

Specific benefits of both synchronous and inverter-based DER are described below.

### 3.4.1 Synchronous DER

As mentioned, self-starting synchronous DER can act as anchor generators to establish and maintain power islands in the distribution network.

Self-starting and establishing a voltage and frequency reference for the power island (when operated in isochronous or droop mode) will enable other synchronous and inverter-based DER to connect. Additional reactive power support can then be provided to maintain acceptable voltage profiles and more loads can be connected. Synchronous DER such as hydroelectric plants or gas generators will also inherently contribute to the system inertia, thereby assisting with frequency regulation on power island and improving the fault level for protection systems to operate correctly.

Synchronous DER could also play an important role in providing auxiliary supply to IBRs, for example for the heating of gear box oil and prevention of condensation so that the wind farms are available when called upon to provide active and reactive power support for the system restoration.

### 3.4.2 Inverter-based DER

Like synchronous DER, self-starting inverter-based DER with black start capability (grid-forming) may be able to act as anchor resources to stablish and maintain power islands in the distribution network. This can enable other synchronous and IBR to connect.

Grid-following IBR can provide reactive power support to the anchor generator to maintain an acceptable voltage profile during energisation of the network and CLPU at primary substations. For example, wind farms can provide reactive power support to absorb the charging power produced when long circuits are energised. Modern wind farms can provide reactive power and voltage support even sometimes when there is no wind available. The effectiveness of this support depends on the location of the DER relative to the circuits being energised or the primary substation. Similar capabilities exist in solar farms and BESS.

Provision of active power by the IBRs means that the anchor generator and other synchronous generators can operate at a reduced load, which can save fuel costs whilst also ensuring that environmental conditions are met.

Cigre logo

<page_number>56</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 4. Networks

## 4.1 General considerations

### 4.1.1 Network synchronisation during system restoration

Connecting separate small islands to each other and consequently forming larger islands is essential. Once two or more restored islands have been established and the path to their synchronising substation energised the islands may be ready to re-synchronise. However, it may be advantageous to maintain separate islands for an extended period of time if synchronising would otherwise introduce tight voltages, oscillatory or transient stability limits. The primary benefit in synchronising the islands is the increase in system strength and the ability to share stabilising load and generation.

The successful synchronisation of an AC system requires two conditions:

* the frequency difference across the circuit breaker must be small and

* the voltage phase angle difference must be small.

The voltage levels on each side of the circuit breaker are usually adjusted to be reasonably close to avoid sudden changes in voltage and reactive power flows.

While synchronising two islands, for matching the frequency, it is preferable that smaller island has a higher frequency than the bigger island as, immediately after synchronisation, power flow direction would be from smaller island to bigger island. This would avoid likely network issues in the smaller island, such as the possibility of the reverse power of the generating units in the smaller island.

To quickly strengthen the interconnection between islands, apart from single synchronising path, other parallel lines and interconnections shall also be kept ready and be connected quickly after the first synchronisation. If such additional interconnections are not possible, the exchange of power between newly synchronised areas should be kept as small as possible.

Special attention should be given to the synchronising criteria when connecting the islands with each other. Synchronising may be done either remotely via SCADA or sometimes locally at a substation using a synchroscope. Synchroscopes should be utilised in situations where the synchronising check relay is configured for auto-reclose checks under normal system operation. In such cases, it is important to pay attention to the synchronising check criteria. Some relays may automatically detect the island situation and set the angle different criteria to zero degree. This enables smooth synchronisation without a significant angle difference when the synchronising breaker closes. However, if the relay uses fixed synchronising check criteria, such as 30 degrees, those may not be suitable for system restoration situations. Large angle difference during synchronisation may cause large power swings and the collapse of both islands. In such case, the criteria must be revised.

In situations where there is a VSC HVDC, it should remain in the island control mode until the grids have been synchronised. When re-synchronising black start islands, any frequency or phase angle difference may result in power swings between the two grids. In future, it may be possible that restoration across two power islands that these two islands could be entirely or mainly supported by VSC HVDC convertors in island control mode. Careful analysis of mentioned power swings is important as they can cause impedance relay tripping. Power swing blocking can mitigate this tripping. However, such blocking is not employed in several countries. Further analysis of converter control strategies involved in such re-connections is also appropriate to avoid excessive interaction.

Over voltage relay operation has also caused tripping due to the voltage transients excited during the energisation of long transmission lines during restoration. Therefore, introducing a minor delay of, e.g., few milliseconds, to the over voltage relay settings might be beneficial to avoid unintentional protection actions.

### 4.1.2 Soft energisation versus hard energisation during system restoration

Soft energisation is a technique where transmission system components from a dead-busbar configuration are energised gradually from close to zero voltage to normal operating voltage instead of energising the components when the system is operated at the normal operating voltage.

The main advantage of soft energisation compared with the hard energisation processes is that switching transients and associated phenomena such as voltage oscillations and transformer inrush currents may be avoided during the early stages of the network restoration. Consequently, the procedure may enable the fast restoration of selected critical load areas using a black start generator

Cigre logo

<page_number>57</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

which may also locate several hundreds of kilometers away from the load centers. As shown in [B28] and [B29], the procedure may be especially useful for situations where harmonic resonance during transformer energisation prevent conventional transmission network energisation. As shown in [B29], it is important to understand and consider the development of the transmission network resonance frequencies during the early stages of the restoration and when making the decision between applied soft energisation and hard energisation procedures.

Aside from the use for energising immediate long transmission lines and transformers, soft energisation has been reported to be applied also using HVDC converters, for example in [B31] and [B32]. Although the main concepts of the processes are very similar, there are also differences how the procedures are applied in practice.

Generally, when applied for transmission system energisation during system restoration, the procedure has typically the following or similar steps [B28]-[B30]:

* The selected transmission system components are connected to each other when the components are de-energised (dead-busbar configuration). The components could include, for example, a long transmission line and selected power transformers required to connect the black-start unit and a critical load area being restored [B28]. It is crucial that control logics allow circuit breakers, disconnectors, transformers, overhead lines and cables to be connected in a dead-busbar configuration because this is not normal operation. Control logics and interlocks must be checked in detail beforehand.

* The black-start unit is started to operate at a very low voltage, e.g., 10 % in [B28]. Thereafter the unit is connected to the transmission system components connected to each other.

* The black-start unit increases its voltage slowly and gradually to the normal system operation voltage. When using a synchronous generator as the black start unit, the voltage is increased by increasing the generator excitation. In [B28], the generator automatic voltage regulator (AVR) is enabled during the voltage ramp-up and AVR action increases the generator voltage reference according to the pre-defined ramp. Note that this excitation needs an independent voltage supply because at the start of soft-energisation there is no generator terminal voltage.

* The speed with which the voltage is ramped should be slow enough to mitigate the risk of voltage oscillations and transformer inrush current exciting a resonance, while being fast enough to ensure that faults can be detected and isolated quickly without causing damage or endangering safety. A 2014 network restoration study by DNV GL examined the feasibility of soft energising a network in the Netherlands with a 50 MVA synchronous machine that simultaneously energised total of 2000 MVA unloaded transformer power. They concluded that any network may be energised with soft energisation as it causes no transient phenomena, as long as the involved generator has suitable voltage control and can handle reactive power in the network (together with shunt reactors if needed). However, they also recommend transformer demagnetisation before energising to the rated voltage. Some consideration should also be given to the impact on auxiliary power supplies and connected equipment. Further details about this case study are provided in Section 4.2.1.

Transformer energisation may excite poorly damped transients with significant 2 and 3 harmonic components. In a weak system, the transient may cause significant over voltages that may even damage the equipment in the grid and prevent system restoration. In the worst case, if the transmission system has resonance frequencies close to the 2 and 3 harmonic, transformer energisation would not be possible due to sustained over-voltages caused by the resonance conditions [B28]. As shown by the simulations and field-test presented in [B28] and [B29], soft energisation may be used for transformer energisation even when system has resonance frequencies close to the harmonic contents of the transformer inrush current.

The Dutch transmission system operator has reported [B30] successfully applying soft energisation for system restoration and validated the procedure using field-tests. Similarly, the Finnish and Austrian TSOs have reported [B28] using soft energisation for the energisation of hundreds of kilometers long transmission line and several large transformers simultaneously using a synchronous generator and provide detailed procedure descriptions, field-test measurements and simulation results.

When planning soft energisation procedures, special attention should be given to protection systems and interlocking schemes. During the procedure, the transmission system voltages are exceptionally low which may cause issues with protection relays. In [B52], the exceptionally low voltages during early stages of the system restoration caused an unintentional trip of inductive shunt compensation due to unexpected action of compensated shunt reactor unbalance relay. Due to the trip of the shunt

cigre logo

<page_number>58</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

compensation, the black-start unit became connected to highly capacitive load and started self-exciting causing uncontrolled voltage rise. Where under-voltage protection is deployed within the grid being energised, for example on the grid side of the HVDC converter transformer, the ramp must be fast enough to avoid this under-voltage protection from tripping. Alternatively, the under-voltage protection could be temporarily disabled during soft energisation, although this may not be practical or preferable in some applications.

When soft starting an inverter or HVDC link, the inverter follows a ramp in its voltage setpoint. The reactive power output responds to the setpoint and regulates the terminal voltage. If a fault is present, the reactive power (and hence fault current) will depend on the voltage setpoint and the impedance between the VSC and fault. At the start of the voltage ramp the fault current could thus be very low and likely below the grid protection minimum operating current. The fault clearance time will thus depend on the fault location and ramp rate. If the ramp takes place over tens of seconds or minutes, this could lead to long fault clearance times. Wide-area monitoring could enable operators to identify abnormal conditions during the early phase of ramping when the short circuit current is very low. This may warrant specific investigation to determine if the fault currents, however low, could cause excessive damage with such long durations. Once the protection trips and isolates the fault, the voltage will immediately recover. If there are any transformers nearby, this jump in voltage will give rise to inrush currents, which could excite the resonance which soft energisation was intended to help avoid. This effect may limit the extent of network which can be soft-energised.

# 4.1.3 Possible network modifications to support changing power system and generation mix

## 4.1.3.1 Control and protection schemes

### 4.1.3.1.1 Maintaining adequate fault level

The risk of different types of faults during system restoration is a key consideration which if not accounted for carefully could result in a subsequent blackout of the restored system. If the blackout occurred during storm conditions, for example, then there could be a much higher risk of collapsed pylons, damaged insulators, etc. Some of these lines may be readily identifiable from the events leading to the blackout, but in many other cases it could be unclear whether a line tripped due to storm damage or the power swings which occurs as the system is collapsing. This contrasts with blackouts due to system instability, where the risk of faults during restoration could be much lower.

In general, the longer the transmission path from the black start generator to a fault the lower the short-circuit current level. There is thus a limit on how much transmission grid a single generator can energise before the short circuit current level drops so low that protection will not be able to detect faults. However, this is highly dependent on the rating of the black start generator.

Many relays incorporate a minimum operating current which must be exceeded to release tripping of the main protection function such as impedance protection or differential protection. The minimum operating current can be configured in several ways, for example, as a percentage of current transformer rating, some percentage of maximum load current, or some percentage of minimum short circuit current magnitude. Busbar and line differential protection are sometimes configured based on equipment rating or short circuit current magnitude due to, for example, historical experiences with maloperation during heavy loading or other non-fault conditions. Similarly, there may not be sufficient current for switch-on-to-fault overcurrent protection to quickly respond when fault equipment has been energised.

Where the minimum operating current setting has been configured based on load current or short circuit current magnitude, the sensitivity of the protection during system restoration could be severely compromised. While the short circuit current magnitude can be evaluated using phasor-domain short circuit simulation or EMT tools, it is vitally important that any wind, solar PV, and BESS are accurately modelled including their current limit, real and reactive power control modes and negative sequence controllers. Due to this complexity some utilities have used hardware in the loop testing to identify protection issues.

The low short circuit current levels on the transmission grid may also have consequences for protection sensitivity on the distribution grid. Distribution grid overcurrent protection and fuses may have been chosen and coordinated based on assumptions such as the maximum available short circuit level. As the short circuit current level during restoration could be significantly lower this may compromise the sensitivity of distribution protection in some cases.

cigre logo

<page_number>59</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 4.1.3.1.2 Negative sequence current protection

In some countries there are requirements for IBRs and VSC HVDC to provide negative sequence current during unbalanced grid conditions such as single or two-phase faults. It has a been common practice for VSC HVDC to incorporate negative sequence current control loops to damp out negative sequence components as these can give rise to even harmonic distortion and overvoltages on the dc side.

The inverter controller time-constants typically result in the negative sequence current being suppressed within 40-100 ms. This sees the negative sequence current rising immediately after the fault occurs, before the controllers begin to respond and act to reduce it. During single-phase to ground faults it is a common assumption that the negative sequence current is equal in magnitude to the positive sequence current, but opposite in phase angle. With an inverter with a negative sequence controller, however, the phase angle will change in time. The exact magnitude and speed of that change depends on the controller parameters. One of the benefits of defining a requirement for negative sequence current response is that the effort required for modelling, simulation and protection assessment is significantly reduced. Phasor domain short circuit tools can be used for initial screening and coordination studies, while more advanced time-domain analysis using EMT or real-time simulation (RTS) can focus on investigating specific issues.

The impact of the absence or much-reduced presence of negative sequence current is different depending on the protection function, the relay manufacturer’s algorithms, and the settings applied. For this reason, it was considered important to use relay-specific models in simulations as well as performing lab-testing of the relay hardware. Negative sequence overcurrent and unit protection are uncommon outside North America. As there tends to be at least some negative sequence current in the initial cycles after fault initiation, Zone 1 distance protection and similar fast-tripping elements are relatively unaffected once the short circuit current magnitude exceeds the relay’s minimum operating current.

When an unbalanced fault occurs, the associated unbalanced grid voltage will give rise to the flow of negative sequence current. Inverter controls may respond to this and act to reduce their negative sequence current component. In an impedance relay, this change in relative magnitudes of positive and negative sequence current can cause the apparent impedance to quickly move around.

Depending on the fault location, the calculated impedance phasor could temporarily pass through fast tripping zones, e.g., Zone 1, and give rise to maloperation. This behaviour cannot be identified by phasor-domain short-circuit simulation tools as they simulate a single snapshot of the fault at a single instance in time and usually assume that there is no negative sequence contribution from inverters.

Phasor-domain short circuit simulation tools with manufacturer-specific relay models should be able to give a good indication of how the relays will respond, but EMT or RTS tools can capture more accurate response assuming that time has been dedicated to ensuring the control loop design and parameterisation closely matches that of the inverters in the field.

Mitigation methods include introducing a delay to instantaneous tripping zones. Alternatively, the risk may be acceptable, and no mitigation taken. The speed with which the impedance value changes is faster than most power swing blocking algorithms based on blinders. Proprietary power swing blocking algorithms available in modern numerical relays may perform better, but hardware testing would be required to validate.

## 4.1.3.1.3 Impedance based relays

Inverter controllers have fast control loops which can lead to rapid changes in output power during and after grid disturbances.

When a short circuit fault occurs resulting in a sudden voltage dip, the inverter current control loops will respond to ensure current responds appropriately. Negative sequence controllers may also respond as discussed above. Once the fault has been isolated and the voltage recovers, the inverters revert to normal operating mode. For inverters operating with a dynamic reactive power control mode this necessitates them quickly reducing reactive power output and, if necessary, increasing active power output. In most cases this transition happens without issue. During system restoration, however, the grid may be weaker, and the grid voltage is much more sensitive to power. This could result in the inverter’s reactive power swinging and resulting in transient over-voltages or under voltages. These could themselves result in the tripping of voltage protection, overcurrent or impedance protection.

Such disturbances could be simulated using EMT or RTS, although the simulated behaviour could differ significantly from that of the IBR in the field. This is because this behaviour could be determined

Cigre logo

<page_number>60</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

by proprietary algorithms within the inverter, which may not always be available to SOs except those with access to validated vendor-specific site-specific models.

### 4.1.3.2 Enhanced remote monitoring capability

During a system restoration, the power system is generally characterised by reduced fault levels and inertia, which has the potential to impact oscillatory stability, voltage control, power quality and transient stability limits. Therefore, there is a need to consider any remediation requirements to control systems. Common requirements include changes to IBR’s closed loop gain, such as that often required to utilise most SVCs during a system restart.

It is also necessary to disable automatic switching schemes which control reactive plant in the power system. These schemes commonly exist to automatically switch capacitors and reactors based on emergency voltage and timing thresholds. The operation of such schemes during a system restart could result in extreme voltage deviations and they therefore should be disabled until adequate three-phase fault levels are available.

Similarly, it may be necessary to disable some special protection schemes which are designed to operate under higher fault level or inertia environments. These could include IBR runback schemes derived from short-circuit ratios or EMT modelling under normal system conditions.

It may also be necessary to modify protection systems, such as through the enabling of ‘weak infeed’ distance protection due to the reduced fault levels or extending the reach of distance elements to cater for a potential loss of inter-tripping functionality. In some instances, it may be necessary to disable or auto-reclose capability or extend the auto-reclose timer to cater for the reduced fault level in the power system.

As noted in Chapter 4.1.1, it may also be necessary to select a revised synchronising check relay setting via SCADA before synchronising islands.

## 4.2 Physical testing of black start capability with cranking from transmission network

### 4.2.1 Black start tests involving soft energisation in Netherlands

In 2014 Dutch TSO TenneT, together with DNV GL, investigated the possibilities to improve the existing black start procedure of the Bergum power plant and energisation of 220/380 kV transmission grid in Eemshaven area (Northern part of the Netherlands). The main reason for the request was to enable TenneT to reduce the restoration time and to increase the number of running power plants during the network restoration process. By having more power plants running the fault level increases and the system is more stable when downstream transformers and loads become supplied again.

The improved network restoration procedure had to be tested and finalized by December 2014. Because of this timeline, changing network assets, such as the installation of point on wave circuit breakers, was not realistic.

### 4.2.1.1 Bergum black start unit North of the Netherlands

The Bergum power plant is a CHP plant consisting of 2x2x50 MVA gas turbines and 2 conserved steam turbines. In 2014, the power plant was the black start unit for the Northern part of the Netherlands. By use of an emergency diesel generator and a dedicated black start diesel unit this power plant could restart one 50 MVA gas turbine to full speed no load (FSNL). This gas turbine can energise one dead busbar at the TenneT substation Bergum and maintain stable substation voltages. This procedure has been tested on a yearly base, without energisation of any 220/380 kV transformer.

#### 4.2.1.1.1 Power system study results before the black start tests

On behalf of TenneT a power system study was launched by DNV GL in which both ENGIE (owner of Bergum power plant) and TenneT participated. It was decided to perform various EMT simulations to investigate the energisation of overhead lines, cables and a 220/380 kV transformer at TenneT’s substation Eemshaven. The transient studies considered energisation of 220 kV transmission network components at nominal and reduced 220 kV substation voltage. Because ‘worst-case’ transformer magnetisation curves were applied, i.e., having a discrete knee-flux point and very low saturation reactance, the voltage oscillations (due to limited fault level) were a risk. Even at reduced voltage level of 85% of the nominal voltage, voltage oscillations were assessed as a risk, especially if transformer residual flux exists. Note that the 50 MVA gas turbine is quite a weak source because of its low fault level (approximately 2500 MVA at generator terminals) and hence has difficulties to control voltage.

Cigre logo <page_number>61</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

As a next step it was decided to study the possibilities of soft-energisation. Using the soft-energisation, the overhead lines, cables and transformers must first be connected in a dead busbar configuration including the generator and its step-up transformer, i.e., no voltage applied initially on any of the equipment. When the generator is at full-speed-no-load (FSNL), without rotor excitation and connected to the 'dead busbar configuration', the generator terminal voltage is then slowly ramped to its rated value. Subsequently, the network section is energised, and transformers do not saturate because flux slowly increases to rated value. Hence, there is no transformer inrush current, and the generator can control voltage without voltage oscillations occurring. For this soft-energisation the generator excitation was changed to be independently supplied by the emergency diesel (normally the generator excitation is supplied by the generator terminals via a dedicated excitation transformer) and implementation of functionality to increase voltage from 0% to 100% of the nominal voltage.

One of the challenges for the soft-energisation methodology is the generator capability to absorb the reactive power produced by the unloaded overhead lines and cables when voltage reaches rated network range. In the load flow study this aspect was investigated extensively. It was observed that the generator had to go beyond its under-excitation capability, which was not acceptable. It was decided to add some more cables at the Eemshaven power plant (also owned by ENGIE) and to have one 70 Mvar reactor in operation, such that the Bergum gas turbine has to produce reactive power instead of absorbing reactive power. For the soft-energisation methodology it was expected that transformer residual flux would not have an impact.

The study indicated that the Bergum 50 MVA gas turbine could soft-energise a network section consisting of one 72 km 220 kV overhead line, 2x220 kV cables at Eemshaven power plant, 2000 MVA total transformer capacity, including one 700 MVA 220/380 kV transformer and its 70 Mvar reactor.

At TenneT's request a test plan was developed to test the soft-energisation methodology during three weekends in October 2014. As part of the test plan a risk assessment was developed to provide insight into risks associated with the tests and mitigation measures that could be practically applied.

## 4.2.1.1.2 Black start tests with soft-energisation methodology

On TenneT's request the soft-energisation methodology was tested in a '3-step approach'. Each step and the corresponding test plan were drafted by DNV GL and reviewed by ENGIE and TenneT. During this development stage ENGIE changed the black start generator excitation supply to the independent emergency diesel. ENGIE also implemented functionality to slowly increase the voltage setpoint from 0 kV to the nominal voltage. All of this was separately tested successfully and reported by ENGIE to TenneT and DNV GL.

Before the black start tests a risk-assessment was carried out and approved by all stakeholders. Hence the black start test could be carried out.

The following 3-steps were carried out during the soft-energisation black start tests in 2014:

* Black start of one 50 MVA Bergum gas turbine and soft-energisation of the 220 kV dead busbar at TenneT 220 kV substation next to the power plant.

* Similar to step 1, including the soft-energisation of the 220 V overhead line between Bergum and substation Vierverlaten. At each substation one 220/110 kV transformer was soft-energised as well.

* Similar to step 2, including the soft-energisation of the 220 kV overhead line from Vierverlaten to Eemshaven, 220 kV cables to and including step-up transformers of two power plant units at Eemshaven and a 700 MVA 220/380 kV transformer and a reactor at Eemshaven.

During the tests the following parameters were measured by dedicated transient recorders:

* Generator terminal phase currents

* Generator terminal voltage

* Generator reactive power

* Generator excitation current

* Substation voltages

* Phase currents at 220 kV winding of 220/380 kV Eemshaven transformer

After each test the findings were evaluated and assessed together with TenneT and ENGIE. Based on this evaluation it was decided whether the next step in the black start test could be carried out.

Cigre logo <page_number>62</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 4.2.1.1.3 Main findings

The main findings of the black start tests are as follows:

* Black start of the Bergum gas turbine occurred without any problems and a dead busbar of Bergum substation could be energised successfully. During the soft-energisation process there was no distortion and/or oscillation measured at the generator terminals and TenneT substation. Step 1 of the program was successful.

* In Step 2 of the test program the Bergum gas turbine was started without problems and soft-energised the network section until approximately 80% nominal voltage. Then a sudden transient increase of generator terminal voltage and its phase currents was measured, and the generator was tripped by its negative sequence protection and opened its generator circuit breaker. The network section was still available (no trips), but without any voltage.

* The generator trip was a total surprise and was evaluated during the day of the test. It was decided to connect the generator again and perform the soft-energisation procedure. This 'second attempt' was successful and there were no transients at all. It was decided that during the next test (Step 3) the gradual voltage increase would be slower.

* In Step 3 the results were similar to Step 2: soft-energisation was successful until approximately 80% nominal voltage, then a transient oscillation occurred, and the generator was tripped by its negative sequence protection. After evaluation it was decided to carry out the soft-energisation procedure again. In this 'second attempt' there were no transients at all and the Bergum gas turbine successfully energised the network section and 2000 MVA transformer capacity.

* The generator trips were investigated in more detail. The transient measurements showed that sine wave distortion could be noted 30s before the actual 'sudden' current and voltage oscillation. It was observed that the transformers went into saturation causing harmonic currents that triggered a resonance between transformers (inductance) and overhead lines/cables (capacitance) in the network section, which also caused voltage oscillations.

* It was expected that transformer residual flux (2000 MVA transformer capacity in the network section) was causing the problem, adding to the flux resulting in transformers saturating more easily. This assumption was supported by the fact that during the 'second attempt' the network section could always be soft energised without any transient oscillations. The 'second attempt' was successful because due to the generator trip, the voltage of the network section declined via a damping oscillation between connected transformers (reactance) and overhead lines and cables (capacitance). This damping voltage oscillation, measured by the transient recorder at TenneT substations, caused the transformers to demagnetise and reduce/eliminate residual flux.

* It was decided to investigate whether transformer demagnetisation could be applied during the soft-energisation process, to prevent a generator trip by its negative sequence protection. DNV GL studied literature and normal transformer demagnetisation. If a declining voltage oscillation (reduction of both voltage amplitude and its polarity) could be triggered, then transformer demagnetisation could be implemented.

* Because network voltage is slowly and gradually increased by the generator excitation during soft-energisation procedure, it implies that voltage can also be reduced slowly and gradually from a certain voltage level down to 0% of the nominal voltage. By doing so, the transformer residual flux can be reduced as part of the soft-energisation methodology, increasing the chance of successful network restoration without a generator trip by its negative sequence protection.

* As part of the soft-energisation procedure transformer demagnetisation is implemented in the Bergum black start process, by increasing voltage slowly and gradually from 0% to 50% of the nominal voltage and then gradually decreasing to 0%. The 50% level was set based on two considerations:

    - During the black start tests with Bergum the severe transient oscillation and generator trip started to occur at approximately 80% of the nominal voltage. Hence a 50% level was not expected to be a risk.

    - Transformers normally get into saturation at voltage levels between 70%-80% of the nominal voltage. Therefore, the 50% level was not expected to be a risk.

cigre logo


<page_number>63</page_number>

63

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* In 2015 the soft-energisation methodology was tested including the described transformer demagnetisation measure. The Bergum gas turbine soft-energised the network section including the 2000 MVA transformer without any transient oscillation/distortion and without a generator trip. During this test a power plant at Eemshaven was started (supplied by the Bergum gas turbine), synchronised and paralleled with the islanded network section for 15 minutes.

## 4.2.1.2 Nemolink HVDC link black start tests with soft-energisation methodology

### 4.2.1.2.1 Introduction

In December 2018, the Nemolink interconnector between Belgium and the UK was commissioned. The interconnector, shown in Figure 4-1, consists of a 140 km bi-pole (+380 kV / - 380 kV) HVDC power cable with a rated power capacity of 1050 MW with two VSC HVDC converter stations in Richborough (Kent, UK) and Zeebrugge (Belgium).

Map showing the physical connection of the Nemolink interconnector between Richborough (UK) and Zeebrugge (Belgium)

Figure 4-1 : Physical connection of Nemolink interconnector

### 4.2.1.2.2 Test description

A top-down restoration test from the UK to Belgium was performed as part of the commissioning tests. The converter station is connected to the 400 kV substation named "Gezelle" owned by Elia, the Belgian Transmission System Operator.

The following network components were separated from the rest of the transmission system and de-energised for the top-down restoration test:

* one 400 kV busbar at "Gezelle"

* a 8 km, 400 kV transmission line between the substations "Gezelle" and "Stevin"

* one 400 kV busbar at "Stevin"

* a 400kV/165kV/36kV, 555 MVA transformer at "Stevin"

* a 10 km, 400 kV underground cable between the substations "Gezelle" and "Van Maerlant"

* a 1 km, 400 kV underground cable between the substations "Gezelle" and the Nemolink convertor station.

The auxiliaries of the converter station were supplied from an emergency diesel generator.

The first part of the test consisted of energising the islanded system as a whole using soft energisation. The following steps were executed:

* The sending end remained connected to a normal operating system at the UK side.

* The separated network elements on the Belgian side were connected to each other under no voltage conditions.

* The System Recovery Ancillary Service procedure was executed on the receiving end convertor at the Belgian side. The voltage at the AC convertor terminals was stabilised at 90 kV (roughly ¼ of nominal voltage)

cigre logo

<page_number>64</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Voltage was progressively increased at the receiving end convertor from 90 kV to 370 kV in 7 seconds.

* This resulted in a reactive power absorption by the convertor up to 114 MVar, mainly due to the reactive power produced by the 400 kV cable between Gezelle and Van Maerlant.

* The frequency initially drops by 50 mHz, followed by a recovery to 50 Hz in 7 seconds.

The pre-configured network, including a line, 2 busbars, a 400 kV cable and a 400kV/165kV transformer was successfully energised, using the soft-start method. All currents and voltages behaved stable and no problems with transformer inrush currents were detected.

Synchronisation of the converter network, with the rest of the Elia grid, using the asynchronous coupler relay at Gezelle was successful. After this synchronisation, the converter successfully changed from a U/f control mode (grid-restoration mode) to the P/Q mode (normal mode of operation).

The test network was again put in no voltage conditions for the second part of the test that consisted in energising the islanded system using the sequential restoration method at near nominal voltage.

The following steps were executed:

* The sending end remained connected to a normal operating system at the UK side.

* The separated network elements on the Belgian side were disconnected from each other in no voltage conditions.

* The System Recovery Ancillary Service procedure was executed on the receiving end convertor at the Belgian side.

* Problems were encountered to put the convertor in "coupled mode" and energise the AC cable between Nemolink and Gezelle at 360 kV (0.9 pu). Zero sequence resonance between the cable's capacitance and the Nemolink 400/400 kV transformer's inductance was supposed to be the reason for this problem.

* It was decided to re-energise cable between Nemolink and Gezelle via the soft start method, followed by the sequential re-energisation of the rest of the system. A stable voltage of 369 kV was reached in Gezelle.

* The 10 km 400 kV cable between the "Gezelle" and "Van Maerlant" was switched in and re-energised. At the instant of switching, voltage peaks up to 600 kV (line-to-neutral) were observed at Nemolink 400 kV terminals. Steady-state voltage was 371 kV (line-to-line) at the AC convertor terminals while the convertor was absorbing 98 Mvar.

* The 8 km 400 kV transmission line between the substations "Gezelle" and "Stevin" was re-energised, resulting in 370 kV at the Stevin busbars.

* Subsequently, closing the breaker of the transformer 400kV/165kV/36kV at Stevin, caused the trip of the circuit breaker at Nemolink. The separated part of the grid was again at zero voltage.

A sympathetic inrush phenomenon on the Nemolink transformer 400kV/400kV caused the trip of the convertor breaker at Nemolink.

The phase-to-ground voltages at the Nemolink convertor remain relatively stable during the first 20 cycles (400 ms) after switching the breaker. Subsequently the voltages start to increase during the next 13 cycles (260 ms) from 300 kV to 520 kV, followed by a trip of the convertor breaker due to phase-to-ground overvoltages, causing the blackout of the partial network.

Staring conditions for this system restoration scenario were:

* The system was weak (Nemolink was the only source)

* The system was only weakly grounded via the Nemolink transformer star point

After the energisation of the transformer at Stevin, inrush currents were observed in particular in the zero-sequence component of the voltage (third harmonic) for phase-to-ground voltages measured at the converter station.

When the transformer at Stevin reaches the non-linear part of the B-H curve, the magnetisation impedance of this particular phase sharply decreases. Due to the high zero sequence impedance of the island this does not result in high currents, but in a zero-sequence voltage in the system.

cigre logo <page_number>65</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

The phase-to-phase voltages remained sinusoidal and did not increase. However, the phase-to-ground voltages changed significantly. Depending on the phase of the third harmonic the peak voltages increased or decreased.

Asymmetrical shapes of the phase-to-ground voltages also caused saturation effects in a nearby transformer which further distorted the phase to ground voltages in the system. This led to prolonged and long lasting non-attenuated inrush effects.

Finally, the HVDC protection initiated a fallback to "converter islanded".

### 4.2.1.2.3 Main findings

The soft energisation method is preferred above the conventional sequential energisation method when a VSC HVDC convertor is used. Especially when the receiving end grid has a low zero-sequence impedance, conventional sequential energisation might cause zero-sequence resonances. This phenomenon can be avoided using soft energisation.

## 4.2.1.3 ALEGro HVDC VSC top-down black start tests with soft-energisation methodology

### 4.2.1.3.1 Introduction

The transmission system operators Elia (Belgium) and Amprion (part of Germany) commissioned a new 1000 MW VSC HVDC interconnector, called ALEGrO, between their control areas in 2020 [B33].

During the commissioning phase of the interconnector, a real live top-down restoration test was carried out from Germany to Belgium, where a part of the 380 kV power system was separated and put in blackout state, without affecting the grid users. The separated part of the Belgian transmission system consists of the yellow marked transmission lines in Figure 4-2 [B33].

In order to approach real live conditions of the restoration strategy, the pump storage plant of Coo, owned by Engie, located in the southeastern part of Belgium, took part in the test. The power plant of Coo consists of 6 pump turbines. The units 1, 2 and 3, 145 MW each, are connected with a common penstock to the upper water reservoir. The corresponding 20 kV/400 kV step-up transformers are connected with a common 380 kV line to the substation of BRUME. The units 4, 5, 6, are connected in a similar way with a nominal capacity of 200 MW. The six pump turbine units and both 380 kV lines were part of the test network. The power plant auxiliaries remained connected to European network [B33].

Geographic overview of the test network map

Figure 4-2: Geographic overview of the test network

Figure 4-3 shows the entire test-grid as single line diagram including ALEGrO. Between the substations of Oberzier and Lixhe, the HVDC VSC converters and the DC cables are depicted. The 380 kV lines between substations Lixhe, Gramme and Brume, where the Coo pump storage plant is connected, are shown as well [B33].

cigre logo

<page_number>66</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Simplified single line diagram of test network showing OBERZIER, ALEGrO HVDC, LIXHE, BRUME, GRAMME, and Coo pump storage plant units.

Figure 4-3: Simplified single line diagram of test network

During the test, one part of the pump storage plant of Coo operated in pump mode as artificial load imitating the power consumed during the first steps of a real top-down restoration process. The other part of the power plant operated in generation mode, acting as an additional network source in the islanded network [B33].

An EMT simulation model was set up to simulate the sequence of the black start and to assess the risks both in normal conditions and under fault conditions to reassure the different stakeholders involved in the tests of its feasibility. The EMT simulation model, comprising a black-boxed model of the HVDC VSC and detailed models of the AC system and of the pumping station was tuned to represent the available information and behaviour of the different injectors of the system [B33].

Some oscillations were detected and discussed with the involved stakeholders before the test but were not considered as a critical threat. In addition, short circuit analysis indicated that potential overvoltages due to the consequential transient phenomena did not exceed the critical assets limits in the worst case [B33].

## 4.2.1.3.2 Test description

After soft energisation of the test grid by ALEGrO, Unit Coo 3 was synchronised with ALEGrO and ramped up in pumping mode in several steps: 2 MW, 12 MW, 25 MW and finally 145 MW, as shown by the red curve in Figure 4-4. ALEGrO adapted automatically the island frequency according to the speed droop (blue curve) [B33].

Subsequently, unit Coo 4 in turbine mode was ramped up in discrete steps to 169 MW as shown by Figure 4-5, which caused the flow reversal on ALEGrO from Belgium to Germany. Between each step, the active power setpoint of ALEGrO was modified to bring the frequency of the islanded network back to the target of 50.50 Hz (figure 45) [B33].

To further investigate the active power repartition between ALEGrO and Coo 4, the ramping up of unit Coo 1 in pumping mode to 135 MW was also tested. As predicted by pre-test simulations, ALEGrO and Coo 4 contributed to the additional load of unit Coo 1 proportional to their speed droop settings [B33].

Finally, the islanded grid was synchronised to the European grid with the bus coupler in LIXHE380 [B33].

The voltage phase difference at the moment of breaker closing was approximately 1.6°, voltage amplitudes were almost equal. The European grid frequency was 49.99 Hz while 50.05 Hz in the separated island just before synchronisation, which succeeded as from the first tentative. A few minutes later, the U/f control mode on ALEGrO was manually switched over to normal P/Q-mode [B33].

cigre logo

<page_number>67</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>time</th>
        <th>frequency (Hz)</th>
        <th>active power (MW)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>08:56:00</td>
        <td>50.50</td>
        <td>10</td>
    </tr>
    <tr>
        <td>08:59:20</td>
        <td>50.48</td>
        <td>10</td>
    </tr>
    <tr>
        <td>09:02:40</td>
        <td>50.50</td>
        <td>10</td>
    </tr>
    <tr>
        <td>09:06:00</td>
        <td>50.48</td>
        <td>25</td>
    </tr>
    <tr>
        <td>09:09:20</td>
        <td>50.23</td>
        <td>145</td>
    </tr>
  </tbody>
</table>

Figure 4-4 : Active power consumption by Coo 3 and frequency of the test network

<table>
  <thead>
    <tr>
        <th>time</th>
        <th>Island system frequency (Hz)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>09:58:00</td>
        <td>50.50</td>
    </tr>
    <tr>
        <td>10:01:20</td>
        <td>50.59</td>
    </tr>
    <tr>
        <td>10:04:40</td>
        <td>50.50</td>
    </tr>
    <tr>
        <td>10:08:00</td>
        <td>50.59</td>
    </tr>
    <tr>
        <td>10:11:20</td>
        <td>50.50</td>
    </tr>
    <tr>
        <td>10:14:40</td>
        <td>50.63</td>
    </tr>
    <tr>
        <td>10:18:00</td>
        <td>50.50</td>
    </tr>
  </tbody>
</table>

Active power injected by Coo 4 and Alegro

<table>
  <thead>
    <tr>
        <th>time</th>
        <th>Coo unit 4 (MW)</th>
        <th>ALEGrO (MW)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>09:58:00</td>
        <td>0</td>
        <td>150</td>
    </tr>
    <tr>
        <td>10:01:20</td>
        <td>49</td>
        <td>101</td>
    </tr>
    <tr>
        <td>10:04:40</td>
        <td>49</td>
        <td>101</td>
    </tr>
    <tr>
        <td>10:08:00</td>
        <td>100</td>
        <td>50</td>
    </tr>
    <tr>
        <td>10:11:20</td>
        <td>100</td>
        <td>50</td>
    </tr>
    <tr>
        <td>10:14:40</td>
        <td>169</td>
        <td>-19</td>
    </tr>
    <tr>
        <td>10:18:00</td>
        <td>150</td>
        <td>0</td>
    </tr>
  </tbody>
</table>

Figure 4-5 : Frequency of the test network, active power production by Coo 4 and flow on ALEGrO

### 4.2.1.3.3 Main findings

This test demonstrated the ability of the ALEGrO HVDC VSC to soft-start a 380 kV power system, exchange active and reactive power in both directions, control voltage and frequency and to integrate active network components such as large synchronous generators [B33].

For the first time, a large synchronous generator (unit Coo 4, 240 MVA) was successfully synchronised with an islanded power system supplied by a VSC type HVDC. The test showed stable load sharing between the ALEGrO converter and the synchronous generator for different operating points. The pre-test EMT simulation results were confirmed by the real-time measurements [B33].

## 4.2.2 Ferroresonance conditions during a trial system restoration in Finnish power system

Ferroresonance is a series resonance with a capacitor and a nonlinear inductance that involves a saturable magnetising inductance such as the magnetising inductances of power transformer. The phenomenon can be caused by an unbalanced operation of the poles in a breaker (i.e., stuck pole conditions). The absence of sufficient damping can escalate the situation.

cigre logo

<page_number>68</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Ferroresonance may occur at the substation equipment, but it may also occur at the transmission system primary components such as power transformers connected to transmission lines. In the literature such as [B34], [B35], there are reported ferroresonance incidents where ferroresonance circuit has been formed between transmission line shunt capacitance and a power transformer connected to the transmission line. The possibility of ferroresonance is also important to consider in series compensated transmission systems [B36].

Ferroresonance may cause high voltages and damage the grid equipment. If ferroresonance occurs during system restoration, it may significantly delay or even prevent system restoration. For this reason, transmission system operating conditions making the system prone to ferroresonance should be identified in advance when planning restoration actions. It is known that exceptional topologies and switching procedures during system restoration may make the transmission system prone to ferroresonance. The topologies that may be encountered when executing restoration actions may be significantly different from the topologies during normal system operation [B37].

The study presented in [B38] and [B29] reports a ferroresonance and subsequent sustained parallel resonance incident that occurred during restoration field-tests in the Finnish 400 kV transmission system. The incident sustained for several minutes since, for an unknown reason, the exceptionally high voltages were not observed in the Control Centre SCADA measurements. Instead, the resonance incident was observed by the operational personnel at the substation hearing a loud noise from the transformer [B38].

The ferroresonance and subsequent sustained parallel resonance incident presented in [B38] occurred when a 400 kV transmission line with a 400 MVA power transformer was being disconnected as part of restoration field-testing. In addition, there was a parallel energised transmission line at the same right-of-way which provided an energy source for the resonance circuit through the capacitive coupling of the transmission lines [B38].

As discussed in [B38] and [B29], a similar topology could have been formed during system restoration in case of unsuccessful transmission line energisation due to, for example, relay protection maloperation or excessive inrush current tripping the lines. In the incident presented in [B38], the ferroresonance circuit was formed between the shunt capacitance of the 400 kV transmission line and the 400 MVA power transformer. In addition, the 400 kV transmission line was shunt compensated with inductive shunt compensation. The shunt compensation level of the line was close to 100 % to avoid overvoltage problems. However, due to the high shunt compensation level the line was operating close to the parallel resonance conditions.

In [B38], it is concluded that the chain of events during the resonance incident was as follows. First, the transformer saturated due to switching transients when transmission line and transformer were disconnected. Then a ferroresonance circuit was formed between the transmission line shunt capacitance and the transformer. The saturated transformer decreased the system impedance and consequently the system entered the sustained parallel resonance state. The reduction of the transformer impedance was sufficient to shift the natural resonance frequency of the disconnected system close to the operating frequency of the parallel energised transmission system. The energised parallel line was then feeding the resonance circuit through capacitive coupling. The circuit remained in this state until the operator disconnected the transmission line from the transformer.

The study presented in [B38] concluded that during system restoration exceptional events and topologies may be encountered and these events may be difficult to see in advance. However, it is important that the possibility for this kind of events is considered when planning restoration actions.

The ferroresonance and subsequent sustained parallel resonance incident encountered in [B38] requires that the system is operated close to parallel resonance conditions. If parallel resonance conditions are avoided, with sufficient margin, ferroresonance and subsequent sustained parallel resonance may be avoided. Furthermore, already triggered ferroresonance may be attenuated by properly changing the grid natural resonance frequency by, for example, changing the amount of shunt compensation in the circuit [B38].

cigre logo

<page_number>69</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 4.2.3 Black start testing in Indian power system

The regulatory provision in respect of mock black start exercises is present in the Indian Electricity grid Code (IEGC) regulations [B39]. Tests are conducted twice a year on identified black start capable units, as mentioned in IEGC. Two successive major blackouts which occurred in India during July 2012 highlighted the importance of such exercises. Key takeaways from 2012 restoration experience to be followed during mock drills include:

* Maintaining load generation balance

* Proper rate of load pick-up

* Maximising the number of black start units available in an island to reduce restoration time

* Minimising the delay in providing start-up power to thermal units

* Ensuring that operators are prepared to handle emergencies

* Minimising start-up time of gas fired units

A total of 89 black start drills were conducted in 2019.

### 4.2.3.1.1 General methodology followed in mock drills

Table 4-1 presents the major activities followed during the mock drills in India.

Table 4-1 The major activities followed during the mock drills in India.

<table>
  <thead>
    <tr>
        <th>Sl. No.</th>
        <th>Process</th>
        <th>Details</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>1</td>
        <td>Preparation</td>
        <td>Meetings with stakeholders, circulation of procedure, detailed discussion on schemes like bus segregation, Subsystem identification, Configuration in SCADA for monitoring and storage, protection and control changes necessary at stations</td>
    </tr>
    <tr>
        <td>2</td>
        <td>Controlled Islanding</td>
        <td>Controlled separation of the subsystem (black start source + line (cranking path) + load) from grid [B40]</td>
    </tr>
    <tr>
        <td>3</td>
        <td>Blackout in Island</td>
        <td>Blackout of the subsystem by manual tripping subject to preconditions</td>
    </tr>
    <tr>
        <td>4</td>
        <td>Black start &amp; island build-up</td>
        <td>Black start of the identified generator and dead bus charging, line (sub system) charging, load build up in islanded system, Active and reactive power control [B41]</td>
    </tr>
    <tr>
        <td>5</td>
        <td>Synchronisation of subsystems</td>
        <td>Check-synchronisation of island with the grid, preferably at an intermediate substation having the facility</td>
    </tr>
    <tr>
        <td>6</td>
        <td>Reports and Analysis</td>
        <td>Documenting the whole operation, Identification of gaps and possible solutions</td>
    </tr>
  </tbody>
</table>

### 4.2.3.1.2 Brief details of cases discussed and reasons for choosing them

Cases presented have been chosen to primarily highlight the joint use of two different generating units as pertains to actual system restoration in India. This is to emulate re-synchronisation of two or more islands together as the restoration progresses towards its advanced stages should it be required in practice.

Case I demonstrates the basic idea of black starting within a dead network followed by load pickup in an island by a single 170 MW hydro unit. Issues specific to its islanding operation are also mentioned. Case II discusses testing the ability of a 200 MW hydro unit in providing cranking power to a thermal power plant and absorbing reactive power associated with charging 180 km of 400 KV lines. Performance improvements from past drills in the same island are also discussed here. Case III shows joint operation of two gas units whereas Case IV shows joint operation of a gas and hydro units.

cigre logo

<page_number>70</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

### 4.2.3.1.3 Case I: Mock drill with T1 hydro unit (170 MW) Sikkim, 2013

T1 is a run of river type hydro generating station with three hours storage capability built on a snow fed river, connected to the grid through 400 kV twin moose D/C line at B1 pooling substation [B40]. As shown in Figure 4-6, with bus splitting at multiple substations as per the plan, an island of 90 MW was formed while maintaining load generation balance. To ensure smooth islanding, the bus coupler involved was made to carry negligible flow prior to opening it. The minimum excitation voltage of the black start unit was changed from 11.7 kV to 10.5 kV so that line charging will be associated with a lower voltage to avoid potential TOVs which may occur on charging a 115 km long line. Third harmonic under voltage protection relay which normally serves to protect full portion of stator windings from the fault was disabled during the exercise, to facilitate reduced voltage excitation and avoid undesired relay operation. As this exercise involved charging multiple line sections, before charging each section the excitation was put in auto mode. Initial line voltage was around 309 kV and with each charging of segments, voltage and reactive power absorption was increasing.

Path of load pick-up during T1 black start diagram

Figure 4-6: Path of load pick-up during T1 black start

<table>
  <thead>
    <tr>
        <th>Time</th>
        <th>T1 Generation (MW)</th>
        <th>T1 Frequency (Hz)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>10:30</td>
        <td>0</td>
        <td>50.0</td>
    </tr>
    <tr>
        <td>11:00</td>
        <td>60</td>
        <td>50.2</td>
    </tr>
    <tr>
        <td>11:30</td>
        <td>40</td>
        <td>50.1</td>
    </tr>
    <tr>
        <td>12:00</td>
        <td>30</td>
        <td>50.0</td>
    </tr>
    <tr>
        <td>12:30</td>
        <td>73</td>
        <td>50.0</td>
    </tr>
  </tbody>
</table>

Figure 4-7: T1 island generation and frequency behaviour during the black start

The delay in under frequency relay stages was increased by 5 seconds to avoid island collapse on transient frequency dip. It was initially planned to rapidly load the unit up to 135 MW after reaching 60 MW as being a Francis turbine unit, there are concerns of turbine vibrations due to cavitation issues. However, after reaching 62 MW load, one 132 kV downstream feeder tripped leading to load reduction to 42 MW. While the governing action started, a further load disconnected reducing net load to 30 MW. This led to hunting and the governor controller could not damp out the oscillations. It was found that the guide vane opening was around 35-40% and the load limiter was at 60%. The oscillations subsided when load limiter was manually made closer to actual guide vane opening. This was followed by quick load pick up and ramping up the voltage before synchronising with the grid with no further issues. Thereafter loads were increased up to 73 MW. Island behaviour is shown in Figure 4-7.

### 4.2.3.1.4 Case II: Black start of SSP hydro unit for extension of start-up power to Wanakbori thermal power station (7 x 210+ 1x 800 MW) in 2015

A black-start exercise was conducted in December 2015 with a 200 MW Francis turbine hydro unit at Sardar Sarovar Project River Bed Power House (SSP-RBPH) in Western Region [B42]. SSP connects three states using six 400 kV lines. Because of its strategic connectivity, a successful black start can expedite simultaneous grid restoration during a blackout. As shown in Figure 4-8, An island was created using a hydro unit at SSP (U#2) with radial loads at two remote substations and station auxiliaries of a nearby 210 MW thermal unit at Wanakbori Thermal Power Station.

The black start unit was kept under free governor mode having a droop of 5% which resulted in narrower island frequency band of 49.2 Hz to 51.2 Hz against 48.7 Hz to 50.4 Hz as recorded during a past exercise with a higher droop value. In previous exercises of this island, tripping due to TOVs had occurred while energising transformers during one instance and energising lines from SSP in the other

cigre logo

<page_number>71</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

instance. However, during the more recent exercise, delaying overvoltage stage-II trip setting of lines from SSP by 150 ms and keeping the AVR in auto mode during the load pick up led to a successful operation as observed in Figure 4-9. The load pick stage may involve sudden load rejection due to a fault in a feeder and keeping AVR in auto mode provides faster response. This 200 MW black start unit energised a total of 180 km Extra High Voltage (EHV) network, 100 MW of load and a 50 Mvar reactor.

Figure 4-8: Island formation for the case of providing SSP hydro power to Wanakbori thermal power station

<table>
  <thead>
    <tr>
        <th>Time</th>
        <th>Island Frequency (Hz)</th>
        <th>Grid frequency (Hz)</th>
        <th>RBPH Unit-2 (MW)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>20-DEC-2015 10:15:06</td>
        <td> </td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:21:06</td>
        <td> </td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:27:06</td>
        <td> </td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:33:06</td>
        <td> </td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:35:00</td>
        <td>49.37</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:39:06</td>
        <td>51.0</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:45:06</td>
        <td>51.16</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:51:06</td>
        <td>50.8</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 10:57:06</td>
        <td>50.5</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:03:06</td>
        <td>50.2</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:09:06</td>
        <td>50.0</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:15:06</td>
        <td>50.1</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:21:06</td>
        <td>50.3</td>
        <td>50.0</td>
        <td> </td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:23:00</td>
        <td> </td>
        <td>50.0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:27:06</td>
        <td>50.4</td>
        <td>50.0</td>
        <td>10</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:33:06</td>
        <td>50.5</td>
        <td>50.0</td>
        <td>20</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:39:06</td>
        <td>50.6</td>
        <td>50.0</td>
        <td>30</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:45:06</td>
        <td>50.7</td>
        <td>50.0</td>
        <td>40</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:50:00</td>
        <td>50.8</td>
        <td>50.0</td>
        <td>50</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:51:06</td>
        <td>50.9</td>
        <td>50.0</td>
        <td>60</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:53:00</td>
        <td>49.15</td>
        <td>50.0</td>
        <td>70</td>
    </tr>
    <tr>
        <td>20-DEC-2015 11:57:06</td>
        <td>50.0</td>
        <td>50.0</td>
        <td>80</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:03:06</td>
        <td>50.1</td>
        <td>50.0</td>
        <td>90</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:09:06</td>
        <td>50.2</td>
        <td>50.0</td>
        <td>98</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:15:06</td>
        <td>50.3</td>
        <td>50.0</td>
        <td>95</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:21:06</td>
        <td>50.4</td>
        <td>50.0</td>
        <td>90</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:27:06</td>
        <td>50.5</td>
        <td>50.0</td>
        <td>85</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:33:06</td>
        <td>50.6</td>
        <td>50.0</td>
        <td>80</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:39:06</td>
        <td>50.7</td>
        <td>50.0</td>
        <td>75</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:45:06</td>
        <td>50.8</td>
        <td>50.0</td>
        <td>70</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:51:06</td>
        <td>50.9</td>
        <td>50.0</td>
        <td>65</td>
    </tr>
    <tr>
        <td>20-DEC-2015 12:57:06</td>
        <td>51.0</td>
        <td>50.0</td>
        <td>60</td>
    </tr>
    <tr>
        <td>20-DEC-2015 13:03:06</td>
        <td>51.1</td>
        <td>50.0</td>
        <td>55</td>
    </tr>
    <tr>
        <td>20-DEC-2015 13:04:00</td>
        <td>50.0</td>
        <td>50.0</td>
        <td>50</td>
    </tr>
    <tr>
        <td>20-DEC-2015 13:09:06</td>
        <td>50.0</td>
        <td>50.0</td>
        <td>45</td>
    </tr>
    <tr>
        <td>20-DEC-2015 13:15:06</td>
        <td>50.0</td>
        <td>50.0</td>
        <td>40</td>
    </tr>
    <tr>
        <td>20-DEC-2015 13:21:06</td>
        <td>50.0</td>
        <td>50.0</td>
        <td>35</td>
    </tr>
    <tr>
        <td>20-DEC-2015 13:27:06</td>
        <td>50.0</td>
        <td>50.0</td>
        <td>30</td>
    </tr>
  </tbody>
</table>

Figure 4-9: Grid and island frequency as a function of time with SSP active power

In comparison to the previous two exercises conducted in the same island, there was a significant improvement in several aspects of the performance. These include smaller load interruption period (30 minutes vs. 51 minutes and 34 minutes), reduced time needed to synchronise the 400 kV lines (from 44 minutes to 29 minutes), increased maximum island load (increase from 42 MW to 98 MW).

### 4.2.3.1.5 Case III: Joint drill of Jhanor Gas plant (3 x 131 MW GT and 1 x 255 MW ST) and Kawas Gas Plant (4 x 106 gas and 2 x 110.5 Steam) in Gujarat in 2016 (GAS + GAS)

To validate the conditions of parallel restoration of multiple islands, a joint black-start exercise involving one 106 MW gas turbine generator (GT-2B) at Kawas and one 144 MW unit (GT-2) at Jhanor was conducted successfully in August 2016 [B42] .The joint island catered a load of around 93 MW during the exercise with island boundaries as shown in Figure 4-10. Following the principles of controlled separation, the islands were created in two stages: 1) separation of combined island from the grid and 2) splitting into two islands further. This was followed by other activities mentioned in the general methodology discussed in [B42], with subsystem reintegration at the end. A standby unit was kept with the intended unit for black start at Jhanor to avoid an unsuccessful exercise due to potential issues with a specific unit in the power station.

During controlled islanding stage, the combined island operated for 17 minutes during which frequency and voltage were within permissible limits. During splitting of the islands, the Kawas Island survived with 43 MW load but Jhanor Grid circuit breaker tripped on unit under-frequency protection, before the unit went on house load. The Jhanor Island collapsed possibly due to load generation imbalance. Therefore, to provide a fast automatic generation pick up at Jhanor, the possibility of switching the unit to isochronous mode (zero droop) just before opening the tie line could be explored to increase the chance of survival of the island disconnected. Under frequency trip settings were 48.5 Hz with 5 seconds delay in Stage-1 and 47.4 Hz with 2 seconds in Stage-2. There was a sharp increase in island frequency (51.77 Hz for Kawas and 51.5 Hz for Jhanor) as seen in Figure 4-11, during the restoration from the black-started generators. Kawas island frequency increased to 50.5 Hz during island splitting at 10:30 hours due to manual governor control. This indicates the need for an automatic governor control with low or no droop as mentioned previously. The load interruption time was more than 40 minutes in both the islands. It took 21 minutes for dead bus charging at Kawas

cigre logo

<page_number>72</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

which needs to be minimised further in the future. Better coordination efforts can reduce these durations. At Kawas & Jhanor dead bus charging requires certain modifications in control circuitry which can be done only by the Control & Instrumentation engineer who is given sole access for this exercise making his presence critical for dead bus charging. However, note that in some gas power stations there is a provision of ‘selector switch’ which is accessible to the generator control room engineers so that dead bus charging can be done without the need for presence of specialised personnel.

Schematic diagram for joint black start of two gas turbine units with house load scheme of Jhanor

Figure 4-10: Schematic diagram for joint black start of two gas turbine units with house load scheme of Jhanor

Figure 4-11: Kawas and Jhanor island and grid frequency as a function of time

<table>
  <thead>
    <tr>
        <th>Time (hh:mm:ss)</th>
        <th>Kawas-MW</th>
        <th>Jhanor-MW</th>
        <th>Island Freq(Hz)-Kawas</th>
        <th>Island Freq(Hz)-Jhanor</th>
        <th>Grid freq(Hz)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>10:00:00</td>
        <td>0</td>
        <td>0</td>
        <td> </td>
        <td> </td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>10:13:00</td>
        <td>0</td>
        <td>0</td>
        <td>49.33</td>
        <td>49.33</td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>10:29:48</td>
        <td>20</td>
        <td>0</td>
        <td>51.50</td>
        <td> </td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>11:20:16</td>
        <td>0</td>
        <td>0</td>
        <td> </td>
        <td> </td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>11:26:00</td>
        <td>0</td>
        <td>10</td>
        <td> </td>
        <td>51.50</td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>11:30:00</td>
        <td>0</td>
        <td>20</td>
        <td> </td>
        <td>51.77</td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>11:50:57</td>
        <td>20</td>
        <td>20</td>
        <td>51.70</td>
        <td>51.70</td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>12:15:00</td>
        <td>20</td>
        <td>20</td>
        <td>51.70</td>
        <td>51.70</td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>12:45:04</td>
        <td>40</td>
        <td>40</td>
        <td>51.50</td>
        <td>51.50</td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>13:10:15</td>
        <td>40</td>
        <td>40</td>
        <td>50.00</td>
        <td>50.00</td>
        <td>50.00</td>
    </tr>
    <tr>
        <td>13:54:00</td>
        <td>40</td>
        <td>40</td>
        <td>50.00</td>
        <td>50.00</td>
        <td>50.00</td>
    </tr>
  </tbody>
</table>

Figure 4-11: Kawas and Jhanor island and grid frequency as a function of time

### 4.2.3.1.6 Case IV: Joint exercise of CP Combined cycle power plant (3 x 138 MW Gas Turbines) and PS1 power house (6 x 200 MW Hydro units), Gujarat, in 2017 (Gas + Hydro)

To observe the coordination between a hydro and a gas unit, joint mock drill of PS1 hydro Unit No. 3 with KA1 substation load and CP Gas Unit with KA2 substation load was carried out in Gujarat Power System in March 2017. As seen in previous case, individual islands built up are to be synchronised with each other before being integrated with the larger grid. For stable islanding operation, around 50 to 60 MW load was required for PS1 unit and around 20 MW to 30 MW for CP unit [B42]. Underfrequency/ADMS (automatic demand management) relays were bypassed at all locations within the island to avoid load disconnection during momentary frequency dip as system is expected to go outside normal frequency bands. Over voltage trip setting at PS1 end for stage 1 was kept at 110% of rated voltage with 4 seconds delay and for stage 2 to be 130% of the rated voltage with no delay. Governor droop setting was at 5%. Hydro unit at PS1 island tripped twice on unit under frequency protection and once on overvoltage protection of an outgoing line during island build up as shown in Figure 4-12 .

The following possible actions will likely increase the likelihood of a successful operation:

* Reviewing the underfrequency settings of the black start unit and increasing the time delay or bypassing it to avoid unit trip during transient frequency dip because of sudden high load from the distribution side

* Closer coordination with the distribution companies

* Lower droop settings for the black start unit

* Keeping AVR on manual mode until island stabilisation

* Longer delays for line overvoltage protection

During blackout creation when outgoing circuits from a generating station were tripped, CP, the gas unit with the ability to remain connected on station house load, survived with 2 MW generation in stable conditions which expedited the restoration process by saving time required for black starting. There was a momentarily voltage dip of around 50 kV while synchronising the islands with each other,

cigre logo

<page_number>73</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

as shown in Figure 4-13, indicating that synchronising operation was not as smooth as envisaged. Therefore, the voltage and frequency differences shall be maintained as low as possible at the synchronising point through better coordination and communication between field staff and operators.

<table>
  <thead>
    <tr>
        <th colspan="4">Figure 4-12: Frequency of PS1 island during the build-up operation</th>
    </tr>
    <tr>
        <th>Event Time</th>
        <th>Frequency (Hz)</th>
        <th>Annotation</th>
        <th>Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Start</td>
        <td>~50.00</td>
        <td>Power was extended up to KA 1 S/S. After few minutes, Unit No. 3 tripped on under Frequency stage-II 86A/86B load 2.2 MW</td>
        <td>Tripped</td>
    </tr>
    <tr>
        <td>T1</td>
        <td>~51.00</td>
        <td>Power was extended up to 400 KV Bus at KS1 S/S. Unit No. 3 remained in service for five to six minutes. Unit No. 3 again tripped on under Frequency.</td>
        <td>Tripped</td>
    </tr>
    <tr>
        <td>T2</td>
        <td>~52.00</td>
        <td>Power was extended up to KA 1 S/S. Load of around 40 MW load was restored within five to six minutes. 400 KV PS1- KS1 line tripped on over voltage and Unit No. 2 tripped</td>
        <td>Tripped</td>
    </tr>
    <tr>
        <td>T3</td>
        <td>~53.00</td>
        <td>Power was extended up to KA 1 S/S. Load of around 50 MW was restored within ten minutes. PS1 island was synchronized with C P island. Subsequently, combined island was synchronized with grid</td>
        <td>Synchronized</td>
    </tr>
  </tbody>
</table>
<table>
  <thead>
    <tr>
        <th colspan="4">Figure 4-13: The synchronisation of the islands.</th>
    </tr>
    <tr>
        <th>Time</th>
        <th>Phase A (kV)</th>
        <th>Phase B (kV)</th>
        <th>Phase C (kV)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>12:28</td>
        <td>160</td>
        <td>160</td>
        <td>160</td>
    </tr>
    <tr>
        <td>12:29</td>
        <td>165</td>
        <td>165</td>
        <td>165</td>
    </tr>
    <tr>
        <td>12:30</td>
        <td>168</td>
        <td>168</td>
        <td>168</td>
    </tr>
    <tr>
        <td>12:31</td>
        <td>170</td>
        <td>170</td>
        <td>170</td>
    </tr>
    <tr>
        <td>12:32</td>
        <td>172</td>
        <td>172</td>
        <td>172</td>
    </tr>
    <tr>
        <td>12:33</td>
        <td>170</td>
        <td>170</td>
        <td>170</td>
    </tr>
    <tr>
        <td>12:34</td>
        <td>168</td>
        <td>168</td>
        <td>168</td>
    </tr>
    <tr>
        <td>12:35</td>
        <td>165</td>
        <td>165</td>
        <td>165</td>
    </tr>
    <tr>
        <td>12:36</td>
        <td>162</td>
        <td>162</td>
        <td>162</td>
    </tr>
    <tr>
        <td>12:37</td>
        <td>160</td>
        <td>160</td>
        <td>160</td>
    </tr>
    <tr>
        <td>12:38</td>
        <td>165</td>
        <td>165</td>
        <td>165</td>
    </tr>
    <tr>
        <td>12:39</td>
        <td>175</td>
        <td>175</td>
        <td>175</td>
    </tr>
    <tr>
        <td>12:40</td>
        <td>185</td>
        <td>185</td>
        <td>185</td>
    </tr>
  </tbody>
</table>

## 4.2.3.1.7 Lessons learnt from the above exercises

The Indian tests provided several lessons learned as summarised below:

* The black start unit may be started at the field flashing limit and then the terminal voltage may be increased gradually by keeping the AVR in manual mode after dead bus charging. At the time of line charging the generator terminal voltage can be kept below 0.7 pu or a value decided through steady-state and transient overvoltage study. This strategy would reduce the probability of unit disconnection due to line over-voltages or transformer over-fluxing. AVR may be kept on auto mode during load pickup after reaching a stable voltage.

* When there is a need for charging long lines and multiple transformers for reaching to the load points, circuit breakers associated with the whole section may be pre-closed just after flashing the unit to a minimum of 30% rated voltage and then voltages may be slowly raised. This is essentially the soft energisation methodology.

* No load charging of long lines is a challenge due to switching overvoltage or steady-state Ferranti effect. Temporary change in time delay settings of over voltage relays is advisable during network energisation. The time delay of Stage-I over-voltage could be increased by 1 or 2 seconds. If required, a delay of 200 milliseconds may be added to Stage-II over-voltage settings. Third harmonic neutral undervoltage protection may be bypassed in some hydro units, if the third harmonic voltage from the stator neutral to a portion of stator winding goes below a limit which resembles stator fault during normal operation. The protection settings shall be returned to normal after completion of the black start exercise.

* Bus reactors at remote ends prior to charging long lines should remain pre-closed during initial phases.

* Circuit breaker switching sequence during dead bus charging must be known to all coordinating station operators as it is a critical activity with direct bearing on the restoration time/customer interruption time in mock tests. Simplified procedure should exist for dead bus charging.

* Low forward power relay of units may be initially disabled before initial load pickup and may be put back into service after restoring some minimum load.

* Gas/Hydro generators may be kept in speed control/isochronous mode (preferably free governor mode of operation (FGMO) with 0% droop) during controlled island separation and during island build-up post a blackout depending. Practically droop may be kept from 1 to 2 %.

* Step load additions at the distribution side should be strictly in consultation with black start unit’s frequency response during isolated running mode and may be limited to 2 to 3% of the machine rating as ramping capabilities during speed control mode may be limited in comparison to normal power mode. By doing so the underfrequency tripping of the units may be avoided.

cigre logo <page_number>74</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* During black start conditions both the bus voltages and frequency varies over a wider range compared to those during integrated grid operation. It was found out that in specific part of the island where load locations are staggered and there are local points where large corridors of EHV lines generate reactive power with no loads in the vicinity, then large load pickup or unit tripping in remote area can lower the frequency momentarily despite high voltage in that area. So, bypassing of under frequency relay (UFR) for generators or ADMS in load points should be avoided in those areas.

* To increase the possibility of units remaining connected during sudden load loss or line disconnection during build-up of the island, over-frequency settings may be delayed in comparison to usual operation, limited by turbine safety considerations on high speed.

* During controlled separation the opening of the last breaker which practically separates the substation should be attempted at zero power flow or at an instant when the power flow is from the island to the main grid i.e., when the island generation is slightly higher than its load.

* Having auto-synchronisation facility in substations helps in smooth integration of island with the grid.

* Noting that a power station generally includes more than one unit, at least one unit is taken as standby along with the operating unit in the same bus so that in event of any unforeseen issues in the operating unit, black start operation can proceed with the other unit.

* While black starting Francis turbines, which have a forbidden zone due to cavitation issues, close coordination between the generator and distribution personnel is necessary for quick load additions during the forbidden zone of operation.

## 4.2.4 Black start tests using a BESS for wind farm energisation

The aim of RINGO project [B42] was to provide new network services and to increase knowledge of future functionalities. It consists of three BESSs in three different areas of the RTE network selected based on several criteria (voltage regulation, environment, administrative criterion, acceptability criterion, etc.).

The black-start capability of the grid-forming BESS was assessed in one of the BESS installations. The BESS installed at Jalancourt substation was selected for this purpose. The 12 MW/24 MWH BESS connecting onto the 63 kV network through a radial connection was used in grid-forming mode. The black-start test consisted of a radial connection, of BESS station in grid-forming mode (owned by RTE) with a wind park (owned by the developer CNR) via the grid of the DSO (owned by Enedis). All relevant parties including the RTE, Enedis, CNR, Nidec and Vestas were involved in the conduct of the tests.

At the time of writing this TB, such a black-start test involving multi-stakeholders is possibly the world first successful onsite demonstration using grid-forming BESS. Thorough organisation was the key to avoid any onsite issues with coordination groups among the four main parties (Nidec/RTE/Enedis/CNR) put in place by RTE. One group focussed on preparing the onsite tests and the other for the dynamic simulation studies.

* The focus of onsite test coordination group was to develop test procedures (test purposes, prerequisites and procedures), to decide the optimal period of time to perform onsite tests and to clearly define the responsibility of each party involved.

* The main scope of dynamic studies Working Group was to perform dynamic EMT simulation studies and to confirm the results by all parties. To ensure good accuracy, manufacturer’s black-boxed models of the BESS and wind farm were used in addition to all required network data such as cables, transformers, and surge arresters relevant for this type of analysis.

The onsite tests consisted of three sequences as highlighted in the circuit diagram shown in Figure 4-14:

* TEST 1: BESS Energising HV passive elements that connects BESS substation to the wind farm by gradual voltage ramp-up. This includes:

    - transformer TRY311 (17 MVA, 63/20kV) at the Jalancourt substation, underground cable (200 m) between Jalancourt/Vingeanne substations, busbar 63 kV and transformer TRY311 (36 MVA, 63/20 kV) at La VINGEANNE substation.

    - 14.6 km cable between Vingeanne substation to the wind farm.

CIGRE logo <page_number>75</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* TEST 2: Coupling of the 14.6 km cable to the wind farm. This is done by first supplying the auxiliary systems of the wind farm. Thereafter five wind turbines within the wind farm were energised one at a time and charge the BESS for several hours.

* TEST 3: Coupling of the separated network, previously created, to the main RTE grid. This consists of closing the AC breaker (BRK ZFONT), using a synchro-phasor, to the overall RTE network and.

Circuit diagram of the Ringo Black-start test showing BESS, Jalancourt (RTE), Vingeanne (Enedis), and wind farm connections with test points 1A, 1B, 2, and 3.

Figure 4-14 – Circuit diagram of the Ringo Black-start test

To prepare for each of the above tests, EMT dynamic studies were performed for the following reasons.

* To investigate the impact on the protection systems.

* To ensure the stable performance of the BESS in grid-forming mode and the five WTGs in grid-following mode, and the overall restored system.

* To investigate a risk of equipment damage caused by transient stress events.

An overview of the dynamic study process is shown in Figure 4-15. An iterative process between the RTE and Nidec was applied to address interoperability issues and to tune BESS control system. This was primarily driven by restrictions in the exchange of detailed EMT models of the BESS and wind farm which could only be provided to RTE.

```mermaid
graph LR
    A[EMT dataprovisionNidecVestasEnedisCNR] --> B[Modeldevelopmentand preliminarysimulationRte]
    B --> C[Run EMTsimulations andperform resultanalysisRte]
    C --> D[Final report by RTEand approval by allpartiesRte EnedisNidec CNR]
    C --> E[Perform C&Pupdates/correctionsand specificationcompliance testsNidec]
    E --> B
    D --> F[Feedback from allinvolved partiesEnedis CNR]
    F --> E
```

Figure 4-15- Flow chart of dynamic studies for the RINGO black-start test

The EMT studies covered several transient phenomena conducted and verified before the onsite tests. These studies took around 4-5 months and 5 iterations and provided valuable information to ensure successful conduct of the tests and to improve the control system to meet the required performance.

Onsite tests were performed successfully and the energisation of the island comprising the BESS and the wind farm was tested for 2 hours. Onsite measurement of BESS for TEST3 is presented in Figure 4-16. It shows islanding operation of the BESS and wind farm, followed by synchronisation to the main grid, switching to the PQ mode and lastly BESS active/reactive power reduction.

cigre logo

<page_number>76</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Time</th>
        <th>P (kWp)</th>
        <th>Q (kVArp)</th>
        <th>V (V)</th>
        <th>Freq (Hz)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>14:31:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:32:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:33:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:34:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:35:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:36:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:37:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:38:00</td>
        <td>0</td>
        <td>-500</td>
        <td>64750</td>
        <td>50.000</td>
    </tr>
    <tr>
        <td>14:39:00</td>
        <td>1500</td>
        <td>-1000</td>
        <td>65250</td>
        <td>50.050</td>
    </tr>
    <tr>
        <td>14:40:00</td>
        <td>1500</td>
        <td>-1000</td>
        <td>65250</td>
        <td>50.050</td>
    </tr>
    <tr>
        <td>14:41:00</td>
        <td>1500</td>
        <td>-1000</td>
        <td>65250</td>
        <td>50.050</td>
    </tr>
    <tr>
        <td>14:42:00</td>
        <td>1500</td>
        <td>-1000</td>
        <td>65250</td>
        <td>50.050</td>
    </tr>
    <tr>
        <td>14:43:00</td>
        <td>0</td>
        <td>-2000</td>
        <td>65250</td>
        <td>50.050</td>
    </tr>
    <tr>
        <td>14:44:00</td>
        <td>0</td>
        <td>-2000</td>
        <td>65250</td>
        <td>50.050</td>
    </tr>
    <tr>
        <td>14:45:00</td>
        <td>0</td>
        <td>-2000</td>
        <td>65250</td>
        <td>50.050</td>
    </tr>
  </tbody>
</table>

Figure 4-16- Onsite measurements of BESS for TEST2 and TEST3

### 4.2.5 Black start tests using a wind farm in Scotland

The 69 MW Dersalloch wind farm in Scotland was used to tests black start capability of the 23, 3 MW direct drive full converter turbines. For the test, four individual turbine converters were equipped with a grid-forming algorithm and external 125 kVA diesel genset were used to provide supply to their auxiliary supplies for the turbines to self-start. The remaining turbines were run in grid-following mode.

A number of black start tests were carried out to prove capability to energise sections of the transmission network to 132 kV and 275 kV, that required a 90 MVA 33 kV/132 kV and a 240 MVA 132 kV/275 kV grid transformers to be energised. The tests firstly used a soft start process ramping voltages to allow for inrush effects, with smaller number of turbines energising the network. These tests were successful over several attempts, with careful selection of transformer tap and risk assessment and mitigation of impacts to protection (to account of reduce fault infeed during testing). Upon successful energisation of the island to 275 kV the remaining grid-following turbines were energised to assist with fault levels and protection coverage.

Given the success of the soft start ramp to energise the test network, a more traditional direct online (hard energisation) method was also tested to energise the same network. The direct online method also proved successful, showing that soft energisation may not be necessary when considering use of grid-forming converters [B45].

## 4.3 Restoration from distribution networks and microgrids

### 4.3.1 Wide-area distributed networks

#### 4.3.1.1 Distribution island - technical considerations

The following is an overview of technical issues associated with establishing a distribution power island that pertain in addition to those commonly experienced during transmission system restoration.

#### 4.3.1.1.1 Voltage control in the power island

The voltage on a distribution network is normally controlled by the automatic tap changing of the grid transformers supplying the distribution network. For a distribution power island, these transformers may be out of service and, even if they are in service (i.e., back energised), operation of their tap changers may have little or no effect on the distribution network voltage. It follows that there will be no monitoring or automatic control of the distribution voltage at the grid substation in a power island.

For a power island, the distribution voltage will initially be controlled by the excitation of the black start DER. That is, the generator will adjust power output to maintain the system voltage at its terminals. The corresponding distribution voltage will then be dependent upon the tap position of the generator transformer.

The operational challenge is to monitor and maintain the distribution voltage within acceptable limits at all locations on the distribution network, given the varying generation/demand scenarios, and that voltage transformers for measuring the distribution voltage will typically only be located at the generation sites. Potential solutions include:

cigre logo <page_number>77</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Selecting the anchor DER voltage set points, voltage regulators, and transformer tap positions, such that the distribution voltage remains within limits on all the network locations for all generation/demand scenarios without any corrective action required (if feasible).

* Switch in/out reactive compensation if available.

* Change the voltage set point of the anchor DER(s), or generator transformer tap position, to change the distribution voltage.

* Command additional DER to generate/absorb Mvar or have them on automatic voltage control (where more than one DER is controlling the voltage, a droop [slope] control should be utilised to avoid ‘hunting’).

## 4.3.1.1.2 High variability of load and generation

A stable power system requires the generation and demand (including losses) to be balanced. For a small power island, there will not be the same diversity of demand as a large power system, and the loss of a single feeder can result in a large load change and a significant generation and demand imbalance. In addition, there will not be the same amount of dispatchable generation which may be called upon if required. As the share of intermittent generation on the power island is increased, this introduces yet another variable in keeping the generation and load balanced.

## 4.3.1.1.3 Oscillations

Oscillations of power, voltage, and frequency can occur on a small distribution network where power flows, voltage magnitudes, and frequency are more closely coupled (due to the relatively small impedances of the circuits in the network). In addition, poor coordination between different frequency controllers and power sharing between multiple DER could result in small frequency perturbations, which could lead to large frequency oscillations. Fast voltage and frequency responses may be required to damp such oscillations and maintain stable operation of the power island system.

## 4.3.1.1.4 Block load pickup capability

Distribution connected anchor generators will typically have an active power range between 20 MW and 50 MW and a BLPU capability of between 2 MW and 12.5 MW. In UK’s context, the smallest load which can be practically connected during system restoration is an individual 11 kV feeder at a primary (33/11 kV) substation. These typically have a maximum demand between 0.5 MW to 6 MW and, for black start purposes, up to 200 per cent of these values should be assumed allowing for a lack of diversity when the load is switched on after a sustained outage, i.e., CLPU.

As a result of the BLPU limitations, anchor generation may only be able to pick up individual lightly loaded feeders, or at most several lower voltage feeders, e.g., 11 kV, simultaneously. Thus, to facilitate the restoration of all demand blocks at a primary substation, or larger blocks of demand to minimise restoration times, it is likely that multiple DERs will require to be coordinated to enhance the BLPU capability within a power island.

## 4.3.1.1.5 Transformer energisation

One of the major challenges with building a distribution power island is the energisation of main grid transformers whose MVA rating could be many times that of the anchor generator rating. A progressive (soft ramp) transformer energisation will have a positive effect on anchor generator capabilities for a successful energisation.

This MVA difference could cause transformer energisation voltage dips far worse than that typically experienced when adopting transmission system restoration. The magnitude of this voltage dip depends on the configuration of the network. For example, as the electrical distance between the anchor generator and the transformer being energised increases, the voltage at the generator terminals will tend to have a smaller drop (i.e., voltage will remain closer to nominal through the event). In some cases, the voltage dip could be significant enough (e.g., more than 20 per cent) to cause under-voltage tripping of the generator.

## 4.3.1.1.6 Circuit energisation

The energisation of distribution and transmission circuits produces reactive power charging that needs to be absorbed by devices such as synchronous machines, reactors or dynamic reactive power support devices. The potential for significant deployment of cables in distribution network, typically smaller sizes of DER generators and their lower reactive power capability compared to transmission connected generators, and lack of reactive power control devices in distribution networks could

cigre logo

<page_number>78</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

exacerbate challenges associated with circuit energisation in the distribution network compared to those experienced in the transmission network.

### 4.3.1.1.7 Issues register

Table 4-2 summarises the technical issues that have been identified in relation to distribution power island operation.

Table 4-2: Issues register – Distribution island technical considerations

<table>
  <thead>
    <tr>
        <th>Technical Issue</th>
        <th>Detailed description</th>
        <th>Possible solutions</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>A distribution power island will have a low fault level relative to normal operation</td>
        <td>Existing protection may not be able to detect faults or operate quickly enough.<br/>Voltage disturbances will be greater causing unwanted protection operations</td>
        <td>Revised protection settings may be required. Older relays may need to be replaced by newer technology with a second group of settings which can be changed remotely by SCADA.</td>
    </tr>
    <tr>
        <td>Power island voltage control</td>
        <td>Existing systems may not be able to monitor or control MV system operating voltage in a power island</td>
        <td>The anchor generator voltage output can be set to provide an acceptable voltage profile for all loading scenarios that is supported by the DER providing reactive power support coordinated by the power island controller.</td>
    </tr>
    <tr>
        <td>High variability of load and generation</td>
        <td>High variability of load and generation makes it hard to maintain a stable system frequency</td>
        <td>Power island controller could be used to balance generation and demand. Wind and solar generation could be curtailed for example.</td>
    </tr>
    <tr>
        <td>System oscillations</td>
        <td>Power, voltage and frequency oscillations can occur on a weak and closely coupled power island</td>
        <td>EMT simulations with actual plant controller models for the anchor generator and other DER need to be carried out to assess the risk. Could be mitigated through the tuning of controllers.</td>
    </tr>
    <tr>
        <td>Inadequate block load capability to restore demand</td>
        <td>Synchronous generators can restore block load between 10-25% of rated MW capacity, which may not be enough to pick up the demand from large primary substations.</td>
        <td>Primary substation load may need to be split, and individual circuits, or small groups of circuits energised to prevent the anchor generators' block load pickup capability being exceeded.</td>
    </tr>
    <tr>
        <td>Transformer energisation</td>
        <td>High inrush current could result in voltage dips at the anchor generator terminals that could cause tripping.</td>
        <td>Soft start approach to demagnetise the transformer and limit the inrush current, and/or implement point on wave switching to reduce the inrush current.</td>
    </tr>
    <tr>
        <td>Circuit energisation</td>
        <td>Charging power of HV circuits could exceed the reactive power capability of the anchor generators.<br/>High temporary over voltages could result from energising long circuits.</td>
        <td>Other DER can provide the reactive power to absorb the charging power.<br/>Circuits could be energised at a reduced voltage e.g., 0.7 pu to limit the temporary over voltages.</td>
    </tr>
  </tbody>
</table>

Cigre logo

<page_number>79</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 4.3.1.2 Distribution island – Operational considerations and automation

### 4.3.1.2.1 Background

Given the technical and operational challenges associated with establishing, growing, maintaining and restoring a distribution power island, and the limited human resources which may be available at the time of a black start (a DSO control room may have as little as two engineers on shift during the night), it is likely that some level of automation will be required for the process to be viable.

The application of automation can be applied in the form of a microgrid control system. Such systems are currently used for coordinating and controlling the power balance, demand side response, and economic dispatch of resources in typically a single customer site and at lower voltages than 33 kV. The control architecture of a microgrid system can either be decentralised (each DER self-regulates based on local measurements), centralised (a central controller makes all the decisions), or hierarchical (a combination of centralised and decentralised). It is possible to have multiple distributed controllers that each communicate with microgrid assets and act in concert to increase resiliency through redundancy. There can also be ‘tertiary control’ where the operation of multiple microgrids interacting with each other is coordinated.

## 4.3.1.2.2 Power island initiation

### 4.3.1.2.2.1 Issue statement

To establish a distribution power island, several initial actions will be required, including:

* Send out black start signals to DER.

* The DER will need to know the difference between a normal grid outage and an outage where a black start is required. Based on this, changes may be required at the plant (e.g., change generator control modes).

* Open/Close DSO circuit breakers/confirm the status of circuit breakers or circuits.

* Demarcation of the power island will be required in terms of the substation and feeders to be included and the initial state of the circuit breakers. This may include bringing on some network initially with the anchor power source depending on the energisation strategy employed.

* Change network protection settings/switch protections out of service.

* Due to the low fault current availability, it is likely that alternative protection settings will be required at strategic locations, and some protections switched out of service to avoid operating in a more dynamic system (e.g., under frequency load shedding).

### 4.3.1.2.2.2 Microgrid controller application

On receipt of a single black start signal, a microgrid controller could initiate all the control signals required to set up the power island and confirm to the relevant control person(s) when all actions were complete or highlight any issues that would inhibit restoration.

## 4.3.1.2.3 Anchor generator start-up

### 4.3.1.2.3.1 Issue statement

The next stage is to start-up the anchor generator. This may be started by power station personnel (on 24/7 manned sites or by personnel sent to site), or via signaling from remote control rooms. Synchronous generators typically prefer, or require, a minimum load to be available within the first few minutes of starting (this can be up to approximately 50% of their rating). This is dependent upon the design and limitations of their prime mover.

For distribution power islands, providing the initial minimum generator demand would be an issue given that the load on any particular feeder will not be known accurately and that the minimum load required is likely to exceed the block load capability of the generator (see Section 4.3.1.2.4).

One potential solution is to install a load bank (or utilise a battery if it is available) which would provide the necessary load for the generator to start, and in incremental steps within the block load capability of the generator.

cigre logo

<page_number>80</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

### 4.3.1.2.3.2 Microgrid controller application

The microgrid controller could send the required ‘generator ready to start’ signals to the anchor DER, whether to start an automatic or manual process. As the generator is starting, the microgrid controller could provide the interface between the generator and load bank to ensure that the required load is provided at the right time.

## 4.3.1.2.4 Block load capability

### 4.3.1.2.4.1 Issue statement

The next stage in the process is for the anchor generator to pick up some customer demand. It is likely that the minimum demand that can be connected at any one time will be that of a primary substation, to ensure that the number of switching operations, and associated time, is not excessive. This would result in demand blocks of several MWs up to ~20 MW.

Given the low inertia of a DER, it is likely that the demand associated with a primary substation will be out with its block load capability. This may be as low as 5-10% of its rating.

### 4.3.1.2.4.2 Microgrid controller application

A microgrid controller could enhance the block load capability of a DER by sending a signal to switch out the anticipated load at the DER load bank, at the same time as energising a primary substation. These operations would have to occur in a tightly synchronised fashion. As a result, the anchor generator would only be required to pick up the difference in active power which may be within its block load capability. If it is not, the microgrid could monitor the change in the output of the anchor DER, and operate the load bank further to make the output active power change of the anchor generator within its block load capability.

## 4.3.1.2.5 Maintaining a stable power island - frequency

### 4.3.1.2.5.1 Issue statement

With the anchor generator connected to demand, the challenge is now to keep the frequency within the acceptable limits given the changing nature of demand and of generation (if intermittent DER is included), and following system disturbances (e.g., a fault outage of a load feeder). At least one synchronous generator or grid-forming inverter is required to provide the frequency control, but its active power capability and inertia may be insufficient to maintain the system frequency resulting in the generator tripping and collapse of the power island.

### 4.3.1.2.5.2 Microgrid controller application

A microgrid controller could be used to ‘preserve’ the power island and ‘protect’ the anchor generator.

For example, as the load increases, frequency starts to drop, the output of the anchor generator exceeds a given threshold (e.g., 90% of its rating). To avoid collapse of the power island the microgrid could act to ‘protect’ the anchor generator. For example, it could ensure any load banks are fully switched out, signal additional DER to provide more active power if available, and as a last resort shed the required amount of load.

If the frequency goes high, and/or the anchor generator is in danger of going below its minimum stable demand, the microgrid controller can take action such as switching in the load bank, connecting additional demand or reducing the output from any additional DER.

## 4.3.1.2.6 Maintaining a stable power island – voltage

### 4.3.1.2.6.1 Issue statement

For a distribution connected power island there may be no automatic way of monitoring or directly controlling the MV voltage, e.g., 33 kV (see Section 4.3.1.1.1).

The operational challenge will be to monitor and maintain the MV voltage within acceptable limits, given the varying generation and demand scenarios.

### 4.3.1.2.6.2 Microgrid controller application

The microgrid controller could be used to monitor the MV voltage at strategic locations (ideally where there are existing voltage transformers) and take corrective action if the voltage goes outside pre-set limits. For example, the microgrid controller could send a signal to the anchor DER to change its voltage set point, signal the anchor DER to change its transformer tap position, switch in/out reactive compensation, switch in/out demand/load banks or send a signal to additional DER to change their operating power factor.

cigre logo <page_number>81</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 4.3.1.2.7 Synchronising the distribution power island to the wider network

### 4.3.1.2.7.1 Issue statement

The distribution power island would be designed to be synchronised to the wider network once the main interconnected transmission network has been restored. The synchronising point could be either at a distribution or transmission voltage level using check synchronising relays.

The conditions will have to be defined when to exit the islanded system operational mode. That is, the power island may have been re-synchronised, but the wider network may still be a weak one such that some black start or islanding functionality is still required on the power island. At a suitable time, it will be required to restore all controls and protection settings etc. back to normal operation.

### 4.3.1.2.7.2 Microgrid controller application

The microgrid controller could be used to signal the DER when the power system has returned to normal and the need to operate resources in islanded mode or black start mode of operation is officially over. At an appropriate time, the microgrid controller could simultaneously reset all DER, network settings, and controls.

## 4.3.1.2.8 Conclusions for the distribution island operational considerations and automation

Throughout the various stages of establishing, growing, maintaining and reconnecting a power island, there will be a balance between automation and human intervention required to make the process viable in terms of timescales and available resources, but also in operating a safe and secure network.

Table 4-3 shows the technical issues that have been identified in relation to distribution power island operational challenges and automation.

Table 4-3: Issues register - distribution island - Operational considerations and automation

<table>
  <thead>
    <tr>
        <th>Operational Issue</th>
        <th>Detailed description</th>
        <th>Possible solutions</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Manual control of distribution power islands may not be viable</td>
        <td>Lack of human resources (Control room engineers) to establish and maintain distribution power islands and associated restoration times with only manual intervention</td>
        <td>Consider microgrid controller with the required functionality and architecture to provide the level of automation required</td>
    </tr>
    <tr>
        <td>Inadequate block load capability to restore demand</td>
        <td>Synchronous generators can restore block load between 10-25% of rated MW capacity, which may not be enough to pick up the demand from large primary substations.</td>
        <td>Primary substation load may need to be split, and individual circuits, or small groups of circuits energised to prevent the anchor generator’s block load pickup capability being exceeded.</td>
    </tr>
  </tbody>
</table>

## 4.3.2 Microgrids

### 4.3.2.1 Principles

A Microgrid is a group of interconnected loads and DER with clearly defined electrical boundaries that acts as a single controllable entity with respect to the grid and can connect and disconnect from the grid to enable it to operate in both grid-connected or island modes, as defined in [B24]. The capability for a microgrid to operate disconnected from the grid, or islanded, can support system restoration.

Microgrids can support system restoration in several capacities: islanding system loads and re-synchronising when the nearby system is restored; expanding the microgrid island to include additional nearby system loads; reducing CLPU when restoring loads. Many of the technical considerations identified in 4.3.1.2 also apply to microgrid design and operation.

### 4.3.2.2 Examples

#### 4.3.2.2.1 Washington State University campus microgrid

##### 4.3.2.2.1.1 Background

A field test was conducted in October 2016 at Washington State University (WSU), Pullman, WA, in collaboration with Pacific Northwest National Laboratory (PNNL) and several utility and manufacturer partners in a project sponsored by the U.S. Department of Energy (DOE). Through the field test, it is

cigre logo <page_number>82</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

validated that microgrids can be utilised to serve the campus critical load as a resiliency resource during a blackout. Technical issues concerning parallel operation and control of generating units are identified. it is shown that distribution system resiliency is enhanced by the WSU microgrid. Technical issues encountered in the field test are addressed by modelling and simulation based on the microgrid and control system models.

## 4.3.2.2.1.2 Field tests

Figure 4-17 is the one-line diagram of the WSU microgrid connected to the utility distribution and transmission system. For the field test, two campus synchronous DER, G2 and G3, are used to form a microgrid. A planned outage was performed by opening the substation breaker to create an outage condition. The plan is to pick up the critical WSU campus load by G2 and G3. Then, cranking power is provided to non-blackstart units (not shown in the figure) that are assumed to be connected on the transmission system on the 115 kV side of the substation transformer.

One-line diagram of the WSU microgrid field test setup showing connections between the transmission system, South Pullman substation, and WSU campus loads with natural gas (G2) and diesel (G3) generators.

Figure 4-17 Field test campus microgrid

## 4.3.2.2.1.3 Load pickup event

In this event, the microgrid resiliency was enhanced by using DER to pick up WSU campus loads. Although unbalanced and non-sinusoidal inrush current was observed, the loads were picked up and served successfully. The results of this event validate that it is feasible to pick up loads by G3 during an outage.

System resiliency is quantified by the total MWh capability to serve critical load over the system restoration horizon (in hours) without the support of utility system. It is assumed that the disturbance and situation awareness take around 30 minutes and 5-year average System Average Interruption Duration Index (SAIDI) is approximately 142 minutes in 2016. The resiliency enhancement is estimated to be 2.3 MWh with the restored 1.23 MW of critical load for a duration of 112 minutes.

## 4.3.2.2.1.4 Coordinated control

### i) Coordinated generator voltage settings

To reconstruct the tripping event, a WSU-like system model was developed. The simulation results show the tripping of G2 takes place at 46.6 seconds with around 736 kvar reactive power consumption. With the coordinated G2 and G3 voltage settings, the circulating reactive power is suppressed and G2 is paralleled successfully. The circulating reactive power between two generators is greatly reduced and the two units operate in parallel smoothly.

### ii) Regulation and power dispatch

Although, by simulation, the paralleling operation is successful, the power dispatch is observed to be uneven. It can degrade the dynamic performance if a unit hits its upper operating limit without remaining capacity to respond to transient events.

The issues found in the field test are extended to microgrid operation. To operate and stabilise a microgrid, two control objectives must be met:

* Regulation: the microgrid controller must control the frequency and voltage at a specific node for re-synchronisation.

* Power dispatch: considering the maximum remaining capacities for restoration and dynamic response, DG power outputs are set to be proportional to their capacities.

cigre logo

<page_number>83</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

To address the two critical issues, a control method combining feedback (regulation) and droop (power dispatch) control is developed and applied to the WSU-like system.

A scenario of planned operation is simulated.

* Start G2 and G3. G3 is connected to the system at 0 second.

* Pick up WSU critical loads by G3 at 200 seconds.

* Parallel G2 to the system at 400 seconds.

* Close EB-M to energise transformer T-B and distribution system at 600 seconds.

* Pick up loads at SPU-BUS (representing cranking power requirement of non-blackstart units on transmission side) at 800 seconds.

Figure 4-18 shows the frequency responses, respectively, at G2, G3, and EB-M (PCC of WSU microgrid). Before 400 seconds, only G3 serves power to the campus critical load. As an incoming unit, G2’s operating frequency is set to be slightly higher than the system frequency, 1.01 pu. After 400 seconds, G2 is paralleled into the system and applies the coordinated control. The PCC frequency is maintained at 1 pu. With the capability to control frequencies, the paralleling is smooth and system frequency is maintained within the desired range.

Figure 4-19 shows the real power output, respectively, at G2, G3 and EB-M (PCC of WSU microgrid). Before 400 seconds, only G3 delivers power to the system. After 400 seconds, G2 also contributes power; the power outputs at G2 and G3 are set to be proportional to their capacities by the dispatch rule. Before 600 seconds, EB-M is open, and no power is flowing from WSU microgrid to the utility system. When EB-M is closed at 600 seconds, power is delivered from the microgrid to energise transformer T-B. Later, power is delivered to the non-blackstart unit on the transmission side at 800 seconds. The non-blackstart unit is represented as a load in the simulation.

<table>
  <thead>
    <tr>
        <th>Time (seconds)</th>
        <th>G3 Frequency (pu)</th>
        <th>G2 Frequency (pu)</th>
        <th>PCC Frequency (pu)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>1.00</td>
        <td>1.01</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>100</td>
        <td>1.00</td>
        <td>1.01</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>200</td>
        <td>1.00</td>
        <td>1.01</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>300</td>
        <td>1.00</td>
        <td>1.01</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>400</td>
        <td>1.00</td>
        <td>1.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>500</td>
        <td>1.00</td>
        <td>1.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>600</td>
        <td>1.00</td>
        <td>1.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>700</td>
        <td>1.00</td>
        <td>1.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>800</td>
        <td>1.00</td>
        <td>1.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>900</td>
        <td>1.00</td>
        <td>1.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>1000</td>
        <td>1.00</td>
        <td>1.00</td>
        <td>1.00</td>
    </tr>
  </tbody>
</table>

cigre logo <page_number>84</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Figure 4-18 Frequency responses of planned scenario

<table>
  <thead>
    <tr>
        <th>Time (seconds)</th>
        <th>G3 real power (kW)</th>
        <th>G2 real power (kW)</th>
        <th>PCC real power (kW)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>100</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>200</td>
        <td>150</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>300</td>
        <td>150</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>400</td>
        <td>100</td>
        <td>100</td>
        <td>0</td>
    </tr>
    <tr>
        <td>500</td>
        <td>100</td>
        <td>100</td>
        <td>0</td>
    </tr>
    <tr>
        <td>600</td>
        <td>100</td>
        <td>100</td>
        <td>0</td>
    </tr>
    <tr>
        <td>700</td>
        <td>100</td>
        <td>100</td>
        <td>0</td>
    </tr>
    <tr>
        <td>800</td>
        <td>400</td>
        <td>250</td>
        <td>650</td>
    </tr>
    <tr>
        <td>900</td>
        <td>400</td>
        <td>250</td>
        <td>650</td>
    </tr>
    <tr>
        <td>1000</td>
        <td>400</td>
        <td>250</td>
        <td>650</td>
    </tr>
  </tbody>
</table>

Figure 4-19 Real power responses of planned scenario

## 4.3.2.2.2 Battery/diesel grid-connected microgrids in an Australian distribution network

AusNet Energy Storage project deployed in early 2014, has provided flexibility to the power distributer to supply an industrial area at the end of a long 22 kV radial feeder with further reliability and resilience. In 2013 AusNet Services, a distribution network owner based in Victoria, Australia (as well Victoria's only transmission network owner), began investigating battery technology as the basis for Grid Energy Storage Systems (GESS) as shown in Figure 4-20. They chose to trial the technology to manage peak demand with the potential to defer investment in network upgrades. The requirement was to deliver a GESS with 1 MVA grid-forming battery storage, and a 1 MVA back up diesel generator. The trial outcomes demonstrated that by embedding a generation source close to the load, peak load has been reduced, which has enabled AusNet Services to postpone network upgrades needed to support increased loads.

Photograph of AusNet GESS installation in Melbourne showing several containerized units with ABB branding

Figure 4-20 AusNet GESS installed in Melbourne

The GESS was developed using a VSG technology. The islanding capabilities of the GESS were used to improve system supply and stability in the case of wider network faults. It has already responded seamlessly to unplanned outages, providing uninterrupted supply to customers at the downstream feeder. In the event of a fault the GESS would island the downstream feeder, creating an islanded microgrid which the GESS would supply until its energy reserves are depleted or the fault is cleared. When the fault is cleared and the upstream system is restored, the GESS would reconnect to the grid, transfer the supply back to network, and begin recharging the batteries. The batteries are recharged on a schedule, programmed to charge based on the time of day.

When transitioning from grid connected mode to island mode, as seen in Figure 4-21, the GESS increases its power output so that the power flow across the upstream breaker is zero and the GESS is entirely supplying the downstream feeder load. Figure 4-21 shows the BESS taking on the entire downstream load (the supply of the GESS auxiliary power accounts for the ~30 kW difference

cigre logo <page_number>85</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

between Ps1PAct and Fed1PAct and between Net1PAct and Fed1PAct). When the power flow across the upstream breaker is sufficiently low, the upstream breaker is opened and the BESS solely supplies the microgrid loads. The generator is then started. The BESS and generator passively load share the downstream feeder load before a safe system shutdown is performed. When initialising or energising the microgrid, the grid-forming BESS starts first to provide a system reference for the generator to synchronise to. When this is completed, the downstream feeder breaker is closed and the GESS supplies the downstream feeder before another safe system shutdown is performed. Finally, Figure 4-21 shows the downstream network being reconnected to the upstream feeder.

<table>
  <thead>
    <tr>
        <th>Time</th>
        <th>Net1PAct (kW)</th>
        <th>Fed1PAct (kW)</th>
        <th>Gen1PAct (kW)</th>
        <th>Ps1PAct (kW)</th>
        <th>Fed1ProtRlyGrpAct</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>08:34:00</td>
        <td>250</td>
        <td>240</td>
        <td>0</td>
        <td>10</td>
        <td>1</td>
    </tr>
    <tr>
        <td>08:39:00</td>
        <td>120</td>
        <td>120</td>
        <td>0</td>
        <td>0</td>
        <td>1</td>
    </tr>
    <tr>
        <td>08:44:00</td>
        <td>10</td>
        <td>10</td>
        <td>0</td>
        <td>0</td>
        <td>1</td>
    </tr>
    <tr>
        <td>08:49:00</td>
        <td>220</td>
        <td>220</td>
        <td>120</td>
        <td>100</td>
        <td>2</td>
    </tr>
    <tr>
        <td>08:54:00</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>1</td>
    </tr>
    <tr>
        <td>08:59:00</td>
        <td>260</td>
        <td>260</td>
        <td>0</td>
        <td>0</td>
        <td>1</td>
    </tr>
  </tbody>
</table>

Figure 4-21 GESS Island Mode Operation. Upstream feeder power (Net1PAct), downstream feeder power (Fed1PAct), generator power (Gen1PAct), BESS power (Ps1PAct) and power system protection group (Fed1ProtRlyGrPAct) during transition from grid connection to islanded microgrid, microgrid system shutdown, microgrid initialisation and reconnection to the network

# 4.4 Physical testing of black start capability with cranking path from distribution network

## 4.4.1 Differences when restarting from the distribution network

The key differences in the formation of testing and assurance strategies for restoration based on DER will be both in the numbers of parties and in the separation of services. Currently many systems utilise single large power stations to provide black start and often these single large generators can provide all the necessary services. These services may include MW, Mvar, voltage control and frequency control. Using a DER as a black starter, the challenge is that not all providers will be able to provide all services. The impact of testing will be that rather than rely on often witnessed large tests there may be many smaller tests and so the practicality of witnessing or even preforming exhaustive tests will be challenging. This may lead to a more statistically based approach or demonstration of functions of individual services rather than absolute testing of each and every element. Many more parties involved

With a DER restoration strategy multiple DER will be required to achieve a capability equivalent to a single large service provider. This means that each part of network to be restored may involve multiple DER parties, or there may be many more individual restoration plans based around smaller individual restoration islands. Existing methods involving detailed assurance plans and witness tests on all providers, all coordinated and led by transmission system operator, would require huge resources. As with other forms of audit and quality assurance, there is still expectation of some independence from the providers themselves if a consistent level of assurance is expected.

cigre logo <page_number>86</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Large scale testing of multiple distribution power islands will prove disruptive and require large numbers of outages often at a voltage level where single circuit security risk occurs. To disrupt supplies or even reduce security on a large scale may be considered but this is unlikely to be accepted by the regulator, government and other stakeholders as an acceptable solution.

## 4.4.1.1 Greater role for DSOs

The DSOs will have a larger role to play, going beyond existing involvement in assurance activities and desktop exercises. The current approach to testing normally involves SOs, the black start provider and the relevant ISO (if applicable) (although some tests do involve more than one generator). Demand customers, and the DSO networks they are connected to, are normally protected from any black start testing. With a DER-based approach the DSO will be involved in hosting and participating in tests. This has various implications for resources and the approach to testing.

## 4.4.1.2 Greater diversity in the types of resource

The existing approach to blackstart mainly involves large coal or gas fired power stations, pumped storage hydro, or (more recently) large HVDC links. For a DER-based approach there may be much greater diversity in the types of generators involved. Where there is a resource type that has not provided restoration services previously novel approaches may be required or a technical limitation could arise warranting special consideration.

Synchronous DER are the most similar to the majority of "traditional" Black start service provider in that they are generally of rotating shaft type machines driven by turbines. Their testing requirements will be of a similar nature though it is recognised specific technical issues may have to be resolved prior to test procedures and test programme being embarked upon. These include any special earthing arrangements due to their position in the network, any special loading requirements associated with running up at no/low load, any specific frequency control necessary, and any special protections required. Nevertheless, the testing procedures and regimes for these machines may well prove similar to those currently used.

Inverter-based DER will be subject to similar testing as synchronous DER, just as HVDC links must provide similar capabilities to large power stations. This includes both reactive power support and stabilising and balancing of generation and load.

## 4.4.1.3 Test multiple DER and the network together

Aside from the individual DER considerations the restoration from DER concept means that multiple DER and the network they are connected to, plus essential demand, must be used in combination to deliver an effective black start service to SOs. Testing therefore presents significant challenges in terms of integration of multiple resources with each other and the associated control and protection on the network, plus potential disruption to demand customers. A complete test of all these components may be necessary to demonstrate the full functionality of any DER-based restoration service and this represents a particular challenge for this approach.

Consistent with the security of supply standards and best-practice engineering design for a cost-effective solution, distribution networks are generally less able, when compared to the transmission system, to accommodate outages without some disruption to customers. Conducting a test of DER-based restoration is likely to have an impact beyond those customers directly involved in the test. This may impose additional costs. The potential impact on demand customers is a significant difference from the current approach to black start testing and the willingness of customers to accept this must be considered carefully.

## 4.4.1.4 More complex outages

Establishing a DER power island then progressing to energise a transmission line would require coordination of outages on the distribution network and the target transmission circuit. This will require careful outage coordination between SOs, potentially with multiple transmission and distribution network owners. However, securing outages is becoming increasingly difficult as the networks become more heavily utilised with greater use of constrain management and related methods.

For any enduring hybrid approach to blackstart involving traditional transmission-led and distributed restoration methods it is expected the old and new testing arrangements would run concurrently. Consideration will also be given to coordination of the two approaches where practical to demonstrate successful power system synchronising. The least disruptive method of achieving this may well be to plan the transmission circuit outage in coordination with the return to service of the distributed restoration outage.

cigre logo <page_number>87</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 4.4.1.5 New telecommunications and more sophisticated control systems

DER are often operated remotely and require site attendance to restart following any outage or shutdown, some requiring special intervention within given timescales. These limitations would apply equally for testing. Delivery of an effective black start service may require new telecommunications and control to be installed.

The testing of telecommunication systems and SCADA will need to be considered. Currently the restoration process relies on OPTEL, an operational telephony system may be used with dedicated fibres, which is highly resilient and supported for black start scenarios. OPTEL extends as far as transmission substations and to each individual DSO. It does not extend into the distribution network. With a DER-based approach any telecommunications, control and protection equipment will need to be tested to ensure black start readiness.

## 4.4.1.6 Testing options

There are several options and opportunities to mitigate the additional risks and costs associated with a DER-based approach.

### 4.4.1.6.1 Testing when commissioning and during outages

It is recognised that commissioning of new DER is an opportunistic time to demonstrate black start restoration preparedness, and this could exempt certain provider from initial rounds of black start testing if appropriate.

An approach to verifying capabilities based on an outage-led approach rather than a more intrusive testing-led approach could be investigated. This would need to be carefully considered by appropriate planning and coordination across DER, distribution and transmission network owners and operators but the underlying philosophy would be that whenever a suitable outage is planned for business-as-usual activities, the opportunity is taken, within agreed bounds, to demonstrate black start functionality.

### 4.4.1.6.2 Trip to island mode

The black start from DER concept includes the establishment of power islands at distribution level, similar in functionality to the microgrid concept that has been demonstrated in numerous projects around the world, examples of which were presented earlier in this Chapter. One feature of many microgrids is the ability to transition seamlessly from grid-connected to island mode and back again. Many industrial facilities and some power stations have the capability to "trip to house load", which means that they can continue operating if they lose their grid connection. Part of the testing strategy for a DER-based approach could be to deliberately create distribution level power islands to demonstrate stable operation before returning to full grid connection, without any adverse impact on customers. This might be referred to as "trip to island mode" and be tested on a routine basis. The frequency of any routine testing of this feature will depend on many variables. Consideration will be given to whether the generation is supplying discrete demand, whether the same technology has been tested elsewhere on the network and other features that may yet come to light such as control and protection arrangements around this feature.

### 4.4.1.6.3 Statistical approach across all DSOs

Given the potentially large numbers of DER engaged to provide black start services it may be useful to consider a statistical approach to testing. This would mean testing being done only on samples of the DER fleet rather than all of them. A more probabilistic approach may well complement any future black start standard. If a similar approach to restoration is being applied across the whole country, it may be reasonable to only require a sample size of actual operational testing to demonstrate assurance. If a statistical approach is agreed, then a reasonable and workable level of assurance in terms of sample size and frequency will be needed. This sample size and frequency of testing does not, however, need to be fixed and provision should be made to allow for variations depending on DER type, organisational processes and previous results of success / failure rates, as well as any new solution requirements that may come to light.

This data would then be recorded across all distribution networks and trends / issues identified, which would then feedback into future test requirements and dictate frequency requirements of tests based on reliability figures seen. A pragmatic approach of demonstrating this particular process on a regular basis rather than an exhaustive demonstration of every instance if possible is recommended. Rolling DSO and SO participation would show a fair and thorough approach and aim to coordinate these tests with the least disruption and generator costs.

cigre logo 

 <page_number>88</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

A probabilistic approach to testing may well fit the nature of DER better. Current testing methods have evolved over time and as the large combustion-based generators that traditionally deliver the majority of black start provision have run less and less so their reliability has reduced. It is difficult to separate this low load factor effect from the natural aging effect on plant reliability seen in the traditional bath-tub curve. The load factor of any DER could be considered in deciding an assurance frequency or even necessity. It could be decided that a generator that frequently power cycles does not need to demonstrate its readiness in terms of startup and ramping; this may relieve a large percentage of witnessed assurance tests.

cigre logo

<page_number>89</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 5. Communications and cybersecurity

## 5.1 Communication protocols including transmission and distribution network interactions

To achieve efficient restoration, communication between the parties participating to the restoration process shall be considered. This concerns mainly SOs, DSOs and generating units participating in the restoration process.

The communication protocol for a blackout shall support bidirectional communications for data transmission and voice communication such that restoration process can be coordinated efficiently and adequately between the involved parties. For instance, it may be necessary to send messages such as those relating to power unit availability and grid infrastructure status, stabilising load block sizes, power set point variation/ramp rates, synchronisation of islands.

It is considered that the best practice approaches require the generating systems concerned by restoration services and each SO and DSO to have a voice communication system in place with sufficient equipment redundancy and backup power supply sources to allow the exchange of information needed for the restoration plan for at least 24 hours, in case of total absence of external electrical energy supply or in case of failure of any individual voice communication system equipment.

Current and future DER high penetration, particularly at DSO level will require an increased focus on the communication facilities between the SO(s) and DSO(s) to facilitate load restoration in the presence of embedded DER. The communication with DER at LV and MV voltage levels will become necessary in terms of commandability and observability to ensure connection of these dispersed resources at the right time for improving restoration process (local for DSO or global for the SO).

It is necessary to develop an emergency communications plan which defines the communications systems that are available, the priority order for utilising these communications and an agreed protocol for when these communications services will be utilised or turned on.

This plan should consider the various communications tiers, which account for how information shall be shared in real-time between both Control Centres and between the teams responsible for emergency management. These tiers may be defined by the following categories:

Table 5-1 Categories of communication

<table>
  <thead>
    <tr>
        <th>Category</th>
        <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Operational Communications</td>
        <td>Communication links between Control Centres intended for use by SOs or controllers. This category shall be used for the purposes of operational commands leading to the operation of the network</td>
    </tr>
    <tr>
        <td>Strategic Communications</td>
        <td>Communication channels established between restart participants utilising back-office or support staff with the objective of assisting in coordination of the restart and operational awareness of SOs or controllers.</td>
    </tr>
    <tr>
        <td>Executive Communications</td>
        <td>Communications between responsible officers within the jurisdiction or executive officers of restart participants</td>
    </tr>
  </tbody>
</table>

## 5.2 Communication system resilience

The provision of backup communications links with an appropriate standby availability should generally be considered as a means of reinforcing the availability of communications between Control Centres during a system restart. These backup blackout-proof systems can include dedicated Public Switched Telephone Networks (PSTN), backup Operational Telephone Network (OTN) links or dedicated terrestrial radio or satellite systems. Testing of all operational telephony system should be conducted regularly, with remediation of any observed defects scheduled with a high priority.

The reliability and testing of these communications links become more challenging when incorporating DER, as discussed below.

cigre logo

<page_number>90</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 5.2.1 Communication resilience when using DER for restart

Under traditional black start processes, a limited number of stakeholders are actively involved such as SOs, transmission and distribution network owners, and a relatively small number of black start service providers, mostly large, transmission-connected power stations. The process and stakeholders involved are well established. Alongside this, operational telecommunications (voice and data) may also use dedicated fibre links ensuring:

* Robust, resilient operational telecoms with a low cyber risk

* Secure, reliable data and voice network for day-to-day operational management and black start operation of the network

The introduction of DER into a black start process results in a significant challenge including (but not limited to):

* The volume and types of stakeholders, which could both increase considerably.

* Distribution network owners/operators will likely be performing new roles.

* There may be a reliance on other parties including aggregators and generator Control Centres which are managed remotely from the resources themselves some of whom are based overseas.

The increase in stakeholder numbers and the variety of stakeholder types are a significant challenge in developing black start processes. They may lead to a vast increase in the number of data points, and the number and type of potential operational telecommunications that could be used (e.g., microwave, satellite) which itself represents an increased risk due to the need to ensure cyber security and end to end power resilience.

Traditionally telecoms resilience concerns power resilience, however it is essential that resilience is considered as a whole. This additionally encompasses both cyber and physical security aspects.

As mentioned above, current black start processes utilise a relatively low number of large, well established players that may use dedicated fibre links between parties with long-standing resilience requirements. Inclusion of DER in the process means a significant change across all areas of resilience, including:

* what resilience is required?

* what resilience is technically and economically achievable?

* how to gain assurance that the required resilience is provided?

Typical approaches have been to consider:

* how the current back start process works

* the key requirements for a black start process.

* the challenges of incorporating DER into the process.

* what futureproofing is needed.

* what options are available to fulfil these requirements.

The assessment of operational telecommunications generally included a review of existing voice and data communication infrastructure; the technologies currently in place; the systems used and an initial review of cyber security. The existing black start process requires an open voice communication channel between the applicable parties and visualisation of network status and operating condition via the integrated energy management systems.

Operational telecommunication networks typically carry data, including control telephony, SCADA and protection to support the operations of Control Centres and various sites as well as operations in the concerned infrastructures including generating units and substations. Such networks are typically power resilient. The communication path to support the black start process is backed up with a combination of battery and diesel backup supply.

Any proposed telecommunication infrastructure would be required to support the end-to-end voice and data communications necessary to facilitate the black start participants in restarting the power system safely and efficiently.

cigre logo <page_number>91</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

System restoration from distribution networks requires extending the current infrastructure to DER, and options to provide a new network.

The provision of backup communications links should be considered as a means of reinforcing the availability of communications between Control Centres. These backup systems can include dedicated PSTN, backup OTN links, terrestrial radio or satellite systems.

Emergency backup communications links must also be available between the SOs, network owners (if different to the SO), and any black start generators. These emergency communications links shall provide an availability of at least 12 hours standby, with 3 hours talk time.

As an example, in Australia’s NEM testing of all operational telephony system must be conducted at least once every 6 months, with remediation of any observed defects in accordance with the following table:

Table 5-2 Examples of remediation requirements for different types of communication links

<table>
  <thead>
    <tr>
        <th>Communications Links Between Control Centres</th>
        <th>Remediation Requirement</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Primary Operational Telephony Link</td>
        <td>24 hours</td>
    </tr>
    <tr>
        <td>Backup Links</td>
        <td>7 days</td>
    </tr>
    <tr>
        <td>Emergency Communications Link</td>
        <td>28 days</td>
    </tr>
  </tbody>
</table>

# 5.3 System restoration under cyber attacks

## 5.3.1 Background

Power system restoration relies on information and communications technology for data acquisition as well as remote control and operations. System restoration involves power plants, transmission, distribution, DER, loads, and the field crew in a wide area. Multiple communication systems are deployed for the facilities and field crew. For example, the SCADA system for a transmission system may rely on optical fibers to support the functions while remote control switching devices on the distribution feeders may utilise wireless systems. The fast-increasing connectivity due to smart grid development, IBR both the large-scale and distributed, demand response, and smart meters has significantly increased vulnerabilities and risks with respect to cyber intrusions [B46], [B47]. These solutions cannot exist without a high level of digitalisation.

Utilities recognise the need to plan and practice their response to a serious event introduced by natural causes such as earthquakes, tsunami floods, and bushfires. Compounding these situations are the cyber-physical threats that are becoming more sophisticated and persistent.

Therefore, SOs, DSOs and other parties are developing and implementing sophisticated IT-solutions not only to make and keep this complex system working but also to find the limits for maximum use of the system. Most of these systems are interacting with each other or with systems connected to the transmission system leading to a complex Cyber-Physical System (CPS). But, although these cyber systems are beneficial and even a prerequisite for a sustainable electricity system, we also need to address the risks of the dependency on these systems.

The fast-developing level of digitalisation brings not only a higher risk of cyber-attacks, but a complex system has also a higher risk of failing caused by software, hardware or human mistakes. Furthermore, in case of a "conventional" high-impact low probability (HILP)-incident leading to a (partial) blackout, the root cause analyses, and restoration of the system will probably be more complicated due to the behaviour of all these interacting systems. Therefore, topics that need special focus are diagnosis, containment and the restoration after a blackout.

## 5.3.2 Cyber physical systems

Cyber physical systems comprise the following three layers.

### 5.3.2.1 Physical layer

The physical layer exists of the electrical system. The electrical system itself is changing rapidly on one hand because of changing character of generation influencing e.g., flow patterns, voltage stability and inertia of the system. On the other hand, mainly because of these generation changes, new devices and components are introduced like high-capacity DC-couplings including converter stations

Cigre logo <page_number>92</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

but also devices to maintain the stability of the grid. In addition, there is a high (regulatory) pressure to operate the grid to the borders of its physical limits.

## 5.3.2.2 Transmission system cyber layer

To control this increasingly complex and highly utilised grid the level of digitalisation is also increasing at a fast pace. Although without doubt highly beneficial and necessary, the other side of the coin is the high dependency of the electrical system on these cyber systems.

## 5.3.2.3 System services cyber layer

The third layer seems to grow the fastest. It consists of all the systems influencing the use of the grid. Not only the SO systems for balancing/frequency management but also the systems that control generation and demand: wholesale and flex market systems, the control of (massive amounts) of EV charging and DPV. An additional characteristic of the behaviour of these decentralised control systems is that they are not under control of and that their behaviour is not always transparent for SOs and DSOs although they could have a massive impact on the system balance.

## 5.3.3 Cyber attacks

Vulnerabilities of the power grid as a cyber-physical system are increasing as the threat of cyberattacks increases. A control center is connected to numerous substations via the SCADA system. Normally circuit breakers at a substation are operated from remote through SCADA or manually at the substation. In a cyberattack scenario, however, breakers can be operated by falsified commands launched via substation automation devices and protocols such as IEDs and GOOSE [B48]-[B50]. Also a scenario where SCADA network is no more available because of cyber-attack shall be considered/managed. Similar attacks are possible for IBRs connected to the utility through SCADA. Falsified breaker operations or denial of service attacks can cause large scale IBRs to be disconnected, leading to a significant loss of generation and control capabilities [B51]. At the distribution system level, numerous remote-controlled switches or voltage/var control devices have been deployed as part of the smart grid development. An intrusion into the communication system can lead to falsified control commands to operate these switches or devices, causing a disruption of the system operation or power outages. Finally, at the customer level, a very large number of smart meters are connected to data concentrators at distribution operating centers. Cyber intrusions can cause falsified data/measurements to be sent from the meters to the utility company, leading to billing errors. Furthermore, cyber intrusion into smart meters can cause a violation of customers' privacy.

## 5.3.4 Impact of cyberattacks on system restoration

Cyberattacks can disable or congest communication systems. Furthermore, due to the nature of the power grid as a cyber-physical system, cyberattacks can also trigger undesirable operations of the switching and control devices and increase the complexity of power system restoration (or on the opposite side to prevent dispatching to operate switching devices or to use the critical tools needed for the restoration). If SOs are aware of the impacted portion of the cyber-power system, system restoration can proceed with partial availability of the cyber and power systems. To this end, it is important to identify the subsystems (cyber and physical) impacted by a cyberattack and isolate the area(s) to allow system restoration to proceed with the available facilities.

At present, power system restoration is primarily concerned with the physical power grid. The issue of cyber system recovery is being considered by several SOs; however, the same level of understanding does not exist as pertaining to the physical grid. It is timely to view system restoration as one that deals with a cyber-physical system and develop the requirements and technologies for both cyber and physical aspects as well as their interdependency.

The risk of a serious interruption of the power is increasing for the following reasons:

* Increasing cyber threat towards critical infrastructures including the electricity system, especially by state-backed actors.

* Increasing attack surface. The fast digitalisation of the transmission system and the expanded system services offer an increasing variety of attack possibilities.

* A cyber-attack is not the only threat of an increasing number of (complex) cyber systems. They can also fail due to software bugs or human errors.

* The complexity of the system and the high dependency on cyber systems makes the operation of the system without these cyber systems highly difficult.

cigre logo <page_number>93</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 5.3.5 Current gaps

Currently a holistic view from the perspective of resilience is missing.

The physical/electrical system is the domain of the electrical engineers and SOs and DSOs can protect the electrical infrastructure, detecting failures and solving them. Close cooperation between engineers in the field and operators in the control room goes without saying.

SOs and DSOs are also having an increasing focus on cyber security and are taking many prevention and protection measures to protect the IT-systems and data. They are also rather well prepared to mitigate attacks or other cyber problems. However, the failure of a cyber system is in principle seen as a problem for the IT/OT specialists. The operator is hardly involved other than being informed that the system is back for normal use again.

This approach is working rather well if the cyber problems can be solved before they lead to a serious problem in the power supply. The question then arises on whether we are prepared for a serious power interruption caused by a failing or corrupted IT-system.

We can be rather confident that all the measures we have taken or are taking in the prevention, detection and mitigation phases will protect us against almost all threats and failures.

However, there is still a risk that we will face a serious power disturbance. Especially a blackout where the functioning of the cyber part of the system is not reliable any more could lead to a long-lasting crisis situation. If this scenario occurs the consequences for society could be disastrous.

To deal with such a critical event and to adequately contain the disturbed part of the system and restore the power supply a holistic approach of the cyber-physical system is needed. Both operators and cyber specialists should be, in close cooperation, prepared for such situations.

## 5.3.6 Diagnosis and containment

In case of a power interruption caused by failing or corrupted cyber systems or in a situation where it is not clear whether the interruption is caused by a failing or unreliable cyber system it is important to make as quick as possible an adequate analysis of the situation. This is a prerequisite for the first place to contain the disturbance as much as possible and in the second place to take the right steps in the restoration process.

In this situation it is impossible for an operator to oversee both the physical and the cyber part of the system and to make the right analyses. An additional problem is that also the tools for root cause analyses are not adequate anymore.

An adequate analysis of the situation is only possible if operators and IT-specialists work close together. But this also means that they both need to have knowledge about the interaction of the physical and the cyber system. This includes the necessary training to be prepared for such situations.

Training and preparation for abnormal situations should be supported by modelling and simulation.

This also raises the question whether most SOs and DSOs do not have 24/7 physical presence of IT specialists as we have for operators and often for physical protection/video surveillance. It makes sense to investigate whether it is needed to have IT expertise available in or close to the control room. Ultimately, this could be the cyber security operations centre with additional tasks.

The main priority during a disruption is to limit the impact of the disturbance as much as possible and to separate the affected parts of the system from the healthy parts. This can only be done both for the physical and the cyber part based on an adequate analysis as mentioned before with cooperation between operators and IT experts.

The main goal of the containment phase should be to realise as soon as possible a stable and controllable basic system state. This is not the normal state but the state in with a part of the system is still functioning and that forms a basis that is stable enough for starting the restoration. However, there are two completely different approaches to reach such a stable state:

* The smart grid approach: to use intelligence to automatically separate the grid in suspected and in healthy (e.g., autarkic islands) parts.

* The “analog” approach: fall back on a state with minimal support of IT and technicians in substations (as we used to apply in the past)

Each approach has advantages but also raises questions, e.g., how to rely on IT in circumstances where the IT is not reliable? Or is it in the current situation still possible to control the system with a

Cigre logo

<page_number>94</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

minimum of IT and switching locally? This is the case in modern substations with field automation instead of a station's computer with the full overview.

Both approaches shall be further investigated where the two could also be used in conjunction.

## 5.3.7 Restoration

The next and final step is to bring the physical and the cyber system to a normal state. However, it could be the case that the cyber system is disturbed or corrupted for a longer time. Even in this case everything should be done to bring the physical system (power supply) back in the normal state or a state as close as possible to normal.

However, we are not very well prepared for such situations. For example, the European Network Code Emergency and Restoration does not consider the loss of cyber systems such as SCADA. This is not sufficient trained at training institutes either. In fact, operators are only trained for "classical" restoration. An additional question is if we can restore without SCADA and with technicians in the crucial substations like we did in the past and what will be the impact on the system restoration duration?

Another complication is that we do not have a clear view on the behavior of the increasing number of IBR as described in chapters 2 and 3 and large amounts of generation and loads increasingly aggregated and steered by intelligent systems. We know rather well how they function under normal operation, but it is not unlikely that they behave unexpected and maybe contra-productive in restoration situations especially as far as DER is concerned. But the same question is relevant for intelligence that steers the increasing number of DC couplings, and how they behave during system restoration. Modelling, simulation and training could strongly support the preparation for such situations.

Another interesting idea to be further elaborated is "creation of safe and controllable crystals" preferably around black-start installations and use this as the starting points for restoration. This approach is of course not new but the context with a high cyber dependency is different from the past. It is worthwhile to investigate whether a possible third "independent" SCADA system could play a role if the main SCADA system is not available.

## 5.3.8 Further works required

The fast digitalisation of the electrical system discussed above raises several questions that needs to be answered. Furthermore, we need these answers urgently because we are already in the middle of this digital transition. Therefore, at least the following topics are of importance:

*   **Structured cyber risk management**

    A better view of cyber risks in relation to the electrical system is needed to avoid blind spots and to prioritise mitigating measures.

*   **Controlling the electrical system when the SCADA system is not available**

    Key questions to be considered include:

    *   What solutions are available to bring back the system in a (basic) controllable state if crucial systems such as SCADA are not available?

    *   Is sending technicians to crucial substations still feasible?

    *   How would it impact the duration of restoration process?

    *   Could smart solutions help, especially in a situation of unreliable IT systems?

*   **Modelling of the cyber part of the CPS**

    We are used to model the physical part of the grid, but the cyber part is becoming equally important. Here we can make a distinction between the cyber systems needed for direct control of the transmission system and the cyber systems controlling the generation and demand side (system services). Modelling is needed to simulate and learn about the behaviour especially in abnormal situations. Modelling and simulation is highly beneficial for training the operators and IT specialists.

*   **Training of operators and IT experts for blackout conditions and include their role in the restoration plan operational documents**

    If a serious power outage caused by a cyber problem occurs, operators and IT experts should be trained to handle this fast and accurate. That means that they need to be trained (together)

cigre logo

<page_number>95</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

for such situations. Development of such training programmes, supported by the necessary modelling and simulation tools is of great need.

*   Behaviour of connected systems in abnormal situations

There is generally a lack of information and understanding about the behaviour of all systems connected to the electricity grid under abnormal operating conditions and non-credible contingencies. One of the key questions is if they support or adversely impact system restoration. As discussed in Chapters 2 and 3 both impacts could occur, and they are sometimes but not always accounted for pre-emptively.

*   Feasibility of a fall-back SCADA

SO(s) and DSO(s) SCADA systems are usually n-1 redundant systems. However, in case of a cyber-attack it is likely that this n-1 principle will not help anymore. A fall-back SCADA with different software (restricted functionality) could be a solution for such a situation. Whether this is the case and how such a solution could look like will require further investigation.

cigre logo

<page_number>96</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 6. Data, models and tools

## 6.1 Background

SOs are required to have verified plans, procedures, and trained resources available to restore the power system following a partial or total shutdown. A range of analytical tools are often used to verify these restoration plans and procedures. The conditions experienced during a restoration process are very different from the conditions encountered during normal system operation. Thus, system restoration dynamic interactions and transient phenomena also often differ from day-to-day power system operation. As such, special care must be taken to ensure that various switching actions during a restoration plan will not lead to undesirable system conditions. Confidence in the restoration plan can be established through simulations studies using accurate data, models and tools. The dynamic interactions during system restoration often involve multiple primary power system equipment such as generators, transmission lines and reactive support equipment. Additionally, the impact on protective devices including surge arresters must also be considered when verifying restoration plans. The dominant frequency of transient interactions could range from low frequency (a few Hz) to a few kHz. Adverse interactions between primary and secondary (protective relays) equipment could also occur during system restoration. Specifically, the performance of existing protection relays with settings determined based on normal system operation must be considered to ensure unexpected trips are minimised during a restoration process. The most rigorous and suitable way of identifying and assessing these interactions is to undertake detailed computer modelling and analysis encompassing all generators and sections of network involved during the restoration. More detailed modelling may be required for this analysis compared to planning, generator connections and operational planning studies.

The focus of these studies is to determine technical capability of various black start sources and develop system restart plans that would be implemented by control room operators during an actual blackout event. Key objectives of these studies include:

* Verify the capability of each black start generator to start and supply auxiliaries of other power stations, facilitating a rebuild of the power system.

* Determine which other power stations can be energised subsequent to the black start generator.

* Determine the preferred paths to allow energisation of the required sections of the power system, and the preferred sequence for network component energisation.

* Confirm ability to restore stabilising load blocks.

* Confirm each electrical island is capable of being maintained and is stable to the extent practicable during the restoration process, i.e., sustaining faults and load/generation disconnections.

* Determine potential changes to operating modes and control system settings of the black start equipment.

* Determine necessary changes to the settings of protective relays for black start generators and network in the energisation path.

* Verify switching actions do not lead to sustained transients and resonant over voltage conditions.

Furthermore, given the challenges of real-life testing and the potentially unacceptable impact on customers, there is scope for more extensive use of modelling and simulation, most likely performed in combination with other testing methods. Whether performed entirely in simulation software or with elements of hardware-in-the loop testing, suitably configured models would provide the means of conducting comprehensive testing on a routine basis. There are significant challenges in this approach given the complexity of the system conditions of interest and there would be costs in developing and maintaining the analysis tools and associated models. There would also be risks associated due to the level of accuracy of the simulation models. The models may not have the necessary details to predict specific responses under system restoration conditions. As shown in [B29], restoration actions may be very different from normal system operation and therefore simulation models cannot necessarily represent all the necessary details that could be important during system restoration. Therefore, simulation results can be supplemented by using whatever real-life testing is performed to validate and gain more confidence in using the models for making decisions on other what-if scenarios. Reference

cigre logo

<page_number>97</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

[B29] proposes that field-tests including at least some level of transmission network energisation should always be included in the restoration planning process.

This chapter provides an overview of commonly used and emerging tools and techniques for analysing various aspects of system restoration ranging from service selection, restoration path development, training and use in Control Centres, long-term planning and assessing the impact of new and emerging technologies on system restoration. Several practical examples from different regions worldwide are presented. In particular the use of EMT and RTS simulation in uncovering several interaction phenomena for both conventional power systems and generation mix including IBR, will be discussed.

# 6.2 Power system modelling and simulation tools

## 6.2.1 Off-line EMT

EMT simulations have become critical when investigating the viability of selected restoration paths and black start service capability as EMT tools allow detailed modelling of network components and phenomena. Performing dynamic simulations using phasor-domain tools may not uncover design considerations that may result in technical challenges.

The fundamental difference between EMT and phasor-domain simulations is in the way circuit elements are mathematically represented to form the network admittance matrix. The representation of the three basic circuit elements in EMT and phasor-domain type simulations are shown below.

R-L circuit diagram

Figure 6-1: R-L circuit

$$ v(t) = R \cdot i(t) + L \frac{di(t)}{dt} $$

$$ V(\omega) = R \cdot I(\omega) + j \cdot (L\omega) \cdot I(\omega) $$

Equation 6-1: Circuit Equations for an R-L circuit

R-C circuit diagram

Figure 6-2: R-C circuit

$$ v(t) = R \cdot i(t) + \frac{1}{C} \int i(t) dt $$

$$ V(\omega) = R \cdot I(\omega) + I(\omega) \frac{1}{j(\omega C)} $$

Equation 6-2 Circuit Equations for an R-C circuit

In phasor-domain representation, the differential equations that describe the dynamic behavior of an electric circuit are approximated by an algebraic equation. Note that in phasor-domain implementation, the network elements are generally represented by the corresponding impedance at the rated system frequency (50 Hz or 60 Hz typically). Thus, network resonance conditions are inherently absent in the phasor-domain formulation.

EMT network equation formulation and circuit solutions can provide:

* The instantaneous values of voltages and currents. Phasor-domain simulations do not capture the instantaneous voltages and currents, and this is a key difference to verify of power electronic interfaced device responses, that account for fast acting IBR controls, e.g., PLL.

* Harmonics in the waveforms are captured.

* Damping (decay) of transients is accurately captured.

* EMT simulations can also capture certain network dynamics such as DC offsets and represent accurately the damping of such transients.

cigre logo

<page_number>98</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Unbalanced network conditions can be studied accurately in EMT type programs, e.g., responses following unbalanced faults. This is also possible with phasor-domain tools representing distinctly the three-phases rather than using positive-sequence quantities.

* Key control system components such as PLL, fast acting control loops and nonlinear control loops can be represented in EMT platforms.

* Nonlinear effects phenomenon of power system equipment such as transformer saturation can be readily represented if such phenomena is deemed to have an impact on inverter response.

* Interactions between primary power system components and protective relays, including more detailed modelling such as CT saturation or accounting for accurate IBR responses.

* Determination of the stable IBR operating envelope under system restoration conditions with a very few online synchronous machines providing the necessary system strength support, and the capability of IBR in supporting system restoration.

Such phenomena either cannot be studied accurately in phasor-domain simulation, or when studied on those platforms the results should be verified against EMT simulation results and field results, where available. Further details about the differences between the phasor-domain and EMT tools can be found in [B52].

The aspects of transformer energisation and long line switching need to be studied using offline EMT simulation tools, as discussed in the examples below.

### 6.2.1.1 Assessment criteria

### 6.2.1.2 Transformer energisation methodology

This chapter presents an example of a ‘step-by-step' methodology that is followed in transformer energisation studies. Similar methodologies can be developed for other types of studies such as line energisation, motor starting, load pick-up and rejection, island synchronisation, and network fault analysis.

A methodology for studying transformer energisation in an offline EMT simulation is as follows:

* Apply correct transformer energisation methodology based on whether the winding to be energised is star connected or delta connected (the residual flux needs to be replicated on the transformer that needs to be energised as well as any other transformers connected to the same busbar).

* Determine the most onerous voltage phase angle by performing multiple energisation studies using statistical breaker model.

* If the transformer has the soft-start capability, ensure that the synchronous generator excitation field voltage (or if possible the IBR voltage) is ramped up gradually over a defined period, e.g.10 seconds, as specified by the generator.

* Integrate model of the following generator relays into the EMT case:

    - Generator differential relay,

    - Unit transformer differential relay including inrush current restraint element (if applicable),

    - Generator over-flux (V/Hz) relay.

* Calculate positive, negative, and zero-sequence driving point frequency-domain harmonic impedances at both high and low sides of the transformer required to be energised.

* Calculate individual harmonic voltage distortion up to 13<sup>th</sup> harmonic, and total harmonic voltage distortion

* Run the study for 10 seconds, and observe if any relays have operated.

* Re-run the study for 30 seconds if any generator limiters are activated.

cigre logo

<page_number>99</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 6.2.2 Real-time EMT simulation (RTS)

### 6.2.2.1 Operating principles

There are some circumstances where the use of RTS provides additional advantages compared to offline EMT simulations. Offline EMT simulations generally take significantly longer than the real-world system operation time. In addition, most offline EMT simulations are performed with software-based tools that inherently lack any hardware interfaces. The simulated power system cannot therefore interact with real-world hardware such as relays or substation controllers. It is common practice for EMT simulation results to be exported and replayed through relays in the lab or in the field. This is useful for evaluating protection performance where real-time feedback of relay tripping time is not required. Examples include evaluating relay response to short-circuit faults, transformer inrush, and power swings. Where real-time feedback is required and suitable hardware is available, RTS modelling can be performed to complement offline EMT studies. RTS has two main distinguishing features.

*   **Fast simulation speed**: RTS must solve within each simulation time step. Note that different components can be run at different time steps. It is also possible to only solve portions of a model that are expected to change at a given time period rather than the entire simulation

*   **Hardware Interfaces**: RTS can exchange digital and analog signals with outside hardware through dedicated, high-speed I/O interfaces in real time and test the performance of these hardware devices on the simulated power system.

The interactive simulation between a RTS and hardware devices is called hardware-in-the-loop simulation. Figure 6-3 shows the architecture of a hardware-in-the-loop RTS platform.

Diagram showing the architecture of real-time hardware-in-the-loop simulation with RTS, including an EMT simulator, Analog I/O card, Amplifier, and Relay.

Figure 6-3 The architecture of real-time hardware-in-the-loop simulation with RTS

First, an accurate power system model is simulated in the RTS. Analog voltage and current signals are obtained from the RTS and sent to the signal amplifier, which then generates secondary voltage and current signals that match with the actual field designs. These signals connect to hardware devices such as protection relays or substation controllers. Once the hardware devices receive the signals, the measurements are processed, and the digital control signals are sent back to the RTS. The digital control signal is implemented in the simulated power system to close the loop.

RTS with ‘hardware-in-the-loop' capability can perform an array of system restorations studies including analysing the system’s transient response, verification of the response of protective relays, and island and synchronisation.

Where hardware-in-loop support for RTS is not possible or not practical (e.g., extremely large-network / multi-device studies), RTS models of plant may be used with sufficient accuracy for most dynamic

cigre logo

<page_number>100</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

analysis scenarios. However, development of such real-time models may be costly, with few manufacturers currently capable of supporting such model development for their products. However, recent work in the large-scale EMT modelling space has yielded a suite of offline EMT model libraries with highly accurate representation of IBR behaviour, and research and development is occurring to determine whether it is possible to support such existing offline EMT model libraries in a real-time (or given possible model inefficiencies, near real-time) environment. This is being dubbed ‘software-in loop’ support for RTS, and may reduce the cost of developing real-time models or procuring hardware in-loop componentry. This also has the advantage of simulation portability.

## 6.2.2.2 Studying system’s transient behaviour

RTS can be utilised to investigate system restoration switching events to verify if the system states meet operation constraints during system restoration process. To simulate the dynamic behavior during the restoration process, EMT model of each single system restoration cranking path should be built in the RTS. An example is shown in Figure 6-4 where the cranking path, GEN1 is the black start unit and it is connected to Bus 1. The transmission line connects to Bus 1 and Bus 3. Bus 2 is the tap stations on the transmission line with no transmission breakers. Transformer ‘TX1’ connects Bus 3 and Bus 4 and various loads in the cranking path will then get connected. The network model should first be validated by comparing the power flow and fault level data with the original network data. Furthermore, the parameters of the black start unit’s excitation system and governors are tuned to reach a more accurate dynamic performance. At each switching step, the frequency and voltage responses are captured and analysed. As an example, Figure 6-5 shows the system dynamic response after a particular switching step. There is a frequency deviation when Load 4 has been picked up, however, the frequency is maintained within the acceptable limits (59.5 Hz to 60.5 Hz). Some transient occurs in the voltage magnitude, and then the system reaches the new equilibrium point in 5 s.

System restoration cranking path diagram showing Gen1, Bus1, Load1, Relay, Load2, Load3, Bus2, Load4, Bus3, TX1, and Bus4

Figure 6-4 System restoration cranking path studied

<table>
  <thead>
    <tr>
        <th>t(s)</th>
        <th>System frequency(Hz)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>1</td>
        <td>60.00</td>
    </tr>
    <tr>
        <td>2</td>
        <td>59.98</td>
    </tr>
    <tr>
        <td>3</td>
        <td>59.97</td>
    </tr>
    <tr>
        <td>4</td>
        <td>59.97</td>
    </tr>
    <tr>
        <td>5</td>
        <td>59.98</td>
    </tr>
  </tbody>
</table>
<table>
  <thead>
    <tr>
        <th>t(s)</th>
        <th>Bus1</th>
        <th>Bus2</th>
        <th>Bus3</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>1.5</td>
        <td>0.996</td>
        <td>0.996</td>
        <td>0.996</td>
    </tr>
    <tr>
        <td>1.52</td>
        <td>0.998</td>
        <td>0.998</td>
        <td>0.999</td>
    </tr>
    <tr>
        <td>1.54</td>
        <td>0.998</td>
        <td>0.999</td>
        <td>1.000</td>
    </tr>
    <tr>
        <td>1.56</td>
        <td>0.999</td>
        <td>1.000</td>
        <td>1.000</td>
    </tr>
  </tbody>
</table>

Figure 6-5 System dynamic response after load energisation

## 6.2.2.3 Verification of the response of protective relays

RTS can be utilised to simulate functions of software-based relay model in the power system, and connect it with the actual hardware relay to compare their responses. In the test path shown in

Figure 6-6, a real hardware relay is connected to Bus 1 and a software-based simulated relay is connected to Bus 2. A phase to ground fault is applied at the end of the transmission line between Bus 2 and Bus 3. This fault is at the protection zone 1 of the software-based simulated relay (80%), but at

cigre logo <page_number>101</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

the protection zone 2 of the real hardware relay (120%). In addition, the settings of the relays are the same as the settings of the actual relays in the field.

Figure 6-7 and Figure 6-8 show the dynamic response including three phase voltage magnitude, three phase current magnitude, and tripping signal of the software-based simulated relay and real hardware relay respectively. The software-based simulated relay trips at 0.2 s while the real hardware relays trips after 30 cycles, which indicates that the relays are operating reliably when a fault occurs during the restoration process and coordinate well with each other.

Diagram of test case for software-based simulated relay and real hardware relay showing Equivalent System, Bus 1, Bus 2, Bus 3, Hardware Relay, Software Relay, and protection zones.

Figure 6-6 Test case for software-based simulated relay and real hardware relay

<table>
  <thead>
    <tr>
        <th>t(s)</th>
        <th>Voltage(Volts)</th>
        <th>Current(Amps)</th>
        <th>Relay signal</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>100</td>
        <td>0</td>
        <td>1</td>
    </tr>
    <tr>
        <td>0.2</td>
        <td>100</td>
        <td>0</td>
        <td>1</td>
    </tr>
    <tr>
        <td>0.4</td>
        <td>~40</td>
        <td>~1</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.6</td>
        <td>~40</td>
        <td>~1</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.8</td>
        <td>~80</td>
        <td>~0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1</td>
        <td>~80</td>
        <td>~0</td>
        <td>0</td>
    </tr>
  </tbody>
</table>

Figure 6-7 Software-based simulated relay response. (a) Three phase voltage magnitude (b) Three phase current magnitude (c) Relay tripping signal

cigre logo
<page_number>

102
</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th colspan="4">Real Hardware relay response data (sampled at tick marks)</th>
    </tr>
    <tr>
        <th>Time t(s)</th>
        <th>Voltage (V) - (a)</th>
        <th>Current (A) - (b)</th>
        <th>Relay Signal - (c)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>±100</td>
        <td>0</td>
        <td>1</td>
    </tr>
    <tr>
        <td>0.2</td>
        <td>±80</td>
        <td>±4</td>
        <td>1</td>
    </tr>
    <tr>
        <td>0.4</td>
        <td>±60</td>
        <td>±2</td>
        <td>1</td>
    </tr>
    <tr>
        <td>0.6</td>
        <td>±40</td>
        <td>±1</td>
        <td>1</td>
    </tr>
    <tr>
        <td>0.8</td>
        <td>±60</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1</td>
        <td>±80</td>
        <td>0</td>
        <td>0</td>
    </tr>
  </tbody>
</table>

Figure 6-8 Real Hardware relay response. (a) Three phase voltage magnitude (b) Three phase current magnitude (c) Relay tripping signal

## 6.2.2.4 Island building and synchronisation

During island synchronisation, it is important to have a generator with an isochronous (constant speed) governor in each core island to control the frequency at system frequency (50 or 60 Hz) when the load is varied. The rest of the generators have governors operating in droop mode to enable load sharing. Prior to synchronisation of two islands, two machines are running in the isochronous mode in each island. Right before the synchronisation, one machine needs to be switched to the full droop mode. A synchroscope takes measurements from both islands. It links two islands when the frequency difference, the voltage magnitude difference, and the voltage angle difference all meet the synchronisation requirements. Even though these requirements are hard to meet in the synchronisation of islands in real life, RTS results can provide guidance of the possibility of successful synchronisation under system restoration condition.

To validate the island synchronisation process, the synchronisation is performed between two boundary buses in island 1 and island 2. Voltage and frequency responses before, at, and after the synchronisation instant are captured in the RTS and analysed. As the two islands' frequencies will vary independently, it is not recommended to match frequency between the islands by constantly adjusting generator speeds in both islands. The frequency in the smaller island is easier to adjust compared to the larger island. Small incremental changes of the speed of the generator are made until the frequency matches the larger island. Two case studies are presented in this chapter, and their dynamic responses are shown in Figure 6-9 and Figure 6-10.

Figure 6-9 shows that two islands are successfully synchronised when the difference of voltage magnitude is around 0.04 pu. and the frequency difference is 0.125 Hz. Some obvious voltage oscillations and a spike in the frequency at the synchronisation instant are observed in both cases, but the system is synchronised successfully. When the frequencies of the two systems are different, the voltage phase angle is constantly changing.

cigre logo <page_number>103</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Figure 6-10 shows an ideal case when frequency difference between two islands is smaller (0.025 Hz). To reflect the actual situation that the system operator sees in the Control Centre, the frequency is slowly changing while the system operator adjusts the generation output to meet the synchronisation requirement. After 25 s, the two islands are synchronised successfully and remain connected. Compared to case 1, the oscillations at and after the synchronisation instant are much smaller. During the synchronisation operation, voltages and frequency are within the acceptable limits.

<table>
  <thead>
    <tr>
        <th>t(s)</th>
        <th>Voltage Bus 1 (p.u.)</th>
        <th>Voltage Bus 2 (p.u.)</th>
        <th>Freq Bus 1 (Hz)</th>
        <th>Freq Bus 2 (Hz)</th>
        <th>Voltage angle difference (degree)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>1.00</td>
        <td>0.96</td>
        <td>60.1</td>
        <td>59.9</td>
        <td>2.5</td>
    </tr>
    <tr>
        <td>5</td>
        <td>1.00</td>
        <td>0.96</td>
        <td>60.1</td>
        <td>59.9</td>
        <td>-2.0</td>
    </tr>
    <tr>
        <td>10</td>
        <td>1.00</td>
        <td>0.96</td>
        <td>60.1</td>
        <td>59.9</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>15</td>
        <td>0.99</td>
        <td>0.99</td>
        <td>60.0</td>
        <td>60.0</td>
        <td>0.0</td>
    </tr>
  </tbody>
</table>

Figure 6-9 Voltage and frequency response before, at, and after the synchronisation moment in Case 1

cigre logo

<page_number>104</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>t(s)</th>
        <th>Bus at island 1</th>
        <th>Bus at island 2</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>1</td>
        <td>0.965</td>
    </tr>
    <tr>
        <td>10</td>
        <td>1</td>
        <td>0.96</td>
    </tr>
    <tr>
        <td>20</td>
        <td>1</td>
        <td>0.96</td>
    </tr>
    <tr>
        <td>30</td>
        <td>1</td>
        <td>0.96</td>
    </tr>
    <tr>
        <td>40</td>
        <td>0.99</td>
        <td>0.985</td>
    </tr>
    <tr>
        <td>50</td>
        <td>0.99</td>
        <td>0.985</td>
    </tr>
  </tbody>
</table>
<table>
  <thead>
    <tr>
        <th>t(s)</th>
        <th>Bus at island 1</th>
        <th>Bus at island 2</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>59.6</td>
        <td>59.75</td>
    </tr>
    <tr>
        <td>10</td>
        <td>59.95</td>
        <td>59.95</td>
    </tr>
    <tr>
        <td>20</td>
        <td>60.05</td>
        <td>60</td>
    </tr>
    <tr>
        <td>30</td>
        <td>60.05</td>
        <td>60</td>
    </tr>
    <tr>
        <td>40</td>
        <td>60</td>
        <td>60</td>
    </tr>
    <tr>
        <td>50</td>
        <td>60</td>
        <td>60</td>
    </tr>
  </tbody>
</table>
<table>
  <thead>
    <tr>
        <th>t(s)</th>
        <th>Voltage angle difference(degree)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>-4</td>
    </tr>
    <tr>
        <td>10</td>
        <td>-0.2</td>
    </tr>
    <tr>
        <td>20</td>
        <td>-2.5</td>
    </tr>
    <tr>
        <td>30</td>
        <td>1</td>
    </tr>
    <tr>
        <td>40</td>
        <td>0</td>
    </tr>
    <tr>
        <td>50</td>
        <td>0</td>
    </tr>
  </tbody>
</table>

Figure 6-10 Voltage and frequency response before, at, and after the synchronisation moment in Case 2

## 6.2.3 Phasor-domain simulation

As discussed in the previous chapter, EMT simulations can be utilised to accurately obtain the system transient behavior. However, if EMT simulation needs to be performed for a large size power system, it requires significant amount of calculation capability and it might also take longer simulation time. Therefore, it is not suitable to perform EMT simulation on a larger power system. Also there is a need to perform steady-state analysis including load flow and fault level calculations to verify that the restoration steps would not violate voltage and equipment loading criteria. Phasor-domain dynamic

cigre logo

<page_number>105</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

simulations should also be carried out to verify overall system stability. Therefore, phasor-domain simulation studies are integral to the overall planning process to determine the restoration plan.

# 6.3 Level of modelling details for each power system component for restoration studies

## 6.3.1 Synchronous generator

### 6.3.1.1 Alternator

For synchronous generator modelling built-in models with two q-axis damper windings, and distribution of saturation on d-axis can be used. Shaft torsional characteristics do not have any impact on black start studies and can be disabled in the model interface.

However, several additional parameters would need to be entered in the EMT model compared to the parameters required for phasor-domain synchronous generator models, such as generator saturation (refer to Chapter 6.3.1.3) and modelling of key generator protection relays (refer to Chapter 6.4.7).

### 6.3.1.2 Synchronous generator control and protection systems

The following shall be generally accounted for. Where possible the use of vendor-specific models is preferred compared to the generic models.

* System normal control loops such as AVR and PSS

    - Also for PSS the logic indicating how the PSS will be engaged/disengaged depending on the loading level.

* Limiters, such as under and over-excitation limiters, or V/Hz limiters

* All possible operating modes for the governor including isochronous and droop control, and automatic switchover between these modes

* Protection functions, such as under- and over-excitation protection, out-of-step (OOS) and loss-of-excitation (LOE)

### 6.3.1.3 Additional details required for self-excitation studies

Synchronous generator self-excitation is a phenomenon where generator terminal voltage increases uncontrolled due to large capacitive load beyond the reactive power capabilities of the generator. The uncontrolled voltage rise may damage the transmission system components. If self-excitation occurs during power system restoration, it may delay, or even prevent the system restoration if critical equipment is damaged [B60].

It is typical that during the early stages of the system restoration, there are not many generators connected to the system and consequently there is not much reactive power capacity in the system. These conditions may make the system prone to self-excitation if, for example, inductive shunt compensation is unexpectedly disconnected causing large capacitive load as reported by [B60]. For this reason, it is important to analyse the possibility of generator self-excitation in the restoration plans using EMT simulations.

In [B60] the Finnish transmission system operator analyses a self-excitation incident occurred during system restoration field-tests. In addition, the paper demonstrates how sensitive the self-excitation studies are to modelling inaccuracies in EMT simulations. According to this study, small inaccuracies in the simulation models may significantly impact the voltage rise in the simulation.

The study presented in [B60] shows that the transient response between the excitation system and the generator may significantly affect the simulation results. As concluded by the paper, the transient response and the interaction between the generator and excitation system are difficult to model without reference field-test measurements from a self-excitation incident with the specific generator and excitation system. However, this may not be possible in practice. For this reason, it is important that the utilities have sufficient safety margins when interpreting the results from self-excitation simulations and applying the results in their restoration plans [B60].

The correct modelling of excitation system limiters such as UEL and OEL is also important. For example, under excitation limiters have significant impact on the ability of the generator to absorb reactive power from the system. Consequently, they have significant impact also on the voltage rise during self-excitation [B60]. Additionally, over excitation limiters would be useful to model where in the early restoration stages the generator runs over excited to account for network shunt reactors which may over compensate line capacitances to avoid over-voltages.

cigre logo <page_number>106</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

In addition to the excitation system structure and parameters, generator and transmission system electrical parameters may significantly influence self-excitation results. It is important that generator parameters are modelled as accurately as possible also including the generator saturation characteristics [B60].

It is also important to pay attention to the modelling of the shunt capacitance of the transmission lines since it affects directly to the capacitive load of the generators during self-excitation. It is well known that the distance between the line phase conductors and ground highly affects the line shunt capacitance. For this reason, hills and forest areas should be correctly considered when calculating the line capacitance.

## 6.3.2 IBR

IBR should be accurately modeled to perform different type of studies that are required to verify a system restoration plan. IBR models should comprise with all relevant regulation, control and protection functions. Key functional requirements are provided below.

* The model should include plant level controls as well as the inverter level (inner) control loops that derive the firing pulses for inverter switches (even if average switch modelling is used where the semiconducting switching devices are not modelled explicitly). This is required to accurately model IBR responses for all restoration studies including line/transformer energisation, load pickup and synchronisation.

* The input signal measuring and filtering modules should be based on actual signal processing algorithms and filters as in the physical implementation. Signal processing and communication delays must be represented in the model.

* Voltage and frequency protection settings.

* Fault ride-through activation and deactivation settings.

* Any other control functions that are activated during restoration conditions that may not be relevant during normal operating conditions.

The use of the vendor-specific models is generally prudent for operational studies where the maximum focus period is typically up to five years ahead. Site specific models are required if the performance of a given IBR for a given location is studied. Generic IBR models can be used when performing longer-term planning studies for system restoration or when vendor-specific models may not be available.

## 6.3.3 Generating unit transformer

A transformer model can be divided into two parts: representation of windings and representation of the iron core. The first part is linear, the second one is nonlinear, and both of them are frequency dependent. Each part plays a different role, depending on the study for which the transformer model is required. For EMT black start studies the transformer winding can be represented with the same level of details as phasor-domain model where the frequency dependency of the winding is neglected.

The three main features associated with the iron core are saturation, hysteresis and eddy current losses. In general, hysteresis loops of modern transformers have a negligible influence on the magnitude of the magnetising current. The necessary information for modelling hysteresis characteristic is not generally provided, and therefore excluded for the transformer modelling for black start studies. Eddy current losses can be neglected for frequencies of up 2-3 kHz, hence excluded from the transformer model required for black start studies. The transformer saturation characteristics plays a significant part in black start studies.

Saturation characteristic can be incorporated from test data/manufacturer’s curves, or estimating the key parameters from transformer geometry. The former approach is a simple and convenient way of determining worst case inrush currents at the design stage. This is because with this approach frequency dependency of the losses is neglected. The latter approach provides marginal accuracy gain, however, the information required for this type of modelling is often only available to the transformer manufacturer.

For energisation inrush studies residual magnetism in the core needs to be accounted for. This phenomenon is commonly known as “remanence”, or residual flux. The degree of magnetising inrush current during energising is a function of:

* The position on the supply voltage wave shape that each phase of the closing circuit breaker actually closes on.

Cigre logo <page_number>107</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* The remanence existing in each of the main legs of the transformer core. The level of remanence in the core is determined by the conditions associated with the de-energising event of the transformer. Even though such conditions are usually unknown, it is useful to anticipate the worst scenario that might be expected on any random energisation.

### 6.3.4 Overhead transmission line

Transmission lines are nonlinear in nature due to frequency dependency in conductors (skin effect) and the ground or earth return path. Two main approaches exist to represent the transmission lines in EMT programs. The simplest method is to use PI sections. The second and more detailed method is to use a distributed transmission line. The PI section model is a lumped parameter model based on series RL elements and parallel CG elements. This model can be adopted to study the transient behaviour when the end-to-end length of the line is shorter than a couple of km, or when studies need to be run for several tens of seconds. This model can also be used when tower geometry is unknown.

The distributed transmission line models are based on the principle of traveling waves. Relative to the PI models, distributed parameter models are more accurate but more computationally intensive.

A Bergeron model is a constant distributed-parameter model at the specified frequency whereas the frequency-dependent distributed parameter model (both Mode and Phase model) is fitted for a given frequency range, hence more accurate. The parameters of the Bergeron model are constant and thus may be used when no frequency dependency is to be represented. However, this model may be quite sensitive to the model frequency specified by the user.

With the extent of data available for network planning studies and phasor-domain load flow cases, a PI model or a Bergeron model can be readily developed (the latter model would need to be converted from the PI model via a phasor-domain to an EMT conversion tool). These models are generally appropriate for short lines if harmonic resonance is not a matter of concern. With a PI or Bergeron model the line impedances need to be explicitly entered in the model. Note that for black start studies, the negative- and zero-sequence impedances, and mutual impedances of the double circuit lines are critical, and need to be entered in the EMT model should either of the PI or Bergeron models be used.

Of three distributed line models the frequency-dependent (phase) model is the most accurate and should be used whenever harmonic resonance needs to be investigated. The use of frequency-dependent (phase) model is envisaged for all transmission lines involved in the system restoration if tower geometry is given.

With frequency-dependent models of the line, the sequence impedances are not often required in the model but calculated automatically through a line constant routine based on given tower geometry and conduct data.

The following information is generally sought:

* Transmission line conductor diameter and resistance pu length (can also be selected from a user-defined list for standard/commonly used conductors).

* Total length of each transmission line.

* Phase transformation data and distances between phase transformations.

* Spacing between conductors in a phase bundle.

* Spacing between phases.

* Shield wire diameter and resistance pu length.

* Height of each conductor and shield wire at the tower and sag to midspan, or average height of each conductor and shield wire above ground.

* Tower dimensions.

* Ground resistivity.

Ground resistivity is not often provided. In the absence of any data approximate values of and can be used (say 100 Ohmmeter).

Care should be taken when modelling transposed transmission lines.

Black start studies involving motor starting, and investigation of the long-term reactive power compensation capability of the generating unit would sometimes necessitate running the studies for several tens of seconds. The use of frequency dependent model may not always be practicable for such studies. Cascaded PI models may be used instead which is effectively a series connection of a

CIGRE logo

<page_number>108</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

number of PI models. Modelling the overhead line with cascaded pi-sections neglects the frequency dependency of the line, resulting in slightly more pessimistic results as there is reduced damping in the model. The number of PI-sections required for the correct representation of the line depends mainly on the expected frequency of the transient oscillation.

### 6.3.5 Surge arrester

The primary reason for inclusion of surge arrester in black start studies is that system restoration can impose excessive TOV lasting for several seconds. Such TOV can compromise insulation of the surge arrester. Modelling surge arresters for voltages in the range 1.0-1.3 pu, and assessment of TOV resulting from switching transients is critical.

Surge arresters exhibit a nonlinear voltage versus current (V-I) characteristic such that they have an extremely high resistance during normal system operation and a relatively low resistance during transient overvoltages. An example of V-I curves for arresters is shown in Figure 6-11.

Voltage in p.u. of rated voltage (crest value)
<table>
  <thead>
    <tr>
        <th>Current (A)</th>
        <th>Voltage (p.u.)</th>
        <th>Notes</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.00001</td>
        <td>0.8</td>
        <td>Continuous operating voltage</td>
    </tr>
    <tr>
        <td>0.001</td>
        <td>1.0</td>
        <td>Rated voltage</td>
    </tr>
    <tr>
        <td>0.1</td>
        <td>1.1</td>
        <td></td>
    </tr>
    <tr>
        <td>10.</td>
        <td>1.3</td>
        <td>Switching protection level</td>
    </tr>
    <tr>
        <td>1000.</td>
        <td>1.6</td>
        <td>Lightning protection level</td>
    </tr>
    <tr>
        <td>100000</td>
        <td>2.2</td>
        <td></td>
    </tr>
  </tbody>
</table>

Figure 6-11 Example of a surge arrester V-I curve

The commonly used frequency-independent surge arrester model is appropriate for simulations involving low frequency transients and most switching frequencies. This is because the frequency dependency will only become relevant at very high frequency overvoltages associated with lightning strikes or transients associated with GIS substations.

Under normal operating conditions a surge arrester typically conducts a very small current, typically in the range of 1-5 mA.

## 6.4 Examples of phenomena uncovered by power system simulation

EMT simulations in the system restoration process are mainly focused on the transient and resonance issues where the restoring system could, for example, be susceptible to provide sufficient damping for such events. The restoration procedure could fail in the process itself or in a contingency event, if the resultant transient and resonance conditions are beyond the capability of the system. Hence, it is important to perform simulation studies beforehand to gain confidence in the restoration process and alter the steps/sequence of restoration if required. The following phenomena could be considered in the simulation study.

### 6.4.1 Transformer energisation study

#### 6.4.1.1 Inrush currents

In the system restoration process, the generator transformers and transmission level transformers in the restoration path need to be energised. Energising a transformer will result in inrush current due to the saturation of the transformer iron core. The peak inrush current can be as high as 6 – 8 times the rated current, but in practice, peak currents are more commonly in the range of up to 3 times the rated

cigre logo <page_number>109</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

current. Inrush is a transient condition, and the current will typically decay (due to system and transformer losses) over a few cycles [B72].

The high current over the transient period can result in a voltage dip at the transformer bus. The magnitude of the dip depends on the system impedance as seen from the transformer bus, as well as the magnitude of the peak inrush current. This voltage dip will decrease, as the inrush current decays over a few cycles as depicted in Figure 6-12.

<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Voltage Phase A (pu)</th>
        <th>Voltage Phase B (pu)</th>
        <th>Voltage Phase C (pu)</th>
        <th>Current Phase A (kA)</th>
        <th>Current Phase B (kA)</th>
        <th>Current Phase C (kA)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.9</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.0</td>
        <td>0.84</td>
        <td>0.93</td>
        <td>0.93</td>
        <td>-15</td>
        <td>7</td>
        <td>7</td>
    </tr>
    <tr>
        <td>1.1</td>
        <td>0.86</td>
        <td>0.94</td>
        <td>0.94</td>
        <td>-13</td>
        <td>6</td>
        <td>6</td>
    </tr>
    <tr>
        <td>1.2</td>
        <td>0.88</td>
        <td>0.95</td>
        <td>0.95</td>
        <td>-11</td>
        <td>5</td>
        <td>5</td>
    </tr>
    <tr>
        <td>1.3</td>
        <td>0.90</td>
        <td>0.96</td>
        <td>0.96</td>
        <td>-10</td>
        <td>4</td>
        <td>4</td>
    </tr>
    <tr>
        <td>1.4</td>
        <td>0.91</td>
        <td>0.96</td>
        <td>0.96</td>
        <td>-9</td>
        <td>4</td>
        <td>4</td>
    </tr>
    <tr>
        <td>1.5</td>
        <td>0.92</td>
        <td>0.97</td>
        <td>0.97</td>
        <td>-8</td>
        <td>3</td>
        <td>3</td>
    </tr>
  </tbody>
</table>

Figure 6-12 Voltage dip and inrush current decay during transformer energisation

Unintended operation of electromechanical overcurrent relays is possible when energising a large grid transformer using a relatively small generator, as the inrush current may take longer to dissipate than under normal grid conditions. The soft-start process is a solution for this issue where the generator and transformer are connected before starting the generator. The generator is then started with its terminal voltage ramped up from zero to rated value over several seconds to several minutes to minimise inrush currents associated with the transformer

Where a transformer is energised from a weak source and harmonic detection is used to block the tripping, it can be challenging to configure the relay to prevent maloperation during inrush and still provide fast, sensitive fault detection. For example, if inrush is detected on Phase A, it may cross-block tripping for a genuine fault on Phase B.

### 6.4.1.2 Resonance conditions

Transformer energisation involves the saturation of a transformer’s non-linear magnetic core. The resulting current contains low order harmonics. These harmonic currents may interact with network resonance frequencies, resulting in excessive overvoltages. A typical resonance overvoltage due to transformer energisation is shown in Figure 6-13.

cigre logo <page_number>110</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Voltage Phase A (pu)</th>
        <th>Voltage Phase B (pu)</th>
        <th>Voltage Phase C (pu)</th>
        <th>Current Phase A (kA)</th>
        <th>Current Phase B (kA)</th>
        <th>Current Phase C (kA)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.9</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.0</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.1</td>
        <td>1.5</td>
        <td>-1.2</td>
        <td>-1.3</td>
        <td>-9.5</td>
        <td>7.5</td>
        <td>5.5</td>
    </tr>
    <tr>
        <td>1.2</td>
        <td>1.2</td>
        <td>-1.1</td>
        <td>-1.2</td>
        <td>-6.5</td>
        <td>5.5</td>
        <td>4.5</td>
    </tr>
    <tr>
        <td>1.3</td>
        <td>1.2</td>
        <td>-1.1</td>
        <td>-1.2</td>
        <td>-5.5</td>
        <td>4.5</td>
        <td>4.0</td>
    </tr>
    <tr>
        <td>1.4</td>
        <td>1.2</td>
        <td>-1.1</td>
        <td>-1.2</td>
        <td>-4.5</td>
        <td>4.0</td>
        <td>3.5</td>
    </tr>
    <tr>
        <td>1.5</td>
        <td>1.2</td>
        <td>-1.1</td>
        <td>-1.2</td>
        <td>-4.0</td>
        <td>3.5</td>
        <td>3.5</td>
    </tr>
    <tr>
        <td>1.6</td>
        <td>1.2</td>
        <td>-1.1</td>
        <td>-1.2</td>
        <td>-4.0</td>
        <td>3.5</td>
        <td>3.5</td>
    </tr>
    <tr>
        <td>1.7</td>
        <td>1.2</td>
        <td>-1.1</td>
        <td>-1.2</td>
        <td>-4.0</td>
        <td>3.5</td>
        <td>3.5</td>
    </tr>
    <tr>
        <td>1.8</td>
        <td>1.2</td>
        <td>-1.1</td>
        <td>-1.2</td>
        <td>-4.0</td>
        <td>3.5</td>
        <td>3.5</td>
    </tr>
  </tbody>
</table>

Figure 6-13 Typical sustained voltage resonance

### 6.4.1.3 Sympathetic inrush (energising parallel transformers)

Sympathetic inrush could occur when energising parallel transformers or even when energising one transformer but with other nearby transformers already energised. This energisation would involve saturation characteristics of all those transformers rather than just the one under energisation. This will result in the development of larger inrush currents compared to what would occur when energising the same transformer in isolation. For example, during a resonance condition discussed above, the escalated bus voltage can cause a nearby energised transformer (or a transformer on the same bus) to enter the core saturation region as illustrated in the simplified diagram shown in Figure 6-14. As a result, the energised transformer can draw excessive inrush current, as depicted in Figure 6-15. The inrush current drawn by both the transformers can lead to a deeper voltage escalation.

Simplified electrical diagram showing parallel transformers connected to a bus with a source, illustrating conditions for sympathetic inrush.

Figure 6-14 Example of conditions resulting in sympathetic inrush currents

cigre logo

<page_number>111</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Inrush Current
<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Phase A (kA)</th>
        <th>Phase B (kA)</th>
        <th>Phase C (kA)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.9</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>1.0</td>
        <td>-10</td>
        <td>7</td>
        <td>4</td>
    </tr>
    <tr>
        <td>1.1</td>
        <td>-6</td>
        <td>4</td>
        <td>2</td>
    </tr>
    <tr>
        <td>1.2</td>
        <td>-5</td>
        <td>3</td>
        <td>2</td>
    </tr>
    <tr>
        <td>1.3</td>
        <td>-4.5</td>
        <td>3</td>
        <td>2</td>
    </tr>
    <tr>
        <td>1.4</td>
        <td>-4</td>
        <td>2.5</td>
        <td>1.8</td>
    </tr>
    <tr>
        <td>1.5</td>
        <td>-4</td>
        <td>2.5</td>
        <td>1.8</td>
    </tr>
    <tr>
        <td>1.6</td>
        <td>-4</td>
        <td>2.5</td>
        <td>1.8</td>
    </tr>
    <tr>
        <td>1.7</td>
        <td>-4</td>
        <td>2.5</td>
        <td>1.8</td>
    </tr>
    <tr>
        <td>1.8</td>
        <td>-4</td>
        <td>2.5</td>
        <td>1.8</td>
    </tr>
  </tbody>
</table>

Sympathetic Inrush (Nearby Transformer)
<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Phase A (kA)</th>
        <th>Phase B (kA)</th>
        <th>Phase C (kA)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.9</td>
        <td>0.5</td>
        <td>-0.5</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.0</td>
        <td>0.5</td>
        <td>-1.5</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.1</td>
        <td>1.5</td>
        <td>-1.5</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.2</td>
        <td>2.0</td>
        <td>-1.8</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.3</td>
        <td>2.5</td>
        <td>-2.0</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.4</td>
        <td>2.8</td>
        <td>-2.5</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.5</td>
        <td>3.0</td>
        <td>-2.8</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.6</td>
        <td>3.0</td>
        <td>-3.0</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.7</td>
        <td>3.0</td>
        <td>-3.0</td>
        <td>0.5</td>
    </tr>
    <tr>
        <td>1.8</td>
        <td>3.0</td>
        <td>-3.0</td>
        <td>0.5</td>
    </tr>
  </tbody>
</table>

Figure 6-15 Inrush current (transformer being energised)

# 6.4.2 Transmission line and cable energisation study

Energising of long transmission lines and cables is generally a part of system restoration process. The operation of the breakers and switches to energise the lines and cables will result a high frequency transient on bus voltage. The switching action leads to travelling waves on transmission lines, in addition to initiating oscillations in local L-C elements. Such travelling waves and local oscillations can appear as high frequency voltage transients in the system. The switching transient frequencies can range up to a few kHz, while the magnitude can exceed 2 pu of the rated voltage peak.

## 6.4.2.1 Switching Over Voltage (SOV)

When energising a long line, the highest transient overvoltage is observed at the remote open end of the line. Figure 6-16 shows a simplified diagram indicating conditions where such SOV could occur. As the switching end of the line is connected to the power system, the high frequency transients at the same end damp faster than the remote open end. These high frequency transients are generally in the order of several kHz. A typical switching transient waveform is shown in Figure 6-17.

Example circuit displaying switching one end of a long line showing Bus A and Bus B with circuit breakers

Figure 6-16 Example circuit displaying switching one end of a long line

cigre logo

<page_number>112</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Remote Phase A (kV)</th>
        <th>Remote Phase B (kV)</th>
        <th>Remote Phase C (kV)</th>
        <th>Sending Phase A (kV)</th>
        <th>Sending Phase B (kV)</th>
        <th>Sending Phase C (kV)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.22</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.24</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
    </tr>
    <tr>
        <td>0.26</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
    </tr>
    <tr>
        <td>0.28</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
    </tr>
    <tr>
        <td>0.30</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
    </tr>
    <tr>
        <td>0.32</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
        <td>[transient]</td>
    </tr>
  </tbody>
</table>

Figure 6-17 Typical switching transient waveform

This transient over-voltage stresses the insulation of the station equipment. SOV studies are carried out to verify the adequacy of the surge arrester to maintain the over-voltage level below the ‘Maximum Protection Level’ of the equipment, and to verify the capability of surge arresters to absorb the energy without exceeding their energy rating.

### 6.4.2.2 Line charging (Ferranti effect)

The line charging or Ferranti effect is a steady-state phenomenon where the bus voltages at the switching and remote ends of the energised line swell due to the reactive power generated by the unloaded or lightly loaded line. For long transmission lines, line reactors are often used to compensate for the excessive reactive power generated by the line. Hence, in most cases, the line charging can be overcome with existing resources during the restoration process.

<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Sending End Voltage (pu)</th>
        <th>Remote End Voltage (pu)</th>
        <th>Reactive Power (MVAr)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.15</td>
        <td>1.01</td>
        <td>1.01</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.20</td>
        <td>1.01</td>
        <td>1.01</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.25</td>
        <td>1.04</td>
        <td>1.08</td>
        <td>140</td>
    </tr>
    <tr>
        <td>0.30</td>
        <td>1.03</td>
        <td>1.06</td>
        <td>150</td>
    </tr>
    <tr>
        <td>0.35</td>
        <td>1.03</td>
        <td>1.05</td>
        <td>152</td>
    </tr>
    <tr>
        <td>0.40</td>
        <td>1.03</td>
        <td>1.05</td>
        <td>155</td>
    </tr>
  </tbody>
</table>

Figure 6-18 Voltage and reactive power showing a line charging (Ferranti) example

Cigre logo 113
<page_number>113</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 6.4.3 Parallel line resonance

When a long transmission line is equipped with the line reactors, the inductance (L) of the reactor with the capacitance (C) of the transmission line creates a resonant circuit. Even though the transmission line is out of service (breakers are opened at both the ends), the resonant circuit is active if the line reactors are still connected to the line (Line B) as shown in Figure 6-19. The induced voltage on this out of service line can be dangerously high due to the parallel resonance as depicted in Figure 6-20. Generally, the initial design avoids the natural frequency of this resonant circuit to be well away from 50 Hz or 60 Hz. However, a substantial voltage can still be induced on the out of service line due to a nearby energised line (or a parallel energised line).

Engineering drawing of parallel transmission lines A and B with reactors and circuit breakers

Figure 6-19 Example circuit

<table>
  <thead>
    <tr>
        <th colspan="4">Line Voltage (In-service Line) (pu)</th>
    </tr>
    <tr>
        <th>Time (s)</th>
        <th>Phase A</th>
        <th>Phase B</th>
        <th>Phase C</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>3.16</td>
        <td>1.0</td>
        <td>-0.5</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>3.18</td>
        <td>-0.5</td>
        <td>1.0</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>3.20</td>
        <td>-0.5</td>
        <td>-0.5</td>
        <td>1.0</td>
    </tr>
    <tr>
        <td>3.22</td>
        <td>1.0</td>
        <td>-0.5</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>3.24</td>
        <td>-0.5</td>
        <td>1.0</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>3.26</td>
        <td>-0.5</td>
        <td>-0.5</td>
        <td>1.0</td>
    </tr>
    <tr>
        <td>3.28</td>
        <td>1.0</td>
        <td>-0.5</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>3.30</td>
        <td>-0.5</td>
        <td>1.0</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>3.32</td>
        <td>-0.5</td>
        <td>-0.5</td>
        <td>1.0</td>
    </tr>
    <tr>
        <th colspan="4">Induced Voltage (Out-of-service Line) (pu)</th>
    </tr>
    <tr>
        <th>Time (s)</th>
        <th>Phase A</th>
        <th>Phase B</th>
        <th>Phase C</th>
    </tr>
    <tr>
        <td>3.16</td>
        <td>0.5</td>
        <td>-1.2</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.18</td>
        <td>0.6</td>
        <td>-1.3</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.20</td>
        <td>0.7</td>
        <td>-1.4</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.22</td>
        <td>0.8</td>
        <td>-1.5</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.24</td>
        <td>0.9</td>
        <td>-1.6</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.26</td>
        <td>1.0</td>
        <td>-1.7</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.28</td>
        <td>1.1</td>
        <td>-1.8</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.30</td>
        <td>1.2</td>
        <td>-1.9</td>
        <td>0.7</td>
    </tr>
    <tr>
        <td>3.32</td>
        <td>1.3</td>
        <td>-2.0</td>
        <td>0.7</td>
    </tr>
  </tbody>
</table>

Figure 6-20 Induced voltage in an out of service line equipped with line reactors

## 6.4.4 IBR reactive current injection

Under restoration conditions, the reactive current injection of the IBR during fault conditions for system intact conditions, as set out in various Grid Codes, may be too aggressive for faults during the system restoration process which may result in voltage overshoots upon fault recovery as shown in Figure 6-21.

cigre logo

<page_number>114</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Inverter Terminal Voltage (pu)</th>
        <th>Active Power (MW)</th>
        <th>Reactive Power (MVAr)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>9.9</td>
        <td>1.0</td>
        <td>190</td>
        <td>-40</td>
    </tr>
    <tr>
        <td>10.0</td>
        <td>0.15</td>
        <td>20</td>
        <td>20</td>
    </tr>
    <tr>
        <td>10.1</td>
        <td>0.2</td>
        <td>-10</td>
        <td>70</td>
    </tr>
    <tr>
        <td>10.2</td>
        <td>1.1</td>
        <td>150</td>
        <td>-20</td>
    </tr>
    <tr>
        <td>10.3</td>
        <td>1.0</td>
        <td>190</td>
        <td>-40</td>
    </tr>
    <tr>
        <td>10.4</td>
        <td>1.0</td>
        <td>195</td>
        <td>-40</td>
    </tr>
    <tr>
        <td>10.5</td>
        <td>1.0</td>
        <td>195</td>
        <td>-40</td>
    </tr>
    <tr>
        <td>10.6</td>
        <td>1.0</td>
        <td>195</td>
        <td>-40</td>
    </tr>
    <tr>
        <td>10.7</td>
        <td>1.0</td>
        <td>195</td>
        <td>-40</td>
    </tr>
  </tbody>
</table>

Figure 6-21 Reactive power injected by the IBR during the fault

## 6.4.5 Load pick-up

Load reconnection is an important task in the restoration process not only to provide power supply to the customers, but also to achieve stable operation in the power system. The loads provide the required damping for unwanted oscillations resulting by switching the different elements in power system. However, the motor loads (induction motors) may be challenging to connect as they draw a large amount of reactive power during the starting process. This may cause a voltage dip for several seconds risking other sensitive loads to be tripped. This is illustrated by Figure 6-22.

<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Terminal Voltage (pu)</th>
        <th>Phase A Current (kA)</th>
        <th>Phase B Current (kA)</th>
        <th>Phase C Current (kA)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>9</td>
        <td>1.0</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>10</td>
        <td>0.91</td>
        <td>0.6</td>
        <td>-0.6</td>
        <td>0.1</td>
    </tr>
    <tr>
        <td>11</td>
        <td>0.91</td>
        <td>0.6</td>
        <td>-0.6</td>
        <td>0.1</td>
    </tr>
    <tr>
        <td>12</td>
        <td>0.91</td>
        <td>0.6</td>
        <td>-0.6</td>
        <td>0.1</td>
    </tr>
    <tr>
        <td>13</td>
        <td>0.91</td>
        <td>0.6</td>
        <td>-0.6</td>
        <td>0.1</td>
    </tr>
    <tr>
        <td>14</td>
        <td>0.92</td>
        <td>0.6</td>
        <td>-0.6</td>
        <td>0.1</td>
    </tr>
    <tr>
        <td>15</td>
        <td>0.98</td>
        <td>0.2</td>
        <td>-0.2</td>
        <td>0.05</td>
    </tr>
    <tr>
        <td>16</td>
        <td>0.98</td>
        <td>0.2</td>
        <td>-0.2</td>
        <td>0.05</td>
    </tr>
    <tr>
        <td>17</td>
        <td>0.98</td>
        <td>0.2</td>
        <td>-0.2</td>
        <td>0.05</td>
    </tr>
    <tr>
        <td>18</td>
        <td>0.98</td>
        <td>0.2</td>
        <td>-0.2</td>
        <td>0.05</td>
    </tr>
    <tr>
        <td>19</td>
        <td>0.98</td>
        <td>0.2</td>
        <td>-0.2</td>
        <td>0.05</td>
    </tr>
  </tbody>
</table>

Figure 6-22 Induction motor terminal voltage and current during startup

cigre logo <page_number>115</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 6.4.6 Other studies

### 6.4.6.1 Ferroresonance

Figure 6-23 depicts an example of the ferroresonance which is at the system fundamental frequency with a sustained overvoltage, unlike typical switching transients which generally damp out rapidly.

**Transformer Terminal Voltages of the Stuck Phase**

<table>
  <tbody>
    <tr>
        <td>Time (s)</td>
        <td>Transformer Primary Voltage (pu)</td>
        <td>Transformer Secondary Voltage (pu)</td>
    </tr>
    <tr>
        <td>0.2</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.3</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.4</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.5</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.6</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.7</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>0.8</td>
        <td>0</td>
        <td>0</td>
    </tr>
  </tbody>
</table>

Figure 6-23 Transformer terminal voltages of the stuck phase

### 6.4.6.2 Generator zero missing

With the increasing use of high voltage cables in the transmission system, a phenomenon ‘zero missing’ can occur with the inception of a fault. The general circuit that could lead to a zero missing condition is shown in Figure 6-24.

Engineering drawing of a circuit with a generator, transformer, and cable showing a fault location

Figure 6-24: An example of a circuit with a generator and a cable.

When the fault occurs, the fault current goes up which includes a DC offset and the current could miss the zero crossing as shown in the Figure 6-25. This will considerbly delay the opening of the circuit breaker leaving the system unprotected for a prolonged time.

**Generator Zero Missing**

<table>
  <tbody>
    <tr>
        <td>Time (s)</td>
        <td>Phase A (kA)</td>
        <td>Phase B (kA)</td>
        <td>Phase C (kA)</td>
    </tr>
    <tr>
        <td>14.98</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.00</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.02</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.04</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.06</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.08</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.10</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.12</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.14</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>15.16</td>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
  </tbody>
</table>

Figure 6-25: Generator zero missing current

cigre logo

<page_number>116</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

### 6.4.6.3 Unbalanced faults

Unbalanced faults could lead to the elevation of voltage in the healthy phases. Especially, for a delta connected system designed to block the zero-sequence current, a single phase to ground fault at the mid-voltage level could potentially cause overvoltage on healthy phases up to 1.8 pu as shown in Figure 6-26.

Single Line to Ground Fault
<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Phase A (kV)</th>
        <th>Phase B (kV)</th>
        <th>Phase C (kV)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0.98</td>
        <td>0.5</td>
        <td>-0.5</td>
        <td>-0.5</td>
    </tr>
    <tr>
        <td>1.00</td>
        <td>-1.0</td>
        <td>1.0</td>
        <td>-1.0</td>
    </tr>
    <tr>
        <td>1.02</td>
        <td>1.8</td>
        <td>-1.8</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>1.04</td>
        <td>1.8</td>
        <td>-1.8</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>1.06</td>
        <td>1.8</td>
        <td>-1.8</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>1.08</td>
        <td>1.8</td>
        <td>-1.8</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>1.10</td>
        <td>1.8</td>
        <td>-1.8</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>1.12</td>
        <td>0.0</td>
        <td>0.0</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>1.14</td>
        <td>-1.0</td>
        <td>1.0</td>
        <td>-1.0</td>
    </tr>
    <tr>
        <td>1.16</td>
        <td>0.5</td>
        <td>-0.5</td>
        <td>-0.5</td>
    </tr>
  </tbody>
</table>

Figure 6-26: Voltage waveforms during a single line ground fault

### 6.4.7 Protection concerns

#### 6.4.7.1 The need to consider protective relays during system restoration

It is not very common for black start studies to explicitly model protective relays. Exceptions to this include synchronous generator voltage and frequency protection, and protection systems commonly embedded in the black-box EMT model of individual IBR units, e.g., a wind turbine, provided by the original equipment manufacturer [[B53]]([B53]).

Few utilities perform detailed protection coordination studies of every black start path. Many utilities perform checks to ensure the short circuit current magnitude along their black start paths exceeds some threshold value, e.g., 10% of line rating. This will generally ensure that the current will exceed the minimum pick-up current of impedance-type protective relay. Abnormal voltage or frequency deviations observed in simulation results can be compared against corresponding trigger values in relay settings sheets. The disadvantage of this approach is that it can only capture high-level characteristics of the relays rather than site-specific settings or behaviour of manufacturer-specific relay algorithms. Modern numerical relays have hundreds of settings, which can impact relay response to system disturbances.

Coordination of generator excitation system controllers and limiters with loss-of-excitation, reverse power flow, and out-of-step protection elements is impracticable without inclusion of models of both relay and excitation systems. Similarly, performance evaluation of inrush detection and blocking elements of transformer protection and nearby line protection may not be effective unless validated manufacturer relay models or relay lab-testing are employed.

Therefore, knowledge gained from performing EMT studies with protective relay modelled assists SOs to:

* Avoid certain system operating conditions or cranking paths which could cause undesired protective relay operation or failure to trip conditions; or

* Modify relay settings applicable for both system normal and black start conditions.

Assessment of protective relay performance during system restoration has sometimes been dealt with through analysis of recorded relay responses encompassing limited number of power system components and relay functions [[B54]]([B54]), [[B55]]([B55]). Relay testing using playback of transient recording or hardware-in-the-loop testing has also been employed [[B56]]([B56]), [[B57]]([B57]), but they tend to be limited to the analysis of specific disturbances or locations due to the engineering time required, availability of testing capabilities, and the coordination and liability issues of the various organisations involved.

Model-based testing can use either offline EMT or RTS to analyse relays’ response to transient disturbances and phasor-domain simulations to study protection coordination [[B58]]([B58]), [[B59]]([B59]). Most EMT

cigre logo <page_number>117</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

simulation tools provide generic protection relay models, but these can only provide very basic information about relay response to transient events. Examples include basic verification of fault detection and zone reach, as well as screening for cases where the measured impedance could enter tripping zones such as during transformer inrush or power swings. The generic models do not capture all the different algorithms and variations across relay technologies or across firmware releases for a single relay model. It is advisable that where generic relay models are applied, they should be created and parameterised with the support of a protection expert to ensure they reflect the behaviour of relays in the field. Where protection issues are identified, the simulated voltages and currents can be replayed through the relay hardware-in-the-loop or field to investigate further.

The use of EMT simulation does, however, allow relay performance to be evaluated for any conceivable system configurations that may arise during restoration. In large power systems, the overall number of system components, such as generators, transformers, and transmission lines, involved during system restoration would be in the order of several hundreds. This, combined with the need to represent several generator relay functions, makes the number of relay models significantly higher than the overall number of generator dynamic models. Despite this challenge, the possibility of unexpected protective relay operation, that cannot be captured by limited physical testing, may require detailed relay model representation in studies.

# 6.5 Case studies

## 6.5.1 EMT studies on relay responses during restoration in the Australian NEM

### 6.5.1.1 Response of differential relays during transformer energisation

This case study discusses spurious transformer differential relay tripping due to energisation of large remote transformers, or sympathetic inrush has discussed previously, which can last for several seconds. As indicated in Figure 6-27, a 350 MW trip-to-house-load black start generator energises four non-blackstart generating unit transformers via a 100 km transmission line. The use of a trip-to-house-load unit obviates the need to energise the black start generator transformer. Figure 6-28 shows that energisation of the 460 MVA transformer resulted in a significant increase in the black start generator field voltage and current, and the amount of reactive power generated. Despite this, the generator retains its stability. The black start generator transformer primary and secondary current waveforms are shown in Figure 6-29.

The case study demonstrates that the two 375 MVA transformers can be successfully energised without any unexpected relay tripping. However, energisation of one 460 MVA transformer resulted in operation of the black start generator transformer differential relay. As illustrated in Figure 6-30, this is caused by the large sustained second harmonic current which lasts for several tens of seconds.

Simplified single line diagram of a trip-to-house-load black start unit energising larger generating unit transformers

Figure 6-27 Simplified single line diagram of a trip-to-house-load black start unit energising larger generating unit transformers

cigre logo <page_number>118</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>time (s)</th>
        <th>Ef (pu)</th>
        <th>If (pu)</th>
        <th>Vref (pu)</th>
        <th>Vt (pu)</th>
        <th>Pg (MW)</th>
        <th>Qg (Mvar)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>40</td>
        <td>0.60</td>
        <td>0.65</td>
        <td>0.95</td>
        <td>0.95</td>
        <td>58</td>
        <td>-62</td>
    </tr>
    <tr>
        <td>50</td>
        <td>0.60</td>
        <td>0.65</td>
        <td>0.95</td>
        <td>0.95</td>
        <td>58</td>
        <td>-62</td>
    </tr>
    <tr>
        <td>60</td>
        <td>0.55</td>
        <td>0.60</td>
        <td>0.95</td>
        <td>1.10</td>
        <td>85</td>
        <td>-130</td>
    </tr>
    <tr>
        <td>70</td>
        <td>0.60</td>
        <td>0.50</td>
        <td>0.95</td>
        <td>1.10</td>
        <td>80</td>
        <td>-138</td>
    </tr>
    <tr>
        <td>80</td>
        <td>0.20</td>
        <td>0.40</td>
        <td>0.95</td>
        <td>1.05</td>
        <td>65</td>
        <td>-135</td>
    </tr>
    <tr>
        <td>90</td>
        <td>0.50</td>
        <td>0.40</td>
        <td>0.95</td>
        <td>0.75</td>
        <td>45</td>
        <td>-50</td>
    </tr>
    <tr>
        <td>100</td>
        <td>0.00</td>
        <td>0.55</td>
        <td>0.95</td>
        <td>1.15</td>
        <td>65</td>
        <td>-60</td>
    </tr>
  </tbody>
</table>

Figure 6-28 Black start generator field voltage, field current, terminal voltage and reactive power response during energisation of 460 MVA transformer

<table>
  <thead>
    <tr>
        <th>time (s)</th>
        <th>ILV (kA)</th>
        <th>IHV (kA)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>68.0</td>
        <td>2.1</td>
        <td>0.2</td>
    </tr>
    <tr>
        <td>70.0</td>
        <td>2.1</td>
        <td>0.2</td>
    </tr>
    <tr>
        <td>72.0</td>
        <td>4.2</td>
        <td>0.3</td>
    </tr>
    <tr>
        <td>74.0</td>
        <td>3.8</td>
        <td>0.3</td>
    </tr>
    <tr>
        <td>76.0</td>
        <td>3.6</td>
        <td>0.3</td>
    </tr>
    <tr>
        <td>78.0</td>
        <td>3.3</td>
        <td>0.3</td>
    </tr>
    <tr>
        <td>80.0</td>
        <td>3.1</td>
        <td>0.3</td>
    </tr>
    <tr>
        <td>82.0</td>
        <td>3.0</td>
        <td>0.3</td>
    </tr>
    <tr>
        <td>84.0</td>
        <td>2.8</td>
        <td>0.3</td>
    </tr>
  </tbody>
</table>

Figure 6-29 Black start generator transformer primary and secondary rms currents

Cigre logo

<page_number>119</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>time (s)</th>
        <th>Ia2r</th>
        <th>Ib2r</th>
        <th>Ic2r</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>70.0</td>
        <td>1.40</td>
        <td>0.40</td>
        <td>0.90</td>
    </tr>
    <tr>
        <td>75.0</td>
        <td>1.30</td>
        <td>0.45</td>
        <td>0.90</td>
    </tr>
    <tr>
        <td>80.0</td>
        <td>1.25</td>
        <td>0.45</td>
        <td>0.90</td>
    </tr>
    <tr>
        <td>85.0</td>
        <td>1.10</td>
        <td>0.40</td>
        <td>0.85</td>
    </tr>
    <tr>
        <td>90.0</td>
        <td>0.85</td>
        <td>0.38</td>
        <td>0.75</td>
    </tr>
    <tr>
        <td>95.0</td>
        <td>0.65</td>
        <td>0.38</td>
        <td>0.65</td>
    </tr>
    <tr>
        <td>100.0</td>
        <td>0.55</td>
        <td>0.38</td>
        <td>0.60</td>
    </tr>
  </tbody>
</table>

Figure 6-30 The ratio of second harmonic current seen by the differential relay

## 6.5.1.2 Response of generator loss of excitation relays

Energisation of long unloaded transmission lines during system restoration will result in significant line charging due to line capacitance. The black start generator would need to consume the resulting reactive power for several minutes. All black start generator models in this case study include both excitation system UEL, and loss-of-excitation (LOE) relays. Excessive reactive power consumption is expected to first result in UEL activation. Sustained reactive power absorption causes the LOE to trigger, resulting in generator tripping.

Under abnormal operating conditions that occur during system restoration, the electrical system impedance viewed from the generator terminals appears very high. Such conditions can result in a loss of co-ordination between the UEL and the LOE relay. This can cause the unit to trip or lose synchronism before any UEL action can take place, although the machine does not approach loss-of-excitation conditions.

This case study presents LOE relay tripping due to energisation of a long lightly loaded transmission line, as shown in Figure 6-31. Figure 6-32 shows the black start generator dynamic response when energising a single circuit of the dual circuit overhead transmission line at t=50 s. This results in activation of the excitation system UEL, as shown in Figure 6-33. The generator response exhibits significant undershoot when UEL is activated. This, combined with the inability of the UEL to further reduce the reactive power consumption, drives the apparent impedance into the LOE characteristics. Figure 6-34 indicates that the apparent impedance crosses the outer circle LOE relay characteristic (zone 2) at approximately t=62 s. To avoid LOE operation due to undershoot, a trip delay of 3 s was included. The relay therefore operates at t=65.4 s. To conveniently observe the generator response and to confirm that a genuine loss-of-synchronism would have occurred, relay operation is not linked to the corresponding circuit breaker tripping. In practice, the generator circuit breaker would have opened before t=66 s, avoiding the excessive oscillations observed in Figure 6-35.

Simplified single line diagram of black start unit energising long sections of transmission network

Figure 6-31 Simplified single line diagram of black start unit energising long sections of transmission network

cigre logo <page_number>120</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>time (s)</th>
        <th>Ef (pu)</th>
        <th>If (pu)</th>
        <th>Vref (pu)</th>
        <th>Vt (pu)</th>
        <th>Pg (MW)</th>
        <th>Qg (Mvar)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>40</td>
        <td>0.6</td>
        <td>0.6</td>
        <td>0.95</td>
        <td>0.95</td>
        <td>58</td>
        <td>-62</td>
    </tr>
    <tr>
        <td>50</td>
        <td>0.6</td>
        <td>0.6</td>
        <td>0.95</td>
        <td>0.95</td>
        <td>58</td>
        <td>-62</td>
    </tr>
    <tr>
        <td>60</td>
        <td>0.5</td>
        <td>0.6</td>
        <td>0.95</td>
        <td>1.08</td>
        <td>85</td>
        <td>-130</td>
    </tr>
    <tr>
        <td>70</td>
        <td>0.5</td>
        <td>0.4</td>
        <td>0.95</td>
        <td>1.08</td>
        <td>80</td>
        <td>-138</td>
    </tr>
    <tr>
        <td>80</td>
        <td>0.4</td>
        <td>0.6</td>
        <td>0.95</td>
        <td>1.08</td>
        <td>110</td>
        <td>-135</td>
    </tr>
    <tr>
        <td>90</td>
        <td>1.5</td>
        <td>0.4</td>
        <td>0.95</td>
        <td>0.80</td>
        <td>45</td>
        <td>-50</td>
    </tr>
    <tr>
        <td>100</td>
        <td>0.4</td>
        <td>0.6</td>
        <td>0.95</td>
        <td>1.15</td>
        <td>60</td>
        <td>-155</td>
    </tr>
  </tbody>
</table>

Figure 6-32 Black start generator dynamic response during line energisation

<table>
  <thead>
    <tr>
        <th>time (s)</th>
        <th>UEL status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>40</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>50</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>60</td>
        <td>0.05</td>
    </tr>
    <tr>
        <td>70</td>
        <td>0.05</td>
    </tr>
    <tr>
        <td>80</td>
        <td>0.05</td>
    </tr>
    <tr>
        <td>90</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>100</td>
        <td>0.00</td>
    </tr>
  </tbody>
</table>

Figure 6-33 UEL response during line energisation

cigre logo <page_number>121</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

<table>
  <thead>
    <tr>
        <th>Reactance (Ω)</th>
        <th>-150</th>
        <th>-100</th>
        <th>-50</th>
        <th>0</th>
        <th>50</th>
        <th>100</th>
        <th>150</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td colspan="8">150</td>
    </tr>
    <tr>
        <td colspan="8">100</td>
    </tr>
    <tr>
        <td colspan="8">50</td>
    </tr>
    <tr>
        <td colspan="8">0</td>
    </tr>
    <tr>
        <td colspan="8">-50</td>
    </tr>
    <tr>
        <td colspan="8">-100</td>
    </tr>
    <tr>
        <td colspan="8">-150</td>
    </tr>
    <tr>
        <td colspan="8">-200</td>
    </tr>
    <tr>
        <td colspan="8">-250</td>
    </tr>
    <tr>
        <td colspan="8">-300</td>
    </tr>
  </tbody>
</table>

Figure 6-34 Impedance trajectory (Ω) during line energisation superimposed on the dual circle mho LOE relay

<table>
  <thead>
    <tr>
        <th>time (s)</th>
        <th>LOE_Zone1_X</th>
        <th>LOE Zone2 X</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>64.60</td>
        <td>0.00</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>64.80</td>
        <td>0.00</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>65.00</td>
        <td>0.00</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>65.20</td>
        <td>0.00</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>65.40</td>
        <td>0.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>65.60</td>
        <td>0.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>65.80</td>
        <td>0.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>66.00</td>
        <td>0.00</td>
        <td>1.00</td>
    </tr>
    <tr>
        <td>66.20</td>
        <td>0.00</td>
        <td>1.00</td>
    </tr>
  </tbody>
</table>

Figure 6-35 LOE relay response during line energisation

## 6.5.1.3 Response of generator negative phase sequence relays

The most dominant harmonic component caused by the transformer energisation is the second harmonic which is a negative sequence component. Unlike the differential relays, negative sequence relays do not come with a restraint function.

Negative sequence relays are generally designed to cater for sustained unbalanced loads during healthy system conditions. Energisation of a transformer during system restoration will result in a lower magnitude of the inrush current relative to system normal conditions. However, the rate of decay of inrush current is significantly lower due to very little or no damping being available from the power system. Negative sequence current occurs during system normal is generally limited to a maximum of 3%. Unbalanced faults result in significantly larger negative sequence currents albeit lasting for a few cycles only. Energisation of generator or network transformers and/or untransposed transmission lines could result in negative sequence currents in excess of 1 pu lasting for several seconds. This will pose more onerous conditions than the fault conditions from the negative sequence relay perspective. Spurious tripping of the generator negative phase sequence relays are demonstrated below in two typical scenarios.

### 6.5.1.3.1 Transformer energisation (large nearby generator)

This case study discusses energisation of multiple generator transformers with the use of a trip-to house-load black start unit as shown in Figure 6-36. Figure 6-37 indicates the current unbalance exhibited by the energisation of the first large generator transformer at t=40 s. In this example the generator transformer differential relays designed such that the 2<sup>nd</sup> harmonic current is restrained as long as needed. Spurious tripping of the transformer differential relay is therefore avoided. Unexpected tripping of the negative sequence relay is, however, observed. Closer inspection of the relay response and settings reveals that slightly lower than usual and conservative trip setting of 5.5% negative sequence current and a K-Factor of 3 is the prime reason for the spurious tripping. Increasing the trip setting to 7% eliminates the spurious tripping without compromising the generator integrity.

cigre logo <page_number>122</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Simplified single line diagram of a trip-to-house-load black start unit energising large generating unit transformers

Figure 6-36 Simplified single line diagram of a trip-to-house-load black start unit energising large generating unit transformers

<table>
  <thead>
    <tr>
        <th>time (s)</th>
        <th>inm (pu)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>37.5</td>
        <td>0.00</td>
    </tr>
    <tr>
        <td>40.0</td>
        <td>3.50</td>
    </tr>
    <tr>
        <td>42.5</td>
        <td>1.50</td>
    </tr>
    <tr>
        <td>45.0</td>
        <td>1.10</td>
    </tr>
    <tr>
        <td>47.5</td>
        <td>0.80</td>
    </tr>
    <tr>
        <td>50.0</td>
        <td>0.60</td>
    </tr>
    <tr>
        <td>52.5</td>
        <td>0.50</td>
    </tr>
    <tr>
        <td>55.0</td>
        <td>0.45</td>
    </tr>
    <tr>
        <td>57.5</td>
        <td>0.40</td>
    </tr>
    <tr>
        <td>60.0</td>
        <td>0.35</td>
    </tr>
  </tbody>
</table>

Figure 6-37 Negative sequence current seen by the negative sequence relay

## 6.5.1.3.2 Transformer energisation (long untransposed line, remote generator)

Untransposed or partially transposed transmission lines can result in the negative sequence current circulation in the transmission system which can be reflected into generators. Additionally, electromagnetic coupling between lines on double-circuit towers can cause excessive negative sequence current component. During system restoration energisation of both circuits of a double-circuit line may not be possible due to the level of line charging and inability of the black start generator to absorb the resulting reactive power. Energisation of a single circuit of the double-circuit lines is considered a typical practice when energising long high voltage transmission lines.

Positive sequence current will flow from generators to rest of the system. Negative sequence current will flow from sources of negative sequence such as untransposed transmission lines and transformer energisation to the generator. Excessive negative sequence current at the network can therefore be reflected at the generator side resulting in spurious tripping of the negative sequence relay.

Figure 6-38 depicts the schematic diagram of the case study where a black start generator is used to energise long sections of EHV transmission network before energising a large network auto-transformer. As shown in Figure 6-39 a sharp second harmonic resonance peak can be observed at both the generator and auto-transformer ends.

Figure 6-40 shows the negative sequence current seen by the negative sequence current relay. In the figure t=55 s and t=65 s indicates energisation of the network auto-transformer and associated line, respectively. As shown in the figure energisation of more than 200 km of transmission lines causes a relatively high continuous negative sequence current of approximately 10% prior to the network auto-transformer energisation.

cigre logo

<page_number>123</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Simplified single line diagram of black start unit energising long sections of transmission network and a large network auto-transformer

Figure 6-38 Simplified single line diagram of black start unit energising long sections of transmission network and a large network auto-transformer

<table>
  <thead>
    <tr>
        <th>Harmonic multiple (50Hz base)</th>
        <th>Remote end (ohms)</th>
        <th>Generator end (ohms)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>0</td>
        <td>0</td>
    </tr>
    <tr>
        <td>5</td>
        <td>~1000</td>
        <td>~1000</td>
    </tr>
    <tr>
        <td>10</td>
        <td>~500</td>
        <td>~500</td>
    </tr>
    <tr>
        <td>15</td>
        <td>~4800</td>
        <td>~4800</td>
    </tr>
    <tr>
        <td>20</td>
        <td>~500</td>
        <td>~500</td>
    </tr>
    <tr>
        <td>25</td>
        <td>~3000</td>
        <td>~3000</td>
    </tr>
    <tr>
        <td>30</td>
        <td>~500</td>
        <td>~500</td>
    </tr>
    <tr>
        <td>35</td>
        <td>~500</td>
        <td>~2200</td>
    </tr>
    <tr>
        <td>40</td>
        <td>~500</td>
        <td>~500</td>
    </tr>
  </tbody>
</table>

Figure 6-39 Harmonic impedance plots at the generator and auto-transformer ends

Negative sequence current seen by the negative sequence relay

Figure 6-40 Negative sequence current seen by the negative sequence relay

## 6.5.2 The use of grid-forming inverters for system restoration

Work is underway worldwide to determine the extent to which grid-forming inverters with black start capability can provide similar capabilities and contributions to those traditionally provided by synchronous generators for restarting large-scale power systems. The example below demonstrates the use of offline EMT modelling for verifying the capability of a grid-forming IBR facility as a black start source.

To assess the ability of an IBR facility to provide such services to the grid, a small test network was set up, as shown in Figure 6-41. The IBR here is assumed to be a BESS. The performance of inverter control in carrying out system restoration is the key interest of studies carried out.

Test network to assess the black start capability of the grid-forming IBR

Figure 6-41 Test network to assess the black start capability of the grid-forming IBR

cigre logo <page_number>124</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

All circuit breakers were assumed open before starting the restoration process. The MVA rating of the IBR and its step-up transformer is 25 MVA, with the step-up transmission transformer rated at 250 MVA, 10 times the IBR rating. The step-down transformer is rated at 500 MVA.

The IBR is started with its service or station load. Subsequently, the breakers B1 to B2 are energised sequentially. With an initial large value of the soft energisation resistance (Rengr), due to the large voltage drop across the resistance, the transformer between B1 and B2 sees a low voltage at its 0.575 kV terminals, thereby reducing the inrush current following the closing of breaker B1.

The next important step in the process is to ascertain the ability of the 25 MVA IBR to energise the 250 MVA transformer by closing breaker B2. Subsequently, energisation of the transmission line, 500 MVA transformer, and load bank bus is undertaken. By this point in the restoration process, the IBR current is at 30% of its rating to energise the cranking path, as seen in Figure 6-42.

A few interesting observations regarding the ability of this 25 MVA IBR to energise the transmission path stand out:

* Due to an initial large value of the soft energisation resistance Rengr, the inverter sees a very marginal inrush current during energisation of the 25 MVA transformer upon closing of B1 at t=6.0s.

* Further, the 250 MVA transformer is energised at a low voltage of 0.3 pu by closing B2 at t=7.0s, which reduces the inrush current by a large amount. This low voltage of 0.3pu is due to the large voltage drop in Rengr. However, once breaker B2 is closed, the value of the resistance is decreased substantially to allow for the voltage at the 500 kV bus to reach 1.0 pu.

* Upon energisation of the transmission line by closing B3 at t=12.0s, 4 Mvar of reactive power is absorbed by the inverter to keep the voltage controlled to the reference value of 1.0 pu. This reactive power is generated by the transmission line as a result of being lightly loaded.

* Subsequent energisation of the 500 MVA transformer by closing B4 at t=17.0s now transiently draws almost 4 Mvar of reactive power from the inverter (with an 8 Mvar swing) as the transformer is energised at close to nominal voltage.

<table>
  <thead>
    <tr>
        <th>Time (s)</th>
        <th>Event</th>
        <th>VB1-IBR (pu)</th>
        <th>VB2-IBR (pu)</th>
        <th>VB5-IBR (pu)</th>
        <th>PB1-IBR (MW)</th>
        <th>IB1-IBR (pu)</th>
        <th>QB1-IBR (Mvar)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>Initial</td>
        <td>1.0</td>
        <td>0.0</td>
        <td>0.0</td>
        <td>0.0</td>
        <td>0.05</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>6</td>
        <td>B1 Close</td>
        <td>1.0</td>
        <td>0.0</td>
        <td>0.0</td>
        <td>0.0</td>
        <td>0.05</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>7</td>
        <td>B2 Close</td>
        <td>1.0</td>
        <td>0.3</td>
        <td>0.0</td>
        <td>1.8</td>
        <td>0.08</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>12</td>
        <td>B3 Close</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>0.1</td>
        <td>4.8</td>
        <td>0.23</td>
        <td>-3.5</td>
    </tr>
    <tr>
        <td>17</td>
        <td>B4 Close</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>4.8</td>
        <td>0.35</td>
        <td>4.2</td>
    </tr>
    <tr>
        <td>20</td>
        <td>Steady</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>1.0</td>
        <td>7.0</td>
        <td>0.29</td>
        <td>-2.2</td>
    </tr>
  </tbody>
</table>

Figure 6-42 Voltage, current, active and reactive power along the energisation path with 25 MVA inverter

While this shows that the IBR can successfully energise a transformer of 10 times its rating, the control gains of the various controllers in the IBR must be appropriately tuned for the system configuration being studied. Sequential energisation of transmission lines and transformers results in a sequential change in effective impedance, thereby introducing a varying phase lag that must be compensated by the IBR controls.

Additionally, as the network is weak during energisation, lower values of active power frequency droop gain and slower PLL response may be required to maintain a stable response. As more resources are

cigre logo 125
<page_number>125</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

energised and the network strength increases, the gains of these controllers can be increased to obtain a faster response. Additionally, a change in the IBR ratings and/or change in the cranking path being followed might require a different set of control gains (or re-tune of the controls) to achieve the same level of stability.

### 6.5.3 Synchronous generator self-excitation due to unexpected disconnection of inductive shunt compensation during soft-energisation

The Finnish transmission system operator has reported [B60] a synchronous generator self-excitation incident which occurred during system restoration field-test. During the tests, a transmission system segment comprising of a 400 kV transmission line that was hundreds of kilometers long, three 400 MVA power transformers and two inductive shunt reactors, about 65 Mvar each, was being energised using a soft-energisation method described in detail in [B28] and [B29]. The schematic diagram of the transmission system is shown in Figure 6-43.

Schematic diagram of the test grid used in the restoration field-tests by the Finnish TSO

Figure 6-43 The test grid used in the restoration field-tests by the Finnish TSO reported in [B60]

In the beginning of the soft energisation procedure, the transmission system segment was energised to about 10 % of the normal operating voltage. In other words, the voltage at the 400 kV system was about 40 kV. At this point, the Station 2 shunt reactor was unexpectedly tripped by the compensated reactor unbalance protection relay. The purpose of the relay is to detect reactor current unbalance which may be an indication of an internal reactor fault. The reactor trip caused a significant capacitive load for the black-start unit which started self-exciting. The self-excitation caused uncontrolled voltage rise in the system and the restoration procedure was aborted [B60].

The process was simulated in advance using EMT simulation software and there was no indication of a shunt reactor trip. The root-cause analysis after the field-tests revealed that the reason for the reactor disconnection was the fixed current compensation term used by the protection relay. The purpose of the current compensation is to compensate for the natural phase unbalance of the shunt reactor. The relay would then monitor the unbalance and trip the reactor if the unbalance increases above the defined threshold setting. However, in this specific type of relay the current compensation was fixed, and configured during the commissioning of the reactor. In other words, it is not dependent from the operating voltage.

When the system voltage was exceptionally low, the reactor current and the natural unbalance currents were small. However, the fixed current compensation at normal operating voltage was still configured in the relay and it caused the relay to erroneously detect a reactor fault and disconnect the reactor from the grid during the critical moments of the system restoration [B60].

It is important to note that technically the protection relay performed correctly. However, the outcome led to disconnection of the critical shunt compensation, and system restoration procedure was aborted.

The incident highlights that it is important to properly consider the details of the protection relays when planning the restoration actions. However, it may not be practically possible to include all the details in the simulation models. For this reason, restoration field-tests are important since the tests may revel issues that are challenging to detect using simulations. In the Finnish case, the incident occurred during system restoration field-tests. This made it possible to gather experience from the issue and revise the protection settings.

cigre logo

<page_number>126</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

## 6.6 Tools used in Control Centres

### 6.6.1 Background

The complexity of power system restoration and the fact that restoration plans cannot cover all conceivable conditions at the time actual system restoration occurs would necessitate the use of supplementary tools to give operators valuable insight on the best alternatives considering the exact system conditions. Tools intended for Control Centres are generally designed with two key purposes in mind:

* Improving awareness by providing additional information about the actual system status, and

* Performing fast dynamic simulation in a given situation to determine a set of adequate subsequent restoration steps to make informed decisions while maintaining all applicable system security criteria.

### 6.6.1.1 Wide-area monitoring systems

#### 6.6.1.1.1 Summary

Understanding system status during restoration is a high priority task to decide which of the already defined restoration plans can be used, and what adjustments might be required. WAMS based on PMUs have been increasingly deployed worldwide by several SOs providing information on power system dynamic response, hence increasing operators' awareness during system intact and contingency conditions. For example, large-scale installation of PMUs in North America has been motivated by the Northeast US blackout in 2003. Some organisations, such as NERC and North American SynchroPhasor Initiative (NASPI), emphasise the impact of PMUs on system restoration.

Compared to traditional SCADA measurements, PMUs capture synchronised voltage phase angle information between different areas. This allows for a more informed decision when re-energising sections of the network and synchronising different islands together. Indeed, WAMS can provide benefit to every stage of system restoration, including preparation, system restoration, and load restoration, examples of which are discussed in [B61], [B62]. These applications can be summarised as follows:

* The primary tasks of the preparation stage are evaluation of the post-disturbance system status and restoration of generating units with initial resources. Practical experiences have already shown that the PMU could support these two tasks significantly: island information in Entergy Power Grid was acquired during Hurricane Gustav on September 1, 2008 [B63] and generator black-start validation was implemented by Salt River Project on April 6, 2005 [B64].

* The goal of the second stage is reintegration of the bulk power network. PMU measurements can assist in monitoring system status and re-synchronisation of islands. During system restoration, PMUs can provide wide-area visualisation and increase state awareness to facilitate system restoration. By combining measurements of voltage, current and frequency and calculating phasors at different locations, PMUs provide a view of an entire region or interconnection. Compared with conventional SCADA systems, which measure once every 1 to 4 seconds, PMUs provide more precise, comprehensive information during each restoration step at much faster rates. A PMU also performs pre- and post-processing of the data collected, including proprietary phasor computation algorithms, anti-alias filtering, and other measures. With real-time data acquisition and analysis, restoration actions can be implemented or modified safely. An automated algorithm for re-energisation of the lost load and re-synchronisation of multiple islands has been discussed in [B62]. Such a tool would assist operators in rebuilding the system again with reduced time.

* In the third stage, the primary objective is to minimise the unserved load. Scheduling of load pickup will be based on response rate capabilities of the available generators. Frequency is an indicator of system response. PMUs can contribute to identification of frequency at each restoration step.

#### 6.6.1.1.2 Practical examples in Indian power system

The synchrophasor initiative in India started in 2010 [B65] with five regional pilot projects whereby PMUs were placed at few of the strategic locations in the regional grids and the PMU measurements were integrated at the regional level. By the end of the year 2015, the total number of PMUs grew to 154 covering 103 substations [B66]. Unified Real time Dynamic State measurement (URTDSM)

Cigre logo 

 <page_number>127</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

Project having 1700 PMU across various 765/400/220 KV substations, covering thousands of transmission lines and HVDCs throughout India is under the final implementation stages with most of the PMUs functional. Due to its enhanced situational awareness capabilities, many applications of PMUs are relevant during system restoration. They are for corrective actions by SOs upon observation of oscillations, resonance and overvoltage or unintended protection system response monitored while restoring; as an aid to frequency matching by monitoring of frequency of different islands; monitoring of Standing phase angle and voltage difference and finally advising the precise timing of synchronisation of islands. Usage for above purposes and others are presently widely prevalent in India. Some of the applications relevant to system restoration are discussed below:

It has often been observed that secondary grid collapse can occur during restoration due to line overloads or overvoltage disconnections or angular imbalance during restoration phases. This may lead to secondary islanding situations and such information is very crucial to the operator to promptly devise alternative paths to synchronise the separated regions. Such conditions may be detected by monitoring the phase angle difference between PMU placed in two nodes in two different islands, which will be sawtooth in shape.

## 6.6.1.2 Dynamic security assessment

Control room operators typically have tools such as Energy Management Systems (EMS) that allow for real-time visibility of power system status and support basic load-flow analysis. There may be some analysis of dynamic events natively supported in these tools, but the representation of system dynamics limitations typically considered during normal system operation is usually not available during system restoration.

DSA tools can sometimes provide specific recommendations to SOs. This is particularly useful if predefined PSR strategies cannot be applied or are only partly applicable. This could happen, for example, when physical damage has occurred to some of the transmission or distribution network elements that were part of pre-studied restoration path. These tools rely on a state-estimator and require additional data such as high-resolution frequency measurements, the states of power plants, and ideally load dynamics behaviour. The residual load behaviour can be estimated by distribution system operators using residual load models for cold-load pickup and distributed energy resources. Time-domain simulations are then performed with different contingencies which are based on current steady-state of the restored power system, e.g., the result of the state estimation, and a risk assessment is provided to SOs.

Determining optimal restoration paths for any what-if scenarios is a decision tree of a very high dimension. A global optimisation of the entire path is technically possible. Local optimisation of the entire process using heuristic methods is not practical due to calculation time required for a complete assessment of the local optimisation problem. A step-by-step approach can be used to calculate one step into the future. For this purpose, the current system status is analysed, and possible options are calculated and evaluated with regard to their impact on the system. Decisions violating security constraints are discarded. A risk averse approach is often applied to cater for modelling inaccuracies and demand/generation forecasts.

Although fast, DSA tools are not always able to analyse and recommend safe and efficient operational responses to events for control room operators, particularly in determining how to securely manage the system with high levels of IBR (such as wind, solar and batteries) and how to conduct a system restart precisely and most confidently should a portion of the system collapse. Overall limited experiences have been reported on the use of DSA tools for system restoration purposes. Reference [B67] discusses the use of DSA for verifying SOs’ planned restoration controls, before any actions are taken.

An enhancement of conventional DSA is a concept sometimes referred to as a digital twin of power system combining dynamic simulations and sensor data analysis is introduced and several possible applications for SOs in the control room [B68].

A Digital Twin (DT) is often referred with a virtual representation of a physical system for analysis purpose. According to [B68], this concept, which is referred to as dynamic digital mirror (DDM), builds the foundation for model dependent, predictive applications in future Control Centres. One possible usage for a DDM is the decision support for the operators in the control room [B68], which also allows a decision support for power system restoration.

The DDM according to [B68] can mirror the dynamic behavior of the power system simultaneously to the real power grid. Figure 6-44 shows a schematic overview of the control room implementation utilising a DDM. As shown in Figure 6-44 the DDM has the ability emulate measurement data (marked

cigre logo <page_number>128</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

as virtual sensors) and communicate that with the control room. As discussed in [B68], the DDM receives also data from physical grid to mirror the actual system state. The control room in Figure 6-44, only displays exemplary functionalities like the SCADA, network analysis or DSA. In contrast to the analysis and guidance systems in the control room, the DDM has a bidirectional communication interface to the control room. This allows for example that the operator can send commands, like e.g., switching commands, to the DDM and see the dynamic behavior of the power system before sending real command to the assets. The benefit of the DDM is in the dynamic time-domain simulation because dynamic effects like power oscillations or voltage stability phenomena are considered and the operators, or for example a DSA, can check if the system will be stable or even not. Therefore, the operator can pre-check all control operations and check if any of them would lead to stability problems.

```mermaid
graph TD
    subgraph Control_Room [Control Room]
        direction LR
        subgraph SCADA [SCADA]
            S1[Operation]
            S2[Receive MeasurementSend Commands]
        end
        subgraph Network_Analysis [Network Analysis]
            N1[Operation]
            N2[Steady-State Performance]
            N3[Steady-StateState Estimation]
        end
        subgraph DSA [DSADynamic Security Assessment]
            D1[Operator Awareness]
            D2[Dynamic, ProtectionPerformance]
            D3[Security Assessment]
        end
        SCADA --> Network_Analysis
        Network_Analysis --> DSA
    end

    subgraph Physical_Grid [Physical Grid]
        Sensor_L[Sensor]
        Sensor_R[Sensor]
    end

    subgraph DDM [Dynamic Digital Mirror - DDMReal Time Simulation Environment]
        VS_L[Virtual Sensor]
        VS_R[Virtual Sensor]
    end

    Control_Room <--> Physical_Grid
    Control_Room <--> DDM
    Physical_Grid <--> DDM
```

Figure 6-44: Schematic view of the DDM in control room

In case of power system restoration, the operator has the opportunity with a DDM to approve restoration plans by applying all measures in the DDM and analyzing the system response of the DDM. Therefore, it is not necessary to simulate the network dynamic simultaneously to the real time operation, which is contrary to the concept of [B68] In this case it would be possible to use a dynamic initialised snapshot for the DDM, which for example can be a result of DSA. The important ability for the DDM in case of power system restoration are the bidirectional communication interface to the control room, which allows the operator to digitally connect and power up all assets within the control room.

If SOs restore their system by energising the components, a DDM can be useful for example to pick up adequate loads for the current grid connected power plants as well as validating the feasibility of restoration plans. Since the DDM mirrors the physical grid, operators also have information about the energy consumption of loads before they were disconnected from the grid. When used for system restoration, a DDM allows the operator to digitally restore the power system and check if all generation units can manage the restoration phase. Figure 6-45 shows a scheme for a system restoration using a DDM. As shown in the exemplary single line diagram of Figure 6-45, some parts of the system are not energised. Without a DDM in the control room, the operators are only able to directly energise the network elements according to a predefined plan, with the risk that the dynamic behavior of the generators and loads can lead to stability problems. In case of a DDM, the operators would also be able to digitally perform their switching commands and check the system response of the DDM and check if all voltages and currents are within their limits and that no further problems would result. The consideration of the system dynamics within the DDM is especially beneficial since dynamic effects in the power-up phase of generators can be critical. DDM can also be further enhanced by incorporating protective relaying considerations.

cigre logo <page_number>129</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

```mermaid
graph TD
    CR[Control Room]
    PG[Physical Grid]
    DDM[DDM]
    
    CR <-->|Sensor Data| PG
    CR <-->|Virtual Sensor Data| DDM
    
    subgraph DDM_Restoration [DDM for Network Restoration]
        direction TB
        L1[Digitally check restoration plan]
        L2[Select adequate loads for current generation]
        L3[Perform switching commands in DDM]
        L4[Analyze system response]
        L5[Check if generators are able to energize the lines]
    end
```

Figure 6-45: System restoration using DDM

### 6.6.1.3 RTS

RTS can be used to assist with rapid assessment of decisions during system restoration in response to unknown events and operating scenarios. By providing the maximum level of modelling detail that an EMT model affords, operators and planners can understand the full impact that contingency events or decisions can have on the stability of the system, near-instantly. Key advantages compared to DSA are applications involving IBR during restoration, or where interactions between primary power system components and protection systems become important.

With non-trivial effort, such RTS may also be extended to include perpetual simulations with network conditions updated from live feeds of network data, allowing operators to spawn highly detailed "what if" scenario analyses at any moment.

## 6.6.2 Operators' training

### 6.6.2.1 Purpose

An operator training simulator (OTS) is a powerful tool used in well-designed training programs for Control Centre staff to gain operational knowledge and skills to practically manage the power system.

The general objective of an OTS is to display the power system and its performance from the Control Centre's operational view. While SCADA and EMS functionalities are used during real time operation in the Control Centre the OTS is used offline. The offline tasks performed reach from post-mortem studies, testbed for implementations of equipment and functionalities, development and verification of procedures, preventive situation determination up to training of Control Centre staff. Especially scenarios which could only hardly experienced in real life (e.g., restoration after severe disturbance) a high-fidelity simulation of an OTS is an added value for the overall power system performance.

### 6.6.2.2 OTS components

Keeping in mind the OTS has no connection to the real world via telemetric lines to receive data from or to control real life equipment, the operational realism is gained by connecting the SCADA/EMS environment to simulation models. To cover the requirements of operational realism the OTS needs as shown in Figure 6-46 replicas of

* the power system under regard including generation, load and power exchanges with external power systems,

* remote transfer capabilities representing ICT (information and communication technology)

* and SCADA/EMS functionalities representing the Control Centre environment,

* a time-controlled calculation mechanism representing continuous simulation of the process.

cigre logo

<page_number>130</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

```mermaid
graph TD
    subgraph Process
        subgraph Operational_realistic_simulation [Operational realistic simulation]
            direction LR
            subgraph Power_system [Power system SCADA timeframe]
                External_System[External System] --- Grid
                G((G)) --- Grid
                L((L)) --- Grid
            end
            Power_system <--> ICT <--> Control_centre[Control centre]
            Remote_transfer[Remote transfer] --- ICT
            SCADA_EMS[SCADA/EMS functionalities] --- Control_centre
        end
    end
```

Figure 6-46: Components of operational realistic simulation

The appropriate and efficient use of the OTS performing operational tasks strongly depends on the modelled components, their design and level of detail. In addition, the data needed and its management is a critical factor. Furthermore, trainer functionalities comprising the development of initial base case situations and timeline scenarios, their application and storage as well as training session control (e.g., start, stop of simulation, rewind, forward in the scenario), dynamically manipulation (e.g., system state, generation and load schedules), training session documentation and evaluation are OTS specific and not common to SCADA/EMS. To deliver a realistic Control Centre view the OTS must cover the phenomena occurring during system operation as shown in Figure 6-47.

```mermaid
graph TD
    subgraph SCADA_timeframe [SCADA - timeframe]
        direction LR
        A[Electro-magnetic phenomena] --- B[Electro-mechanical phenomena] --- C[Voltage control] --- D[Primary control] --- E[Secondary control AGC] --- F[Thermodynamik]
        G[Protection] --- H[Operator performed actions] --- I[Start Hydro/GT/RES units] --- J[Warm start thermal units] --- K[Cold start thermal units] --- L[Operational planning] --- M[Maintenance]
    end
    
    subgraph Time_Scale [Time Scale]
        direction LR
        ms[milliseconds] --- s[seconds] --- min[minutes] --- h[hours] --- d[days]
    end

    subgraph Dynamics
        direction LR
        short[short-term dynamics]
        mid[Mid-term dynamics]
        long[Long-term dynamics]
    end
```

Figure 6-47: Phenomena of interest for OTS view

## 6.6.2.3 OTS design

To gain this objective it is required to replicate the physical behaviour of the power system as well as the condition based and event-based performance of primary and secondary power system equipment including their control possibilities (SCADA/EMS functionality). The representation of the physical system behaviour is based on a load flow calculation, which is fed by the system topology including calculation parameters and generation and load data as shown in Figure 6-48.

```mermaid
graph TD
    PV[PV-nodes• Generation scheduleP; Q; Qmin; Qmax;] --> G((G))
    G --> Grid
    Ext[External System] --- Grid
    Grid --- L((L))
    L --- PQ[PQ-nodes• Load scheduleP; Q;]
    
    Ref[Reference-node Slack• Power exchange schedule] --> Grid
    
    Grid --> Topo[Topology evaluation]
    Topo --> Matrix[Matrix• Series branch• Shunt branch]
    Matrix --> LF[Load flow calculationSingle phase 1-SystemThree phase 1/2/0-System]
```

Figure 6-48: models and data used for OTS design

cigre logo <page_number>131</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

The calculation results are transferred to the SCADA/EMS and are displayed as measurement values in the operational diagrams (e.g., substation diagram). Using the SCADA control facilities operational actions (e.g., switching, transformer tap changing) performed change the system topology.

As shown in Figure 6-48 the technical performance of PV-nodes, PQ-nodes are described using schedules. These could be replaced by detailed dynamic models.

Additional functionalities (e.g., threshold limit violation detection) and models (e.g., fault-protection, parallel switching device) triggered by events or creating new events could be added to this principal design. Fault protection models can be included ranging from logically based decision making sending the trigger signal to the related switchgear to elaborated protection models based on short circuit calculation.

To connect these equipment models including protection models to the SCADA/EMS environment the ICT connections for remote transfer must be modelled. A simple coupling is reached by sending pseudo remote control telegrams.

The implementation of specific models and their level of detail is not limited. At least it is important that all models used and especially the interaction between models and the coupling to SCADA/EMS including data transfers and data management fits into the SCADA timeframe to create operational realism. Limiting factors are the available calculation capacity (e.g., resolution of transient phenomena) and more often the availability of data needed to parameterise the implemented models (e.g., protection relays, specific generation data, specific load data such as CLPU).

### 6.6.2.4 OTS design types

In general, two different design types of OTS are available. The ‘attached’ OTS make use of the original hardware and software of the Control Centre’s SCADA/EMS. The ‘standalone’ type uses its own hard- and software and is independent from the Control Centre environment. Both have their advantages and their challenges when implemented in operator training.

The attached type uses a replica of the original SCADA/EMS functionality including its power system representation. This is an advantage in training where one to one representation and functionality is required, like in initial training for operators starting their job in the Control Centre.

Standalone types are not limited to a specific Control Centre and could be employed in training tasks which requires a broader scope of the power system, like training across Control Centres. Compared to the attached type, the standalone type uses its own SCADA/EMS including data base and event management.

## 6.7 Restoration process documentation tools used for planning and investment decision makings

### 6.7.1 Investment decision making

When intending to plan for future black start needs in the power system many different future possible scenarios will need to be addressed, each requiring a black start solution measured against a black start standard. To guide future investment decisions a Monte-Carlo method has been derived by National Grid ESO. This is a bespoke piece of software capable of taking a range of inputs. The model is a computational tool which uses restoration pathways themselves proved feasible through network modelling, such as those we will produced as an output from research. The model runs simulations of system black out across random time periods and overlays a wide range of user inputs (such as market-based information, operational conditions data, human factors, etc.). Using the @Risk Monte-Carlo sampling software it simulates a particular restoration sequence which it repeats many time times to map a wider restoration envelope spanning a range of eventualities across any given year or season. Thus, by quantifying various pathways to restoration a statistical measure of how likely success is obtained, rather than relying on theoretical proof that a restoration plan is feasible. The restoration target can be set to the black start standard to ensure necessary pathways are utilised to ensure the standard is maintained at all times.

### 6.7.2 Optimisation

One of the challenges in developing new restoration plans is to examine numerous possible restoration scenarios and paths, and to identify those solutions that are optimal and technically feasible. Analytical planning support tools are intended to perform the following three activities:

* Identify the location and size of new black start resources to meet restoration criteria and objectives.

cigre logo

<page_number>132</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Determine an optimal suitable energisation sequence of non-blackstart generators and transmission paths, starting from black start generators, to build active power capability as fast as possible and restore critical loads.

* Ensure feasibility of the restoration sequence found by leveraging available generation, dispatchable loads and reactive power resources.

Several approaches and analytical tools have been used in different countries to develop restoration strategies and to support system planners to be able to sift through numerous possible restoration scenarios and paths. This chapter discusses examples of two such restoration tools, used by some of the SOs in North America, to answer the above questions. These tools include System Restoration Navigator (SRN) and Optimal Blackstart Capability (OBC), which are described below.

### 6.7.2.1 System Restoration Navigator (SRN) Tool

SRN is primarily intended for developing new system restart plans and to review and update existing plans [[B69]]([B69]), [[B70]]([B70]). The main goal of the SRN is to find the optimal paths to energise non-blackstart generator units and/or critical loads considering the operational constraints of both generation and transmission network. During early restoration, as the system is lightly loaded, high voltages are of major concern. To find a transmission path for cranking a non-blackstart unit or a critical load, the charging current of each line is calculated. A path with the least charging current is selected to be energised. Alternatively, to find a path with the least switching time, the switching time of the line can also be used as a weight. The shortest path algorithm for weighted undirected graph can be applied to find the path with least total weights. To satisfy the operating constraints, active and reactive outputs of generating units are adjusted and some non-critical load or dispatchable loads may have to be picked up. This is achieved by running Optimal Power flow (OPF) on each restoration step. For the optimal cranking path, as devised by SRN, time-domain simulations are then carried out to ensure satisfactory transient performance during energisation of large motor loads, transformers and transmission lines.

### 6.7.2.2 Optimal Blackstart Capability (OBC) tool

One of the system technical requirements usually considered by system planners is the black start capability [[B71]]([B71]). This is to determine whether it is helpful to install additional black start generators to accelerate the restoration process. There is a need to evaluate the installation strategy of both placement and size of new black start generators and quantify the benefits with the appropriate criteria. The OBC tool is designed to assess the effectiveness of the existing black start resources and to identify new locations/size for additional black start resources. Figure 22 shows a sample result of a simulation performed using OBC tool to identify the optimal size of a potential black start resource at a given location. It can be seen from the figure that the restoration time is reduced by increasing the size of the black start unit to 60 MW. However, any further increase in size has no impact on restoration time.

<table>
  <thead>
    <tr>
        <th>Additional Blackstart Capability (MW)</th>
        <th>Restoration Time (min)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>0</td>
        <td>195</td>
    </tr>
    <tr>
        <td>15</td>
        <td>195</td>
    </tr>
    <tr>
        <td>30</td>
        <td>185</td>
    </tr>
    <tr>
        <td>45</td>
        <td>185</td>
    </tr>
    <tr>
        <td>60</td>
        <td>175</td>
    </tr>
    <tr>
        <td>75</td>
        <td>175</td>
    </tr>
    <tr>
        <td>80</td>
        <td>175</td>
    </tr>
  </tbody>
</table>

Figure 6-49: Sample simulation to identify optimal black start size at a given location

CIGRE logo

<page_number>133</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 7. Conclusion

This section summarises the conclusions of this TB as follows:

* Impact of reduced number of online synchronous generators

    - A reduction in the number of traditional black start generators, and resultant impact on the diversity and capability of the options, including impacts on ability to restart the grid and supply load. It is not guaranteed that these traditional black start generators would continue to exist or be available for black start functions in future.

    - A reduction in the number of baseload non-blackstart synchronous generators with multiple effects:

        - When offline these units can take up to five times longer to restart compared to a restart when they were online before the blackout.

        - Reduced load restoration capability as often most of the demand is supplied by these baseload units.

    - Reduced network support capability as many of these non-blackstart units provide positive contribution to the voltage and frequency control, and system strength and inertia support in addition to the MW generation.

For these reasons it is essential to a variety of consider other options for system restoration.

* IBR role during system restoration

    - Both the grid-following and in particular the grid-forming inverters can have a much more substantial role during system restoration than they currently have, including in both grid and supply reconstruction. The use of the grid-forming inverters, in particular using BESS, was presented with both the simulation studies, and practical examples of testing and their ongoing use not just to self-start themselves but to perform the functions that a synchronous generator can fulfil in terms of energising wider power system and other generation. The TB has also discussed the criteria for deciding on how to progressively bring online grid-following inverters such as wind farms and LCC HVDC links to ensure their stability can be maintained.

        - It is anticipated that in most power systems worldwide transmission connected IBRs will have a bigger role to play during system restoration. Key reasons include the presence of larger and more capable transmission-connected installations, and the relative ease of restoration compared to the distribution system as many power systems around the world are experiencing increased uptake of different types of DER (see below).

        - To optimise the benefits provided by intermittent IBRs such as wind and solar, there is a need for BESS of both grid-following and grid-forming types due to the energy storage capability they provide, hence enhancing the reliability and consistency of the restoration with high IBR shares.

* The impact of distributed energy resources

    - DER (in particular the non-controllable forms) can cause two significant challenges during restoration load pick-up including both during very early stages (CLPU) and subsequently as more loads are picked up.

        - Reducing the load required for stable operation of large synchronous generators, especially coal fired stations. At the worst case if DER offsets significant load, synchronous generators would need to be turned off to match the net load conditions.

        - De-stabilising impact of non-controllable DER on synchronous generators during cold load pick-up such that a synchronous generator could suddenly pick up a much larger DER size than the load connected to the same feeder.

These mean that with significant penetration of DER such as DPV, certain restoration pathways may not be possible, and restart may eventually become impossible during daylight hours unless mitigation measures are implemented. Detailed modelling and

Cigre logo <page_number>134</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

analysis including considerations for the control system response of IBR-based DER and option development for the mitigation measures required is therefore crucial as otherwise system restoration could be severely impacted.

🢒 However, it is important to note that DER can also be utilised to assist during system restoration, especially larger units whether synchronous or IBR-based. This approach has already been applied in the UK details of which were presented in the TB.

* The need for clear and upfront technical performance requirements

🢒 Understanding power system restoration needs, with rapidly changing power systems and generation mix, will provide insight into the necessary modifications in the design of new IBRs yet to be connected. Retrofitting the capability after a few years will be significantly more expensive if possible at all. The same applies to network elements, such as protective relays. There is a need to develop more specific technical and regulatory requirements, grid codes and tariffs for the expected performance of grid-forming and grid-following inverters during system restoration. This is recognising that black start conditions are vastly different and more onerous compared to system normal conditions, and as such additional capabilities, beyond the self-start ability, will likely be required which are not needed during normal operating conditions. It is also important to identify the extent to which IBR will need to emulate the natural and inherent response of a synchronous machine during system restoration, avoiding expensive and unnecessary cost of additional hardware for the IBR.

* Importance of physical testing of system-wide restoration capability

🢒 Several examples were presented in the TB signifying the importance of conducting black start tests to assess the collective capability of the black start source and the surrounding network rather than focusing on the black start source only. Most case studies presented uncovered some unknowns and teething issues whose resolution permitted system operators to repeat the tests successfully. Identifying such network and generator interaction issues during an actual blackout event could be very costly potentially hindering the successful implementation of restoration plans.

* Impact of cyberattacks on system restoration

🢒 SOs, DSOs and other parties are developing and implementing sophisticated IT-solutions not only to make and keep this complex system working but also to find the limits for maximum use of the system. Most of these systems are interacting with each other or with systems connected to the transmission system leading to a complex CPS. These complexities are further exacerbated by changes in the generation mix and consumer preferences among other factors. The risk of a serious interruption of the power is increasing for the following reasons:

* Increasing cyber threat towards critical infrastructures including the electricity system, especially by state-backed actors.

* Increasing attack surface. The fast digitalisation of the transmission system and the expanded system services offer an increasing variety of attack possibilities.

* A cyber-attack is not the only threat of an increasing number of (complex) cyber systems. They can also fail due to software bugs or human errors.

* The complexity of the system and the high dependency on cyber systems makes the operation of the system without these cyber systems already highly difficult.

🢒 The following topics were identified of particular importance:

* Structured cyber risk management

A better view of cyber risks in relation to the electrical system is needed to avoid blind spots and to prioritise mitigating measures.

* Controlling the electrical system when the SCADA system is not available

* Modelling the cyber part of the CPS

cigre logo <page_number>135</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

* Training of operators and IT experts for blackout conditions and include their role in the restoration plan operational documents

▪ Increasing need to perform detailed power system modelling and simulation

🢒 Fundamental to analysing most phenomena during system restoration and developing system restart plans are offline EMT simulation tools. These tools have been very widely used worldwide for black start studies, because the key phenomena of importance cannot be studied adequately with other simulation tools. Increased uptake of IBR and their more complex dynamic responses would further necessitate the need for EMT modelling. The need for additional studies when integrating IBR in system restoration was discussed, and several simulation case studies were presented. Similar to the physical testing of system-wide black start capability, the use of wide-area EMT simulation was shown to be an effective tool in pre-emptively identifying teething issues and make the necessary modifications to avoid the occurrence of such issues in practice. Modelling and simulation, and physical testing can be used complementarily where simulation results can be validated against the actual test results, and thereafter using the simulation models to assess some of the what-if scenarios which may not be practicable to test in the real system.

🢒 Wide-area EMT models comprising up to several hundred dynamic models and several thousand busbars have been successfully developed and tested [B52]. They are currently in use for a range of applications including generator connection studies, and power system planning and operation. Whilst these models are currently in use in a few countries only, it is expected that several other countries especially those experiencing a rapid IBR uptake will develop and use these models in the next 2-5 years. These wide-area models will be very useful for assessing interactions between power system equipment during system restoration especially as the system dynamics become more complex as mentioned above.

🢒 The advantages and applications of RTS – including the use of hardware-in-the-loop approach allowing a hybrid use of simulation models and hardware – were discussed, and a few examples were presented including the use for testing relay performance during system restoration.

▪ Control Centre applications

🢒 Faster and more informative analytical tools with focus on Control Centres were then discussed. The tools include WAMS, DSA, OTS and RTS. Practical examples of using these tools for system restoration purposes are currently limited. However, rapidly changing power system and generation mix worldwide should encourage the development and use of such tools to better understand and manage their impact on various aspects of power system technical performance during system restoration.

cigre logo

<page_number>136</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

# 8. References

[B1] M. M. Adibi et al, Power System Restoration Methodologies and Implementation Strategies, Wiley IEEE Press, 2010

[B2] A. P. Guarini, F.S. Eloy, F.R.M. Alves, “Brazilian Interconnected Power System – Criteria and Actions to Improve the Restoration Process”, C2-104 Report, Biennial Cigré 2018, Paris, France

[B3] Report on the Grid Disturbances on 30th July and 31st July 2012, CERC, available at [https://cercind.gov.in/2012/orders/Final_Report_Grid_Disturbance.pdf](https://cercind.gov.in/2012/orders/Final_Report_Grid_Disturbance.pdf)

[B4] Report on Blackout in Türkiye on 31st March 2015, ENTSO-E, available at [https://docstore.entsoe.eu/Documents/SOC%20documents/Regional_Groups_Continental_Europe/20150921_Black_Out_Report_v10_w.pdf](https://docstore.entsoe.eu/Documents/SOC%20documents/Regional_Groups_Continental_Europe/20150921_Black_Out_Report_v10_w.pdf)

[B5] Black system South Australia 28 September 2016, available at [https://www.aemo.com.au/-/media/Files/Electricity/NEM/Market_Notices_and_Events/Power_System_Incident_Reports/2017/Integrated-Final-Report-SA-Black-System-28-September-2016.pdf](https://www.aemo.com.au/-/media/Files/Electricity/NEM/Market_Notices_and_Events/Power_System_Incident_Reports/2017/Integrated-Final-Report-SA-Black-System-28-September-2016.pdf)

[B6] B. Badrzadeh, Workshop – Large Disturbances – System Operation and Market Performance, 27 August, CIGRE Session Paris 2018

[B7] J. D. Macêdo, Workshop – Large Disturbances – System Operation and Market Performance, 27 August, CIGRE Session Paris 2018

[B8] Technical Brochure 712 (2017) System restoration procedure and practices, WG C2.23, www.e-cigre.org

[B9] Technical Brochure 833 (2021) Operating strategies and preparedness for system operational resilience, WG C2.25, www.e-cigre.org

[B10] Pacific Northwest National Laboratory, Electric Grid Blackstart: Trends, Challenges, and Opportunities, April 2022.

[B11] S. Imai, D. Novosel, D. Karlsson and A. Apostolov, "Unexpected Consequences: Global Blackout Experiences and Preventive Solutions," in IEEE Power and Energy Magazine, vol. 21, no. 3, pp. 16-29, May-June 2023.

[B12] F. Capitanescu, "Are We Prepared Against Blackouts During the Energy Transition?: Probabilistic Risk-Based Decision Making Encompassing Jointly Security and Resilience," in IEEE Power and Energy Magazine, vol. 21, no. 3, pp. 77-86, May-June 2023.

[B13] R. Robertson and T. Boston, “The utility operational response to the 14 August 2003 blackout: Analysis and case studies,” IEEE Power Energy Mag., vol. 21, no. 3, pp. 43–50, May/Jun

[B14] J. Giri, "Real-Time Grid Management: Keeping the Lights On!," in IEEE Power and Energy Magazine, vol. 21, no. 3, pp. 51-60, May-June 2023.

[B15] A. Bose, R. Podmore and U. Spanel, "Challenges in Operator Training: Avoiding Blackouts in the Evolving Power Grid," in IEEE Power and Energy Magazine, vol. 21, no. 3, pp. 61-69, May-June 2023.

[B16] C. Hardt, D. Premm, P. Mayer, F. Mosallat, S. Goyal, “Practical experience with mitigation of sub-synchronous control interaction in power systems with low system strength”, *CIGRE Science & Engineering*, vol 21, no. June 2021

[B17] Integrating Inverter-Based Resources into Low Short Circuit Strength Systems, Reliability Guideline, North American Electric Reliability Corporation (NERC), December 2017

[B18] S. Huang, J. Schmall, J. Conto, J. Adams, Y. Zhang and C. Carter, "Voltage control challenges on weak grids with high penetration of wind generation: ERCOT experience," 2012 IEEE Power and Energy Society General Meeting, 2012, pp. 1-7, doi: 10.1109/PESGM.2012.6344713.

cigre logo <page_number>137</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

[B19] A.P. Guarini, N.C. Maciel, G.N. Taranto, “Brazilian Interconnected Power System - The Use of Wind Power Farm in the Restoration Process”, C2-C6-302 Report, Biennial Cigré 2020, Paris, France

[B20] M. Bahrman and P. -E. Bjorklund, "The New Black Start: System Restoration with <u>Help from Voltage-Sourced Converters," in IEEE Power and Energy Magazine, vol. 12, no. 1, pp. 44-53, Jan.-Feb. 2014</u>

[B21] T. Midtsund, A. Becker, J. Karlsson, K. A. Egeland, “A Live Black-start Capability test of a Voltage Source HVDC Converter” 2015 CIGRÉ Canada Conference

[B22] N. MacLeod, N Cowton, J. Egan “System Restoration Using the Black Start Capability of the 500MW Eirgrid East- West VSC HVDC Interconnector”

[B23] Cold Load Pickup Issues, IEEE PES PSRC Working group D1, 2004

[B24] "IEEE Standard for Interconnection and Interoperability of Distributed Energy Resources with Associated Electric Power Systems Interfaces," in IEEE Std 1547-2018 (Revision of IEEE Std 1547-2003), vol., no., pp.1-138, 6 April 2018

[B25] C. Hachmann, M. Valov, G. Lammert, W. Heckmann und M. Braun, “Unterstutzung des Netzwiederaufbaus durch Ausregelung der dezentralen Erzeugung im Verteilnetz” Konferenz Zukunftige Stromnetze fur erneuerbare Energien Berlin, January 2018

[B26] AEMO, ‘Behaviour of distributed resources during power systems disturbances - Overview of key findings’, May 2021 [https://aemo.com.au/-/media/files/initiatives/der/2021/capstone-report.pdf?la=en&hash=BF184AC51804652E268B3117EC12327A]

[B27] Technical Brochure 733 (2018) System operation emphasizing DSO/TSO interaction and coordination, JWG C2/C6.36, www.e-cigre.org

[B28] A.-J. Nikkilä, A. Kuusela, M. Weixelbraun, L. Haarla, M. Laasonen, A. Pahkin. ” Fast restoration of a critical remote load area using a gradual voltage build-up procedure”, IET Gener. Transm. Distrib., 2020, Vol. 14 Iss. 7, pp. 1320-1328.

[B29] A.-J. Nikkilä. “Power system restoration after a system level blackout: Measures for system operation to manage technical uncertainties during the bottom-up restoration of a transmission network”, Doctoral Dissertation, Tampere University, Finland, 2022, [https://urn.fi/URN:ISBN:978-952-03-2507-7](https://urn.fi/URN:ISBN:978-952-03-2507-7)

[B30] DNV GL: ‘Reducing the risks of network restoration – DNV GL's soft energisation approach’ (DNV GL, Oslo, Norway, 2016)

[B31] Z.S. Joukhah: ‘Operation of HVDC converters for transformer inrush current reduction’. PhD thesis, Universitat Politecnica de Catalunya, Barcelona, Spain, 2017

[B32] S. Li, M. Zhou, Z. Liu, J. Zhang and Y. Li, "A study on VSC-HVDC based black start compared with traditional black start," 2009 International Conference on Sustainable Power Generation and Supply, 2009, pp. 1-6

[B33] P. Van Meirhaeghe, F. Villella, B. Rennings, M. Livrozet and M. Locht. “A full-scope live system restoration test of an HVAC network using an HVDC VSC”, CIGRE conference, Ljubljana, June 2021

[B34] E. J. Dolan, D. A. Gillies and E. W. Kimbark, "Ferroresonance in a Transformer Switched with an EHV Line," in IEEE Transactions on Power Apparatus and Systems, vol. PAS-91, no. 3, pp. 1273-1280, May 1972

[B35] D. A. N. Jacobson, L. Marti, R. W. Menzies, “Modelling ferroresonance in a 230 kV Transformer-Terminated Double-Circuit Transmission Line”, International Conference on Power Systems Transients, Budapest, Hungary, 1999.

[B36] R. Rogersten and R. Eriksson, "Dealing with Ferroresonance in Series-Compensated Power Systems: An Operational Guideline," IEEE PES Innovative Smart Grid Technologies Europe, 2021.

[B37] Technical Brochure 569 (2014) Resonance and Ferroresonance in Power Networks, WG C4.307, www.e-cigre.org

cigre logo <page_number>138</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

[B38] A.-J. Nikkilä, A. Kuusela, A. Harjula, T. Rauhala, L. Haarla, “Ferroresonance and subsequent sustained parallel resonance occurrence during power system restoration: analyses for system operation”, CIGRE Science & Engineering, vol. 21 pp. 70−92, June 2021.

[B39] Central Electricity Regulatory Commission (Indian Electricity Grid Code) Regulations 2010 (as amended) (http://cercind.gov.in)

[B40] U. K. Verma, et al, "Black start Drill in Eastern Regional Power System-Case study of Teesta V", 6th International Conference on Power System Protection and Automation, January 2014

[B41] M. M. Adibi, R. J. Kafka, S. Maram and L. M. Mili, "On Power System Controlled Separation," in IEEE Transactions on Power Systems, vol. 21, no. 4, pp. 1894-1902, Nov. 2006

[B42] A. Gartia, V. Pandey, A. P. Das and P. K. Prajapati, "Black Start Exercise – Experience & Learning over past 7 years in Western Region, India," 2018 20th National Power Systems Conference (NPSC), 2018, pp. 1-6

[B43] RTE France website, Energy Storage: Experiment RINGO in Vingeanne, 2021, link, Accessed on 7/7/2021

[B44] H. Saad, V. Rudan, F. Pezet, A. Verdicchio, S. Subrin, Y. Vernay, P. Nguyen, G. Postiglione, S. Lima Barroso Pereira, S. Abibou, M. Aguado, "Experience and EMT Study for Onsite Grid Forming Test Using BESS – RINGO Black Start Project", 21<sup>st</sup> Wind and Solar Integration Workshop, October 2022, Netherlands.

[B45] National Grid ESO Distributed Restart ‘Power Engineering Trials - Demonstration of Black Start from DERs (Live Trial Report) Part 1’ ]. [https://www.nationalgrideso.com/electricity-transmission/document/226951/download]

[B46] C. C. Liu, A. Stefanov, J. Hong, and P. Panciatici, “Intruder in the Grid,” IEEE Power and Energy Magazine, Jan/Feb 2012, pp. 58-66.

[B47] C. C. Sun, A. Hahn, and C. C. Liu, “Cyber Security of a Power Grid,” Int. J. Electrical Power and Energy Systems, vol. 99, Jan 2018, pp. 45-56.

[B48] C. -W. Ten, C. -C. Liu and G. Manimaran, "Vulnerability Assessment of Cybersecurity for SCADA Systems," in IEEE Transactions on Power Systems, vol. 23, no. 4, pp. 1836-1846, Nov. 2008

[B49] C. -W. Ten, J. Hong and C. -C. Liu, "Anomaly Detection for Cybersecurity of the Substations," in IEEE Transactions on Smart Grid, vol. 2, no. 4, pp. 865-873, Dec. 2011

[B50] J. Hong, C. -C. Liu and M. Govindarasu, "Integrated Anomaly Detection for Cyber Security of the Substations," in IEEE Transactions on Smart Grid, vol. 5, no. 4, pp. 1643-1653, July 2014

[B51] C. C. Sun, R. Zhu, and C. C. Liu, “Cyber Attack and Defense for Smart Inverters in a Distribution System,” CIGRE Symposium, Study Committee D2, Helsinki, Finland, June 2019.

[B52] Technical Brochure 881 (2022) Electromagnetic transient simulation models for large-scale system impact studies in power systems having a high penetration of inverter-connected generation, WG C4.56, www.e-cigre.org

[B53] Delfino, B.; Denegri, G.B.; Invernizzi, M.; Morini, A.; Cima Bonini, E.; Marconato, R.; Scarpellini, P., "Black-start and restoration of a part of the Italian HV network: modelling and simulation of a field test," IEEE Transactions on Power Systems, vol.11, no.3, pp.1371,1379, August 1996

[B54] S. Turner, "Black start generator protection considerations," 2010 63rd Annual Conference for Protective Relay Engineers, 2010, pp. 1-5

[B55] Yu Cui, Guo-ping Yan and Jin-guan Liu, "Protection performance analysis and settings during power black-start of northern Jiangsu district," CICED 2010 Proceedings, 2010, pp. 1-4.

[B56] McLaren P.; Arendt, L.; Wilson, P., “Incorporating PSCAD/EMTDC into a Real-Time Playback Test Set”, IPST - International Conference on Power Systems Transients, Lyon, France, 2007

CIGRE logo <page_number>139</page_number>

TB 911 - Power system restoration accounting for a rapidly changing power system and generation mix

[B57] Y. Liu, H. Gao, M. Xiang, X. Wei, P. Wei and C. Zhou, "Performance testing of complete digital relays based on ATP-EMTP and IEC61850-9-2," 2011 4<sup>th</sup> International Conference on Electric Utility Deregulation and Restructuring and Power Technologies (DRPT), 2011, pp. 83-87

[B58] CIGRE WG B5.17, “Technical Brochure 295: Relay software models for use in electromagnetic transient analysis program’’, Paris, 2006.

[B59] P. G. McLaren et al., "Software models for relays," in IEEE Transactions on Power Delivery, vol. 16, no. 2, pp. 238-245, April 2001

[B60] A. -J. Nikkilä, A. Kuusela, M. Laasonen, L. Haarla and A. Pahkin, "Self-Excitation of a Synchronous Generator During Power System Restoration," in IEEE Transactions on Power Systems, vol. 34, no. 5, pp. 3902-3911, Sept. 2019

[B61] CIGRE Study Committee C2, ‘‘Power system restoration – World practices and future trends’’, CIGRE Science and Engineering Journal, Volume No.14, pp.6-22, June 2019.

[B62] Technical Brochure 750 (2018) Wide Area Monitoring Systems – Support for Control Room Applications, WG C2.17, www.e-cigre.org

[B63] S. Kolluri, S. Mandal, F. Galvan and M. Thomas, "Island formation in energy power grid during Hurricane Gustav," in Power & Energy Society General Meeting, IEEE PES, 2009, pp. 1-5.

[B64] K. Koellner, C. Anderson, and R. Moxley, "Generator black start validation using synchronized phasor measurement," in Power Systems Conference and Exposition, PSCE, IEEE PES, 2006, pp. 1356-1362.

[B65] POSOCO (2012) Synchrophasors initiative in India, New Delhi, Technical report, July 2012. [http://www.erldc.org/Other_Doc/synchrophasor_initiatives_in_india.pdf](http://www.erldc.org/Other_Doc/synchrophasor_initiatives_in_india.pdf)

[B66] P. K. Agarwal and Chandan Kumar,“Validation and Tuning of Remedial Action Schemes in Indian Grid Operations Using Synchrophasor Technology,” in Power System Grid Operation Using Synchrophasor Technology, Power Electronics and Power Systems, Switzerland,2019,ch 16,pp 391-407

[B67] Technical Brochure 742 (2018) A Proposed Framework for Coordinated Power System Stability Control, JWG C2/C4.37, www.e-cigre.org

[B68] C. Brosinsky, T. Sennewald, R. Krebs, D. Westermann, “Applicational Concept for a Dynamic Power System Mirror in the Control Room”, CIGRE Symposium, Aalborg, Denmark, 2019

[B69] S. Liu, R. Podmore and Y. Hou, "System Restoration Navigator: A decision support tool for System Restoration," 2012 IEEE Power and Energy Society General Meeting, 2012, pp

[B70] N. Bhatt, S. Liu, R. Podmore, B. Croes, "System restoration tools: system restoration navigator integrated into EPRI operator training simulator (SRN/OTS) ", Journal of Power and Energy Engineering 2015; 3:378-383.

[B71] W. Sun, C. -C. Liu and S. Liu, "Black start capability assessment in power system restoration," 2011 IEEE Power and Energy Society General Meeting, 2011, pp. 1-7

[B72] O. Lennerhag, G. Sundberg, R. Rogersten and S. Råström, "Towards an Impedance-Based Criterion for Efficient Analysis of Resonant Overvoltages in the Swedish Transmission System," 2022 20th International Conference on Harmonics & Quality of Power (ICHQP)

CIGRE logo <page_number>140</page_number>

CIGRE logo and background image showing a world map on a computer screen with currency exchange rates

<table>
  <thead>
    <tr>
        <th colspan="4">CURRENCY EXCHANGE RATES</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>EUR €</td>
        <td>EURO</td>
        <td>1,3308</td>
        <td>▲</td>
    </tr>
    <tr>
        <td>JPY ¥</td>
        <td>JAPANESE YEN</td>
        <td>0,0096</td>
        <td>▼</td>
    </tr>
    <tr>
        <td>GBP £</td>
        <td>POUND STERLING</td>
        <td>1,6875</td>
        <td>▲</td>
    </tr>
    <tr>
        <td>CNY ¥</td>
        <td>CHINESE YUAN</td>
        <td>0,1622</td>
        <td>▼</td>
    </tr>
    <tr>
        <td>AUD $</td>
        <td>AUSTRALIAN DOLLAR</td>
        <td>0,9220</td>
        <td>▼</td>
    </tr>
    <tr>
        <td>CAD $</td>
        <td>CANADIAN DOLLAR</td>
        <td>0,9258</td>
        <td>▲</td>
    </tr>
  </tbody>
</table>

ISBN : 978-2-85873-616-4

CIGRE logo **TECHNICAL BROCHURES**
©2023 - CIGRE

Reference 911 - August 2023