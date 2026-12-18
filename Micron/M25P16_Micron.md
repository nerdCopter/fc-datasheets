![figure](M25P16_Micron_artifacts/p1_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory

Features

## Micron M25P16 Serial Flash Embedded Memory

16Mb, 3V

## Features

- SPI bus compatible serial interface
- 16Mb Flash memory
- 75 MHz clock frequency (maximum)
- 2.7V to 3.6V single supply voltage
- Page program (up to 256 bytes) in 0.64ms (TYP)
- Erase capability
- -Sector erase: 512Kb in 0.6 s (TYP)
- -Bulk erase: 16Mb in 13 s (TYP)
- Write protection
- -Hardware write protection: protected area size defined by non-volatile bits BPO, BP1, BP2
- Deep power down: 1μA (TYP)
- Electronic signature
- -JELDEC standard 2-byte signature (2015h)
- -Unique ID code (UID) and 16 bytes of read-only data, available upon customer request
- -RES command, one-byte signature (14h) for backward compatibility
- More than 100,000 write cycles per sector
- More than 20 years data retention
- Automotive grade parts available
- Packages (RoHS compliant)
- -SO8N (MN) 150 mils
- -SO8W (MW) 208 mils
- -SO16 (MF) 300 mils
- -VFDFPN8 (MP) MLP8 6mm x 5mm
- -VFDFPN8 (ME) MLP8 8mm x 6mm
- -UFDFPN8 (MC) MLP8 4mm x 3mm

![figure](M25P16_Micron_artifacts/p2_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory

## Features

## Contents

| Important Notes andWarnings ...                                        |   6 |
|------------------------------------------------------------------------|-----|
| Functional Description ...                                             |   7 |
| Signal Descriptions ...                                                |   9 |
| SPI Modes ...                                                          |  10 |
| Operating Features ...                                                 |  12 |
| Page Programming ...                                                   |  12 |
| Sector Erase, Bulk Erase ...                                           |  12 |
| Polling during a Write, Program, or Erase Cycle ...                    |  12 |
| Active Power, Standby Power, and Deep Power-Down ...                   |  12 |
| Status Register ...                                                    |  13 |
| Data Protection by Protocol ...                                        |  13 |
| Software Data Protection ...                                           |  13 |
| Hardware Data Protection ...                                           |  13 |
| Hold Condition ...                                                     |  15 |
| Configuration and Memory Map ...                                       |  17 |
| Memory Configuration and Block Diagram ...                             |  17 |
| Memory Map – 16Mb Density ...                                          |  18 |
| Command Set Overview ...                                               |  19 |
| WRITE ENABLE ...                                                       |  21 |
| WRITE DISABLE ...                                                      |  22 |
| READ IDENTIFICATION ...                                                |  23 |
| READ STATUS REGISTER ...                                               |  25 |
| WIP Bit ...                                                            |  27 |
| WEL Bit ...                                                            |  27 |
| Block Protect Bits ...                                                 |  27 |
| SRWD Bit ...                                                           |  27 |
| WRITE STATUS REGISTER ...                                              |  28 |
| READ DATA BYTES ...                                                    |  30 |
| READ DATA BYTES at HIGHER SPEED ...                                    |  31 |
| PAGE PROGRAM ...                                                       |  32 |
| SECTOR ERASE ...                                                       |  33 |
| BULK ERASE ...                                                         |  34 |
| DEEP POWER-DOWN ...                                                    |  35 |
| RELEASE from DEEP POWER-DOWN ...                                       |  36 |
| READ ELECTRONIC SIGNATURE ...                                          |  37 |
| Power-Up/Down and Supply Line Decoupling ...                           |  38 |
| Power-Up Timing and Write Inhibit Voltage Threshold Specifications ... |  40 |
| Maximum Ratings and Operating Conditions ...                           |  41 |
| Electrical Characteristics ...                                         |  43 |
| AC Characteristics ...                                                 |  44 |
| Package Information ...                                                |  50 |
| Device Ordering Information ...                                        |  58 |
| Standard Parts ...                                                     |  58 |
| Automotive Parts ...                                                   |  59 |
| Revision History ...                                                   |  61 |
| Rev. J – 1/18 ...                                                      |  61 |
| Rev. I – 4/15 ...                                                      |  61 |
| Rev. H – 1/14 ...                                                      |  61 |
| Rev. G – 1/13 ...                                                      |  61 |
| Rev. F – 10/12 ...                                                     |  61 |

![figure](M25P16_Micron_artifacts/p3_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Features

| Rev. E – 8/12   |   61 |
|-----------------|------|
| Rev. D – 5/12   |   61 |
| Rev. C – 3/12   |   61 |
| Rev. B – 3/12   |   61 |
| Rev. A – 9/2011 |   62 |

![figure](M25P16_Micron_artifacts/p4_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Features

## List of Figures

| Figure 1: Logic Diagram ...                                                |   7 |
|----------------------------------------------------------------------------|-----|
| Figure 2: Pin Connections: SO8, VFQFPN, VDFPN ...                          |   8 |
| Figure 3: Pin Connections: SO16 ...                                        |   8 |
| Figure 4: SPI Modes Supported ...                                          |  10 |
| Figure 5: Bus Master and Memory Devices on the SPI Bus ...                 |  11 |
| Figure 6: Hold Condition Activation ...                                    |  16 |
| Figure 7: Block Diagram ...                                                |  17 |
| Figure 8: WRITE ENABLE Command Sequence ...                                |  21 |
| Figure 9: WRITE DISABLE Command Sequence ...                               |  22 |
| Figure 10: READ IDENTIFICATION Command Sequence ...                        |  24 |
| Figure 11: READ STATUS REGISTER Command Sequence ...                       |  25 |
| Figure 12: Status Register Format ...                                      |  25 |
| Figure 13: Status Register Format ...                                      |  26 |
| Figure 14: WRITE STATUS REGISTER Command Sequence ...                      |  28 |
| Figure 15: READ DATA BYTES Command Sequence ...                            |  30 |
| Figure 16: READ DATA BYTES at HIGHER SPEED Command Sequence ...            |  31 |
| Figure 17: PAGE PROGRAM Command Sequence ...                               |  32 |
| Figure 18: SECTOR ERASE Command Sequence ...                               |  33 |
| Figure 19: BULK ERASE Command Sequence ...                                 |  34 |
| Figure 20: DEEP POWER-DOWN Command Sequence ...                            |  35 |
| Figure 21: RELEASE from DEEP POWER-DOWN Command Sequence ...               |  36 |
| Figure 22: READ ELECTRONIC SIGNATURE Command Sequence ...                  |  37 |
| Figure 23: Power-Up Timing ...                                             |  39 |
| Figure 24: AC Measurement I/O Waveform ...                                 |  44 |
| Figure 25: Serial Input Timing ...                                         |  48 |
| Figure 26: Write Protect Setup and Hold during WRSR when SRWD=1 Timing ... |  48 |
| Figure 27: Hold Timing ...                                                 |  49 |
| Figure 28: Output Timing ...                                               |  49 |
| Figure 29: SO8N 150 mils Body Width ...                                    |  50 |
| Figure 30: SO8W 208 mils Body Width ...                                    |  51 |
| Figure 31: SO16W 300 mils Body Width ...                                   |  52 |
| Figure 32: DFN8 6mm x 5mm ...                                              |  53 |
| Figure 33: VFDFPN8 (MLP8) 6mm x 5mm ...                                    |  54 |
| Figure 34: VFDFPN8 (MLP8) 8mm x 6mm ...                                    |  55 |
| Figure 35: UFDFPN8 (MLP8) 4mm x 3mm ...                                    |  56 |
| Figure 36: UFDFPN8 (MLP8) 2mm x 3mm ...                                    |  57 |

![figure](M25P16_Micron_artifacts/p5_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Features

## List of Tables

| Table 1:   | Signal Names ...                                                    |   7 |
|------------|---------------------------------------------------------------------|-----|
| Table 2:   | Signal Descriptions ...                                             |   9 |
| Table 3:   | Protected Area Sizes ...                                            |  13 |
| Table 4:   | Protected Area Sizes ...                                            |  13 |
| Table 5:   | Protected Area Sizes ...                                            |  14 |
| Table 6:   | Protected Area Sizes ...                                            |  14 |
| Table 7:   | Protected Area Sizes ...                                            |  15 |
| Table 8:   | Protected Area Sizes ...                                            |  15 |
| Table 9:   | Sectors 31:0 ...                                                    |  18 |
| Table 10:  | Command Set Codes ...                                               |  20 |
| Table 11:  | READ IDENTIFICATION Data Out Sequence ...                           |  23 |
| Table 12:  | Status Register Protection Modes ...                                |  29 |
| Table 13:  | Power-Up Timing and VWI Threshold ...                               |  40 |
| Table 14:  | Absolute Maximum Ratings ...                                        |  41 |
| Table 15:  | Operating Conditions ...                                            |  41 |
| Table 16:  | Data Retention and Endurance ...                                    |  41 |
| Table 17:  | DC Current Specifications ...                                       |  43 |
| Table 18:  | DC Voltage Specifications ...                                       |  43 |
| Table 19:  | AC Measurement Conditions ...                                       |  44 |
| Table 20:  | Capacitance ...                                                     |  44 |
| Table 21:  | AC Specifications (25 MHz, Device Grade 3, VCC[min]=2.7V) ...       |  44 |
| Table 22:  | Instruction Times (25 MHz, Device Grade 3, VCC[min]=2.7V) ...       |  45 |
| Table 23:  | AC Specifications (75 MHz, Device Grade 3 and 6, VCC[min]=2.7V) ... |  46 |
| Table 24:  | Instruction Times (75 MHz, Device Grade 3 and 6, VCC[min]=2.7V) ... |  47 |
| Table 25:  | Part Number Example ...                                             |  58 |
| Table 26:  | Part Number Information Scheme ...                                  |  58 |
| Table 27:  | Part Number Example ...                                             |  59 |
| Table 28:  | Part Number Information Scheme ...                                  |  59 |

![figure](M25P16_Micron_artifacts/p6_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Important Notes and Warnings

## Important Notes and Warnings

Micron Technology, Inc. ("Micron") reserves the right to make changes to information published in this document, including without limitation specifications and product descriptions. This document supersedes and replaces all information supplied prior to the publication hereof. You may not rely on any information set forth in this document if you obtain the product described herein from any unauthorized distributor or other source not authorized by Micron.

Automotive Applications. Products are not designed or intended for use in automotive applications unless specifically designated by Micron as automotive-grade by their respective data sheets. Distributor and customer/distributor shall assume the sole risk and liability for and shall indemnify and hold Micron harmless against all claims, costs, damages, and expenses and reasonable attorneys' fees arising out of, directly or indirectly, any claim of product liability, personal injury, death, or property damage resulting directly or indirectly from any use of non-automotive-grade products in automotive applications. Customer/distributor shall ensure that the terms and conditions of sale between customer/distributor and any customer of distributor/customer (1) state that Micron products are not designed or intended for use in automotive applications unless specifically designated by Micron as automotive-grade by their respective data sheets and (2) require such customer of distributor/customer to indemnify and hold Micron harmless against all claims, costs, damages, and expenses and reasonable attorneys' fees arising out of, directly or indirectly, any claim of product liability, personal injury, death, or property damage resulting from any use of non-automotive-grade products in automotive applications.

Critical Applications. Products are not authorized for use in applications in which failure of the Micron component could result, directly or indirectly in death, personal injury, or severe property or environmental damage ("Critical Applications"). Customer must protect against death, personal injury, and severe property and environmental damage by incorporating safety design measures into customer's applications to ensure that failure of the Micron component will not result in such harms. Should customer or distributor purchase, use, or sell any Micron component for any critical application, customer and distributor shall indemnify and hold harmless Micron and its subsidiaries, subcontractors, and affiliates and the directors, officers, and employees of each against all claims, costs, damages, and expenses and reasonable attorneys' fees arising out of, directly or indirectly, any claim of product liability, personal injury, or death arising in any way out of such critical application, whether or not Micron or its subsidiaries, subcontractors, or affiliates were negligent in the design, manufacture, or warning of the Micron product.

Customer Responsibility. Customers are responsible for the design, manufacture, and operation of their systems, applications, and products using Micron products. ALL SEMICONDUCTOR PRODUCTS HAVE INHERENT FAILURE RATES AND LIMITED USEFUL LIVES. IT IS THE CUSTOMER'S SOLE RESONIBILITY TO DETERMINE WHETHER THE MICRON PRODUCT IS SUITABLE AND FIT FOR THE CUSTOMER'S SYSTEM, APPLICATION, OR PRODUCT. Customers must ensure that adequate design, manufacturing, and operating safeguards are included in customer's applications and products to eliminate the risk that personal injury, death, or severe property or environmental damages will result from failure of any semiconductor component.

Limited Warranty. In no event shall Micron be liable for any indirect, incidental, punitive, special or consequential damages (including without limitation lost profits, lost savings, business interruption, costs related to the removal or replacement of any products or rework charges) whether or not such damages are based on tort, warranty, breach of contract or other legal theory, unless explicitly stated in a written agreement executed by Micron's duly authorized representative.

![figure](M25P16_Micron_artifacts/p7_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Functional Description

## Functional Description

The M25P16 is an 16Mb (2Mb x 8) serial Flash memory device with advanced write protection mechanisms accessed by a high speed SPI-compatible bus. The device supports high-performance commands for clock frequency up to 75MHz.

The memory can be programmed 1 to 256 bytes at a time using the PAGE PROGRAM command. It is organized as 32 sectors, each containing 256 pages. Each page is 256 bytes wide. Memory can be viewed either as 8,192 pages or as 2,097,152 bytes. The entire memory can be erased using the BULK ERASE command, or it can be erased one sector at a time using the SECTOR ERASE command.

This datasheet details the functionality of the M25P16 device based on 110nm process.

## Figure 1: Logic Diagram

![figure](M25P16_Micron_artifacts/p7_pic2.png)

Electrical diagram

## Table 1: Signal Names

| Signal Name   | Function           | Direction   |
|---------------|--------------------|-------------|
| C             | Serial clock       | Input       |
| DQ0           | Serial data input  | Input       |
| DQ1           | Serial data output | Output      |
| S#            | Chip select        | Input       |
| W#            | Write protect      | Input       |
| HOLD#         | Hold               | Input       |
| V CC          | Supply voltage     | -           |
| V SS          | Ground             | -           |

![figure](M25P16_Micron_artifacts/p8_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Functional Description

Figure 2: Pin Connections: SO8, VFQFPN, VDFPN

S#

1

8

V CC

DQ1

2

7

HOLD#

W#

3

6

C

V SS

4

5

DQ0

Note:

1. There is an exposed central pad on the underside of the MLP8 package that is pulled internally to $V_{SS}$ , and must not be connected to any other voltage or signal line on the PCB. The Package Mechanical section provides information on package dimensions and how to identify pin 1.

## Figure 3: Pin Connections: SO16

HOLD#

1

16

C

V CC

2

15

DQ0

DNU

3

14

DNU

DNU

4

13

DNU

DNU

5

12

DNU

DNU

6

11

DNU

S#

7

10

V SS

DQ1

8

9

W#/V PP

Notes:

1. DUI = Don't Use

2. The Package Mechanical section provides information on package dimensions and how to identify pin 1.

![figure](M25P16_Micron_artifacts/p9_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Signal Descriptions

## Signal Descriptions

Table 2: Signal Descriptions

| Signal   | Type   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DQ1      | Output | Serial data: The DQ1 output signal is used to transfer data serially out of the device. Data is shifted out on the falling edge of the serial clock (C).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| DQ0      | Input  | Serial data: The DQ0 input signal is used to transfer data serially into the device. It receives commands, addresses, and the data to be programmed. Values are latched on the rising edge of the serial clock (C).                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| C        | Input  | Clock: The C input signal provides the timing of the serial interface. Commands, ad- presses, or data present at serial data input (DQ0) is latched on the rising edge of the serial clock (C). Data on DQ1 changes after the falling edge of C.                                                                                                                                                                                                                                                                                                                                                                                                                 |
| S#       | Input  | Chip select: When the S# input signal is HIGH, the device is deselected and DQ1 is at high impedance. Unless an internal PROGRAM, ERA, or WRITE STATUS REGISTER cy- cle is in progress, the device will be in the standby power mode (not the deep power- down mode). Driving S# LOW enables the device, placing it in the active power mode. After power-up, a falling edge on S# is required prior to the start of any command.                                                                                                                                                                                                                                |
| HOLD#    | Input  | Hold: The HOLD# signal is used to pause any serial communications with the device without deselecting the device. During the hold condition, DQ1 is High-Z. DQ0 and C are "Don't Care." To start the hold condition, the device must be selected, with S# driven LOW.                                                                                                                                                                                                                                                                                                                                                                                            |
| W#/VPP   | Input  | Write protect: The W#/VPP signal is both a control input and a power supply pin. The two functions are selected by the voltage range applied to the pin. If the W#/VPP input is kept in a low voltage range (0 V to VCC) the pin is seen as a control input. The W# input signal is used to freeze the size of the area of memory that is protected against program or erase commands as specified by the values in BP2, BP1, and BP0 bits of the Status Register. VPP acts as an additional power supply if it is in the range of VPPH, as defined in the AC Measurement Conditions table. Avoid applying VPPH to the W#/VPP pin during a BULK ERASE operation. |
| VCC      | Power  | Device core power supply: Source voltage.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| VSS      | Ground | Ground: Reference for the VCC supply voltage.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| DNU      | –      | Do not use.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

![figure](M25P16_Micron_artifacts/p10_pic1.png)

Logo

## SPI Modes

These devices can be driven by a microcontroller with its serial peripheral interface (SPI) running in either of the following two SPI modes:

- CPOL = 0, CPHA = 0
- CPOL = 1, CPHA = 1

For these two modes, input data is latched in on the rising edge of serial clock (C), and output data is available from the falling edge of C.

The difference between the two modes is the clock polarity when the bus master is in standby mode and not transferring data:

- C remains at 0 for (CPOL = 0, CPHA = 0)
- C remains at 1 for (CPOL = 1, CPHA = 1)

## Figure 4: SPI Modes Supported

![figure](M25P16_Micron_artifacts/p10_pic2.png)

Electrical diagram

Because only one device is selected at a time, only one device drives the serial data output (DQ1) line at a time, while the other devices are High-Z. An example of three devices connected to an MCU on an SPI bus is shown here.

## Micron M25P16 Serial Flash Embedded Memory

## SPI Modes

![figure](M25P16_Micron_artifacts/p11_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory SPI Modes

Figure 5: Bus Master and Memory Devices on the SPI Bus

![figure](M25P16_Micron_artifacts/p11_pic2.png)

Electrical diagram

Notes: 1. WRITE PROTECT (W#) and HOLD# should be driven HIGH or LOW as appropriate.

2. Resistors (R) ensure that the memory device is not selected if the bus master leaves the S# line High-Z.
3. The bus master may enter a state where all I/O are High-Z at the same time; for example, when the bus master is reset. Therefore, C must be connected to an external pulldown resistor so that when all I/O are High-Z, S# is pulled HIGH while C is pulled LOW. This ensures that S# and C do not go HIGH at the same time and that the $t$ SHCH require-ment is met.
4. The typical value of R is $100k\Omega$ , assuming that the time constant $R\times C_{p}$ ( $C_{p}$ = parasitic capacitance of the bus line) is shorter than the time during which the bus master leaves the SPI bus High-Z.
5. Example: Given that $C_{p}$ = 50pF ( $R\times C_{p}$ = 5μs), the application must ensure that the bus master never leaves the SPI bus High-Z for a time period shorter than 5μs.

![figure](M25P16_Micron_artifacts/p12_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Operating Features

## Operating Features

## Page Programming

To program one data byte, two commands are required: WRITE ENABLE, which is one byte, and a PAGE PROGRAM sequence, which is four bytes plus data. This is followed by the internal PROGRAM cycle of duration t pp. To spread this overhead, the PAGE PROGRAM command allows up to 256 bytes to be programmed at a time (changing bits from 1 to 0), provided they lie in consecutive addresses on the same page of memory. To optimize timings, it is recommended to use the PAGE PROGRAM command to program all consecutive targeted bytes in a single sequence than to use several PAGE PROGRAM sequences with each containing only a few bytes.

## Sector Erase, Bulk Erase

The PAGE PROGRAM command allows bits to be reset from 1 to 0. Before this can be applied, the bytes of memory need to have been erased to all 1s (FFh). This can be achieved a sector at a time using the SECTOR ERASE command, or throughout the entire memory using the BULK ERASE command. This starts an internal ERASE cycle of duration t SE or t BE. The ERASE command must be preceded by a WRITE ENABLE command.

## Polling during a Write, Program, or Erase Cycle

An improvement in the time to complete the following commands can be achieved by not waiting for the worst case delay (t W, t PP, t SE, or t BE).

- WRITE STATUS REGISTER
- PROGRAM
- ERASE (SECTOR ERASE, BULK ERASE)

The write in progress (WIP) bit is provided in the status register so that the application program can monitor this bit in the status register, polling it to establish when the previous WRITE cycle, PROGRAM cycle, or ERASE cycle is complete.

## Active Power, Standby Power, and Deep Power-Down

When chip select (S#) is LOW, the device is selected, and in the ACTIVE POWER mode. When S# is HIGH, the device is deselected, but could remain in the ACTIVE POWER mode until all internal cycles have completed (PROGRAM, ERASE, WRITE STATUS REGISTER). The device then goes in to the STANDBY POWER mode. The device consumption drops to I CC1.

The DEEP POWER-DOWN mode is entered when the DEEP POWER-DOWN command is executed. The device consumption drops further to I CC2. The device remains in this mode until the RELEASE FROM DEEP POWER-DOWN command is executed. While in the DEEP POWER-DOWN mode, the device ignores all WRITE, PROGRAM, and ERASE commands. This provides an extra software protection mechanism when the device is not in active use, by protecting the device from inadvertent WRITE, PROGRAM, or ERASE operations. For further information, see the DEEP POWER DOWN command.

![figure](M25P16_Micron_artifacts/p13_pic1.png)

Logo

## Status Register

The status register contains a number of status and control bits that can be read or set (as appropriate) by specific commands. For a detailed description of the status register bits, see READ STATUS REGISTER (page 25).

## Data Protection by Protocol

Non-volatile memory is used in environments that can include excessive noise. The following capabilities help protect data in these noisy environments.

Power on reset and an internal timer (tPUW) can provide protection against inadvertent changes while the power supply is outside the operating specification.

PROGRAM, ERASE, and WRITE STATUS REGISTER commands are checked before they are accepted for execution to ensure they consist of a number of clock pulses that is a multiple of eight.

All commands that modify data must be preceded by a WRITE ENABLE command to set the write enable latch (WEL) bit.

In addition to the low power consumption feature, the DEEP POWER-DOWN mode offers extra software protection since all PROGRAM, and ERASE commands are ignored when the device is in this mode.

## Software Data Protection

Memory can be configured as read-only using the block protect bits (BP2, BP1, BP0) as shown in the Protected Area Sizes table.

## Hardware Data Protection

Hardware data protection is implemented using the write protect signal applied on the W# pin. This freezes the status register in a read-only mode. In this mode, the block protect (BP) bits and the status register write disable bit (SRWD) are protected.

## Table 3: Protected Area Sizes

|   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   |
|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|
|                                    0 |                                    0 | none                              | All sectors (sectors 0 to 3)        |
|                                    0 |                                    1 | Upper 4th (sector 3)              | Lower 3/4ths (sectors 0 to 2)       |
|                                    1 |                                    0 | Upper half (sectors 2 and 3)      | Lower half (sectors 0 and 1)        |
|                                    1 |                                    1 | All sectors (sectors 0 to 3)      | none                                |

Note: 1. 0 0 = unprotected area (sectors): The device is ready to accept a BULK ERASE command only if all block protect bits (BP1, BP0) are 0.

## Table 4: Protected Area Sizes

|   Status Register Content - BP Bit 2 |   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   |
|--------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|
|                                    0 |                                    0 |                                    0 | none                              | All sectors (sectors 0 to 7)        |

## Micron M25P16 Serial Flash Embedded Memory Operating Features

![figure](M25P16_Micron_artifacts/p14_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Operating Features

## Table 4: Protected Area Sizes (Continued)

|   Status Register Content - BP Bit 2 |   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   |
|--------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|
|                                    0 |                                    0 |                                    1 | Upper 8th (sectors 7)             | Lower 7/8ths (sectors 0 to 6)       |
|                                    0 |                                    1 |                                    0 | Upper 4th (sectors 6 and 7)       | Lower 3/4ths (sectors 0 to 5)       |
|                                    0 |                                    1 |                                    1 | Upper half (sectors 4 to 7)       | Lower half (sectors 0 to 3)         |
|                                    1 |                                    0 |                                    0 | All sectors (sectors 0 to 7)      | none                                |
|                                    1 |                                    0 |                                    1 | All sectors (sectors 0 to 7)      | none                                |
|                                    1 |                                    1 |                                    0 | All sectors (sectors 0 to 7)      | none                                |
|                                    1 |                                    1 |                                    1 | All sectors (sectors 0 to 7)      | none                                |

Note: 1. 0 0 0 = unprotected area (sectors): The device is ready to accept a BULK ERASE command only if all block protect bits (BP2, BP1, BP0) are 0.

## Table 5: Protected Area Sizes

|   Status Register Content - BP Bit 2 |   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   |
|--------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|
|                                    0 |                                    0 |                                    0 | none                              | All sectors (sectors 0 to 15)       |
|                                    0 |                                    0 |                                    1 | Upper 16th (sector 15)            | Lower 15/16ths (sectors 0 to 14)    |
|                                    0 |                                    1 |                                    0 | Upper 8th (sectors 14 and 15)     | Lower 7/8ths (sectors 0 to 13)      |
|                                    0 |                                    1 |                                    1 | Upper 4th (sectors 12 to 15)      | Lower 3/4ths (sectors 0 to 11)      |
|                                    1 |                                    0 |                                    0 | Upper half (sectors 8 to 15)      | Lower half (sectors 0 to 7)         |
|                                    1 |                                    0 |                                    1 | All sectors (sectors 0 to 15)     | none                                |
|                                    1 |                                    1 |                                    0 | All sectors (sectors 0 to 15)     | none                                |
|                                    1 |                                    1 |                                    1 | All sectors (sectors 0 to 15)     | none                                |

Note: 1. 0 0 0 = unprotected area (sectors): The device is ready to accept a BULK ERASE command only if all block protect bits (BP2, BP1, BP0) are 0.

## Table 6: Protected Area Sizes

|   Status Register Content - BP Bit 2 |   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   |
|--------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|
|                                    0 |                                    0 |                                    0 | none                              | All sectors (sectors 0 to 31)       |
|                                    0 |                                    0 |                                    1 | Upper 32nd (sector 31)            | Lower 31/32nds (sectors 0 to 30)    |
|                                    0 |                                    1 |                                    0 | Upper 16th (sectors 30 and 31)    | Lower 15/16ths (sectors 0 to 29)    |
|                                    0 |                                    1 |                                    1 | Upper 8th (sectors 28 to 31)      | Lower 7/8ths (sectors 0 to 27)      |
|                                    1 |                                    0 |                                    0 | Upper 4th (sectors 24 to 31)      | Lower 3/4ths (sectors 0 to 23)      |
|                                    1 |                                    0 |                                    1 | Upper half (sectors 16 to 31)     | Lower half (sectors 0 to 15)        |
|                                    1 |                                    1 |                                    0 | All sectors (sectors 0 to 31)     | none                                |

![figure](M25P16_Micron_artifacts/p15_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Operating Features

## Table 6: Protected Area Sizes (Continued)

|   Status Register Content - BP Bit 2 |   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   | Memory Content   |
|--------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|------------------|
|                                    1 |                                    1 |                                    1 | All sectors (sectors 0 to 31)     | none                                |                  |

Note: 1. 0 0 0 = unprotected area (sectors): The device is ready to accept a BULK ERASE command only if all block protect bits (BP2, BP1, BP0) are 0.

## Table 7: Protected Area Sizes

|   Status Register Content - BP Bit 2 |   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   | Memory Content   |
|--------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|------------------|
|                                    0 |                                    0 |                                    0 | none                              | All sectors (sectors 0 to 63)       |                  |
|                                    0 |                                    0 |                                    1 | Upper 64th (sector 63)            | Lower 63/64ths (sectors 0 to 62)    |                  |
|                                    0 |                                    1 |                                    0 | Upper 32nd (sectors 62 and 63)    | Lower 31/32nds (sectors 0 to 61)    |                  |
|                                    0 |                                    1 |                                    1 | Upper 16th (sectors 60 and 63)    | Lower 15/16ths (sectors 0 to 59)    |                  |
|                                    1 |                                    0 |                                    0 | Upper 8th (sectors 56 to 63)      | Lower 7/8ths (sectors 0 to 55)      |                  |
|                                    1 |                                    0 |                                    1 | Upper 4th (sectors 48 to 63)      | Lower 3/4ths (sectors 0 to 47)      |                  |
|                                    1 |                                    1 |                                    0 | Upper half (sectors 32 to 63)     | Lower half (sectors 0 to 31)        |                  |
|                                    1 |                                    1 |                                    1 | All sectors (sectors 0 to 63)     | none                                |                  |

Note: 1. 0 0 0 = unprotected area (sectors): The device is ready to accept a BULK ERASE command only if all block protect bits (BP2, BP1, BP0) are 0.

## Table 8: Protected Area Sizes

|   Status Register Content - BP Bit 2 |   Status Register Content - BP Bit 1 |   Status Register Content - BP Bit 0 | Memory Content - Protected Area   | Memory Content - Unprotected Area   | Memory Content   |
|--------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------|-------------------------------------|------------------|
|                                    0 |                                    0 |                                    0 | none                              | All sectors (sectors 0 to 127)      |                  |
|                                    0 |                                    0 |                                    1 | Upper 64th (sectors 126 and 127)  | Lower 63/64ths (sectors 0 to 125)   |                  |
|                                    0 |                                    1 |                                    0 | Upper 32nd (sectors 124 to 127)   | Lower 31/32nds (sectors 0 to 123)   |                  |
|                                    0 |                                    1 |                                    1 | Upper 16th (sectors 120 to 127)   | Lower 15/16ths (sectors 0 to 119)   |                  |
|                                    1 |                                    0 |                                    0 | Upper 8th (sectors 112 to 127)    | Lower 7/8ths (sectors 0 to 111)     |                  |
|                                    1 |                                    0 |                                    1 | Upper 4th (sectors 96 to 127)     | Lower 3/4ths (sectors 0 to 95)      |                  |
|                                    1 |                                    1 |                                    0 | Upper half (sectors 64 to 127)    | Lower half (sectors 0 to 63)        |                  |
|                                    1 |                                    1 |                                    1 | All sectors (sectors 0 to 127)    | none                                |                  |

Note: 1. The device is ready to accept a BULK ERASE command only if all block protect bits (BP2, BP1, BP0) are 0.

## Hold Condition

The HOLD# signal is used to pause any serial communications with the device without resetting the clocking sequence. However, taking this signal LOW does not terminate any WRITE STATUS REGISTER, PROGRAM, or ERASE cycle that is currently in progress.

![figure](M25P16_Micron_artifacts/p16_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Operating Features

To enter the hold condition, the device must be selected, with S# LOW. The hold condition starts on the falling edge of the HOLD# signal, if this coincides with serial clock (C) being LOW. The hold condition ends on the rising edge of the HOLD# signal, if this coincides with C being LOW. If the falling edge does not coincide with C being LOW, the hold condition starts after C next goes LOW. Similarly, if the rising edge does not coincide with C being LOW, the hold condition ends after C next goes LOW.

During the hold condition, DQ1 is HIGH impedance while DQ0 and C are Don't Care. Typically, the device remains selected with S# driven LOW for the duration of the hold condition. This ensures that the state of the internal logic remains unchanged from the moment of entering the hold condition. If S# goes HIGH while the device is in the hold condition, the internal logic of the device is reset. To restart communication with the device, it is necessary to drive HOLD# HIGH, and then to drive S# LOW. This prevents the device from going back to the hold condition.

Figure 6: Hold Condition Activation

![figure](M25P16_Micron_artifacts/p16_pic2.png)

Electrical diagram

![figure](M25P16_Micron_artifacts/p17_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Configuration and Memory Map

## Configuration and Memory Map

## Memory Configuration and Block Diagram

Each page of memory can be individually programmed; bits are programmed from 1 to 0. The device is sector or bulk-erasable, but not page-erasable; bits are erased from 0 to 1. The memory is configured as follows:

- 2, 097,152 bytes (8 bits each)
- 32 sectors (512Kb, 65KB each)
- 8,192 pages (256 bytes each)

## Figure 7: Block Diagram

![figure](M25P16_Micron_artifacts/p17_pic2.png)

Electrical diagram

![figure](M25P16_Micron_artifacts/p18_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Memory Map - 16Mb Density

## Memory Map - 16Mb Density

Table 9: Sectors 31:0

|   Sector | Address Range - Start   | Address Range - End   |
|----------|-------------------------|-----------------------|
|       31 | 001F 0000               | 001F FFFF             |
|       30 | 001F 0000               | 001F FFFF             |
|       29 | 001D 0000               | 001D FFFF             |
|       28 | 001C 0000               | 001C FFFF             |
|       27 | 001B 0000               | 001B FFFF             |
|       26 | 001A 0000               | 001A FFFF             |
|       25 | 0019 0000               | 0019 FFFF             |
|       24 | 0018 0000               | 0018 FFFF             |
|       23 | 0017 0000               | 0017 FFFF             |
|       22 | 0016 0000               | 0016 FFFF             |
|       21 | 0015 0000               | 0015 FFFF             |
|       20 | 0014 0000               | 0014 FFFF             |
|       19 | 0013 0000               | 0013 FFFF             |
|       18 | 0012 0000               | 0012 FFFF             |
|       17 | 0011 0000               | 0011 FFFF             |
|       16 | 0010 0000               | 0010 FFFF             |
|       15 | 000F 0000               | 000F FFFF             |
|       14 | 000E 0000               | 000E FFFF             |
|       13 | 000D 0000               | 000D FFFF             |
|       12 | 000C 0000               | 000C FFFF             |
|       11 | 000B 0000               | 000B FFFF             |
|       10 | 000A 0000               | 000A FFFF             |
|        9 | 0009 0000               | 0009 FFFF             |
|        8 | 0008 0000               | 0008 FFFF             |
|        7 | 0007 0000               | 0007 FFFF             |
|        6 | 0006 0000               | 0006 FFFF             |
|        5 | 0005 0000               | 0005 FFFF             |
|        4 | 0004 0000               | 0004 FFFF             |
|        3 | 0003 0000               | 0003 FFFF             |
|        2 | 0002 0000               | 0002 FFFF             |
|        1 | 0001 0000               | 0001 FFFF             |
|        0 | 0000 0000               | 0000 FFFF             |

![figure](M25P16_Micron_artifacts/p19_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Command Set Overview

## Command Set Overview

All commands, addresses, and data are shifted in and out of the device, most significant bit first.

Serial data inputs DQ0 and DQ1 are sampled on the first rising edge of serial clock (C) after chip select (S#) is driven LOW. Then, the one-byte command code must be shifted in to the device, most significant bit first, on DQ0 and DQ1, each bit being latched on the rising edges of C.

Every command sequence starts with a one-byte command code. Depending on the command, this command code might be followed by address or data bytes, by address and data bytes, or by neither address or data bytes. For the following commands, the shifted-in command sequence is followed by a data-out sequence. S# can be driven HIGH after any bit of the data-out sequence is being shifted out.

- READ DATA BYTES (READ)
- READ DATA BYTES at HIGHER SPEED
- READ STATUS REGISTER
- READ IDENTIFICATION
- RELEASE from DEEP POWER-DOWN

For the following commands, S# must be driven HIGH exactly at a byte boundary. That is, after an exact multiple of eight clock pulses following S# being driven LOW, S# must be driven HIGH. Otherwise, the command is rejected and not executed.

- PAGE PROGRAM
- SECTOR ERASE
- BULK ERASE
- WRITE STATUS REGISTER
- WRITE ENABLE
- WRITE DISABLE

All attempts to access the memory array are ignored during a WRITE STATUS REGISTER command cycle, a PROGRAM command cycle, or an ERASE command cycle. In addition, the internal cycle for each of these commands continues unaffected.

![figure](M25P16_Micron_artifacts/p20_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Command Set Overview

Table 10: Command Set Codes

| Command Name                    | One-Byte Command Code   | One-Byte Command Code   |   Bytes - Address |   Bytes - Dummy | Bytes - Data   | Bytes   |
|---------------------------------|-------------------------|-------------------------|-------------------|-----------------|----------------|---------|
| WRITE ENABLE                    | 0000 0110               | 06h                     |                 0 |               0 | 0              |         |
| WRITE DISABLE                   | 0000 0100               | 04h                     |                 0 |               0 | 0              |         |
| READ IDENTIFICATION             | 1001 1111               | 9Fh                     |                 0 |               0 | 1 to 20        |         |
| READ IDENTIFICATION             | 1001 1110               | 9Eh                     |                 0 |               0 | 1 to 20        |         |
| READ STATUS REGISTER            | 0000 0101               | 05h                     |                 0 |               0 | 1 to ∞         |         |
| WRITE STATUS REGISTER           | 0000 0001               | 01h                     |                 0 |               0 | 1              |         |
| READ DATA BYTES                 | 0000 0011               | 03h                     |                 3 |               0 | 1 to ∞         |         |
| READ DATA BYTES at HIGHER SPEED | 0000 1011               | 0Bh                     |                 3 |               1 | 1 to ∞         |         |
| PAGE PROGRAM                    | 0000 0010               | 02h                     |                 3 |               0 | 1 to 256       |         |
| SECTOR ERASE                    | 1101 1000               | D8h                     |                 3 |               0 | 0              |         |
| BULK ERASE                      | 1100 0111               | C7h                     |                 0 |               0 | 0              |         |
| DEEP POWER-DOWN                 | 1011 1001               | B9h                     |                 0 |               0 | 0              |         |
| RELEASE from DEEP POWER-DOWN    | 1010 1011               | ABh                     |                 0 |               0 | 1 to ∞         |         |

![figure](M25P16_Micron_artifacts/p21_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory WRITE ENABLE

## WRITE ENABLE

The WRITE ENABLE command sets the write enable latch (WEL) bit.

The WEL bit must be set before execution of every PROGRAM, ERASE, and WRITE command.

The WRITE ENABLE command is entered by driving chip select (S#) LOW, sending the command code, and then driving S# HIGH.

## Figure 8: WRITE ENABLE Command Sequence

![figure](M25P16_Micron_artifacts/p21_pic2.png)

Electrical diagram

![figure](M25P16_Micron_artifacts/p22_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory

WRITE DISABLE

## WRITE DISABLE

The WRITE DISABLE command resets the write enable latch (WEL) bit.

The WRITE DISABLE command is entered by driving chip select (S#) LOW, sending the command code, and then driving S# HIGH.

The WEL bit is reset under the following conditions:

- Power-up
- Completion of any ERASE operation
- Completion of any PROGRAM operation
- Completion of any WRITE STATUS REGISTER operation
- Completion of WRITE DISABLE operation

Figure 9: WRITE DISABLE Command Sequence

![figure](M25P16_Micron_artifacts/p22_pic2.png)

Electrical diagram

![figure](M25P16_Micron_artifacts/p23_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ IDENTIFICATION

## READ IDENTIFICATION

The READ IDENTIFICATION command reads the following device identification data:

- Manufacturer identification (1 byte): This is assigned by JEDEC.
- Device identification (2 bytes): This is assigned by device manufacturer; the first byte indicates memory type and the second byte indicates device memory capacity.
- A Unique ID code (UID) (17 bytes,16 available upon customer request): The first byte contains length of data to follow; the remaining 16 bytes contain optional Customized Factory Data (CFD) content.

Table 11: READ IDENTIFICATION Data Out Sequence

| Manufacturer Identification   | Device Identification - Memory Type   | Device Identification - Memory Capacity   | UID - CFD Length   | UID - CFD Content   |
|-------------------------------|---------------------------------------|-------------------------------------------|--------------------|---------------------|
| 20h                           | 20h                                   | 12h                                       | 10h                | 16 bytes            |
| 20h                           |                                       | 13h                                       |                    |                     |
| 20h                           |                                       | 14h                                       |                    |                     |
| 20h                           |                                       | 15h                                       |                    |                     |
| 20h                           |                                       | 16h                                       |                    |                     |
| 20h                           |                                       | 17h                                       |                    |                     |
| 20h                           |                                       | 18h                                       |                    |                     |

Note: 1. The CFD bytes are read-only and can be programmed with customer data on demand. If customers do not make requests, the devices are shipped with all the CFD bytes programmed to zero. Parts with a top marking year and week code greater than "06/2015" and assembled in the UDFFPN8 4mm x 3mm CFD package area are programmed with an UID. To decode top marking year and week codes (week of assembly), see TN-12-24 "Serial Flash Memory Device Marking for the M25P/PE/PX, M45PE, and N25Q Product Families" on micron.com.

A READ IDENTIFICATION command is not decoded while an ERASE or PROGRAM cycle is in progress and has no effect on a cycle in progress. The READ IDENTIFICATION command must not be issued while the device is in EEPROM POWER-DOWN mode.

The device is first selected by driving S# LOW. Then the 8-bit command code is shifted in and content is shifted out on DQ1 as follows: the 24-bit device identification that is stored in the memory, the 8-bit CFD length, followed by 16 bytes of CFD content. Each bit is shifted out during the falling edge of serial clock (C).

The READ IDENTIFICATION command is terminated by driving S# HIGH at any time during data output. When S# is driven HIGH, the device is put in the STANDBY POWER mode and waits to be selected so that it can receive, decode, and execute commands.

![figure](M25P16_Micron_artifacts/p24_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ IDENTIFICATION

Figure 10: READ IDENTIFICATION Command Sequence

![figure](M25P16_Micron_artifacts/p24_pic2.png)

Electrical diagram

Don't Care

![figure](M25P16_Micron_artifacts/p25_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ STATUS REGISTER

## READ STATUS REGISTER

The READ STATUS REGISTER command allows the status register to be read. The status register may be read at any time, even while a PROGRAM, ERASE, or WRITE STATUS REGISTER cycle is in progress. When one of these cycles is in progress, it is recommended to check the write in progress (WIP) bit before sending a new command to the device. It is also possible to read the status register continuously.

## Figure 11: READ STATUS REGISTER Command Sequence

Figure 12: Status Register Format

![figure](M25P16_Micron_artifacts/p25_pic2.png)

Electrical diagram

![figure](M25P16_Micron_artifacts/p25_pic3.png)

Flow chart

![figure](M25P16_Micron_artifacts/p26_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ STATUS REGISTER

## Figure 13: Status Register Format

b7

b0

| SRWD                          | 0                             | 0                             | BP1                           | BPO                           | WEL                           | WIP                           |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| status register write protect | status register write protect | status register write protect | status register write protect | status register write protect | status register write protect | status register write protect |

![figure](M25P16_Micron_artifacts/p27_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ STATUS REGISTER

## WIP Bit

The write in progress (WIP) bit indicates whether the memory is busy with a WRITE STATUS REGISTER cycle, a PROGRAM cycle, or an ERASE cycle. When the WIP bit is set to 1, a cycle is in progress; when the WIP bit is set to 0, a cycle is not in progress.

## WEL Bit

The write enable latch (WEL) bit indicates the status of the internal write enable latch. When the WEL bit is set to 1, the internal write enable latch is set; when the WEL bit is set to 0, the internal write enable latch is reset and no WRITE STATUS REGISTER, PROGRAM, or ERASE command is accepted.

## Block Protect Bits

The block protect bits are non-volatile. They define the size of the area to be software protected against PROGRAM and ERASE commands. The block protect bits are written with the WRITE STATUS REGISTER command.

When one or more of the block protect bits is set to 1, the relevant memory area, as defined in the Protected Area Sizes table, becomes protected against PAGE PROGRAM and SECTOR ERASE commands. The block protect bits can be written provided that the hardware protected mode has not been set. The BULK ERASE command is executed only if all block protect bits are 0.

## SRWD Bit

The status register write disable (SRWD) bit is operated in conjunction with the write protect (W#/V PP) signal. When the SRWD bit is set to 1 and W#/V PP is driven LOW, the device is put in the hardware protected mode. In the hardware protected mode, the non-volatile bits of the status register (SRWD, and the block protect bits) become readonly bits and the WRITE STATUS REGISTER command is no longer accepted for execution.

![figure](M25P16_Micron_artifacts/p28_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory WRITE STATUS REGISTER

## WRITE STATUS REGISTER

The WRITE STATUS REGISTER command allows new values to be written to the status register. Before the WRITE STATUS REGISTER command can be accepted, a WRITE ENABLE command must have been executed previously. After the WRITE ENABLE command has been decoded and executed, the device sets the write enable latch (WEL) bit.

The WRITE STATUS REGISTER command is entered by driving chip select (S#) LOW, followed by the command code and the data byte on serial data input (DQ0). The WRITE STATUS REGISTER command has no effect on b6, b5, b4, b1, and b0 of the status register. The status register b6, b5, and b4 are always read as "0". S# must be driven HIGH after the eighth bit of the data byte has been latched in. If not, the WRITE STATUS REGISTER command is not executed.

Figure 14: WRITE STATUS REGISTER Command Sequence

![figure](M25P16_Micron_artifacts/p28_pic2.png)

Electrical diagram

As soon as S# is driven HIGH, the self-timed WRITE STATUS REGISTER cycle is initiated; its duration is 'W. While the WRITE STATUS REGISTER cycle is in progress, the status register may still be read to check the value of the write in progress (WIP) bit. The WIP bit is 1 during the self-timed WRITE STATUS REGISTER cycle, and is 0 when the cycle is completed. Also, when the cycle is completed, the WEL bit is reset.

The WRITE STATUS REGISTER command allows the user to change the values of the block protect bits (BP2, BP1, BP0). Setting these bit values defines the size of the area that is to be treated as read-only, as defined in the Protected Area Sizes table.

The WRITE STATUS REGISTER command also allows the user to set and reset the status register write disable (SRWD) bit in accordance with the write protect (W#/V PP) signal. The SRWD bit and the W#/V PP signal allow the device to be put in the hardware protected (HPM) mode. The WRITE STATUS REGISTER command is not executed once the HPM is entered. The options for enabling the status register protection modes are summarized here.

![figure](M25P16_Micron_artifacts/p29_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory WRITE STATUS REGISTER

Table 12: Status Register Protection Modes

|   W#/V PP Signal |   SRWD Bit | Protection Mode (PM)          | Status Register Write Protection   | Memory Content - Protected Area   | Memory Content - Unprotected Area   | Notes    |
|------------------|------------|-------------------------------|------------------------------------|-----------------------------------|-------------------------------------|----------|
|                1 |          0 | Software protected mode (SPM) | Software protection                | Commands not accepted             | Commands accepted                   | 1, 2, 3  |
|                0 |          0 | Software protected mode (SPM) | Software protection                | Commands not accepted             | Commands accepted                   | 1, 2, 3  |
|                1 |          1 | Software protected mode (SPM) | Software protection                | Commands not accepted             | Commands accepted                   | 1, 2, 3  |
|                0 |          1 | Hardware protected mode (HPM) | Hardware protection                | Commands not accepted             | Commands accepted                   | 3, 4, 5, |

Notes:

1. Software protection: status register is writable (SRWD, BP2, BP1, and BP0 bit values can be changed) if the WRITE ENABLE command has set the WEL bit.
2. PAGE PROGRAM, SECTOR ERASE, and BULK ERASE commands are not accepted.
3. PAGE PROGRAM and SECTOR ERASE commands can be accepted.
4. Hardware protection: status register is not writable (SRWD, BP2, BP1, and BP0 bit values cannot be changed).
5. PAGE PROGRAM, SECTOR ERASE, and BULK ERASE commands are not accepted.

When the SRWD bit of the status register is 0 (its initial delivery state), it is possible to write to the status register provided that the WEL bit has been set previously by a WRITE ENABLE command, regardless of whether the W#/V PP signal is driven HIGH or LOW. When the status register SRWD bit is set to 1, two cases need to be considered depending on the state of the W#/V PP signal:

- If the W#/V PP signal is driven HIGH, it is possible to write to the status register provided that the WEL bit has been set previously by a WRITE ENABLE command.
- If the W#/V PP signal is driven LOW, it is not possible to write to the status register even if the WEL bit has been set previously by a WRITE ENABLE command. Therefore, attempts to write to the status register are rejected, and are not accepted for execution. The result is that all the data bytes in the memory area that have been put in SPM by the status register block protect bits (BP2, BP1, BP0) are also hardware protected against data modification.

Regardless of the order of the two events, the HPM can be entered in either of the following ways:

- Setting the status register SRWD bit after driving the W#/V PP signal LOW
- Driving the W#/V PP signal LOW after setting the status register SRWD bit.

The only way to exit the HPM is to pull the W#/V PP signal HIGH. If the W#/V PP signal is permanently tied HIGH, the HPM can never be activated. In this case, only the SPM is available, using the status register block protect bits (BP2, BP1, BP0).

![figure](M25P16_Micron_artifacts/p30_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ DATA BYTES

## READ DATA BYTES

The device is first selected by driving chip select (S#) LOW. The command code for READ DATA BYTES is followed by a 3-byte address (A23-A0), each bit being latched-in during the rising edge of serial clock (C). Then the memory contents at that address is shifted out on serial data output (DQ1), each bit being shifted out at a maximum frequency $R$ during the falling edge of C.

The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out. Therefore, the entire memory can be read with a single READ DATA BYTES command. When the highest address is reached, the address counter rolls over to 000000h, allowing the read sequence to be continued indefinitely.

The READ DATA BYTES command is terminated by driving S# HIGH. S# can be driven HIGH at any time during data output. Any READ DATA BYTES command issued while an ERASE, PROGRAM, or WRITE cycle is in progress is rejected without any effect on the cycle that is in progress.

## Figure 15: READ DATA BYTES Command Sequence

![figure](M25P16_Micron_artifacts/p30_pic2.png)

Electrical diagram

Don't Care

Note:

1.

Cx = 7 + (A[MAX] + 1).

![figure](M25P16_Micron_artifacts/p31_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ DATA BYTES at HIGHER SPEED

## READ DATA BYTES at HIGHER SPEED

The device is first selected by driving chip select (S#) LOW. The command code for the READ DATA BYTES at HIGHER SPEED command is followed by a 3-byte address (A23A0) and a dummy byte, each bit being latched-in during the rising edge of serial clock (C). The memory contents at that address are shifted out on serial data output (DQ1) at a maximum frequency c , during the falling edge of C.

The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out. Therefore, the entire memory can be read with a single READ DATA BYTES at HIGHER SPEED command. When the highest address is reached, the address counter rolls over to 000000h, allowing the read sequence to be continued indefinitely.

The READ DATA BYTES at HIGHER SPEED command is terminated by driving S# HIGH. S# can be driven HIGH at any time during data output. Any READ DATA BYTES at HIGHER SPEED command issued while an ERASE, PROGRAM, or WRITE cycle is in progress is rejected without any effect on the cycle that is in progress.

Figure 16: READ DATA BYTES at HIGHER SPEED Command Sequence

![figure](M25P16_Micron_artifacts/p31_pic2.png)

Electrical diagram

Note: 1. Cx = 7 + (A[MAX] + 1).

![figure](M25P16_Micron_artifacts/p32_pic1.png)

Logo

## PAGE PROGRAM

The PAGE PROGRAM command allows bytes in the memory to be programmed, which means the bits are changed from 1 to 0. Before a PAGE PROGRAM command can be accepted a WRITE ENABLE command must be executed. After the WRITE ENABLE command has been decoded, the device sets the write enable latch (WEL) bit.

The PAGE PROGRAM command is entered by driving chip select (S#) LOW, followed by the command code, three address bytes, and at least one data byte on serial data input (DQ0).

If the eight least significant address bits (A7-A0) are not all zero, all transmitted data that goes beyond the end of the current page are programmed from the start address of the same page; that is, from the address whose eight least significant bits (A7-A0) are all zero. S# must be driven LOW for the entire duration of the sequence.

If more than 256 bytes are sent to the device, previously latched data are discarded and the last 256 data bytes are guaranteed to be programmed correctly within the same page. If less than 256 data bytes are sent to device, they are correctly programmed at the requested addresses without any effects on the other bytes of the same page.

For optimized timings, it is recommended to use the PAGE PROGRAM command to program all consecutive targeted bytes in a single sequence rather than to use several PAGE PROGRAM sequences, each containing only a few bytes.

S# must be driven HIGH after the eighth bit of the last data byte has been latched in. Otherwise the PAGE PROGRAM command is not executed.

As soon as S# is driven HIGH, the self-timed PAGE PROGRAM cycle is initiated; the cycles's duration is t pp. While the PAGE PROGRAM cycle is in progress, the status register may be read to check the value of the write in progress (WIP) bit. The WIP bit is 1 during the self-timed PAGE PROGRAM cycle, and 0 when the cycle is completed. At some unspecified time before the cycle is completed, the write enable latch (WEL) bit is reset.

A PAGE PROGRAM command is not executed if it applies to a page protected by the block protect bits BP2, BP1, and BP0.

Figure 17: PAGE PROGRAM Command Sequence

![figure](M25P16_Micron_artifacts/p32_pic2.png)

Electrical diagram

Note: 1. Cx = 7 + (A[MAX] + 1).

## Micron M25P16 Serial Flash Embedded Memory PAGE PROGRAM

![figure](M25P16_Micron_artifacts/p33_pic1.png)

Logo

## SECTOR ERASE

The SECTOR ERASE command sets to 1 (FFh) all bits inside the chosen sector. Before the SECTOR ERASE command can be accepted, a WRITE ENABLE command must have been executed previously. After the WRITE ENABLE command has been decoded, the device sets the write enable latch (WEL) bit.

The SECTOR ERASE command is entered by driving chip select (S#) LOW, followed by the command code, and three address bytes on serial data input (DQ0). Any address inside the sector is a valid address for the SECTOR ERASE command. S# must be driven LOW for the entire duration of the sequence.

S# must be driven HIGH after the eighth bit of the last address byte has been latched in. Otherwise the SECTOR ERASE command is not executed. As soon as S# is driven HIGH, the self-timed SECTOR ERASE cycle is initiated; the cycle's duration is tSE. While the SECTOR ERASE cycle is in progress, the status register may be read to check the value of the write in progress (WIP) bit. The WIP bit is 1 during the self-timed SECTOR ERASE cycle, and is 0 when the cycle is completed. At some unspecified time before the cycle is completed, the WEL bit is reset.

A SECTOR ERASE command is not executed if it applies to a sector that is hardware or software protected.

## Figure 18: SECTOR ERASE Command Sequence

![figure](M25P16_Micron_artifacts/p33_pic2.png)

Other

Note: 1. Cx = 7 + (A[MAX] + 1).

## Micron M25P16 Serial Flash Embedded Memory

## SECTOR ERASE

![figure](M25P16_Micron_artifacts/p34_pic1.png)

Logo

## BULK ERASE

The BULK ERASE command sets all bits to 1 (FFh). Before the BULK ERASE command can be accepted, a WRITE ENABLE command must have been executed previously. After the WRITE ENABLE command has been decoded, the device sets the write enable latch (WEL) bit.

The BULK ERASE command is entered by driving chip select (S#) LOW, followed by the command code on serial data input (DQ0). S# must be driven LOW for the entire duration of the sequence.

S# must be driven HIGH after the eighth bit of the command code has been latched in. Otherwise the BULK ERASE command is not executed. As soon as S# is driven HIGH, the self-timed BULK ERASE cycle is initiated; the cycle's duration is tBE. While the BULK ERASE cycle is in progress, the status register may be read to check the value of the write In progress (WIP) bit. The WIP bit is 1 during the self-timed BULK ERASE cycle, and is 0 when the cycle is completed. At some unspecified time before the cycle is completed, the WEL bit is reset.

The BULK ERASE command is executed only if all block protect (BP2, BP1, BP0) bits are 0. The BULK ERASE command is ignored if one or more sectors are protected.

## Figure 19: BULK ERASE Command Sequence

![figure](M25P16_Micron_artifacts/p34_pic2.png)

Electrical diagram

## Micron M25P16 Serial Flash Embedded Memory BULK ERASE

![figure](M25P16_Micron_artifacts/p35_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory DEEP POWER-DOWN

## DEEP POWER-DOWN

Executing the DEEP POWER-DOWN command is the only way to put the device in the lowest power consumption mode, the DEEP POWER-DOWN mode. The DEEP POWER-DOWN command can also be used as a software protection mechanism while the device is not in active use because in the DEEP POWER-DOWN mode the device ignores all WRITE, PROGRAM, and ERASE commands.

Driving chip select (S#) HIGH deselects the device, and puts it in the STANDBY POWER mode if there is no internal cycle currently in progress. Once in STANDBY POWER mode, the DEEP POWER-DOWN mode can be entered by executing the DEEP POWER-DOWN command, subsequently reducing the standby current from $I_{CC1}$ to $I_{CC2}$ .

To take the device out of DEEP POWER-DOWN mode, the RELEASE from DEEP POWER-DOWN command must be issued. Other commands must not be issued while the device is in DEEP POWER-DOWN mode. The DEEP POWER-DOWN mode stops automatically at power-down. The device always powers up in STANDBY POWER mode.

The DEEP POWER-DOWN command is entered by driving S# LOW, followed by the command code on serial data input (DQ0). S# must be driven LOW for the entire duration of the sequence.

S# must be driven HIGH after the eighth bit of the command code has been latched in. Otherwise the DEEP POWER-DOWN command is not executed. As soon as S# is driven HIGH, it requires a delay of $t_{DP}$ before the supply current is reduced to $I_{CC2}$ and the DEEP POWER-DOWN mode is entered.

Any DEEP POWER-DOWN command issued while an ERASE, PROGRAM, or WRITE cycle is in progress is rejected without any effect on the cycle that is in progress.

## Figure 20: DEEP POWER-DOWN Command Sequence

![figure](M25P16_Micron_artifacts/p35_pic2.png)

Other

![figure](M25P16_Micron_artifacts/p36_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory RELEASE from DEEP POWER-DOWN

## RELEASE from DEEP POWER-DOWN

Once the device has entered DEEP POWER-DOWN mode, all commands are ignored except RELEASE from DEEP POWER-DOWN and READ ELECTRONIC SIGNATURE. Executing either of these commands takes the device out of the DEEP POWER-DOWN mode.

The RELEASE from DEEP POWER-DOWN command is entered by driving chip select (S#) LOW, followed by the command code on serial data input (DQ0). S# must be driven LOW for the entire duration of the sequence.

The RELEASE from DEEP POWER-DOWN command is terminated by driving S# HIGH. Sending additional clock cycles on serial clock C while S# is driven LOW causes the command to be rejected and not executed.

After S# has been driven HIGH, followed by a delay, $t_{RES}$ , the device is put in the STANDBY mode. S# must remain HIGH at least until this period is over. The device waits to be selected so that it can receive, decode, and execute commands.

Any RELEASE from DEEP POWER-DOWN command issued while an ERASE, PROGRAM, or WRITE cycle is in progress is rejected without any effect on the cycle that is in progress.

Figure 21: RELEASE from DEEP POWER-DOWN Command Sequence

![figure](M25P16_Micron_artifacts/p36_pic2.png)

Electrical diagram

Don't Care

![figure](M25P16_Micron_artifacts/p37_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory READ ELECTRONIC SIGNATURE

## READ ELECTRONIC SIGNATURE

Once the device enters DEEP POWER-DOWN mode, all commands are ignored except READ ELECTRONIC SIGNATURE and RELEASE from DEEP POWER-DOWN. Executing either of these commands takes the device out of the DEEP POWER-DOWN mode.

The READ ELECTRONIC SIGNATURE command is entered by driving chip select (S#) LOW, followed by the command code and three dummy bytes on serial data input (DQ0). Each bit is latched in on the rising edge of serial clock C. The 8-bit electronic signature is shifted out on serial data output DQ1 on the falling edge of C; S# must be driven LOW the entire duration of the sequence for the electronic signature to be read. However, driving S# HIGH after the command code, but before the entire 8-bit electronic signature has been output for the first time, still ensures that the device is put into STANDBY mode.

Except while an ERASE, PROGRAM, or WRITE STATUS REGISTER cycle is in progress, the READ ELECTRONIC SIGNATURE command provides access to the 8-bit electronic signature of the device, and can be applied even if DEEP POWER-DOWN mode has not been entered. The READ ELECTRONIC SIGNATURE command is not executed while an ERASE, PROGRAM, or WRITE STATUS REGISTER cycle is in progress and has no effect on the cycle in progress.

The READ ELECTRONIC SIGNATURE command is terminated by driving S# high after the electronic signature has been read at least once. Sending additional clock cycles C while S# is driven LOW causes the electronic signature to be output repeatedly.

If S# is driven HIGH, the device is put in STANDBY mode immediately unless it was previously in DEEP POWER-DOWN mode. If previously in DEEP POWER-DOWN mode, the device transitions to STANDBY mode with delay as described here. Once in STANDBY mode, the device waits to be selected so that it can receive, decode, and execute instructions.

- If S# is driven HIGH before the electronic signature is read, transition to STANDBY mode is delayed by tRES1, as shown in the RELEASE from DEEP POWER-DOWN command sequence. S# must remain HIGH for at least tRES1(max).
- If S# is driven HIGH after the electronic signature is read, transition to STANDBY mode is delayed by tRES2. S# must remain HIGH for at least tRES2(max).

## Figure 22: READ ELECTRONIC SIGNATURE Command Sequence

Note: 1. Cx = 7 + (A[MAX] + 1).

![figure](M25P16_Micron_artifacts/p37_pic2.png)

Electrical diagram

![figure](M25P16_Micron_artifacts/p38_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Power-Up/Down and Supply Line Decoupling

## Power-Up/Down and Supply Line Decoupling

At power-up and power-down, the device must not be selected; that is, chip select (S#) must follow the voltage applied on $V_{CC}$ until $V_{CC}$ reaches the correct value:

- $V_{CC,min}$ at power-up, and then for a further delay of $t_{VSL}$
- $V_{SS}$ at power-down

A safe configuration is provided in the SPI Modes section.

To avoid data corruption and inadvertent write operations during power-up, a poweron-reset (POR) circuit is included. The logic inside the device is held reset while $V_{CC}$ is less than the POR threshold voltage, $V_{WI}$ - all operations are disabled, and the device does not respond to any instruction. Moreover, the device ignores the following instructions until a time delay of 'PUW has elapsed after the moment that $V_{CC}$ rises above the $V_{WI}$ threshold:

- WRITE ENABLE
- PAGE PROGRAM
- SECTOR ERASE
- BULK ERASE
- WRITE STATUS REGISTER

However, the correct operation of the device is not guaranteed if, by this time, $V_{CC}$ is still below $V_{CC,min}$ . No WRITE STATUS REGISTER, PROGRAM, or ERASE instruction should be sent until:

- 'PUW after $V_{CC}$ has passed the $V_{WI}$ threshold
- 'VSL after $V_{CC}$ has passed the $V_{CC,min}$ level

If the time, $t$ VSL, has elapsed, after $V_{CC}$ rises above $V_{CC,min}$ , the device can be selected for READ instructions even if the $t$ PUW delay has not yet fully elapsed.

$V_{PPH}$ must be applied only when $V_{CC}$ is stable and in the $V_{CC,min}$ to $V_{CC,max}$ voltage range.

![figure](M25P16_Micron_artifacts/p39_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Power-Up/Down and Supply Line Decoupling

## Figure 23: Power-Up Timing

![figure](M25P16_Micron_artifacts/p39_pic2.png)

Line chart

After power-up, the device is in the following state:

- Standby power mode (not the deep power-down mode)
- Write enable latch (WEL) bit is reset
- Write in progress (WIP) bit is reset
- Write lock bit = 0
- Lock down bit = 0

Normal precautions must be taken for supply line decoupling to stabilize the $V_{CC}$ supply. Each device in a system should have the $V_{CC}$ line decoupled by a suitable capacitor close to the package pins; generally, this capacitor is of the order of 100 nF.

At power-down, when $V_{CC}$ drops from the operating voltage to below the POR threshold voltage $V_{WI}$ , all operations are disabled and the device does not respond to any instruction.

Note: If power-down occurs while a WRITE, PROGRAM, or ERASE cycle is in progress, some data corruption may result.

![figure](M25P16_Micron_artifacts/p40_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Power-Up Timing and Write Inhibit Voltage Threshold Specifications

## Power-Up Timing and Write Inhibit Voltage Threshold Specifications

Table 13: Power-Up Timing and $V_{WI}$ Threshold

| Symbol   | Parameter                       |   Min | Max   | Unit   |
|----------|---------------------------------|-------|-------|--------|
| tVSL     | VCC(min) to S# LOW              |    30 | -     | μs     |
| tPUW     | Time delay to write instruction |   1.0 | 10    | ms     |
| VWI      | Write Inhibit voltage           |   1.0 | 2.1   | V      |

Note: 1. Parameters are characterized by

If the time, tVSL, has elapsed, after VCC rises above VCC(min), the device can be selected for READ instructions even if the tPUW delay has not yet fully elapsed.

VPPH must be applied only when VCC is stable and in the VCCmin to VCCmax voltage range.

![figure](M25P16_Micron_artifacts/p41_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Maximum Ratings and Operating Conditions

## Maximum Ratings and Operating Conditions

Caution: Stressing the device beyond the absolute maximum ratings may cause permanent damage to the device. These are stress ratings only and operation of the device beyond any specification or condition in the operating sections of this data sheet is not recommended. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## Table 14: Absolute Maximum Ratings

| Symbol   | Parameter                                            | Min   | Max      | Units   |   Notes |
|----------|------------------------------------------------------|-------|----------|---------|---------|
| T STG    | Storage temperature                                  | -65   | 150      | °C      |         |
| T LEAD   | Lead temperature during soldering                    | -     | See note | °C      |       1 |
| V IO     | Input and output voltage (with respect to ground)    | -0.6  | V CC+0.6 | V       |       2 |
| V CC     | Supply voltage                                       | -0.6  | 4.0      | V       |         |
| V PP     | FAST PROGRAM / ERASE voltage                         | -0.2  | 10.0     | V       |         |
| V ESD    | Electrostatic discharge voltage (Human Body mod- el) | -2000 | 2000     | V       |       3 |

Notes:

1. The T LEAD signal is compliant with JEDEC Std J-STD-020C (for small body, Sn-Pb or Pb assembly), the Micron RoHS-compliant 7191395 specification, and the European directive on Restrictions on Hazardous Substances (RoHS) 2002/95/EU.
2. The minimum voltage may reach the value of -2V for no more than 20ns during transitions; the maximum may reach the value of V CC +2V for no more than 20ns during transitions.
3. The V ESD signal: JEDEC Std JESD22-A114A (C1 = 100 pF, R1 = 1500Ω, R2 = 500Ω).

## Table 15: Operating Conditions

| Symbol   | Parameter                                               |   Min | Typical   |   Max | Unit   |   Notes |
|----------|---------------------------------------------------------|-------|-----------|-------|--------|---------|
| V CC     | Supply voltage                                          |   2.7 | -         |   3.6 | V      |         |
| V PPH    | Supply voltage on W#/V PP pin for FAST PRO-GRAM / ERASE |   8.5 | -         |   9.5 | V      |         |
| T A      | Ambient operating temperature (grade 6)                 |   -40 | -         |    85 | °C     |       1 |
| T A      | Ambient operating temperature (grade 3)                 |   -40 | -         |   125 | °C     |       2 |
| T AVPP   | Ambient operating temperature for FAST PROGRAM / ERASE  |    15 | 25        |    35 | °C     |         |

Notes:

1. Autograde 6 and standard parts (grade 6) are tested to 85 °C. Autograde 6 follows the high reliability certified test flow.
2. Autograde 3 is tested to 125 °C.

## Table 16: Data Retention and Endurance

| Symbol               | Condition                     |     Min | Max   | Unit             |
|----------------------|-------------------------------|---------|-------|------------------|
| Program/Erase Cycles | Grade 6, grade 3, autograde 6 | 100,000 | -     | Cycles per block |
| Data Retention       | at 55°C                       |      20 | -     | Years            |

![figure](M25P16_Micron_artifacts/p42_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Maximum Ratings and Operating Conditions

![figure](M25P16_Micron_artifacts/p43_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Electrical Characteristics

## Electrical Characteristics

Table 17: DC Current Specifications

| Symbol   | Parameter                                   | Test Conditions                              | Min   | Max        | Units   |
|----------|---------------------------------------------|----------------------------------------------|-------|------------|---------|
| I LI     | Input leakage current                       | -                                            | -     | ±2         | μA      |
| I LO     | Output leakage current                      | -                                            | -     | ±2         | μA      |
| I CC1    | Standby current (grade 6)                   | S# = V CC, V IN = V SS or V CC               | -     | 50         | μA      |
| I CC1    | Standby current (grade 3)                   | S# = V CC, V IN = V SS or V CC               | -     | 100        | μA      |
| I CC2    | Deep power-down current (grade 6)           | S# = V CC, V IN = V SS or V CC               | -     | 10         | μA      |
| I CC2    | Deep power-down current (grade 3)           | S# = V CC, V IN = V SS or V CC               | -     | 100 100 50 | μA      |
| I CC3    | Operating current (READ)                    | C = 0.1 V CC / 0.9 V CC at 75MHz, DQ1 = open | -     | 8          | mA      |
| I CC3    | Operating current (READ)                    | C = 0.1 V CC / 0.9 V CC at 33MHz, DQ1 = open | -     | 4          | mA      |
| I CC4    | Operating current (PAGE PROGRAM)            | S# = V CC                                    | -     | 15         | mA      |
| I CC5    | Operating current (WRITE STATUS REGISTER)   | S# = V CC                                    | -     | 15         | mA      |
| I CC6    | Operating current (SECTOR ERASE)            | S# = V CC                                    | -     | 15         | mA      |
| I CC7    | Operating current (BULK ERASE)              | S# = V CC                                    | -     | 15         | mA      |
| I CCPP   | Operating current (FAST PROGRAM/ERASE)      | S# = V CC, V pp = V PPH                      | -     | 20         | mA      |
| I PP     | V pp operating current (FAST PROGRAM/ERASE) | S# = V CC, V pp = V PPH                      | -     | 20         | mA      |

Table 18: DC Voltage Specifications

| Symbol   | Parameter           | Test Conditions   | Min      | Max      | Units   |
|----------|---------------------|-------------------|----------|----------|---------|
| V IL     | Input LOW voltage   | -                 | -0.5     | 0.3 V CC | V       |
| V IH     | Input HIGH voltage  | -                 | 0.7 V CC | V CC+0.4 | V       |
| V OL     | Output LOW voltage  | I OL = 1.6mA      | -        | 0.4      | V       |
| V OH     | Output HIGH voltage | I OH = -100 μA    | V CC-0.2 | -        | V       |

![figure](M25P16_Micron_artifacts/p44_pic1.png)

Logo

## AC Characteristics

In the following AC specifications, output HIGH-Z is defined as the point where data out is no longer driven; however, this is not applicable to the M25PX64 device.

Table 19: AC Measurement Conditions

| Symbol   | Parameter                        | Min      | Max      | Unit   |
|----------|----------------------------------|----------|----------|--------|
| C L      | Load capacitance                 | 30       | 30       | pF     |
| C L      | Input rise and fall times        | -        | 5        | ns     |
| C L      | Input pulse voltages             | 0.2 V CC | 0.8 V CC | V      |
| C L      | Input timing reference voltages  | 0.3 V CC | 0.7 V CC | V      |
| C L      | Output timing reference voltages | V CC / 2 | V CC / 2 | V      |

## Figure 24: AC Measurement I/O Waveform

![figure](M25P16_Micron_artifacts/p44_pic2.png)

Cad drawing

Table 20: Capacitance

| Symbol   | Parameter                      | Test Condition   | Min   |   Max | Unit   |   Notes |
|----------|--------------------------------|------------------|-------|-------|--------|---------|
| C OUT    | Output capacitance (DQ1)       | V OUT = 0 V      | -     |     8 | pF     |       1 |
| C IN     | Input capacitance (other pins) | V IN = 0 V       | -     |     6 | pF     |       1 |

Note: 1. Values are sampled only, not 100% tested, at T A = 25°C and a frequency of 25 MHz.

Table 21: AC Specifications (25 MHz, Device Grade 3, V CC[min]=2.7V)

| Symbol   | Alt.   | Parameter                               | Min   | Typ   | Max   | Unit   | Notes   |
|----------|--------|-----------------------------------------|-------|-------|-------|--------|---------|
| f C      | f C    | Clock frequency for commands (See note) | D.C.  | -     | 25    | MHz    | 1       |
| f R      | -      | Clock frequency for READ command        | D.C.  | -     | 20    | MHz    |         |
| t CH     | t CLH  | Clock HIGH time                         | 18    | -     | -     | ns     | 2       |
| t CL     | t CLL  | Clock LOW time                          | 18    | -     | -     | ns     | 2       |
| t CLCH   | -      | Clock rise time (peak to peak)          | 0.1   | -     | -     | V/ns   | 3, 4    |
| t CHCL   | -      | Clock fall time (peak to peak)          | 0.1   | -     | -     | V/ns   | 3, 4    |
| t SLCH   | t CSS  | S# active setup time (relative to C)    | 10    | -     | -     | ns     |         |

## Micron M25P16 Serial Flash Embedded Memory AC Characteristics

![figure](M25P16_Micron_artifacts/p45_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory AC Characteristics

Table 21: AC Specifications (25 MHz, Device Grade 3, $V_{CC}[min]=2.7V$) (Continued)

| Symbol       | Alt.   | Parameter                                            | Min   | Typ   | Max   | Unit   |   Notes |
|--------------|--------|------------------------------------------------------|-------|-------|-------|--------|---------|
| $$t_{CHSL}$$ | —      | S# not active hold time (relative to C)              | 10    | —     | —     | ns     |         |
| $$t_{DVCH}$$ | tDSU   | Data in setup time                                   | 5     | —     | —     | ns     |         |
| $$t_{CHDX}$$ | tDH    | Data in hold time                                    | 5     | —     | —     | ns     |         |
| $$t_{CHSH}$$ | —      | S# active hold time (relative to C)                  | 10    | —     | —     | ns     |         |
| $$t_{SHCH}$$ | —      | S# not active setup time (relative to C)             | 10    | —     | —     | ns     |         |
| $$t_{SHSL}$$ | tCSH   | S# deselect time                                     | 100   | —     | —     | ns     |         |
| $$t_{HQZ}$$  | tDIS   | Output disable time                                  | —     | —     | 15    | ns     |       3 |
| $$t_{CLQV}$$ | tV     | Clock LOW to output valid                            | —     | —     | 15    | ns     |         |
| $$t_{CLQX}$$ | tHO    | Output hold time                                     | 0     | —     | —     | ns     |         |
| $$t_{HLCH}$$ | —      | HOLD# setup time (relative to C)                     | 10    | —     | —     | ns     |         |
| $$t_{CHHH}$$ | —      | HOLD# hold time (relative to C)                      | 10    | —     | —     | ns     |         |
| $$t_{HHCH}$$ | —      | HOLD# setup time (relative to C)                     | 10    | —     | —     | ns     |         |
| $$t_{CHHL}$$ | —      | HOLD# hold time (relative to C)                      | 10    | —     | —     | ns     |         |
| $$t_{HHQX}$$ | tLZ    | HOLD# to output LOW-Z                                | —     | —     | 15    | ns     |       3 |
| $$t_{HLQZ}$$ | tHZ    | HOLD# to output HIGH-Z                               | —     | —     | 20    | ns     |       3 |
| $$t_{WHSL}$$ | —      | WRITE PROTECT setup time                             | 20    | —     | —     | ns     |       5 |
| $$t_{SHWL}$$ | —      | WRITE PROTECT hold time                              | 100   | —     | —     | ns     |       5 |
| $$t_{DP}$$   | —      | S# HIGH to DEEP POWER-DOWN mode                      | —     | —     | 3     | μs     |       3 |
| $$t_{RES1}$$ | —      | S# HIGH to STANDBY without READ ELECTRONIC SIGNATURE | —     | —     | 30    | μs     |       3 |
| $$t_{RES2}$$ | —      | S# HIGH to STANDBY with READ ELECTRONIC SIGNATURE    | —     | —     | 30    | μs     |       3 |

Notes:

1. READ DATA BYTES at HIGHER SPEED, PAGE PROGRAM, SECTOR ERASE, BLOCK ERASE, DEEP POWER-DOWN, READ ELECTRONIC SIGNATURE, WRITE ENABLE/DISABLE, READ ID, READ/WRITE STATUS REGISTER
2. The $t_{CH}$ and $t_{CL}$ signals must be greater than or equal to 1/f $C$ .
3. The $t_{CLCH}$ , $t_{CHCL}$ , $t_{SHQZ}$ , $t_{HHQX}$ , $t_{HLQZ}$ , $t_{DP}$ , $t_{RES1}$ , and $t_{RES2}$ signal values are guaranteed by characterization, not 100% tested in production.
4. The $t_{CLCH}$ and $t_{CHCL}$ signals clock rise and fall time values are expressed as a slew-rate.
5. The $t_{WHSL}$ and $t_{SHWL}$ signals are only applicable as a constraint for a WRITE STATUS REGISTER command when SRWD bit is set at 1.

Table 22: Instruction Times (25 MHz, Device Grade 3, $V_{CC}[min]=2.7V$)

| Symbol     | Parameter                           | Min   | Typ               |   Max | Units   | Notes   |
|------------|-------------------------------------|-------|-------------------|-------|---------|---------|
| $$t_{W}$$  | WRITE STATUS REGISTER cycle time    | —     | 1.5               |    15 | ms      |         |
| $$t_{PP}$$ | PAGE PROGRAM cycle time (256 bytes) | —     | 0.8               |     5 | ms      | 2, 3    |
| $$t_{PP}$$ | PAGE PROGRAM cycle time (n bytes)   | —     | int (n/8) x 0.025 |       |         |         |
| $$t_{SE}$$ | SECTOR ERASE cycle time             | —     | 0.8               |     3 | s       |         |

![figure](M25P16_Micron_artifacts/p46_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory AC Characteristics

Table 22: Instruction Times (25 MHz, Device Grade 3, $V_{CC}[min]=2.7V$) (Continued)

| Symbol   | Parameter             | Min   |   Typ |   Max | Units   | Notes   |
|----------|-----------------------|-------|-------|-------|---------|---------|
| tBE      | BULK ERASE cycle time | -     |    10 |    20 | s       |         |

Notes:

1. Applies to the entire table: Typical values are given for $T_{A}=85^{\circ}C$ .

2. When using the PAGE PROGRAM command to program consecutive bytes, optimized timings are obtained in one sequence that includes all the bytes rather than in several sequences of only a few bytes (1 $\leq$ n $\leq$ 256).

3. (A) corresponds to the upper integer part of A. For example, int(12/8) = 2 and int(32/8) = 4.

Table 23: AC Specifications (75 MHz, Device Grade 3 and 6, $V_{CC}[min]=2.7V$)

| Symbol   | Alt.   | Parameter                                              | Min   | Typ   | Max   | Unit   | Notes   |
|----------|--------|--------------------------------------------------------|-------|-------|-------|--------|---------|
| fC       | fC     | Clock frequency for all commands (except READ)         | D.C.  | -     | 75    | MHz    |         |
| fR       | -      | Clock frequency for READ command                       | D.C.  | -     | 33    | MHz    |         |
| tCH      | tCLH   | Clock HIGH time                                        | 6     | -     | -     | ns     | 2       |
| tCL      | tCLL   | Clock LOW time                                         | 6     | -     | -     | ns     | 2       |
| tCLCH    | -      | Clock rise time (peak to peak)                         | 0.1   | -     | -     | V/ns   | 3, 4    |
| tCHCL    | -      | Clock fall time (peak to peak)                         | 0.1   | -     | -     | V/ns   | 3, 4    |
| tSLCH    | tCSS   | S# active setup time (relative to C)                   | 5     | -     | -     | ns     |         |
| tCHSL    |        | S# not active hold time (relative to C)                | 5     | -     | -     | ns     |         |
| tDVCH    | tDSU   | Data In setup time                                     | 2     | -     | -     | ns     |         |
| tCHDX    | tDH    | Data In hold time                                      | 5     | -     | -     | ns     |         |
| tCHSH    | -      | S# active hold time (relative to C)                    | 5     | -     | -     | ns     |         |
| tSHCH    | -      | S# not active setup time (relative to C)               | 5     | -     | -     | ns     |         |
| tSHSL    | tCSH   | S# deselect time                                       | 100   | -     | -     | ns     |         |
| tSHQZ    | tDIS   | Output disable time                                    | -     | -     | 8     | ns     | 3       |
| tCLQV    | tV     | Clock LOW to output valid under 30 pF                  | -     | -     | 8     | ns     |         |
| tCLQV    | tV     | Clock LOW to output valid under 10 pF                  | -     | -     | 6     | ns     |         |
| tCLQX    | tHO    | Output hold time                                       | 0     | -     | -     | ns     |         |
| tHLCH    | -      | HOLD# setup time (relative to C)                       | 5     | -     | -     | ns     |         |
| tCHHH    | -      | HOLD# hold time (relative to C)                        | 5     | -     | -     | ns     |         |
| tHHCH    | -      | HOLD# setup time (relative to C)                       | 5     | -     | -     | ns     |         |
| tCHHH    | -      | HOLD# hold time (relative to C)                        | 5     | -     | -     | ns     |         |
| tHHHQ    | tLZ    | HOLD# to output LOW-Z                                  | -     | -     | 8     | ns     | 3       |
| tHLQZ    | tHZ    | HOLD# to output HIGH-Z                                 | -     | -     | 8     | ns     | 3       |
| tWHSL    | -      | WRITE PROTECT setup time                               | 20    | -     | -     | ns     | 5       |
| tSHWL    | -      | WRITE PROTECT hold time                                | 100   | -     | -     | ns     | 5       |
| tDP      | -      | S# HIGH to DEEP POWER-DOWN mode                        | -     | -     | 3     | μs     | 3       |
| tRES1    | -      | S# HIGH to STANDBY without READ ELECTRONIC SIGNA- TURE | -     | -     | 30    | μs     | 3       |

![figure](M25P16_Micron_artifacts/p47_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory AC Characteristics

Table 23: AC Specifications (75 MHz, Device Grade 3 and 6, $V_{CC}[min]=2.7V]$ (Continued)

| Symbol   | Alt.   | Parameter                                         | Min   | Typ   |   Max | Unit   |   Notes |
|----------|--------|---------------------------------------------------|-------|-------|-------|--------|---------|
| tRES2    | -      | S# HIGH to STANDBY with READ ELECTRONIC SIGNATURE | -     | -     |    30 | μs     |       3 |

Notes:

1. Applies to entire table: 110nm technology devices are identified by the process identification digit 4 in the device marking and the process letter B in the part number.

2. The $t_{CH}$ and $t_{CL}$ signal values must be greater than or equal to 1/ $f_{C}$ .

3. The $t_{CLCH}$ , $t_{CHCL}$ , $t_{SHQZ}$ , $t_{HHQX}$ , $t_{HLQZ}$ , $t_{DP}$ , and $t_{RDP}$ signal values are guaranteed by characterization, not 100% tested in production.

4. The $t_{CLCH}$ and $t_{CHCL}$ signals clock rise and fall time values are expressed as a slew-rate.

5. The $t_{WHSL}$ and $t_{SHWL}$ signal values are only applicable as a constraint for a WRITE STATUS REGISTER command when SRWD bit is set at 1.

Table 24: Instruction Times (75 MHz, Device Grade 3 and 6, $V_{CC}[min]=2.7V]$

| Symbol   | Parameter                                             | Min   | Typ              |   Max | Units   | Notes   |
|----------|-------------------------------------------------------|-------|------------------|-------|---------|---------|
| tW       | WRITE STATUS REGISTER cycle time                      | -     | 1.3              |    15 | ms      |         |
| tPP      | PAGE PROGRAM cycle time (256 bytes)                   | -     | 0.64             |     5 | ms      | 3, 4    |
| tPP      | PAGE PROGRAM cycle time (n bytes, where n = 1 to 4)   | -     | 0.01             |       |         |         |
| tPP      | PAGE PROGRAM cycle time (n bytes, where n = 5 to 246) | -     | int (n/8) x 0.02 |       |         |         |
| tSE      | SECTOR ERASE cycle time                               | -     | 0.6              |     3 | s       |         |
| tBE      | BULK ERASE cycle time                                 | -     | 8                |    20 | s       |         |
|          |                                                       |       | 13               |    40 |         |         |

Notes:

1. Applies to the entire table: Typical values are given for $T_{A}=25^{\circ}C$ .

2. Applies to the entire table: 110nm technology devices are identified by the process identification digit 4 in the device marking and the process letter B in the part number.

3. When using the PAGE PROGRAM command to program consecutive bytes, optimized timings are obtained in one sequence that includes all the bytes rather than in several sequences of only a few bytes (1 ≤ n ≤ 256).

4. (A) corresponds to the upper integer part of A. For example, int(12/8) = 2 and int(32/8) = 4.

![figure](M25P16_Micron_artifacts/p48_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory AC Characteristics

## Figure 25: Serial Input Timing

![figure](M25P16_Micron_artifacts/p48_pic2.png)

Cad drawing

## Figure 26: Write Protect Setup and Hold during WRSR when SRWD=1 Timing

![figure](M25P16_Micron_artifacts/p48_pic3.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p49_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory AC Characteristics

## Figure 27: Hold Timing

![figure](M25P16_Micron_artifacts/p49_pic2.png)

Electrical diagram

## Figure 28: Output Timing

![figure](M25P16_Micron_artifacts/p49_pic3.png)

Electrical diagram

![figure](M25P16_Micron_artifacts/p50_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

## Package Information

Figure 29: S08N 150 mils Body Width

![figure](M25P16_Micron_artifacts/p50_pic2.png)

Cad drawing

Notes: 1. The 1 that appears in the top view of the package indicates the position of pin 1.

2. Drawing is not to scale.

![figure](M25P16_Micron_artifacts/p51_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

## Figure 30: SO8W 208 mils Body Width

![figure](M25P16_Micron_artifacts/p51_pic2.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p51_pic3.png)

Cad drawing

Note:

1.

Drawing is not to scale.

![figure](M25P16_Micron_artifacts/p51_pic4.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p51_pic5.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p52_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

Figure 31: SO16W 300 mils Body Width

![figure](M25P16_Micron_artifacts/p52_pic2.png)

Cad drawing

Note: 1. h = 0.25mm MIN, 0.75mm MAX

![figure](M25P16_Micron_artifacts/p52_pic3.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p52_pic4.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p53_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

## Figure 32: DFN8 6mm x 5mm

![figure](M25P16_Micron_artifacts/p53_pic2.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p53_pic3.png)

Cad drawing

Note: 1. Drawing is not to scale.

![figure](M25P16_Micron_artifacts/p54_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

## Figure 33: VFDFPN8 (MLP8) 6mm x 5mm

![figure](M25P16_Micron_artifacts/p54_pic2.png)

Cad drawing

Note: 1. Drawing is not to scale.

![figure](M25P16_Micron_artifacts/p55_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

Figure 34: VFDFPN8 (MLP8) 8mm x 6mm

![figure](M25P16_Micron_artifacts/p55_pic2.png)

Cad drawing

Note: 1. Drawing is not to scale.

![figure](M25P16_Micron_artifacts/p56_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

## Figure 35: UFDFPN8 (MLP8) 4mm x 3mm

![figure](M25P16_Micron_artifacts/p56_pic2.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p56_pic3.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p56_pic4.png)

Cad drawing

![figure](M25P16_Micron_artifacts/p56_pic5.png)

Cad drawing

Notes: 1. The dimension 0.30 ±0.05 applies to the metallic terminal and is measured between 0.15mm and 0.30mm from terminal tip. If the terminal has the optional radius on the other end of the terminal, the dimensions should not be measured in that radius area.

2. Maximum package warping is 0.05mm; maximum allowable burrs is 0.076mm in all directions; bilateral coplanarity zone apples to the exposed heat sink slug as well as to the terminals.
3. Drawing is not to scale.

![figure](M25P16_Micron_artifacts/p57_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Package Information

## Figure 36: UFDFPN8 (MLP8) 2mm x 3mm

![figure](M25P16_Micron_artifacts/p57_pic2.png)

Cad drawing

Note: 1. Drawing is not to scale.

![figure](M25P16_Micron_artifacts/p58_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Device Ordering Information

## Device Ordering Information

## Standard Parts

Micron Serial NOR Flash devices are available in different configurations and densities. Verify valid part numbers by using Micron's part catalog search at micron.com. To compare features and specifications by device type, visit micron.com/products. Contact the factory for devices not found.

For more information on how to identify products and top-side marking by the process identification letter, refer to technical note TN-12-24, "Serial Flash Memory Device Marking for the M25P, M25PE, M25PX, and N25Q Product Families."

Table 25: Part Number Example

| Device Type   |   Density | Security Features   | Operating Voltage   | Package   |   Device Grade | Packing Option   | Plating Technology   | Lithography   | Automotive Grade   |
|---------------|-----------|---------------------|---------------------|-----------|----------------|------------------|----------------------|---------------|--------------------|
| M25P          |        16 | –                   | V                   | MN        |              6 | T                | P                    | B             | A                  |

## Table 26: Part Number Information Scheme

| Part Number Category   | Category Details                                                                                 | Category Details                                                                                 | Notes   |
|------------------------|--------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|---------|
| Device type            | M25P = Serial Flash memory for code storage                                                      | M25P = Serial Flash memory for code storage                                                      |         |
| Density                | 16 = 16Mb (2 Meg x 8)                                                                            | 16 = 16Mb (2 Meg x 8)                                                                            |         |
| Security features      | - = no extra security                                                                            | - = no extra security                                                                            | 1       |
| Security features      | S = CFD programmed with UID                                                                      | S = CFD programmed with UID                                                                      |         |
| Operating voltage      | V = V CC = 2.7V to 3.6V                                                                          | V = V CC = 2.7V to 3.6V                                                                          |         |
| Package                | MN = SO8N (150 mils width)                                                                       | MN = SO8N (150 mils width)                                                                       | 2       |
| Package                | MW = SO8W (208 mils width)                                                                       | MW = SO8W (208 mils width)                                                                       |         |
| Package                | MF = SO16W (300 mils width)                                                                      | MF = SO16W (300 mils width)                                                                      |         |
| Package                | MP = VFDPFN8 6mm x 5mm (MLP8)                                                                    | MP = VFDPFN8 6mm x 5mm (MLP8)                                                                    |         |
| Package                | ME = VFDPFN8 8mm x 6mm (MLP8)                                                                    | ME = VFDPFN8 8mm x 6mm (MLP8)                                                                    | 3       |
| Package                | MC = UFDPFN8 4mm x 3mm (MLP8)                                                                    | MC = UFDPFN8 4mm x 3mm (MLP8)                                                                    |         |
| Device Grade           | 6 = Industrial temperature range: -40°C to 85°C. Device tested with standard test flow.          | 6 = Industrial temperature range: -40°C to 85°C. Device tested with standard test flow.          |         |
| Device Grade           | 3 = Automotive temperature range: -40°C to 125°C. Device tested with high reliability test flow. | 3 = Automotive temperature range: -40°C to 125°C. Device tested with high reliability test flow. | 4, 5    |
| Packing Option         | - = Standard packing (tube for SO8N, SO8W, and SO16W packages; tray for MLP packages)            | - = Standard packing (tube for SO8N, SO8W, and SO16W packages; tray for MLP packages)            |         |
| Packing Option         | T = Tape and reel packing                                                                        | T = Tape and reel packing                                                                        |         |
| Plating technology     | P or G = RoHS compliant                                                                          | P or G = RoHS compliant                                                                          |         |
| Lithography            | B = 110nm technology, Fab 13 diffusion plant                                                     | B = 110nm technology, Fab 13 diffusion plant                                                     |         |

![figure](M25P16_Micron_artifacts/p59_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Device Ordering Information

## Table 26: Part Number Information Scheme (Continued)

| Part Number Category   | Category Details                                                                   | Notes   |
|------------------------|------------------------------------------------------------------------------------|---------|
| Automotive Grade       | A = Automotive: -40°C to 85°C part. Device tested with high reliability test flow. | -       |
| Automotive Grade       | - = Standard: -40°C to 125°C.                                                      |         |

Notes:

1. Secure options are available upon customer request.

2. Package is available only for products in the 110nm process technology.
3. Note for new designs. Use the MP package for new designs.
4. Micron recommends the use of the automotive grade device in the automotive environment, autograde 6 and grade 3.
5. Device grade 3 is available in an SO8 RoHS compliant package.

Note: The category of second Level Interconnect is marked on the package and on the inner box label, in compliance with JEDEC Standard JESD97. The maximum ratings related to soldering conditions are also marked on the inner box label.

## Automotive Parts

## Table 27: Part Number Example

| Part Number Category - Device Type   |   Part Number Category - Density | Part Number Category - Security Features   | Part Number Category - Operating Voltage   | Part Number Category - Package   |   Part Number Category - Device Grade | Part Number Category - Packing Option   | Part Number Category - Plating Technology   | Part Number Category - Lithography   | Part Number Category - Automotive   | Automotive Grade   |
|--------------------------------------|----------------------------------|--------------------------------------------|--------------------------------------------|----------------------------------|---------------------------------------|-----------------------------------------|---------------------------------------------|--------------------------------------|-------------------------------------|--------------------|
| M25P                                 |                               16 | -                                          | V                                          | MN                               |                                     6 | T                                       | P                                           | B                                    | A                                   |                    |

## Table 28: Part Number Information Scheme

| Part Number Category   | Category Details                                                                                 |   Notes |
|------------------------|--------------------------------------------------------------------------------------------------|---------|
| Device type            | M25P = Serial Flash memory for code storage                                                      |         |
| Density                | 16 = 8Mb (2 Meg x 8)                                                                             |         |
| Security features      | - = no extra security                                                                            |         |
| Operating voltage      | V = V CC = 2.7V to 3.6V                                                                          |         |
| Package                | MN = SO8N (150 mils width)                                                                       |         |
| Package                | MF = SO16W (300 mils width)                                                                      |         |
| Device Grade           | 6 = Industrial temperature range: -40°C to 85°C. Device tested with high reliability test flow.  |         |
| Device Grade           | 3 = Automotive temperature range: -40°C to 125°C. Device tested with high reliability test flow. |       1 |
| Packing Option         | - = Tube                                                                                         |         |
| Packing Option         | T = Tape and reel packing                                                                        |         |
| Packing Option         | Y = Tray                                                                                         |         |
| Plating technology     | P = RoHS compliant                                                                               |         |

![figure](M25P16_Micron_artifacts/p60_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Device Ordering Information

Table 28: Part Number Information Scheme (Continued)

| Part Number Category   | Category Details                                                                                                  |   Notes |
|------------------------|-------------------------------------------------------------------------------------------------------------------|---------|
| Lithography            | B = 110nm technology, Fab 13 diffusion plant                                                                      |         |
| Automotive Grade       | A = Automotive: -40°C to 85°C part. Only with temperature grade 6. Device tested with high reliability test flow. |       1 |
| Automotive Grade       | - = Automotive: -40°C to 125°C.                                                                                   |         |

Note: 1. Micron recommends the use of the automotive grade device in the automotive environment, autograde 6 and grade 3.

![figure](M25P16_Micron_artifacts/p61_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Revision History

## Revision History

Rev. J - 1/18

• Added Important Notes and Warnings section for further clarification aligning to industry standards

Rev. I - 4/15

• UID programmed for package UFDFPN8 4 x 3

• Updated note 1 in the Read Identification Data Out Sequence table

Rev. H - 1/14

• In standard and automotive ordering information, revised package option and changed Fab 2 to Fab 13

Rev. G - 1/13

• Removed part numbers from page 1

• Updated READ Identification in the Command Set Codes table to include 9Eh information

• Updated SO8W 208 mils Body Width drawing

• Updated Device Ordering Information section

Rev. F - 10/12

• Updated ordering information and package options

• Deleted old, extraneous pre-Micron revision history changes

Rev. E - 8/12

• Updated Command Set to include RELEASE FROM DEEP POWER-DOWN

• Updated Memory Map to eliminate the 64KB block box

Rev. D - 5/12

• In Signal Names table, changed direction column for DQ0 and DQ1 to input and output respectively

• Changed the Write Disable Command Sequenced graphic

• Revised Write Status Register topic

• Revised Power-Up/Down and Supply Line Decoupling topic

Rev. C - 3/12

• Updated address range in Memory Map

Rev. B - 3/12

• Corrected error in SO8N package drawing.

• Updated packing options in the Part Number Information Scheme table in Device Or- dering Information

![figure](M25P16_Micron_artifacts/p62_pic1.png)

Logo

## Micron M25P16 Serial Flash Embedded Memory Revision History

## Rev. A – 9/2011

- Applied Micron brand

8000 S. Federal Way, P.O. Box 6, Boise, ID 83707-0006, Tel: 208-368-4000

www.micron.com/products/support Sales inquiries: 800-932-4992

Micron and the Micron logo are trademarks of Micron Technology, Inc.

All other trademarks are the property of their respective owners.

This data sheet contains minimum and maximum limits specified over the power supply and temperature range set forth herein. Although considered final, these specifications are subject to change, as further product development and data characterization sometimes occur.

## Mouser Electronics

Authorized Distributor

Click to View Pricing, Inventory, Delivery &amp; Lifecycle Information:

## Micron Technology:

| M25P16-VMC6TG   | M25P16-VMF3TPB   | M25P16-VMF6P   | M25P16-VMF6TP   | M25P16-VMN6YPBA   | M25P16-VMP6G   |
|-----------------|------------------|----------------|-----------------|-------------------|----------------|
| M25P16-VMN6TP   | M25P16-VMN6TPBA  | M25P16-VMW6G   | M25P16-VMP6TG   | M25P16-VMN3PB     | M25P16-        |
| VMN3TPB         | M25P16-VMN3YPB   | M25P16-VMN6P   | M25P16-VMN6PBA  | M25P16-V6D11      |                |
---

## Source notes
- Source: `Micron/M25P16_Micron.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `M25P16_Micron_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 1 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
Products and specifications discussed herein are subject to change by Micron without notice.
~~~~

### Supplement page 2

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 2 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 3

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 3 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 4

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 4 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 5

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 5 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 6

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 6 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 7

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 7 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 8

~~~~text
9DQ1
VSSS#
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 8 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 9

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 9 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 10

~~~~text
MSB
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 10 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 11

~~~~text
SCK
CS3 CS2 CS1
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 11 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 12

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 12 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 13

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 13 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 14

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 14 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 15

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 15 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 16

~~~~text
HOLD condition (standard use) HOLD condition (nonstandard use)
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 16 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 17

~~~~text
Generator
Data Buffer
X Decoder
Y Decoder
00000h
1FFFFFh
000FFh
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 17 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 18

~~~~text
30 001E 0000 001E FFFF
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 18 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 19

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 19 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 20

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 20 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 21

~~~~text
0 1 2 4 53 76
MSB
0 0 0 0 0 011
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 21 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 22

~~~~text
0 1 2 4 53 76
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 22 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 23

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 23 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 24

~~~~text
UIDDevice
MSB MSB
LSBLSB
7 8 15 16 32310
MSB
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 24 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 25

~~~~text
MSB
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 25 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 26

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 26 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 27

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 27 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 28

~~~~text
MSB
MSB
DIN DIN DIN DIN DINDIN DIN DIN DIN
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 28 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 29

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 29 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 30

~~~~text
MSB
7 8 Cx0
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 30 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 31

~~~~text
7 8 Cx0
MSB
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 31 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 32

~~~~text
7 8 Cx0
MSB
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 32 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 33

~~~~text
7 8 Cx0
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 33 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 34

~~~~text
70
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 34 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 35

~~~~text
70
MSB
Deep Power-Down ModeStandby Mode
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 35 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 36

~~~~text
70
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 36 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 37

~~~~text
7 8 Cx0
MSB
MSB
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 37 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 38

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 38 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 39

~~~~text
Chip selection not allowed
READ access allowed Device fully
accessible
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 39 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 40

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 40 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 41

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 41 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 42

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 42 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 43

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 43 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 44

~~~~text
timing reference levels
Input levels
0.5VCC
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 44 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 45

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 45 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 46

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 46 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 47

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 47 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 48

~~~~text
MSB IN
tCHSHtCHSL
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 48 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 49

~~~~text
tQLQH
tQHQL
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 49 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 50

~~~~text
Gauge plane
0.10 MIN/
0.40 MIN/
1.27 MAX
0.28 MIN/
0.48 MAX
0.17 MIN/
0.23 MAX
 x 45°0.25 MIN/ 0.50 MAX
0.10 MAX
1.75 MAX/
1.27 TYP
1.04 TYP
1.25 MIN
3.90 ±0.10
6.00 ±0.20
4.90 ±0.10
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 50 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 51

~~~~text
1.70 MIN/
1.91 MAX
1.78 MIN/
2.16 MAX 0.15 MIN/
5.08 MIN/
5.49 MAX
5.08 MIN/
5.49 MAX
7.70 MIN/
8.10 MAX
0.36 MIN/
0.48 MAX
1.27 TYP
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 51 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 52

~~~~text
0.23 MIN/
0.32 MAX
0.40 MIN/
1.27 MAX
0.20 ±0.12.5 ±0.15
10.30 ±0.20
7.50 ±0.10
10.00 MIN/
10.65 MAX
0.33 MIN/
0.51 MAX
1.27 TYP
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 52 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 53

~~~~text
0.20 TYP
Seating plane
Leads coplinarity
laser marking
1.27
TYP3.00 ±0.20
0.02 +0.03 -0.02
0.40 +0.08 -0.053.00 ±0.20
0.80 ±0.10
0.08 C
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 53 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 54

~~~~text
0.20 TYP
5.75 TYP
indicator 1.27
TYP4 +0.30 -0.20
0.60 +0.15 -0.10
0.85 +0.15 -0.05
0.40 +0.08 -0.053.40 ±0.20
0.10 MAX/
2x
4.75 TYP
0.65 TYP
0.10 C B
0.10 C A
0.10 C A B
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 54 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 55

~~~~text
8.00 TYP
6.00 TYP 4.80 TYP
0.85 TYP
1.27 MIN
5.16 TYP
0.00 MIN/0.05 MAX
0.82 MIN 0.15 MAX0.50 -0.05 +0.10
0.40 -0.05 +0.08
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 55 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 56

~~~~text
0.10 C
0.10 C
2X
2X
Bottom View
0.10 C
Seating Plane
0.20 DIA TYP
0.10 C A B
Datum A
Datum B
Datum A or B
0.127 MIN/
0.80 TYP
0.80 TYP
0.40 TYP
0.02 -0.02 +0.03
0.55 -0.10 +0.05//
0.60 ±0.05
0.20 ±0.10
4.00 ±0.10
0.80 ±0.10
8 x (0.60 ±0.05)
3.00 ±0.10
5678
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 56 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 57

~~~~text
0.55 -0.10 +0.05
0.02 -0.02 +0.03
0.50 TYP
0.08 MAX
2.00 -0.10 +0.10
1.60 -0.10 +0.10
3.00 -0.10 +0.10 0.20 -0.10 +0.10
0.45 -0.05 +0.05
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 57 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 58

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 58 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 59

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 59 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 60

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 60 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 61

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 61 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

### Supplement page 62

~~~~text
PDF: 09005aef8456656c
m25p16.pdf - Rev. J 1/18 EN 62 Micron Technology, Inc. reserves the right to change products or specifications without notice. © 2011 Micron Technology, Inc. All rights reserved.
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
• SPI bus compatible serial interface
• 2.7V to 3.6V single supply voltage
• Page program (up to 256 bytes) in 0.64ms (TYP)
• Erase capability
– Sector erase: 512Kb in 0.6 s (TYP)
– Bulk erase: 16Mb in 13 s (TYP)
– Hardware write protection: protected area size
defined by non-volatile bits BP0, BP1, BP2
• Deep power down: 1µA (TYP)
– JEDEC standard 2-byte signature (2015h)
– Unique ID code (UID) and 16 bytes of read-only
– RES command, one-byte signature (14h) for
• More than 100,000 write cycles per sector
– SO8N (MN) 150 mils
– VFDFPN8 (MP) MLP8 6mm x 5mm
– VFDFPN8 (ME) MLP8 8mm x 6mm
– UFDFPN8 (MC) MLP8 4mm x 3mm
Products and specifications discussed herein are subject to change by Micron without notice.
~~~~

### Count supplement page 2

~~~~text
Important Notes and Warnings .........................................................................................................................  6
SPI Modes ......................................................................................................................................................  10
Polling during a Write, Program, or Erase Cycle ............................................................................................  12
Active Power, Standby Power, and Deep Power-Down ..................................................................................  12
Hold Condition ..........................................................................................................................................  15
Memory Configuration and Block Diagram ..................................................................................................  17
Command Set Overview .................................................................................................................................  19
WRITE ENABLE ..............................................................................................................................................  21
READ STATUS REGISTER ................................................................................................................................  25
WIP Bit ......................................................................................................................................................  27
WEL Bit ......................................................................................................................................................  27
Block Protect Bits .......................................................................................................................................  27
SRWD Bit ...................................................................................................................................................  27
READ DATA BYTES at HIGHER SPEED ............................................................................................................  31
DEEP POWER-DOWN .....................................................................................................................................  35
AC Characteristics ..........................................................................................................................................  44
Rev. I – 4/15 ................................................................................................................................................  61
Rev. H – 1/14 ..............................................................................................................................................  61
~~~~

### Count supplement page 3

~~~~text
Rev. E – 8/12 ...............................................................................................................................................  61
Rev. B – 3/12 ...............................................................................................................................................  61
Rev. A – 9/2011 ...........................................................................................................................................  62
~~~~

### Count supplement page 4

~~~~text
List of Figures
Figure 1:   Logic Diagram ...................................................................................................................................  7
Figure 2:   Pin Connections: SO8, VFQFPN , VDFPN  ...........................................................................................  8
Figure 3:   Pin Connections: SO16 ......................................................................................................................  8
Figure 4:   SPI Modes Supported ......................................................................................................................  10
Figure 5:   Bus Master and Memory Devices on the SPI Bus ...............................................................................  11
Figure 6:   Hold Condition Activation ...............................................................................................................  16
Figure 8:   WRITE ENABLE Command Sequence ..............................................................................................  21
Figure 9:   WRITE DISABLE Command Sequence .............................................................................................  22
Figure 10:   READ IDENTIFICATION Command Sequence ................................................................................  24
Figure 11:   READ STATUS REGISTER Command Sequence ..............................................................................  25
Figure 14:   WRITE STATUS REGISTER Command Sequence .............................................................................  28
Figure 15:   READ DATA BYTES Command Sequence ........................................................................................  30
Figure 24:   AC Measurement I/O Waveform .....................................................................................................  44
Figure 25:   Serial Input Timing ........................................................................................................................  48
Figure 26:   Write Protect Setup and Hold during WRSR when SRWD=1 Timing  .................................................  48
Figure 27:   Hold Timing ..................................................................................................................................  49
Figure 35:   UFDFPN8 (MLP8) 4mm x 3mm ......................................................................................................  56
~~~~

### Count supplement page 5

~~~~text
Table 9:   Sectors 31:0 ......................................................................................................................................  18
Table 11:   READ IDENTIFICATION Data Out Sequence ....................................................................................  23
Table 21:   AC Specifications (25 MHz, Device Grade 3, VCC[min]=2.7V) .............................................................  44
Table 22:   Instruction Times (25 MHz, Device Grade 3, V CC[min]=2.7V) ............................................................  45
Table 23:   AC Specifications (75 MHz, Device Grade 3 and 6, VCC[min]=2.7V) ....................................................  46
Table 24:   Instruction Times (75 MHz, Device Grade 3 and 6, V CC[min]=2.7V) ...................................................  47
~~~~

### Count supplement page 6

~~~~text
information supplied prior to the publication hereof. You may not rely on any information set forth in this docu-
ment if you obtain the product described herein from any unauthorized distributor or other source not authorized
Automotive Applications. Products are not designed or intended for use in automotive applications unless specifi-
cally designated by Micron as automotive-grade by their respective data sheets. Distributor and customer/distrib-
utor shall assume the sole risk and liability for and shall indemnify and hold Micron harmless against all claims,
automotive-grade products in automotive applications. Customer/distributor shall ensure that the terms and con-
ditions of sale between customer/distributor and any customer of distributor/customer (1) state that Micron
demnify and hold Micron harmless against all claims, costs, damages, and expenses and reasonable attorneys'
Critical Applications. Products are not authorized for use in applications in which failure of the Micron compo-
nent could result, directly or indirectly in death, personal injury, or severe property or environmental damage
("Critical Applications"). Customer must protect against death, personal injury, and severe property and environ-
mental damage by incorporating safety design measures into customer's applications to ensure that failure of the
product liability, personal injury, or death arising in any way out of such critical application, whether or not Mi-
cron or its subsidiaries, subcontractors, or affiliates were negligent in the design, manufacture, or warning of the
Customer Responsibility. Customers are responsible for the design, manufacture, and operation of their systems,
applications, and products using Micron products. ALL SEMICONDUCTOR PRODUCTS HAVE INHERENT FAIL-
URE RATES AND LIMITED USEFUL LIVES. IT IS THE CUSTOMER'S SOLE RESPONSIBILITY TO DETERMINE
WHETHER THE MICRON PRODUCT IS SUITABLE AND FIT FOR THE CUSTOMER'S SYSTEM, APPLICATION, OR
in customer's applications and products to eliminate the risk that personal injury, death, or severe property or en-
vironmental damages will result from failure of any semiconductor component.
breach of contract or other legal theory, unless explicitly stated in a written agreement executed by Micron's duly
~~~~

### Count supplement page 7

~~~~text
The M25P16 is an 16Mb (2Mb x 8) serial Flash memory device with advanced write pro-
tection mechanisms accessed by a high speed SPI-compatible bus. The device supports
high-performance commands for clock frequency up to 75MHz.
The memory can be programmed 1 to 256 bytes at a time using the PAGE PROGRAM
tire memory can be erased using the BULK ERASE command, or it can be erased one
sector at a time using the SECTOR ERASE command.
VCC
VSS
W#
DQ0 Serial data input Input
DQ1 Serial data output Output
W# Write protect Input
VCC Supply voltage –
VSS Ground –
~~~~

### Count supplement page 8

~~~~text
Figure 2: Pin Connections: SO8, VFQFPN , VDFPN
VCC
VSS
C W#
ternally to VSS, and must not be connected to any other voltage or signal line on the
how to identify pin 1.
VCC
 W#/VPP
Notes: 1. DU = Don't Use
~~~~

### Count supplement page 9

~~~~text
DQ1 Output Serial data: The DQ1 output signal is used to transfer data serially out of the device.
DQ0 Input Serial data: The DQ0 input signal is used to transfer data serially into the device. It
C Input Clock: The C input signal provides the timing of the serial interface. Commands, ad-
dresses, or data present at serial data input (DQ0) is latched on the rising edge of the
S# Input Chip select: When the S# input signal is HIGH, the device is deselected and DQ1 is at
high impedance. Unless an internal PROGRAM, ERASE, or WRITE STATUS REGISTER cy-
cle is in progress, the device will be in the standby power mode (not the deep power-
After power-up, a falling edge on S# is required prior to the start of any command.
without deselecting the device. During the hold condition, DQ1 is High-Z. DQ0 and C
are "Don’t Care." To start the hold condition, the device must be selected, with S#
W#/VPP Input Write protect: The W#/VPP signal is both a control input and a power supply pin. The
two functions are selected by the voltage range applied to the pin. If the W#/VPP input
is kept in a low voltage range (0 V to VCC) the pin is seen as a control input. The W#
program or erase commands as specified by the values in BP2, BP1, and BP0 bits of the
Status Register. VPP acts as an additional power supply if it is in the range of VPPH, as
defined in the AC Measurement Conditions table. Avoid applying VPPH to the W#/VPP
VCC Power Device core power supply: Source voltage.
VSS Ground Ground: Reference for the VCC supply voltage.
~~~~

### Count supplement page 10

~~~~text
• CPOL = 0, CPHA = 0
• CPOL = 1, CPHA = 1
• C remains at 0 for (CPOL = 0, CPHA = 0)
put (DQ1) line at a time, while the other devices are High-Z. An example of three devi-
ces connected to an MCU on an SPI bus is shown here.
~~~~

### Count supplement page 11

~~~~text
SDO
SDI
(0, 0) or (1, 1)
R R R
VCC
VCC VCC VCC
VSS
VSS VSS VSS
Notes: 1. WRITE PROTECT (W#) and HOLD# should be driven HIGH or LOW as appropriate.
S# line High-Z.
3. The bus master may enter a state where all I/O are High-Z at the same time; for exam-
ple, when the bus master is reset. Therefore, C must be connected to an external pull-
down resistor so that when all I/O are High-Z, S# is pulled HIGH while C is pulled LOW.
This ensures that S# and C do not go HIGH at the same time and that the tSHCH require-
ment is met.
4. The typical value of R is 100kΩ, assuming that the time constant R × Cp (Cp = parasitic
5. Example: Given that Cp = 50pF (R × Cp = 5μs), the application must ensure that the bus
~~~~

### Count supplement page 12

~~~~text
the internal PROGRAM cycle of duration tPP. To spread this overhead, the PAGE PRO-
GRAM command allows up to 256 bytes to be programmed at a time (changing bits
from 1 to 0), provided they lie in consecutive addresses on the same page of memory. To
The PAGE PROGRAM command allows bits to be reset from 1 to 0. Before this can be
applied, the bytes of memory need to have been erased to all 1s (FFh). This can be ach-
ieved a sector at a time using the SECTOR ERASE command, or throughout the entire
memory using the BULK ERASE command. This starts an internal ERASE cycle of dura-
tion tSE or tBE. The ERASE command must be preceded by a WRITE ENABLE command.
not waiting for the worst case delay (tW, tPP, tSE, or tBE).
The write in progress (WIP) bit is provided in the status register so that the application
program can monitor this bit in the status register, polling it to establish when the pre-
vious WRITE cycle, PROGRAM cycle, or ERASE cycle is complete.
REGISTER). The device then goes in to the STANDBY POWER mode. The device con-
sumption drops to ICC1.
is executed. The device consumption drops further to ICC2. The device remains in this
ERASE operations. For further information, see the DEEP POWER DOWN command.
~~~~

### Count supplement page 13

~~~~text
bits, see READ STATUS REGISTER (page 25).
Non-volatile memory is used in environments that can include excessive noise. The fol-
lowing capabilities help protect data in these noisy environments.
Power on reset and an internal timer (tPUW) can provide protection against inadvertent
the write enable latch (WEL) bit.
fers extra software protection since all PROGRAM, and ERASE commands are ignored
Memory can be configured as read-only using the block protect bits (BP2, BP1, BP0) as
W# pin. This freezes the status register in a read-only mode. In this mode, the block pro-
tect (BP) bits and the status register write disable bit (SRWD) are protected.
BP Bit 1 BP Bit 0 Protected Area Unprotected Area
0 0 none All sectors (sectors 0 to 3)
0 1 Upper 4th (sector 3) Lower 3/4ths (sectors 0 to 2)
1 0 Upper half (sectors 2 and 3) Lower half (sectors 0 and 1)
1 1 All sectors (sectors 0 to 3) none
Note: 1. 0 0 = unprotected area (sectors): The device is ready to accept a BULK ERASE command
only if all block protect bits (BP1, BP0) are 0.
BP Bit 2 BP Bit 1 BP Bit 0 Protected Area Unprotected Area
0 0 0 none All sectors (sectors 0 to 7)
~~~~

### Count supplement page 14

~~~~text
BP Bit 2 BP Bit 1 BP Bit 0 Protected Area Unprotected Area
0 0 1 Upper 8th (sectors 7) Lower 7/8ths (sectors 0 to 6)
0 1 0 Upper 4th (sectors 6 and 7) Lower 3/4ths (sectors 0 to 5)
0 1 1 Upper half (sectors 4 to 7) Lower half (sectors 0 to 3)
1 0 0 All sectors (sectors 0 to 7) none
1 0 1 All sectors (sectors 0 to 7) none
1 1 0 All sectors (sectors 0 to 7) none
1 1 1 All sectors (sectors 0 to 7) none
~~~~

### Count supplement page 16

~~~~text
To enter the hold condition, the device must be selected, with S# LOW. The hold condi-
tion starts on the falling edge of the HOLD# signal, if this coincides with serial clock (C)
being LOW. The hold condition ends on the rising edge of the HOLD# signal, if this co-
incides with C being LOW. If the falling edge does not coincide with C being LOW, the
hold condition starts after C next goes LOW. Similarly, if the rising edge does not coin-
cide with C being LOW, the hold condition ends after C next goes LOW.
During the hold condition, DQ1 is HIGH impedance while DQ0 and C are Don’t Care.
~~~~

### Count supplement page 17

~~~~text
I/O Shift Register
and Counter
~~~~

### Count supplement page 19

~~~~text
be driven HIGH. Otherwise, the command is rejected and not executed.
command cycle, a PROGRAM command cycle, or an ERASE command cycle. In addi-
tion, the internal cycle for each of these commands continues unaffected.
~~~~

### Count supplement page 20

~~~~text
Address Dummy Data
~~~~

### Count supplement page 21

~~~~text
The WRITE ENABLE command sets the write enable latch (WEL) bit.
The WEL bit must be set before execution of every PROGRAM, ERASE, and WRITE com-
mand.
Don’t Care
DQ[0]
High-ZDQ1
~~~~

### Count supplement page 22

~~~~text
Don’t Care
DQ[0]
High-ZDQ1
0 0 0 0 0 001
~~~~

### Count supplement page 23

~~~~text
• Manufacturer identification (1 byte): This is assigned by JEDEC.
• A Unique ID code (UID) (17 bytes,16 available upon customer request): The first byte
customers do not make requests, the devices are shipped with all the CFD bytes pro-
grammed to zero. Parts with a top marking year and week code greater than "06/2015"
rial Flash Memory Device Marking for the M25P/PE/PX, M45PE, and N25Q Product Fami-
lies" on micron.com.
A READ IDENTIFICATION command is not decoded while an ERASE or PROGRAM cy-
cle is in progress and has no effect on a cycle in progress. The READ IDENTIFICATION
during data output. When S# is driven HIGH, the device is put in the STANDBY POWER
~~~~

### Count supplement page 24

~~~~text
High-ZDQ1
DOUT DOUT DOUT DOUT
DOUT DOUT
Don’t Care
~~~~

### Count supplement page 25

~~~~text
register may be read at any time, even while a PROGRAM, ERASE, or WRITE STATUS
REGISTER cycle is in progress. When one of these cycles is in progress, it is recommen-
ded to check the write in progress (WIP) bit before sending a new command to the de-
vice. It is also possible to read the status register continuously.
High-ZDQ1
DOUT DOUT DOUT DOUT DOUT
DOUT DOUT DOUT DOUT
Don’t Care
b7
b0
~~~~

### Count supplement page 27

~~~~text
set to 0, the internal write enable latch is reset and no WRITE STATUS REGISTER, PRO-
GRAM, or ERASE command is accepted.
When one or more of the block protect bits is set to 1, the relevant memory area, as de-
fined in the Protected Area Sizes table, becomes protected against PAGE PROGRAM and
ly if all block protect bits are 0.
protect (W#/VPP) signal. When the SRWD bit is set to 1 and W#/V PP is driven LOW, the
only bits and the WRITE STATUS REGISTER command is no longer accepted for execu-
tion.
~~~~

### Count supplement page 28

~~~~text
ABLE command must have been executed previously. After the WRITE ENABLE com-
mand has been decoded and executed, the device sets the write enable latch (WEL) bit.
WRITE STATUS REGISTER command has no effect on b6, b5, b4, b1, and b0 of the sta-
tus register. The status register b6, b5, and b4 are always read as "0". S# must be driven
DIN DIN DIN DIN DINDIN DIN DIN DIN
As soon as S# is driven HIGH, the self-timed WRITE STATUS REGISTER cycle is initi-
ated; its duration is tW. While the WRITE STATUS REGISTER cycle is in progress, the sta-
tus register may still be read to check the value of the write in progress (WIP) bit. The
register write disable (SRWD) bit in accordance with the write protect (W#/VPP) signal.
The SRWD bit and the W#/VPP signal allow the device to be put in the hardware protec-
ted (HPM) mode. The WRITE STATUS REGISTER command is not executed once the
HPM is entered. The options for enabling the status register protection modes are sum-
marized here.
~~~~

### Count supplement page 29

~~~~text
W#/VPP
ENABLE command, regardless of whether the W#/VPP signal is driven HIGH or LOW.
When the status register SRWD bit is set to 1, two cases need to be considered depend-
ing on the state of the W#/VPP signal:
• If the W#/VPP signal is driven HIGH, it is possible to write to the status register provi-
ded that the WEL bit has been set previously by a WRITE ENABLE command.
• If the W#/VPP signal is driven LOW, it is not possible to write to the status register even
tempts to write to the status register are rejected, and are not accepted for execution.
Regardless of the order of the two events, the HPM can be entered in either of the fol-
lowing ways:
• Setting the status register SRWD bit after driving the W#/VPP signal LOW
• Driving the W#/VPP signal LOW after setting the status register SRWD bit.
The only way to exit the HPM is to pull the W#/VPP signal HIGH. If the W#/VPP signal is
~~~~

### Count supplement page 30

~~~~text
READ DATA BYTES is followed by a 3-byte address (A23-A0), each bit being latched-in
shifted out on serial data output (DQ1), each bit being shifted out at a maximum fre-
quency fR during the falling edge of C.
The first byte addressed can be at any location. The address is automatically incremen-
ted to the next higher address after each byte of data is shifted out. Therefore, the entire
dress is reached, the address counter rolls over to 000000h, allowing the read sequence
DQ[0]
A[MAX]
A[MIN]
High-ZDQ1
DOUT DOUT DOUT DOUT DOUT
DOUT DOUT DOUT DOUT
Note: 1. Cx = 7 + (A[MAX] + 1).
~~~~

### Count supplement page 31

~~~~text
A0) and a dummy byte, each bit being latched-in during the rising edge of serial clock
(DQ1) at a maximum frequency fC, during the falling edge of C.
The first byte addressed can be at any location. The address is automatically incremen-
ted to the next higher address after each byte of data is shifted out. Therefore, the entire
ing the read sequence to be continued indefinitely.
A[MAX]
A[MIN]
DOUT DOUT DOUT DOUT DOUT
DOUT DOUT DOUT DOUT
Note: 1. Cx = 7 + (A[MAX] + 1).
~~~~

### Count supplement page 32

~~~~text
cepted a WRITE ENABLE command must be executed. After the WRITE ENABLE com-
mand has been decoded, the device sets the write enable latch (WEL) bit.
As soon as S# is driven HIGH, the self-timed PAGE PROGRAM cycle is initiated; the cy-
cles's duration is tPP. While the PAGE PROGRAM cycle is in progress, the status register
the self-timed PAGE PROGRAM cycle, and 0 when the cycle is completed. At some un-
DQ[0]
A[MAX]
A[MIN]
DIN DIN DIN DIN DIN
Note: 1. Cx = 7 + (A[MAX] + 1).
~~~~

### Count supplement page 33

~~~~text
side the sector is a valid address for the SECTOR ERASE command. S# must be driven
the self-timed SECTOR ERASE cycle is initiated; the cycle's duration is tSE. While the
A[MAX]
A[MIN]
Note: 1. Cx = 7 + (A[MAX] + 1).
~~~~

### Count supplement page 34

~~~~text
can be accepted, a WRITE ENABLE command must have been executed previously. Af-
ter the WRITE ENABLE command has been decoded, the device sets the write enable
command code on serial data input (DQ0). S# must be driven LOW for the entire dura-
tion of the sequence.
~~~~

### Count supplement page 35

~~~~text
DOWN command can also be used as a software protection mechanism while the de-
vice is not in active use because in the DEEP POWER-DOWN mode the device ignores
DOWN command, subsequently reducing the standby current from ICC1 to ICC2.
To take the device out of DEEP POWER-DOWN mode, the RELEASE from DEEP POW-
ER-DOWN command must be issued. Other commands must not be issued while the
device is in DEEP POWER-DOWN mode. The DEEP POWER-DOWN mode stops auto-
matically at power-down. The device always powers up in STANDBY POWER mode.
command code on serial data input (DQ0). S# must be driven LOW for the entire dura-
tion of the sequence.
HIGH, it requires a delay of tDP before the supply current is reduced to ICC2 and the
tDP
~~~~

### Count supplement page 36

~~~~text
Once the device has entered DEEP POWER-DOWN mode, all commands are ignored ex-
cept RELEASE from DEEP POWER-DOWN and READ ELECTRONIC SIGNATURE. Exe-
cuting either of these commands takes the device out of the DEEP POWER-DOWN
After S# has been driven HIGH, followed by a delay, tRES, the device is put in the STAND-
Any RELEASE from DEEP POWER-DOWN command issued while an ERASE, PRO-
GRAM, or WRITE cycle is in progress is rejected without any effect on the cycle that is in
High-ZDQ1
tRDP
~~~~

### Count supplement page 37

~~~~text
However, driving S# HIGH after the command code, but before the entire 8-bit electron-
ic signature has been output for the first time, still ensures that the device is put into
If S# is driven HIGH, the device is put in STANDBY mode immediately unless it was pre-
viously in DEEP POWER-DOWN mode. If previously in DEEP POWER-DOWN mode, the
mode, the device waits to be selected so that it can receive, decode, and execute instruc-
tions.
mode is delayed by tRES1, as shown in the RELEASE from DEEP POWER-DOWN com-
mand sequence. S# must remain HIGH for at least tRES1(max).
mode is delayed by tRES2. S# must remain HIGH for at least tRES2(max).
DOUT DOUT DOUT DOUT DOUT DOUT DOUT DOUT
tRES2
Note: 1. Cx = 7 + (A[MAX] + 1).
~~~~

### Count supplement page 38

~~~~text
must follow the voltage applied on VCC until VCC reaches the correct value:
• VCC,min at power-up, and then for a further delay of tVSL
• VSS at power-down
less than the POR threshold voltage, VWI – all operations are disabled, and the device
does not respond to any instruction. Moreover, the device ignores the following instruc-
tions until a time delay of tPUW has elapsed after the moment that VCC rises above the
VWI threshold:
However, the correct operation of the device is not guaranteed if, by this time, VCC is still
below VCC.min. No WRITE STATUS REGISTER, PROGRAM, or ERASE instruction should
• tPUW after VCC has passed the VWI threshold
• tVSL after VCC has passed the VCC,min level
If the time, tVSL, has elapsed, after VCC rises above VCC,min, the device can be selected
for READ instructions even if the tPUW delay has not yet fully elapsed.
VPPH must be applied only when VCC is stable and in the VCC,min to VCC,max voltage
~~~~

### Count supplement page 39

~~~~text
VCC
VCC,min
VWI
tVSL
VCC,max
Normal precautions must be taken for supply line decoupling to stabilize the VCC sup-
ply. Each device in a system should have the VCC line decoupled by a suitable capacitor
At power-down, when VCC drops from the operating voltage to below the POR threshold
voltage VWI, all operations are disabled and the device does not respond to any instruc-
tion.
~~~~

### Count supplement page 40

~~~~text
Symbol Parameter Min Max Unit
tVSL VCC(min) to S# LOW 30 – μs
If the time, tVSL, has elapsed, after VCC rises above VCC(min), the device can be selected
VPPH must be applied only when VCC is stable and in the VCCmin to VCCmax voltage
Power-Up Timing and Write Inhibit Voltage Threshold Specifi-
cations
~~~~

### Count supplement page 41

~~~~text
Caution: Stressing the device beyond the absolute maximum ratings may cause perma-
nent damage to the device. These are stress ratings only and operation of the device be-
yond any specification or condition in the operating sections of this data sheet is not
Symbol Parameter Min Max Units Notes
TSTG Storage temperature –65 150 °C
TLEAD Lead temperature during soldering – See note °C 1
VIO Input and output voltage (with respect to ground) –0.6 VCC+0.6 V 2
VCC Supply voltage –0.6 4.0 V
VPP FAST PROGRAM / ERASE voltage –0.2 10.0 V
VESD Electrostatic discharge voltage (Human Body mod-
Notes: 1. The TLEAD signal is compliant with JEDEC Std J-STD-020C (for small body, Sn-Pb or Pb as-
sembly), the Micron RoHS-compliant 7191395 specification, and the European directive
2. The minimum voltage may reach the value of –2V for no more than 20ns during transi-
tions; the maximum may reach the value of VCC +2V for no more than 20ns during tran-
sitions.
3. The VESD signal: JEDEC Std JESD22-A114A (C1 = 100 pF, R1 = 1500Ω, R2 = 500Ω).
Symbol Parameter Min Typical Max Unit Notes
VCC Supply voltage 2.7 – 3.6 V
TA Ambient operating temperature (grade 6) –40 – 85 °C 1
TA Ambient operating temperature (grade 3) –40 – 125 °C 2
TAVPP Ambient operating temperature for FAST
~~~~

### Count supplement page 43

~~~~text
ILI Input leakage current – – ±2 µA
ILO Output leakage current – – ±2 µA
ICC1 Standby current (grade 6) S# = VCC, VIN = VSS or VCC – 50 µA
ICC1 Standby current (grade 3) – 100 µA
ICC2 Deep power-down current (grade
S# = VCC, VIN = VSS or VCC – 10 µA
ICC2 Deep power-down current (grade
ICC3 Operating current (READ) C = 0.1VCC / 0.9VCC at 75MHz, DQ1 =
C = 0.1VCC / 0.9VCC at 33MHz, DQ1 =
ICC4 Operating current
S# = VCC – 15 mA
ICC5 Operating current
S# = VCC – 15 mA
ICC6 Operating current
S# = VCC – 15 mA
ICC7 Operating current
S# = VCC – 15 mA
ICCPP Operating current
S# = VCC, Vpp = VPPH – 20 mA
IPP Vpp operating current
S# = VCC, Vpp = VPPH – 20 mA
VIL Input LOW voltage – –0.5 0.3VCC V
VIH Input HIGH voltage – 0.7VCC VCC+0.4 V
VOL Output LOW voltage IOL = 1.6mA – 0.4 V
VOH Output HIGH voltage IOH = –100µA VCC–0.2 – V
~~~~

### Count supplement page 44

~~~~text
Input pulse voltages 0.2 VCC 0.8 VCC V
Input timing reference voltages 0.3 VCC 0.7 VCC V
0.8VCC
0.2VCC
0.7VCC
0.3VCC
COUT Output capacitance (DQ1) VOUT = 0 V – 8 pF 1
CIN Input capacitance (other pins) VIN = 0 V – 6 pF
Note: 1. Values are sampled only, not 100% tested, at TA = 25°C and a frequency of 25 MHz.
fC fC Clock frequency for commands (See note) D.C. – 25 MHz 1
fR – Clock frequency for READ command D.C. – 20 MHz
tCH tCLH Clock HIGH time 18 – – ns 2
tCL tCLL Clock LOW time 18 – – ns 2
tCLCH – Clock rise time (peak to peak) 0.1 – – V/ns 3, 4
tCHCL – Clock fall time (peak to peak) 0.1 – – V/ns 3, 4
tSLCH tCSS S# active setup time (relative to C) 10 – – ns
~~~~

### Count supplement page 45

~~~~text
tCHSL — S# not active hold time (relative to C) 10 – – ns
tDVCH tDSU Data in setup time 5 – – ns
tCHDX tDH Data in hold time 5 – – ns
tCHSH – S# active hold time (relative to C) 10 – – ns
tSHCH – S# not active setup time (relative to C) 10 – – ns
tSHSL tCSH S# deselect time 100 – – ns
tSHQZ tDIS Output disable time – – 15 ns 3
tCLQV tV Clock LOW to output valid – – 15 ns
tCLQX tHO Output hold time 0 – – ns
tHLCH – HOLD# setup time (relative to C) 10 – – ns
tCHHH – HOLD# hold time (relative to C) 10 – – ns
tHHCH – HOLD# setup time (relative to C) 10 – – ns
tCHHL – HOLD# hold time (relative to C) 10 – – ns
tHHQX tLZ HOLD# to output LOW-Z – – 15 ns 3
tHLQZ tHZ HOLD# to output HIGH-Z – – 20 ns 3
tWHSL – WRITE PROTECT setup time 20 – – ns 5
tSHWL – WRITE PROTECT hold time 100 – – ns 5
tDP – S# HIGH to DEEP POWER-DOWN mode – – 3 μs 3
tRES1 – S# HIGH to STANDBY without READ ELECTRONIC SIGNA-
TURE
DEEP POWER-DOWN, READ ELECTRONIC SIGNATURE, WRITE ENABLE/DISABLE, READ ID,
2. The tCH and tCL signals must be greater than or equal to 1/fC.
3. The tCLCH, tCHCL, tSHQZ, tHHQX, tHLQZ, tDP, tRES1, and tRES2 signal values are guaranteed by
4. The tCLCH and tCHCLsignals clock rise and fall time values are expressed as a slew-rate.
5. The tWHSL and tSHWLsignals are only applicable as a constraint for a WRITE STATUS REGIS-
TER command when SRWD bit is set at 1.
tW WRITE STATUS REGISTER cycle time – 1.5 15 ms
tPP PAGE PROGRAM cycle time (256 bytes) – 0.8 5 ms 2, 3
tPP PAGE PROGRAM cycle time (n bytes) – int (n/8) x
~~~~

### Count supplement page 46

~~~~text
Notes: 1. Applies to the entire table: Typical values are given for TA = 85 °C.
3. int(A) corresponds to the upper integer part of A. For example, int(12/8) = 2 and
fC fC Clock frequency for all commands (except READ) D.C. – 75 MHz
tCH tCLH Clock HIGH time 6 – – ns 2
tCL tCLL Clock LOW time 6 – – ns 2
tCLCH – Clock rise time (peak to peak) 0.1 – – V/ns 3, 4
tCHCL – Clock fall time (peak to peak) 0.1 – – V/ns 3, 4
tSLCH tCSS S# active setup time (relative to C) 5 – – ns
tDVCH tDSU Data In setup time 2 – – ns
tCHDX tDH Data In hold time 5 – – ns
tSHCH – S# not active setup time (relative to C) 5 – – ns
tSHSL tCSH S# deselect time 100 – – ns
tSHQZ tDIS Output disable time – – 8 ns 3
tCLQV tV Clock LOW to output valid under 30 pF – – 8 ns
tCLQX tHO Output hold time 0 – – ns
tHLCH – HOLD# setup time (relative to C) 5 – – ns
tHHCH – HOLD# setup time (relative to C) 5 – – ns
tCHHL – HOLD# hold time (relative to C) 5 – – ns
tHHQX tLZ HOLD# to output LOW-Z – – 8 ns 3
tHLQZ tHZ HOLD# to output HIGH-Z – – 8 ns 3
tWHSL – WRITE PROTECT setup time 20 – – ns 5
tSHWL – WRITE PROTECT hold time 100 – – ns 5
tDP – S# HIGH to DEEP POWER-DOWN mode – – 3 μs 3
~~~~

### Count supplement page 47

~~~~text
Notes: 1. Applies to entire table: 110nm technology devices are identified by the process identifi-
cation digit 4 in the device marking and the process letter B in the part number.
2. The tCH and tCL signal values must be greater than or equal to 1/fC.
3. The tCLCH, tCHCL, tSHQZ, tHHQX, tHLQZ, tDP, and tRDP signal values are guaranteed by charac-
terization, not 100% tested in production.
4. The tCLCH and tCHCL signals clock rise and fall time values are expressed as a slew-rate.
5. The tWHSL and tSHWL signal values are only applicable as a constraint for a WRITE STATUS
Notes: 1. Applies to the entire table: Typical values are given for TA = 25 °C.
2. Applies to the entire table: 110nm technology devices are identified by the process iden-
tification digit 4 in the device marking and the process letter B in the part number.
~~~~

### Count supplement page 48

~~~~text
LSB IN
~~~~

### Count supplement page 49

~~~~text
tCHHL
tHHQXtHLQZ
LSB OUT
DQ0 ADDRESS LSB IN
tCLQX
~~~~

### Count supplement page 50

~~~~text
0.25mm
0o MIN/
8o MAX
Notes: 1. The 1 that appears in the top view of the package indicates the position of pin 1.
~~~~

### Count supplement page 51

~~~~text
0.05 MIN/
0.25 MAX 0º MIN/
10º MAX
~~~~

### Count supplement page 54

~~~~text
0.05 MAX
0.85 +0.15 -0.05
M
0.05
~~~~

### Count supplement page 55

~~~~text
0.00 MIN/0.05 MAX
0.05
0.82 MIN 0.15 MAX0.50 -0.05 +0.10
0.40 -0.05 +0.08
~~~~

### Count supplement page 56

~~~~text
Top View
Side View
0.05 C
M
M
See detail A
Even Terminal/Side
Detail A
Terminal Tip
2. Maximum package warping is 0.05mm; maximum allowable burrs is 0.076mm in all di-
rections; bilateral coplanarity zone apples to the exposed heat sink slug as well as to the
~~~~

### Count supplement page 58

~~~~text
pare features and specifications by device type, visit micron.com/products. Contact the
Packing Option – = Standard packing (tube for SO8N, SO8W, and SO16W packages; tray for MLP pack-
ages)
~~~~

### Count supplement page 59

~~~~text
4. Micron recommends the use of the automotive grade device in the automotive environ-
ment, autograde 6 and grade 3.
inner box label, in compliance with JEDEC Standard JESD97. The maximum ratings re-
lated to soldering conditions are also marked on the inner box label.
~~~~

### Count supplement page 60

~~~~text
Note: 1. Micron recommends the use of the automotive grade device in the automotive environ-
~~~~

### Count supplement page 61

~~~~text
dustry standards
• Updated READ Identification in the Command Set Codes table to include 9Eh infor-
mation
~~~~
