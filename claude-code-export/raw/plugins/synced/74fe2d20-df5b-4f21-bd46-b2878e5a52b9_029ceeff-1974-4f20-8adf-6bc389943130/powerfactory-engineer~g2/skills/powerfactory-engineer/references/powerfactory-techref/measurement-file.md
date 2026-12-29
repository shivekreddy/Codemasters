# PowerFactory 2025 Technical Reference: Measurement File (ElmFile)

Source: `TechRef_MeasurementFile.pdf`, DIgSILENT PowerFactory 2025, 12 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Measurement File Format (p.4)
  - 1.2 COMTRADE File (p.5)
  - 1.3 Operation (p.5)
    - 1.3.1 Basic (p.5)
    - 1.3.2 Conversion from Data File to Output (p.6)
- 2 Input/Output definition of the Dynamic Model (p.7)
- 3 Example Configuration (p.7)
- A Parameter Definitions (p.10)

---
<!-- p.4 -->

## 1 General Description

The Measurement File (ElmFile) is used for reading data from a file during calculation. The data
read can be accessed using output signals y1..y24. A typical application is to read measured
data from the file and set active and reactive power of a load. The values read from the file
can be re-scaled with a proportional factor and an offset. The approximation between two
consecutive values is by default linear, however can be disable to be consider as constant
values.

There are two different file formats for the Measurement File model. These are the Measure-
ment File and the COMTRADE file. In the following ’data file’ denotes either the measurement
or the COMTRADE file.

### 1.1 Measurement File Format

The measurement file is a simple ASCII file with a column for every variable. Therefore the file
is editable with every ASCII editor. Although the file format is not a common standard it can
easily be created using the export functions of spreadsheet programs. Here are the first lines of
a measurement file.
    5
    -0.020000    0.000000      0.000000    0.000000     0.000000        0.000000
    -0.010000    0.000000      0.000000    0.000000     0.000000        0.000000
    0.000000     0.000000      0.000000    0.000000     0.000000        0.000000
    0.005500     0.435995      0.001297    0.898800     1.139681        6.691059
    0.012597     0.448618      0.004374    0.896480     1.643522        6.769249
    0.022597     0.472649      0.009146    0.891938     1.646332        7.113850

The file format must fulfil the following criteria:

      • Variables are stored in columns
      • Number of variables is set in the first line (excluding time)

      • First column is time
      • Columns are separated by blanks, tabstops or commas
      • Number of columns is constant
      • No empty lines

      • Decimal separator is always ’.’ independent of system settings or language
      • Numbers in floating point or scientific notation
      • No digit grouping symbols in numbers

      • The number of characters in a line must not exceed 1024

Unlike the COMTRADE file the measurement file does not need a configuration file. Only data
values and the number of columns are stored in the measurement file. No additional data like
variable names or date and time can be stored in the measurement file.

Note: The ASCII Result Export command has the option to export Measurement Files.
<!-- p.5 -->

### 1.2 COMTRADE File

COMTRADE is the abbreviation for ’Common format for transient data exchange’. This is a
standard file format for exchanging data between programs or measurement systems. There
are several revisions of the standard, the COMTRADE file import is based on the following
revisions:

    • IEEE C37.111-1191

    • IEC 60255-24; First Edition 2001-05

The data is always defined by two files. These are the data file and the configuration file. The
configuration file stores information like date and time of measurement, signal names, signal
types (analog or digital), ratio of transducers and more. The data file contains just numbers
with the measured data. To read and calculate the values from the data file the configuration
file is required always. Both, the configuration and the measurement file, shall have the same
filename differing only by extensions that indicate the type of the files. Both files should be
stored in the same directory. Therefore it is not required to specify the name of the configuration
file in PowerFactory. The name is created automatically from the name of the data file. The file
extension are:

    • *cfg: Configuration file
    • *.dat: Data file

The corresponding configuration file for a data file named ’sample1.dat’ is ’sample1.cfg’. For a
more detailed information about the COMTRADE standard please refer to the standards listed
above.

Note: Like the data import described here the command ASCII Results Export has the option
to handle COMTRADE files.

### 1.3 Operation

#### 1.3.1 Basic

Values are read from the data file during simulation and are assigned to the output signals
y1...y24. The following plot is an example for a signal which was read from a data file:
<!-- p.6 -->

                                                                                                                            DIgSILENT
            1.00

            0.80                  start of data
                                  in file
                   -0.236 s       t=0.014 s
                    0.945         y=0.945

            0.60

            0.40

            0.20                                                                           end of data
                                                                                           in file
                                                                                           t=2.000 s           2.809 s
                                                                                           y=0.258             0.258

            0.00
                              -0.00                             1.00                    2.00             [s]         3.00

                                                          Figure 1.1: Plot file input

                                                  Table 1.1: Special cases and their causes

        Special Case                                            Caused by
        Output is always 0                                      Selected variable index (icol) exceeds number
                                                                of variables.
                                                                Or in case of reading a measurement file:
                                                                The number of variables defined in the first line
                                                                of the file is smaller than the number of columns
                                                                excluding time column.
        Output is constant up to a certain                      Starting time of simulation is smaller than time
        simulation time                                         stamp of first sample in data file. See figure 1.1
        Output is constant after a certain                      Simulation time exceeds time of last sample in
        simulation time                                         data file. See figure 1.1
        The following error message is                          Consecutive lines in the data file with identical or
        displayed: DIgSI/err - time-axes                        decreasing time stamps were found. The simu-
        in measurement-file filename                            lation will continue but the error message has to
        must be strong monotonous (line                         be confirmed.
        n)!
        The data file can’t be overwritten                      The data file is still used by PowerFactory for
        after using it in a PowerFactory                        calculation. Reset the calculation to release the
        calculation                                             file. To reset press either the icon Reset Cal-
                                                                culation or choose Reset Calculation from the
                                                                Calculation item in the main menu.
        The output is the expected value                        COMTRADE files according to standard IEC
        multiplied by a factor.                                 650255-24 only:
                                                                ’P or S’ (’prim’) is set to ’P’ but the expected
                                                                values are secondary.
                                                                ’P or S’ (’prim’) is set to ’S’ but the expected
                                                                values are primary.

#### 1.3.2 Conversion from Data File to Output

A data file contains several variables. They are linked to the output signal using the variable
icol. The first column in the table of the dialog box specifies the variable index in the data file.
The variable index starts with 1.

Measurement files only: The first column in the file is the time, therefore the variable index is
<!-- p.7 -->

equal to (column number -1).

Every single variable can be scaled using the following formula:

                                            yi = a · xi + b

with:

    • yi : output value (y1..y24)
    • a: scaling factor (parameter a in table)

    • xi : value read from file
    • b: offset (parameter b in table)

Note: Do not confound the parameters and with the parameters used in the analog channel def-
inition of the COMTRADE configuration file. They are completely independent from the values
set in the table.

Primary and secondary values in COMTRADE standard IEC 650255-24: Configuration
files according to COMTRADE standard IEC 650255-24 store information about the voltage
or current transformer ratio for analog channels. A primary and a secondary transformer ra-
tio is stored in the configuration file. An identifier in the configuration file indicates if the value
read from the data file is a primary or secondary value. Using the indicator and the ratios a
primary or secondary value can be calculated. Please refer to the COMTRADE standard for
more information.

The column P or S (parameter prim) in the table specifies if the output is to be the primary or
the secondary value. prim is completely independent of the identifier in the configuration file.

## 2 Input/Output definition of the Dynamic Model

The output signals are named from y1 to y24. The assignment from the column in the file to
the output signals y1-y24 is user defined (icol). Therefore it is possible to read measurement or
COMTRADE files with more than 24 columns or variables.

## 3 Example Configuration

In the example the active and reactive power of a load are defined by a measurement file. P
and Q of the load are set using the input signals Pext and Qext. The output signal y1 of the
measurement file model is connected to Pext of the load. y2 is connected to Qext. P and Q of
the load are set to 0 in the Load Flow calculation to get the same load like in the measurement
file when starting the simulation.

The simulation result is shown in figure 3.2, where can be seen that the output power from the
load correspond to the defined signals in the ElmFile.
<!-- p.8 -->

                                                                                      DIgSILENT
                  LoadFromFile:

                                                      Pext
                                        0                               0

                                File                                          Load
                             ElmFile*                 Qext                  ElmLod*
                                        1                               1

                                            Figure 3.1: Block diagram
<!-- p.9 -->

                                                                                                 DIgSILENT
            10.00

              8.00

              6.00

              4.00

              2.00

              0.00
                 0.00                              1.00                      2.00   [s]   3.00
                             Measurement File: Measurement value 2
                             Measurement File: Measurement value 1

            10.00

              8.00

              6.00

              4.00

              2.00

              0.00
                 0.00                               1.00                     2.00   [s]   3.00
                             File Userdefined Load: Reactive Power in Mvar
                             File Userdefined Load: Active Power in MW

                                                Figure 3.2: Plot P/Q
<!-- p.10 -->

## A Parameter Definitions

                              Table A.1: Measurement File Parameters

                  Parameter     Description                            Unit
                  loc name      Name
                  iopt imp      Import from
                  f name        Filename
                  outserv       Out of Service
                  icol          Column j
                  afac          Factor a
                  bfac          Factor b
                  prim          P or S (COMTRADE IEC 650255-24 only)
                  tini          Time index
                  approx        Approximation
