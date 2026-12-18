W25M02GV

![figure](W25M02GV_RevF_artifacts/p1_pic1.png)

Logo

![figure](W25M02GV_RevF_artifacts/p1_pic2.png)

Logo

3V 2G-BIT (2 x 1G-BIT) SERIAL SLC NAND FLASH MEMORY WITH

DUAL/QUAD SPI BUFFER READ &amp; CONTINUOUS READ CONCURRENT OPERATIONS

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p2_pic1.png)

Logo

## Table of Contents

|   1. | GENERAL DESCRIPTIONS...                                                                |   6 |
|------|----------------------------------------------------------------------------------------|-----|
|   2. | FEATURES...                                                                            |   6 |
|   3. | PACKAGE TYPES AND PIN CONFIGURATIONS...                                                |   7 |
|      | 3.1 Pad Configuration WSON 8x6-mm ...                                                  |   7 |
|      | 3.2 Pad Description WSON 8x6-mm...                                                     |   7 |
|      | 3.3 Pin Configuration SOIC 300-mil ...                                                 |   8 |
|      | 3.4 Pin Description SOIC 300-mil...                                                    |   8 |
|      | 3.5 Ball Configuration TFBGA 8x6-mm (5x5 or 6x4 Ball Array)...                         |   9 |
|      | 3.6 Ball Description TFBGA 8x6-mm ...                                                  |   9 |
|   4. | PIN DESCRIPTIONS...                                                                    |  10 |
|      | 4.1 Serial MCP (SpiStack®) Device Configuration ...                                    |  10 |
|      | 4.2 Chip Select (/CS)...                                                               |  10 |
|      | 4.3 Serial Data Input, Output and IOs (DI, DO and IO0, IO1, IO2, IO3) ...              |  10 |
|      | 4.4 Write Protect (/WP)...                                                             |  11 |
|      | 4.5 HOLD (/HOLD)...                                                                    |  11 |
|      | 4.6 Serial Clock (CLK)...                                                              |  11 |
|   5. | SINGLE DIE (W25N01GV) BLOCK DIAGRAM...                                                 |  12 |
|   6. | FUNCTIONAL DESCRIPTIONS...                                                             |  13 |
|      | 6.1 Device Operation Flow ...                                                          |  13 |
|      | 6.1.1 Stacked Die Operations ...                                                       |  13 |
|      | 6.1.2 Standard SPI Instructions ...                                                    |  13 |
|      | 6.1.3 Dual SPI Instructions ...                                                        |  14 |
|      | 6.1.4 Quad SPI Instructions ...                                                        |  14 |
|      | 6.1.5 Hold Function...                                                                 |  14 |
|      | 6.2 Write Protection ...                                                               |  15 |
|   7. | PROTECTION, CONFIGURATION AND STATUS REGISTERS...                                      |  16 |
|  7.1 | Protection Register / Status Register-1 (Volatile Writable, OTP lockable)...           |  16 |
|      | 7.1.1 Block Protect Bits (BP3, BP2, BP1, BP0, TB) - Volatile Writable, OTP lockable... |  16 |
|      | 7.1.2 Write Protection Enable Bit (WP-E) - Volatile Writable, OTP lockable...          |  17 |
|      | 7.1.3 Status Register Protect Bits (SRP1, SRP0) - Volatile Writable, OTP lockable...   |  17 |
|  7.2 | Configuration Register / Status Register-2 (Volatile Writable)...                      |  18 |
|      | 7.2.1 One Time Program Lock Bit (OTP-L) - OTP lockable...                              |  18 |
|      | 7.2.2 Enter OTP Access Mode Bit (OTP-E) - Volatile Writable...                         |  18 |
|      | 7.2.3 Status Register-1 Lock Bit (SR1-L) - OTP lockable...                             |  18 |
|      | 7.2.4 ECC Enable Bit (ECC-E) - Volatile Writable...                                    |  19 |
|      | 7.2.5 Buffer Read / Continuous Read Mode Bit (BUF) - Volatile Writable...              |  19 |
|  7.3 | Status Register-3 (Status Only)...                                                     |  20 |
|      | 7.3.1 Look-Up Table Full (LUT-F) - Status Only...                                      |  20 |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p3_pic1.png)

Logo

|     | 7.3.2                              | Cumulative ECC Status (ECC-1, ECC-0) - Status Only ...20                                  |
|-----|------------------------------------|-------------------------------------------------------------------------------------------|
|     | 7.3.3                              | Program/Erase Failure (P-FAIL, E-FAIL) - Status Only ...21                                |
|     | 7.3.4                              | Write Enable Latch (WEL) - Status Only ...21                                              |
|     | 7.3.5                              | Erase/Program In Progress (BUSY) - Status Only ...21                                      |
|     | 7.3.6                              | Reserved Bits - Non Functional ...21                                                      |
|     | 7.4                                | Single Die W25N01GV Status Register Memory Protection ...22                               |
|  8. | INSTRUCTIONS...                    | 23                                                                                        |
|     | 8.1                                | Device ID and Instruction Set Tables ...23                                                |
|     | 8.1.1                              | Manufacturer and Device Identification ...23                                              |
|     | 8.1.2                              | Instruction Set Table 1 (Continuous Read, BUF = 0, xxIT Default Power Up Mode) (11) ...24 |
|     | 8.1.3                              | Instruction Set Table 2 (Buffer Read, BUF = 1, xxIT Default Power Up Mode) (12) ...25     |
| 8.2 | Instruction Descriptions...        | 27                                                                                        |
|     | 8.1.2                              | Software Die Select (C2h) ...27                                                           |
|     | 8.2.2                              | Device Reset (FFh)...28                                                                   |
|     | 8.2.3                              | Read JEDEC ID (9Fh) ...29                                                                 |
|     | 8.2.4                              | Read Status Register (0Fh / 05h) ...30                                                    |
|     | 8.2.5                              | Write Status Register (1Fh / 01h) ...31                                                   |
|     | 8.2.6                              | Write Enable (06h)...32                                                                   |
|     | 8.2.7                              | Write Disable (04h)...32                                                                  |
|     | 8.2.8                              | Bad Block Management (A1h)...33                                                           |
|     | 8.2.9                              | Read BBM Look Up Table (A5h) ...34                                                        |
|     | 8.2.10                             | Last ECC Failure Page Address (A9h) ...35                                                 |
|     | 8.2.11                             | 128KB Block Erase (D8h)...36                                                              |
|     | 8.2.12                             | Load Program Data (02h) / Random Load Program Data (84h) ...37                            |
|     | 8.2.13                             | Quad Load Program Data (32h) / Quad Random Load Program Data (34h) ...38                  |
|     | 8.2.14                             | Program Execute (10h)...39                                                                |
|     | 8.2.15                             | Page Data Read (13h)...40                                                                 |
|     | 8.2.16                             | Read Data (03h) ...41                                                                     |
|     | 8.2.17                             | Fast Read (0Bh) ...42                                                                     |
|     | 8.2.18                             | Fast Read with 4-Byte Address (0Ch)...43                                                  |
|     | 8.2.19                             | Fast Read Dual Output (3Bh) ...44                                                         |
|     | 8.2.20                             | Fast Read Dual Output with 4-Byte Address (3Ch)...45                                      |
|     | 8.2.21                             | Fast Read Quad Output (6Bh)...46                                                          |
|     | 8.2.22                             | Fast Read Quad Output with 4-Byte Address (6Ch) ...47                                     |
|     | 8.2.23                             | Fast Read Dual I/O (BBh)...48                                                             |
|     | 8.2.24                             | Fast Read Dual I/O with 4-Byte Address (BCh) ...49                                        |
|     | 8.2.25                             | Fast Read Quad I/O (EBh) ...50                                                            |
|     | 8.2.26                             | Fast Read Quad I/O with 4-Byte Address (ECh)...52                                         |
|     | 8.2.27                             | Accessing Unique ID / Parameter / OTP Pages (OTP-E=1)...54                                |
|     | 8.2.28                             | Parameter Page Data Definitions ...55                                                     |
|  9. | ELECTRICAL CHARACTERISTICS (1) ... | 56                                                                                        |

## W25M02GV

|   9.1 | Absolute Maximum Ratings(2)                                   |   56 |
|-------|---------------------------------------------------------------|------|
|   9.2 | Operating Ranges                                              |   56 |
|   9.3 | Power-up Power-down Timing Requirements                       |   57 |
|   9.4 | DC Electrical Characteristics                                 |   58 |
|   9.5 | AC Measurement Conditions                                     |   59 |
|   9.6 | AC Electrical Characteristics(3)                              |   60 |
|   9.7 | Serial Output Timing                                          |   62 |
|   9.8 | Serial Input Timing                                           |   62 |
|   9.9 | /HOLD Timing                                                  |   62 |
|  9.10 | /WP Timing                                                    |   62 |
|   10. | INVALID BLOCK MANAGEMENT                                      |   63 |
|       | 10.1 Invalid blocks                                           |   63 |
|       | 10.2 Initial invalid blocks                                   |   63 |
|   11. | PACKAGE SPECIFICATIONS                                        |   64 |
|       | 11.1 8-Pad WSON 8x6-mm (Package Code ZE)                      |   64 |
|       | 11.2 16-Pin SOIC 300-mil (Package Code SF)                    |   65 |
|       | 11.3 24-Ball TFBGA 8x6-mm (Package Code TB, 5x5-1 Ball Array) |   66 |
|       | 11.4 24-Ball TFBGA 8x6-mm (Package Code TC, 6x4 Ball Array)   |   67 |
|   12. | ORDERING INFORMATION                                          |   68 |
|       | 12.1 Valid Part Numbers and Top Side Marking                  |   69 |
|   13. | REVISION HISTORY                                              |   70 |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p5_pic1.png)

Logo

## Table of Figures

| Figure 1a. W25M02GV Pad Assignments, 8-pad WSON 8x6-mm (Package Code ZE) ...7                        | Figure 1a. W25M02GV Pad Assignments, 8-pad WSON 8x6-mm (Package Code ZE) ...7                        |
|------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| Figure 1b. W25M02GV Pin Assignments, 16-pin SOIC 300-mil (Package Code SF) ...8                      | Figure 1b. W25M02GV Pin Assignments, 16-pin SOIC 300-mil (Package Code SF) ...8                      |
| Figure 1c. W25M02GV Ball Assignments, 24-ball TFBGA 8x6-mm (Package Code TB & TC) ...9               | Figure 1c. W25M02GV Ball Assignments, 24-ball TFBGA 8x6-mm (Package Code TB & TC) ...9               |
| Figure 2a. W25M02GV Device Configuration...10                                                        | Figure 2a. W25M02GV Device Configuration...10                                                        |
| Figure 2b. Single Die W25N01GV Flash Memory Architecture and Addressing ...12                        | Figure 2b. Single Die W25N01GV Flash Memory Architecture and Addressing ...12                        |
| Figure 2c. W25M02GV Flash Memory Operation Diagram...13                                              | Figure 2c. W25M02GV Flash Memory Operation Diagram...13                                              |
| Figure 3a. Protection Register / Status Register-1 (Address Axh) ...16                               | Figure 3a. Protection Register / Status Register-1 (Address Axh) ...16                               |
| Figure 3b. Configuration Register / Status Register-2 (Address Bxh) ...18                            | Figure 3b. Configuration Register / Status Register-2 (Address Bxh) ...18                            |
| Figure 3c. Status Register-3 (Address Cxh) ...20                                                     | Figure 3c. Status Register-3 (Address Cxh) ...20                                                     |
| Figure 4. Software Die Select Instruction ...27                                                      | Figure 4. Software Die Select Instruction ...27                                                      |
| Figure 5. Device Reset Instruction...28                                                              | Figure 5. Device Reset Instruction...28                                                              |
| Figure 6. Read JEDEC ID Instruction ...29                                                            | Figure 6. Read JEDEC ID Instruction ...29                                                            |
| Figure 7. Read Status Register Instruction...30                                                      | Figure 7. Read Status Register Instruction...30                                                      |
| Figure 8. Write Status Register-1/2/3 Instruction...31                                               | Figure 8. Write Status Register-1/2/3 Instruction...31                                               |
| Figure 9. Write Enable Instruction...32                                                              | Figure 9. Write Enable Instruction...32                                                              |
| Figure 10. Write Disable Instruction...32                                                            | Figure 10. Write Disable Instruction...32                                                            |
| Figure 11. Bad Block Management Instruction...33                                                     | Figure 11. Bad Block Management Instruction...33                                                     |
| Figure 12. Read BBM Look Up Table Instruction ...34                                                  | Figure 12. Read BBM Look Up Table Instruction ...34                                                  |
| Figure 13. Last ECC Failure Page Address Instruction...35                                            | Figure 13. Last ECC Failure Page Address Instruction...35                                            |
| Figure 14. 128KB Block Erase Instruction ...36                                                       | Figure 14. 128KB Block Erase Instruction ...36                                                       |
| Figure 15. Load / Random Load Program Data Instruction...37                                          | Figure 15. Load / Random Load Program Data Instruction...37                                          |
| Figure 16. Quad Load / Quad Random Load Program Data Instruction ...38                               | Figure 16. Quad Load / Quad Random Load Program Data Instruction ...38                               |
| Figure 17. Program Execute Instruction ...39                                                         | Figure 17. Program Execute Instruction ...39                                                         |
| Figure 18. Page Data Read Instruction ...40                                                          | Figure 18. Page Data Read Instruction ...40                                                          |
| Figure 19a. Read Data Instruction (Buffer Read Mode, BUF=1)...41                                     | Figure 19a. Read Data Instruction (Buffer Read Mode, BUF=1)...41                                     |
| Figure 19b. Read Data Instruction (Continuous Read Mode, BUF=0)...41                                 | Figure 19b. Read Data Instruction (Continuous Read Mode, BUF=0)...41                                 |
| Figure 20a. Fast Read Instruction (Buffer Read Mode, BUF=1)...42                                     | Figure 20a. Fast Read Instruction (Buffer Read Mode, BUF=1)...42                                     |
| Figure 20b. Fast Read Instruction (Continuous Read Mode, BUF=0)...42                                 | Figure 20b. Fast Read Instruction (Continuous Read Mode, BUF=0)...42                                 |
| Figure 21a. Fast Read with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)...43                 | Figure 21a. Fast Read with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)...43                 |
| Figure 21b. Fast Read with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)...43             | Figure 21b. Fast Read with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)...43             |
| Figure 22a. Fast Read Dual Output Instruction (Buffer Read Mode, BUF=1)...44                         | Figure 22a. Fast Read Dual Output Instruction (Buffer Read Mode, BUF=1)...44                         |
| Figure 22b. Fast Read Dual Output Instruction (Continuous Read Mode, BUF=0)...44                     | Figure 22b. Fast Read Dual Output Instruction (Continuous Read Mode, BUF=0)...44                     |
| Figure 23a. Fast Read Dual Output with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)...45     | Figure 23a. Fast Read Dual Output with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)...45     |
| Figure 23b. Fast Read Dual Output with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)...45 | Figure 23b. Fast Read Dual Output with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)...45 |
| Figure 24a. Fast Read Quad Output Instruction (Buffer Read Mode, BUF=1)...46                         | Figure 24a. Fast Read Quad Output Instruction (Buffer Read Mode, BUF=1)...46                         |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p6_pic1.png)

Logo

| Figure 24b. Fast Read Quad Output Instruction (Continuous Read Mode, BUF=0)...                     |   46 |
|----------------------------------------------------------------------------------------------------|------|
| Figure 25a. Fast Read Quad Output with 4-Byte Address Instruction (Buffer Read Mode, BUF=1) ...    |   47 |
| Figure 25b. Fast Read Quad Output with 4-Byte Address Instruction (Continuous Read Mode, BUF=0) 47 |      |
| Figure 26a. Fast Read Dual I/O Instruction (Buffer Read Mode, BUF=1) ...                           |   48 |
| Figure 26b. Fast Read Dual I/O Instruction (Continuous Read Mode, BUF=0) ...                       |   48 |
| Figure 27a. Fast Read Dual I/O with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)...        |   49 |
| Figure 27b. Fast Read Dual I/O with 4-Byte Address Instruction (Continuous Read Mode, BUF=0) ...   |   49 |
| Figure 28a. Fast Read Quad I/O Instruction (Buffer Read Mode, BUF=1)...                            |   50 |
| Figure 28b. Fast Read Quad I/O Instruction (Continuous Read Mode, BUF=0)...                        |   51 |
| Figure 29a. Fast Read Quad I/O with 4-Byte Address Instruction (Buffer Read Mode, BUF=1) ...       |   52 |
| Figure 29b. Fast Read Quad I/O with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)...    |   53 |
| Figure 30a. Power-up Timing and Voltage Levels...                                                  |   57 |
| Figure 30b. Power-up, Power-Down Requirement...                                                    |   57 |
| Figure 31. AC Measurement I/O Waveform ...                                                         |   59 |
| Figure 32. Flow chart of create initial invalid block table ...                                    |   63 |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p7_pic1.png)

Logo

## 1. GENERAL DESCRIPTIONS

The W25M02GV (2 x 1G-bit) Serial MCP (Multi Chip Package) Flash memory is based on the W25N Serial SLC NAND SpiFlash ® series by stacking two individual W25N01GV die into a standard 8-pin package. It offers the highest memory density for the low pin-count package, as well as Concurrent Operations in Serial Flash memory for the first time. The W25M SpiStack ® series is ideal for small form factor system designs, and applications that demand high Program/Erase data throughput. All W25N SpiFlash family devices are offered in space-saving packages which were impossible to use in the past for the typical NAND flash memory.

The SpiStack ® product series introduces a new 'Software Die Select (C2h)' instruction, and a factory assigned 'Die ID#' for each stacked die. Each W25N01GV die can be accessed independently even though the interface is shared. The SpiStack ® feature only allows a single die to be Active and have control of the SPI interface at any given time to avoid bus contention.

The W25M02GV supports the standard Serial Peripheral Interface (SPI), Dual/Quad I/O SPI: Serial Clock, Chip Select, Serial Data I/O (DI), I/O (DI), I/O2 (I/W), and I/O3 (H/OLD). SPI clock frequencies of up to 104MHz are supported allowing equivalent clock rates of 208MHz (104MHz x 2) for Dual I/O and Fast 116MHz (104MHz x 4) for Quad I/O when using the Fast Read Dual/Quad I/O instructions.

The W25M02GV provides a new Continuous Read Mode that allows for efficient access to the entire memory array with a single Read command. This feature is ideal for code shadowing applications. Additionally, the device supports JEDEC standard manufacturer and device ID, one 2,048-Byte Unique ID page, one 2,048-Byte parameter page and ten 2,048-Byte OTP pages. To provide better NAND flash memory manageability, user configurable internal ECC, bad block management are also available in W25M02GV.

## 2. FEATURES

- New Family of SpiFlash Memories

-W25M02GV: 2x1G-bit / 2x128M-byte

- Standard SPI: CLK, /CS, DI, DO, /WP, /Hold

- Dual SPI: CLK, /CS, IO, IO1, IO1, /WP, /Hold

- Quad SPI: CLK, /CS, IO, IO1, IO2, IO3

- Compatible SPI serial flash commands

- Highest Performance Serial NAND Flash

- 104MHz Standard/Dual/Quad SPI clocks

- 208/416MHz equivalent Dual/Quad SPI

- 50MB/S continuous data transfer rate

- Fast Program/Erase performance

- More than 100,000 erase/program cycles (4)

- More than 10-year data retention

- Efficient 'Continuous Read Mode' (1)

- Alternative method to the Buffer Read Mode

- No need to issue 'Page Data Read'

between Read commands

- Allows direct read access to the entire array

- Flexible 'Concurrent Operations'

- Independent single die access

- Allows 'Read while Program/Erase'

- Allows 'Multi Die Program/Erase'

- Improves Program/Erase throughput

- Low Power, Wide Temperature Range

- Single 2.7 to 3.6V supply

- 25mA active, 20μA standby current

- - -40°C to +85°C operating range

- Flexible Architecture with 128KB blocks

- Uniform 128K-Byte Block Erase

- Flexible page data load methods

- Advanced Features

- On chip 1-Bit ECC for memory array

- ECC status bits indicate ECC results

- bad block management and LUT(2) access

- Software and Hardware Write-Protect

- Power Supply Lock-Down and OTP protection

- 2KB Unique ID and 2KB parameter pages

- Ten 2KB OTP pages (3)

- Space Efficient Packaging

- 8-pad WSON 8x6-mm

- 16-pin SOIC 300-mil

- 24-ball TFBGA 8x6-mm

- Contact Winbond for other package options

Notes:

1. Only the Read command structures are different between the 'Continuous Read Mode' and the 'Buffer Read Mode', all other commands are identical.
2. LUT stands for Look-Up Table.
3. OTP pages can only be programmed.
4. Endurance specification is based on the on-chip ECC or 1bit/528 byte ECC(Error Correcting Code)

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p8_pic1.png)

Logo

## 3. PACKAGE TYPES AND PIN CONFIGURATIONS

W25M02GV is offered in an 8-pad WSON 8x6-mm (package code ZE), a 16-pin SOIC 300-mil (package code SF), and two 24-ball 8x6-mm TFBGA (package code TB &amp; TC) packages as shown in Figure 1a-c respectively. Package diagrams and dimensions are illustrated at the end of this datasheet.

## 3.1 Pad Configuration WSON 8x6-mm

Figure 1a. W25M02GV Pad Assignments, 8-pad WSON 8x6-mm (Package Code ZE)

![figure](W25M02GV_RevF_artifacts/p8_pic2.png)

Other

## 3.2 Pad Description WSON 8x6-mm

|   PAD NO. | PAD NAME    | I/O   | FUNCTION                                      |
|-----------|-------------|-------|-----------------------------------------------|
|         1 | /CS         | I     | Chip Select Input                             |
|         2 | DO (IO1)    | I/O   | Data Output (Data Input Output 1) (1)         |
|         3 | /WP (IO2)   | I/O   | Write Protect Input (Data Input Output 2) (2) |
|         4 | GND         |       | Ground                                        |
|         5 | DI (IO0)    | I/O   | Data Input (Data Input Output 0) (1)          |
|         6 | CLK         | I     | Serial Clock Input                            |
|         7 | /HOLD (IO3) | I/O   | Hold Input (Data Input Output 3) (2)          |
|         8 | VCC         |       | Power Supply                                  |

## Notes:

1. IO0 and IO1 are used for Standard and Dual SPI instructions
2. IO0 – IO3 are used for Quad SPI instructions, /WP &amp; /HOLD functions are only available for Standard/Dual SPI.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p9_pic1.png)

Logo

## 3.3 Pin Configuration SOIC 300-mil

Figure 1b. W25M02GV Pin Assignments, 16-pin SOIC 300-mil (Package Code SF)

![figure](W25M02GV_RevF_artifacts/p9_pic2.png)

Electrical diagram

## 3.4 Pin Description SOIC 300-mil

|   PIN NO. | PIN NAME    | I/O   | FUNCTION                                      |
|-----------|-------------|-------|-----------------------------------------------|
|         1 | /HOLD (IO3) | I/O   | Hold Input (Data Input Output 3) (2)          |
|         2 | VCC         |       | Power Supply                                  |
|         3 | N/C         |       | No Connect                                    |
|         4 | N/C         |       | No Connect                                    |
|         5 | N/C         |       | No Connect                                    |
|         6 | N/C         |       | No Connect                                    |
|         7 | /CS         | I     | Chip Select Input                             |
|         8 | DO (IO1)    | I/O   | Data Output (Data Input Output 1) (1)         |
|         9 | /WP (IO2)   | I/O   | Write Protect Input (Data Input Output 2) (2) |
|        10 | GND         |       | Ground                                        |
|        11 | N/C         |       | No Connect                                    |
|        12 | N/C         |       | No Connect                                    |
|        13 | N/C         |       | No Connect                                    |
|        14 | N/C         |       | No Connect                                    |
|        15 | DI (IO0)    | I/O   | Data Input (Data Input Output 0) (1)          |
|        16 | CLK         | I     | Serial Clock Input                            |

## Notes:

1. IO0 and IO1 are used for Standard and Dual SPI instructions
2. IO0 – IO3 are used for Quad SPI instructions, /WP &amp; /HOLD functions are only available for Standard/Dual SPI.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p10_pic1.png)

Logo

## 3.5 Ball Configuration TFBGA 8x6-mm (5x5 or 6x4 Ball Array)

Figure 1c. W25M02GV Ball Assignments, 24-ball TFBGA 8x6-mm (Package Code TB &amp; TC)

![figure](W25M02GV_RevF_artifacts/p10_pic2.png)

Other

## 3.6 Ball Description TFBGA 8x6-mm

| BALL NO.   | PIN NAME    | I/O   | FUNCTION                                      |
|------------|-------------|-------|-----------------------------------------------|
| B2         | CLK         | I     | Serial Clock Input                            |
| B3         | GND         |       | Ground                                        |
| B4         | VCC         |       | Power Supply                                  |
| C2         | /CS         | I     | Chip Select Input                             |
| C4         | /WP (IO2)   | I/O   | Write Protect Input (Data Input Output 2) (2) |
| D2         | DO (IO1)    | I/O   | Data Output (Data Input Output 1) (1)         |
| D3         | DI (IO0)    | I/O   | Data Input (Data Input Output 0) (1)          |
| D4         | /HOLD (IO3) | I/O   | Hold Input (Data Input Output 3) (2)          |
| Multiple   | NC          |       | No Connect                                    |

## Notes:

1. IO0 and IO1 are used for Standard and Dual SPI instructions
2. IO0 – IO3 are used for Quad SPI instructions, /WP &amp; /HOLD functions are only available for Standard/Dual SPI.

![figure](W25M02GV_RevF_artifacts/p11_pic1.png)

Logo

## 4. PIN DESCRIPTIONS

## 4.1 Serial MCP (SpiStack ® ) Device Configuration

Figure 2a. W25M02GV/ Device Configuration

![figure](W25M02GV_RevF_artifacts/p11_pic2.png)

Electrical diagram

All signal pins are shared by the stacked dies within the package. Each die is assigned a 'Die ID#' in the factory. Only a single die is active at any given time, and have the control of the SPI bus to communicate with the external SPI controller. However, all the dies will accept two instructions regardless their Active or Idle status: 1) 'Software Die Select (C2h)' instruction; it is used to set any single die to be active according to the 8-bit Die ID following the instruction. 2) 'Device Reset (FFh)' instruction; it is used to reset all the stacked dies to their power-up state. Die #0 will always be Active after power-up or Device Reset.

## 4.2 Chip Select (/CS)

The SPI Chip Select (/CS) pin enables and disables device operation. When /CS is high the device is deselected and the Serial Data Output (DO, or IO0, IO1, IO2, IO3) pins are at high impedance. When deselected, the devices power consumption will be at standby levels unless an internal erase, program or write status register cycle is in progress. When /CS is brought low the device will be selected, power consumption will increase to active levels and instructions can be written to and data read from the device. After power-up, /CS must transition from high to low before a new instruction will be accepted. The /CS input must track the VCC supply level at power-up and power-down (see 'Write Protection' and Figure 30b). If needed, a pull-up resistor on the /CS pin can be used to accomplish this.

## 4.3 Serial Data Input, Output and IOs (DI, DO and IO0, IO1, IO2, IO3)

The W25M02GV supports standard SPI, Dual SPI and Quad SPI operation. Standard SPI instructions use the unidirectional DI (input) pin to serially write instructions, addresses or data to the device on the rising edge of the Serial Clock (CLK) input pin. Standard SPI also uses the unidirectional DO (output) to read data or status from the device on the falling edge of CLK.

Dual and Quad SPI instructions use the bidirectional IO pins to serially write instructions, addresses or data to the device on the rising edge of CLK and read data or status from the device on the falling edge of CLK.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p12_pic1.png)

Logo

## 4.4 Write Protect (/WP)

The Write Protect (/WP) pin can be used to prevent the Status Register from being written. Used in coniunion with the Status Register's Block Protect bits BP[3:0] and Status Register Protect SRP bits SRP[1:0], a portion as small as 256K-Byte (2x128KB blocks) or up to the entire memory array can be hardware protected. The WP-E bit in the Protection Register (SR-1) controls the functions of the /WP pin.

When WP-E=0, the device is in the Software Protection mode that only SR-1 can be protected. The /WP pin functions as a data I/O pin for the Quad SPI operations, as well as an active low input pin for the Write Protection function for SR-1. Refer to section 7.1.3 for detail information.

When WP-E=1, the device is in the Hardware Protection mode that /WP becomes a dedicated active low input pin for the Write Protection of the entire device. If /WP is tied to GND, all 'Write/Program/Erase' functions are disabled. The entire device (including all registers, memory array, OTP pages) will become read-only. Quad SPI read operations are also disabled when WP-E is set to 1.

## 4.5 HOLD (/HOLD)

During Standard and Dual SPI operations, the /HOLD pin allows the device to be paused while it is actively selected. When /HOLD is brought low, while /CS is low, the DO pin will be at high impedance and signals on the DI and CLK pins will be ignored (don't care). When /HOLD is brought high, device operation can resume. The /HOLD function can be useful when multiple devices are sharing the same SPI signals. The /HOLD pin is active low.

When a Quad SPI Read/Buffer Load command is issued, /HOLD pin will become a data I/O pin for the Quad operations and no HOLD function is available until the current Quad operation finishes. /HOLD (IO3) must be driven high by the host, or an external pull-up resistor must be placed on the PCB, in order to avoid allowing the /HOLD input to float.

## 4.6 Serial Clock (CLK)

The SPI Serial Clock Input (CLK) pin provides the timing for serial input and output operations. ("See SPI Operations")

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p13_pic1.png)

Logo

## 5. SINGLE DIE (W25N01GV) BLOCK DIAGRAM

![figure](W25M02GV_RevF_artifacts/p13_pic2.png)

Cad drawing

Figure 2b. Single Die W25N01GV Flash Memory Architecture and Addressing

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p14_pic1.png)

Logo

## 6. FUNCTIONAL DESCRIPTIONS

## 6.1 Device Operation Flow

Figure 2c. W25M02GV Flash Memory Operation Diagram

![figure](W25M02GV_RevF_artifacts/p14_pic2.png)

Flow chart

## 6.1.1 Stacked Die Operations

Once the device is power on, Die #0 will be active and have control of the SPI bus. 'Software Die Select (C2h)' instruction followed by the 8-bit Die ID can be used to select the active die. The active die is available to accept any instruction issued by the controller and perform specific operations. The inactive/idle die does not accept any other instructions except the 'Software Die Select (C2h)' and 'Device Reset (FFh)'. However, the inactive/idle die can still perform internal Program/Erase operation which was initiated when the die was active. Therefore, 'Read (on Active die) while Program/Erase (on Idle die)' and 'Multi-die Program/Erase (both Active &amp; Idle dies)' concurrent operations are feasible in the SpiStack ® series. 'Software Die Select (C2h)' instruction will only change the active/idle status of the stacked dies, and it will not interrupt any on-going Program/Erase operations.

## 6.1.2 Standard SPI Instructions

The W25M02GV is accessed through an SPI compatible bus consisting of four signals: Serial Clock (CLK), Chip Select (/CS), Serial Data Input (DI) and Serial Data Output (DO). Standard SPI instructions

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p15_pic1.png)

Logo

use the DI input pin to serially write instructions, addresses or data to the device on the rising edge of CLK. The DO output pin is used to read data or status from the device on the falling edge of CLK.

SPI bus operation Mode 0 (0,0) and 3 (1,1) are supported. The primary difference between Mode 0 and Mode 3 concerns the normal state of the CLK signal when the SPI bus master is in standby and data is not being transferred to the Serial Flash. For Mode 0, the CLK signal is normally low on the falling and rising edges of /CS. For Mode 3, the CLK signal is normally high on the falling and rising edges of /CS.

## 6.1.3 Dual SPI Instructions

The W25M02GV supports Dual SPI operation when using instructions such as 'Fast Read Dual Output (3Bh)' and 'Fast Read Dual I/O (BBh)'. These instructions allow data to be transferred to or from the device at two to three times the rate of ordinary Serial Flash devices. The Dual SPI Read instructions are ideal for quickly downloading code to RAM upon power-up (code-shadowing) or for executing non-speedcritical code directly from the SPI bus (XIP). When using Dual SPI instructions, the DI and DO pins become bidirectional I/O pins: I0 and I01.

## 6.1.4 Quad SPI Instructions

The W25M02GV supports Quad SPI operation when using instructions such as 'Fast Read Quad Output (6Bh)', 'Fast Read Quad I/O (EBh)' and 'Quad Program Data Load (32h/34h)'. These instructions allow data to be transferred to or from the device four to six times the rate of ordinary Serial Flash. The Quad Read instructions offer a significant improvement in continuous and random access transfer rates allowing fast code-shadowing to RAM or execution directly from the SPI bus (XIP). When using Quad SPI instructions the DI and DO pins become bidirectional I0 and I01, and the /WP and /HOLD pins become IO2 and IO3 respectively.

## 6.1.5 Hold Function

For Standard SPI and Dual SPI operations, the /HOLD signal allows the W25M02GV operation to be paused while it is actively selected (when /CS is low). The /HOLD function may be useful in cases where the SPI data and clock signals are shared with other devices. For example, consider if the page buffer was only partially written when a priority interrupt requires use of the SPI bus. In this case the /HOLD function can save the state of the instruction and the data in the buffer so programming can resume where it left off once the bus is available again. The /HOLD function is only available for standard SPI and Dual SPI operation, not during Quad SPI. When a Quad SPI command is issued, /HOLD pin will act as a dedicated IO pin (IO3).

To initiate a /HOLD condition, the device must be selected with /CS low. A /HOLD condition will activate on the falling edge of the /HOLD signal if the CLK signal is already low. If the CLK is not already low the /HOLD condition will activate after the next falling edge of CLK. The /HOLD condition will terminate on the rising edge of the /HOLD signal if the CLK signal is already low. If the CLK is not already low the /HOLD condition will terminate after the next falling edge of CLK. During a /HOLD condition, the Serial Data Output (DO) is high impedance, and Serial Data Input (DI) and Serial Clock (CLK) are ignored. The Chip Select (/CS) signal should be kept active (low) for the full duration of the /HOLD operation to avoid resetting the internal logic state of the device.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p16_pic1.png)

Logo

## 6.2 Write Protection

Applications that use non-volatile memory must take into consideration the possibility of noise and other adverse system conditions that may compromise data integrity. To address this concern, the W25M02GV provides several means to protect the data from inadvertent writes.

- Device resets when VCC is below threshold
- Write enable/disable instructions and automatic write disable after erase or program
- Software and Hardware (/WP pin) write protection using Protection Register (SR-1)
- Lock Down write protection for Protection Register (SR-1) until the next power-up
- One Time Program (OTP) write protection for memory array using Protection Register (SR-1)
- Hardware write protection using /WP pin when WP-E is set to 1

Upon power-up or at power-down, the W25M02GV will maintain a reset condition while VCC is below the threshold value of Vww, (See Power-up Timing and Voltage Levels and Figure 30a). While reset, all operations are disabled and no instructions are recognized. During power-up and after the VCC voltage exceeds Vww, all program and erase related instructions are further disabled for a time delay of twpu. This includes the Write Enable, Program Execute, Block Erase and the Write Status Register instructions. Note that the chip select pin (/CS) must track the VCC supply level at power-up until the VCC-min level and tsv1 time delay is reached, and it must also track the VCC supply level at power-down to prevent adverse command sequence. If needed a pull-up resistor on /CS can be used to accomplish this.

After power-up the device is automatically placed in a write-disabled state with the Status Register Write Enable Latch (WEL) set to a 0. A Write Enable instruction must be issued before a Program Execute, Block Erase or Bad Block Management instruction will be accepted. After completing a program or erase instruction the Write Enable Latch (WEL) is automatically cleared to a write-disabled state of 0.

Software controlled write protection is facilitated using the Write Status Register instruction and setting the Status Register Protect (SRP0, SRP1) and Block Protect (TB, BP[3:0]) bits. These settings allow a portion or the entire memory array to be configured as read only. Used in conjunction with the Write Protect (WP) pin, changes to the Status Register can be enabled or disabled under hardware control. See Protection Register section for further information.

The WP-E bit in Protection Register (SR-1) is used to enable the hardware protection. When WP-E is set to 1, bringing /WP low in the system will block any Write/Program/Erase command to the W25M02GV, the device will become read-only. The Quad SPI operations are also disabled when WP-E is set to 1.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p17_pic1.png)

Logo

## 7. PROTECTION, CONFIGURATION AND STATUS REGISTERS

Three Status Registers are provided for each stacked W25N01GV die: Protection Register (SR-1), Configuration Register (SR-2) &amp; Status Register (SR-3). Each register is accessed by Read Status Register and Write Status Register commands combined with 1-Byte Register Address respectively.

The Read Status Register instruction (05h / 0Fh) can be used to provide status on the availability of the flash memory array, whether the device is write enabled or disabled, the state of write protection, Read modes, Protection Register/OTP area lock status, Erase/Program results, ECC usage/status. The Write Status Register instruction can be used to configure the device write protection features, Software/Hardware write protection, Read modes, enable/disable ECC, Protection Register/OTP area lock. Write access to the Status Register is controlled by the state of the non-volatile Status Register Protect bits (SRP0, SRP1), the Write Enable instruction, and when WP-E is set to 1, the /WP pin.

## 7.1 Protection Register / Status Register-1 (Volatile Writable, OTP lockable)

Figure 3a. Protection Register / Status Register-1 (Address Axh)

![figure](W25M02GV_RevF_artifacts/p17_pic2.png)

Flow chart

## 7.1.1 Block Protect Bits (BP3, BP2, BP1, BP0, TB) - Volatile Writable, OTP lockable

The Block Protect bits (BP3, BP2, BP1, BP0 &amp; TB) are volatile read/write bits in the status register-1 (S6, S5, S4, S3 &amp; S2) that provide Write Protection control and status. Block Protect bits can be set using the Write Status Register Instruction. All, none or a portion of the memory array can be protected from Program and Erase instructions (see Status Register Memory Protection table). The default values for the Block Protection bits are 1 after power up to protect the entire array. If the SR1-L bit in the Configuration Register (SR-2) is set to 1, the default values will the values that are OTP locked.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p18_pic1.png)

Logo

## 7.1.2 Write Protection Enable Bit (WP-E) - Volatile Writable, OTP lockable

The Write Protection Enable bit (WP-E) is a volatile read/write bits in the status register-1 (S1). The WP-E bit, in conjunction with SRP1 &amp; SRP0, controls the method of write protection: software protection, hardware protection, power supply lock-down or one time programmable (OTP) protection, /WP pin functionality, and Quad SPI operation enable/disable. When WP-E = 0 (default value), the device is in Software Protection mode, /WP &amp; /HOLD pins are multiplexed as IO pins, and Quad program/read functions are enabled all the time. When WP-E is set to 1, the device is in Hardware Protection mode, all Quad functions are disabled and /WP &amp; /HOLD pins become dedicated control input pins.

## 7.1.3 Status Register Protect Bits (SRP1, SRP0) - Volatile Writable, OTP lockable

The Status Register Protect bits (SRP1 and SRP0) are volatile read/write bits in the status register (S0 and S7). The SRP bits control the method of write protection: software protection, hardware protection, power supply lock-down or one time programmable (OTP) protection.

|   Software Protection (Driven by Controller, Quad Program/Read is enabled) - SRP1 |   Software Protection (Driven by Controller, Quad Program/Read is enabled) - SRP0 |   Software Protection (Driven by Controller, Quad Program/Read is enabled) - WP-E | Software Protection (Driven by Controller, Quad Program/Read is enabled) - /WP /IO2   | Software Protection (Driven by Controller, Quad Program/Read is enabled) - Descriptions               | Software Protection (Driven by Controller, Quad Program/Read is enabled) - Descriptions               |
|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
|                                                                                 0 |                                                                                 0 |                                                                                 0 | X                                                                                     | No /WP functionality /WP pin will always function as IO2                                              | No /WP functionality /WP pin will always function as IO2                                              |
|                                                                                 0 |                                                                                 1 |                                                                                 0 | 0                                                                                     | SR-1 cannot be changed (/WP = 0 during Write Status) /WP pin will function as IO2 for Quad operations | SR-1 cannot be changed (/WP = 0 during Write Status) /WP pin will function as IO2 for Quad operations |
|                                                                                 0 |                                                                                 1 |                                                                                 0 | 1                                                                                     | SR-1 can be changed (/WP = 1 during Write Status) /WP pin will function as IO2 for Quad operations    | SR-1 can be changed (/WP = 1 during Write Status) /WP pin will function as IO2 for Quad operations    |
|                                                                                 1 |                                                                                 0 |                                                                                 0 | X                                                                                     | Power Lock Down(1) SR-1 /WP pin will always function as IO2                                           | Power Lock Down(1) SR-1 /WP pin will always function as IO2                                           |
|                                                                                 1 |                                                                                 1 |                                                                                 0 | X                                                                                     | Enter OTP mode to protect SR-1 (allow SR1-L=1) /WP pin will always function as IO2                    | Enter OTP mode to protect SR-1 (allow SR1-L=1) /WP pin will always function as IO2                    |

| Hardware Protection (System Circuit / PCB layout, Quad Program/Read is disabled) - SRP1   | Hardware Protection (System Circuit / PCB layout, Quad Program/Read is disabled) - SRP0   |   Hardware Protection (System Circuit / PCB layout, Quad Program/Read is disabled) - WP-E | Hardware Protection (System Circuit / PCB layout, Quad Program/Read is disabled) - /WP only   | Hardware Protection (System Circuit / PCB layout, Quad Program/Read is disabled) - Descriptions   |
|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| 0                                                                                         | X                                                                                         |                                                                                         1 | VCC                                                                                           | SR-1 can be changed                                                                               |
| 1                                                                                         | 0                                                                                         |                                                                                         1 | VCC                                                                                           | Power Lock-Down(1) SR-1                                                                           |
| 1                                                                                         | 1                                                                                         |                                                                                         1 | VCC                                                                                           | Enter OTP mode to protect SR-1 (allow SR1-L=1)                                                    |
| X                                                                                         | X                                                                                         |                                                                                         1 | GND                                                                                           | All "Write/Program/Erase" commands are blocked Entire device (SRs, Array, OTP area) is read-only  |

## Notes:

1. When SRP1, SRP0 = (1, 0), a power-down, power-up cycle will change SRP1, SRP0 to (0, 0) state.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p19_pic1.png)

Logo

## 7.2 Configuration Register / Status Register-2 (Volatile Writable)

Figure 3b. Configuration Register / Status Register-2 (Address Bxh)

![figure](W25M02GV_RevF_artifacts/p19_pic2.png)

Flow chart

## 7.2.1 One Time Program Lock Bit (OTP-L) - OTP lockable

In addition to the main memory array, W25M02GV also provides an OTP area for the system to store critical data that cannot be changed once it's locked. The OTP area consists of 10 pages of 2,112-Byte each. The default data in the OTP area are FFh. Only Program command can be issued to the OTP area to change the data from '1' to '0', and data is not reversible ('0' to '1') by the Erase command. Once the correct data is programmed in and verified, the system developer can set OTP-L bit to 1, so that the entire OTP area will be locked to prevent further alteration to the data.

## 7.2.2 Enter OTP Access Mode Bit (OTP-E) - Volatile Writable

The OTP-E bit must be set to 1 in order to use the standard Program/Read commands to access the OTP area as well as to read the Unique ID / Parameter Page information. The default value after power up or a RESET command is 0.

## 7.2.3 Status Register-1 Lock Bit (SR1-L) - OTP lockable

The SR1-L lock bit is used to OTP lock the values in the Protection Register (SR-1). Depending on the settings in the SR-1, the device can be configured to have a portion of or up to the entire array to be write-protected, and the setting can be OTP locked by setting SR1-L bit to 1. SR1-L bit can only be set to 1 permanently when SRP1 &amp; SRP0 are set to (1,1), and OTP Access Mode must be entered (OTP-E=1) to execute the programming. Please refer to 8.2.26 for detailed information.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p20_pic1.png)

Logo

## 7.2.4 ECC Enable Bit (ECC-E) - Volatile Writeable

W25M02GV has a built-in ECC algorithm that can be used to preserve the data integrity. Internal ECC calculation is done during page programming, and the result is stored in the extra 64-Byte area for each page. During the data read operation, ECC engine will verify the data values according to the previously stored ECC information and to make necessary corrections if needed. The verification and correction status is indicated by the ECC Status Bits. ECC function is enabled by default when power on (ECC-E=1), and it will not be reset to 0 by the Device Reset command.

## 7.2.5 Buffer Read / Continuous Read Mode Bit (BUF) - Volatile Writable

Each stacked W25N01GV die provides two different modes for read operations, Buffer Read Mode (BUF=1) and Continuous Read Mode (BUF=0). Prior to any Read operation, a Page Data Read command is needed to initiate the data transfer from a specified page in the memory array to the Data Buffer. By default, after power up, the data in page 0 will be automatically loaded into the Data Buffer and the device is ready to accept any read commands.

The Buffer Read Mode (BUF=1) requires a Column Address to start outputting the existing data inside the Data Buffer, and once it reaches the end of the data buffer (Byte 2,111), DO (IO1) pin will become high-Z state.

The Continuous Read Mode (BUF=0) doesn't require the starting Column Address. The device will always start output the data from the first column (Byte 0) of the Data buffer, and once the end of the data buffer (Byte 2,048) is reached, the data output will continue through the next memory page. With Continuous Read Mode, it is possible to read out the entire memory array using a single read command. Please refer to respective command descriptions for the dummy cycle requirements for each read commands under different read modes.

For W25M02GVxixG part number, the default value of BUF bit after power up is 1 for both stacked dies. BUF bit can be written to 0 individually in the Status Register-2 to perform the Continuous Read operation.

For W25M02GVxxiT part number, the default value of BUF bit after power up is 0 for both stacked dies. BUF bit can be written to 1 individually in the Status Register-2 to perform the Buffer Read operation.

|   BUF |   ECC-E | Read Mode (Starting from Buffer)   | ECC Status      | Data Output Structure   |
|-------|---------|------------------------------------|-----------------|-------------------------|
|     1 |       0 | Buffer Read                        | N/A             | 2,048 + 64              |
|     1 |       1 | Buffer Read                        | Page based      | 2,048 + 64              |
|     0 |       0 | Continuous Read                    | N/A             | 2,048                   |
|     0 |       1 | Continuous Read                    | Operation based | 2,048                   |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p21_pic1.png)

Logo

## 7.3 Status Register-3 (Status Only)

Figure 3c. Status Register-3 (Address Cxh)

![figure](W25M02GV_RevF_artifacts/p21_pic2.png)

Flow chart

## 7.3.1 Look-Up Table Full (LUT-F) - Status Only

To facilitate the NAND flash memory bad block management, each stacked W25N01GV die is equipped with an internal Bad Block Management Look-Up-Table (BBM LUT). Up to 20 bad memory blocks may be replaced by a good memory block respectively. The addresses of the blocks are stored in the internal Look-Up Table as Logical Block Address (LBA, the bad block) &amp; Physical Block Address (PBA, the good block). The LUT-F bit indicates whether the 20 memory block links have been fully utilized or not. The default value of LUT-F is 0, once all 20 links are used, LUT-F will become 1, and no more memory block links may be established.

## 7.3.2 Cumulative ECC Status (ECC-1, ECC-0) - Status Only

ECC function is used in NAND flash memory to correct limited memory errors during read operations. The ECC Status Bits (ECC-1, ECC-0) should be checked after the completion of a Read operation to verify the data integrity. The ECC Status bits values are don't care if ECC-E=0. These bits will be cleared to 0 after a power cycle or a RESET command.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p22_pic1.png)

Logo

|   ECC Status - ECC-1 |   ECC Status - ECC-0 | Descriptions                                                                                                                                                                                                                                                                        |
|----------------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                    0 |                    0 | Entire data output is successful, without any ECC correction.                                                                                                                                                                                                                       |
|                    0 |                    1 | Entire data output is successful, with 1~4 bit/page ECC corrections in either a single page or multiple pages.                                                                                                                                                                      |
|                    1 |                    0 | Entire data output contains more than 4 bits errors only in a single page which cannot be repaired by ECC. In the Continuous Read Mode, an additional command can be used to read out the Page Address (PA) which had the errors.                                                   |
|                    1 |                    1 | Entire data output contains more than 4 bits errors/page in multiple pages. In the Continuous Read Mode, the additional command can only provide the last Page Address (PA) that had failures, the user cannot obtain the PAs for other failure pages. Data is not suitable to use. |

Notes:

1. ECC-1,ECC-0 = (1,1) is only applicable during Continuous Read operation (BUF=0).

## 7.3.3 Program/Erase Failure (P-FAIL, E-FAIL) - Status Only

The Program/Erase Failure Bits are used to indicate whether the internally-controlled Program/Erase operation was executed successfully or not. These bits will also be set respectively when the Program or Erase command is issued to a locked or protected memory array or OTP area. Both bits will be cleared at the beginning of the Program Execute or Block Erase instructions as well as the device RESET instruction.

## 7.3.4 Write Enable Latch (WEL) - Status Only

Write Enable Latch (WEL) is a read only bit in the status register (S1) that is set to 1 after executing a Write Enable Instruction. The WEL status bit is cleared to 0 when the device is write disabled. A write disable state occurs upon power-up or after any of the following instructions: Write Disable, Program Execute, Block Erase, Page Data Read, Program Execute and Bad Block Management for OTP pages.

## 7.3.5 Erase/Program In Progress (BUSY) - Status Only

BUSY is a read only bit in the status register (S0) that is set to a 1 state when the device is powering up or executing a Page Data Read, Bad Block Management, Program Execute, Block Erase, Program Execute for OTP area, OTP Locking or after a Continuous Read instruction. During this time the device will ignore further instructions except for the Read Status Register and Read JEDEC ID instructions. When the program, erase or write status register instruction has completed, the BUSY bit will be cleared to a 0 state indicating the device is ready for further instructions.

## 7.3.6 Reserved Bits - Non Functional

There are a few reserved Status Register bits that may be read out as a '0' or '1'. It is recommended to ignore the values of those bits. During a 'Write Status Register' instruction, the Reserved Bits can be written as '0', but there will not be any effects.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p23_pic1.png)

Logo

## 7.4 Single Die W25N01GV Status Register Memory Protection

| STATUS REGISTER(1) - TB   |   STATUS REGISTER(1) - BP3 |   STATUS REGISTER(1) - BP2 | STATUS REGISTER(1) - BP1   | W25N01GV (1G-BIT / 128M-BYTE) MEMORY PROTECTION(2) - BP0   | W25N01GV (1G-BIT / 128M-BYTE) MEMORY PROTECTION(2) - PROTECTED BLOCK(S)   | W25N01GV (1G-BIT / 128M-BYTE) MEMORY PROTECTION(2) - PROTECTED PAGE ADDRESS PA[15:0]   | W25N01GV (1G-BIT / 128M-BYTE) MEMORY PROTECTION(2) - PROTECTED DENSITY   | PROTECTED PORTION   |
|---------------------------|----------------------------|----------------------------|----------------------------|------------------------------------------------------------|---------------------------------------------------------------------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------|---------------------|
| X                         |                          0 |                          0 | 0                          | 0                                                          | NONE                                                                      | NONE                                                                                   | NONE                                                                     | NONE                |
| 0                         |                          0 |                          0 | 0                          | 1                                                          | 1022 & 1023                                                               | FF80h - FFFFh                                                                          | 256KB                                                                    | Upper 1/512         |
| 0                         |                          0 |                          0 | 1                          | 0                                                          | 1020 thru 1023                                                            | FF00h - FFFFh                                                                          | 512KB                                                                    | Upper 1/256         |
| 0                         |                          0 |                          0 | 1                          | 1                                                          | 1016 thru 1023                                                            | FE00h - FFFFh                                                                          | 1MB                                                                      | Upper 1/128         |
| 0                         |                          0 |                          1 | 0                          | 0                                                          | 1008 thru 1023                                                            | FC00h - FFFFh                                                                          | 2MB                                                                      | Upper 1/64          |
| 0                         |                          0 |                          1 | 0                          | 1                                                          | 992 thru 1023                                                             | F800h - FFFFh                                                                          | 4MB                                                                      | Upper 1/32          |
| 0                         |                          0 |                          1 | 1                          | 0                                                          | 960 thru 1023                                                             | F000h - FFFFh                                                                          | 8MB                                                                      | Upper 1/16          |
| 0                         |                          0 |                          1 | 1                          | 1                                                          | 896 thru 1023                                                             | E000h - FFFFh                                                                          | 16MB                                                                     | Upper 1/8           |
| 0                         |                          1 |                          0 | 0                          | 0                                                          | 768 thru 1023                                                             | C000h - FFFFh                                                                          | 32MB                                                                     | Upper 1/4           |
| 0                         |                          1 |                          0 | 0                          | 1                                                          | 512 thru 1023                                                             | 8000h - FFFFh                                                                          | 64MB                                                                     | Upper 1/2           |
| 1                         |                          0 |                          0 | 0                          | 1                                                          | 0 & 1                                                                     | 0000h - 007Fh                                                                          | 256KB                                                                    | Lower 1/512         |
| 1                         |                          0 |                          0 | 1                          | 0                                                          | 0 thru 3                                                                  | 0000h - 00FFh                                                                          | 512KB                                                                    | Lower 1/256         |
| 1                         |                          0 |                          0 | 1                          | 1                                                          | 0 thru 7                                                                  | 0000h - 01FFh                                                                          | 1MB                                                                      | Lower 1/128         |
| 1                         |                          0 |                          1 | 0                          | 0                                                          | 0 thru 15                                                                 | 0000h - 03FFh                                                                          | 2MB                                                                      | Lower 1/64          |
| 1                         |                          0 |                          1 | 0                          | 1                                                          | 0 thru 31                                                                 | 0000h - 07FFh                                                                          | 4MB                                                                      | Lower 1/32          |
| 1                         |                          0 |                          1 | 1                          | 0                                                          | 0 thru 63                                                                 | 0000h - 0FFFh                                                                          | 8MB                                                                      | Lower 1/16          |
| 1                         |                          0 |                          1 | 1                          | 1                                                          | 0 thru 127                                                                | 0000h - 1FFFh                                                                          | 16MB                                                                     | Lower 1/8           |
| 1                         |                          1 |                          0 | 0                          | 0                                                          | 0 thru 255                                                                | 0000h - 3FFFh                                                                          | 32MB                                                                     | Lower 1/4           |
| 1                         |                          1 |                          0 | 0                          | 1                                                          | 0 thru 511                                                                | 0000h - 7FFFh                                                                          | 64MB                                                                     | Lower 1/2           |
| X                         |                          1 |                          0 | 1                          | X                                                          | 0 thru 1023                                                               | 0000h - FFFFh                                                                          | 128MB                                                                    | ALL                 |
| X                         |                          1 |                          1 | X                          | X                                                          | 0 thru 1023                                                               | 0000h - FFFFh                                                                          | 128MB                                                                    | ALL                 |

## Notes:

1. X = don't care

2. If any Erase or Program command specifies a memory region that contains protected data portion, this command will be ignored.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p24_pic1.png)

Logo

## 8. INSTRUCTIONS

The Standard/Dual/Quad SPI instruction set for each stacked W25N01GV die consists of 28 basic instructions that are fully controlled through the SPI bus (see Instruction Set Table1, 2). Instructions are initiated with the falling edge of Chip Select (/CS). The first byte of data clocked into the DI input provides the instruction code. Data on the DI input is sampled on the rising edge of clock with most significant bit (MSB) first.

Instructions vary in length from a single byte to several bytes and may be followed by address bytes, data bytes, dummy bytes (don't care), and in some cases, a combination. Instructions are completed with the rising edge of edge /CS. Clock relative timing diagrams for each instruction are included in Figures 4 through 29. All read instructions can be completed after any clocked bit. However, all instructions that Write. Program or Erase must complete on a byte boundary (/CS driven high after a full 8-bits have been clocked) otherwise the instruction will be ignored. This feature further protects the device from inadvertent writes. Additionally, while the device is performing Program or Erase operation, BBM management, Page Data Read or OTP locking operations, BUSY bit will be high, and all instructions except for Read Status Register or Read JEDEC ID will be ignored until the current operation cycle has completed.

## 8.1 Device ID and Instruction Set Tables

## 8.1.1 Manufacturer and Device Identification

| MANUFACTURER ID                | (MF7 - MF0)   |
|--------------------------------|---------------|
| Winbond Serial Flash           | EFh           |
| Device ID                      | (ID15 - ID0)  |
| Single Die W25N01GV 2x stacked | AB21h         |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p25_pic1.png)

Logo

## 8.1.2 Instruction Set Table 1 (Continuous Read, BUF = 0, xxIT Default Power Up Mode) (11)

| Commands                                  | OpCode    | Byte2     | Byte3     | Byte4      | Byte5      | Byte6      | Byte7      | Byte8      | Byte9      |
|-------------------------------------------|-----------|-----------|-----------|------------|------------|------------|------------|------------|------------|
| Device RESET                              | FFh       |           |           |            |            |            |            |            |            |
| Software Die Select                       | C2h       | Die ID7-0 |           |            |            |            |            |            |            |
| JEDEC ID                                  | 9Fh       | Dummy     | EFh       | ABh        | 21h        |            |            |            |            |
| Read Status Register                      | 0Fh / 05h | SR Addr   | S7-0      | S7-0       | S7-0       | S7-0       | S7-0       | S7-0       | S7-0       |
| Write Status Register                     | 1Fh / 01h | SR Addr   | S7-0      |            |            |            |            |            |            |
| Write Enable                              | 06h       |           |           |            |            |            |            |            |            |
| Write Disable                             | 04h       |           |           |            |            |            |            |            |            |
| BB Management (Swap Blocks)               | A1h       | LBA       | LBA       | PBA        | PBA        |            |            |            |            |
| Read BBM LUT                              | A5h       | Dummy     | LBA0      | LBA0       | PBA0       | PBA0       | LBA1       | LBA1       | PBA1       |
| Last ECC failure Page Address             | A9h       | Dummy     | PA15-8    | PA7-0      |            |            |            |            |            |
| Block Erase                               | D8h       | Dummy     | PA15-8    | PA7-0      |            |            |            |            |            |
| Program Data Load (Reset Buffer)          | 02h       | CA15-8    | CA7-0     | Data-0     | Data-1     | Data-2     | Data-3     | Data-4     | Data-5     |
| Random Program Data Load                  | 84h       | CA15-8    | CA7-0     | Data-0     | Data-1     | Data-2     | Data-3     | Data-4     | Data-5     |
| Quad Program Data Load (Reset Buffer)     | 32h       | CA15-8    | CA7-0     | Data-0 / 4 | Data-1 / 4 | Data-2 / 4 | Data-3 / 4 | Data-4 / 4 | Data-5 / 4 |
| Random Quad Program Data Load             | 34h       | CA15-8    | CA7-0     | Data-0 / 4 | Data-1 / 4 | Data-2 / 4 | Data-3 / 4 | Data-4 / 4 | Data-5 / 4 |
| Program Execute                           | 10h       | Dummy     | PA15-8    | PA7-0      |            |            |            |            |            |
| Page Data Read                            | 13h       | Dummy     | PA15-8    | PA7-0      |            |            |            |            |            |
| Read                                      | 03h       | Dummy     | Dummy     | Dummy      | D7-0       | D7-0       | D7-0       | D7-0       | D7-0       |
| Fast Read                                 | 0Bh       | Dummy     | Dummy     | Dummy      | D7-0       | D7-0       | D7-0       | D7-0       | D7-0       |
| Fast Read with 4-Byte Address             | 0Ch       | Dummy     | Dummy     | Dummy      | Dummy      | D7-0       | D7-0       | D7-0       | D7-0       |
| Fast Read Dual Output                     | 3Bh       | Dummy     | Dummy     | Dummy      | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Dual Output with 4-Byte Address | 3Ch       | Dummy     | Dummy     | Dummy      | Dummy      | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Quad Output                     | 6Bh       | Dummy     | Dummy     | Dummy      | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   |
| Fast Read Quad Output with 4-Byte Address | 6Ch       | Dummy     | Dummy     | Dummy      | Dummy      | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   |
| Fast Read Dual I/O                        | BBh       | Dummy / 2 | Dummy / 2 | Dummy / 2  | Dummy / 2  | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Dual I/O with 4-Byte Address    | BCh       | Dummy / 2 | Dummy / 2 | Dummy / 2  | Dummy / 2  | Dummy / 2  | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Quad I/O                        | EBh       | Dummy / 4 | Dummy / 4 | Dummy / 4  | Dummy / 4  | Dummy / 4  | Dummy / 4  | D7-0 / 4   | D7-0 / 4   |
| Fast Read Quad I/O with 4-Byte Address    | ECh       | Dummy / 4 | Dummy / 4 | Dummy / 4  | Dummy / 4  | Dummy / 4  | Dummy / 4  | Dummy / 4  | D7-0 / 4   |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p26_pic1.png)

Logo

## 8.1.3 Instruction Set Table 2 (Buffer Read, BUF = 1, xxIG Default Power Up Mode) (12)

| Commands                                  | OpCode    | Byte2      | Byte3     | Byte4      | Byte5      | Byte6      | Byte7      | Byte8      | Byte9      |
|-------------------------------------------|-----------|------------|-----------|------------|------------|------------|------------|------------|------------|
| Device RESET                              | FFh       |            |           |            |            |            |            |            |            |
| Software Die Select                       | C2h       | Die ID7-0  |           |            |            |            |            |            |            |
| JEDEC ID                                  | 9Fh       | Dummy      | EFh       | ABh        | 21h        |            |            |            |            |
| Read Status Register                      | 0Fh / 05h | SR Addr    | S7-0      | S7-0       | S7-0       | S7-0       | S7-0       | S7-0       | S7-0       |
| Write Status Register                     | 1Fh / 01h | SR Addr    | S7-0      |            |            |            |            |            |            |
| Write Enable                              | 06h       |            |           |            |            |            |            |            |            |
| Write Disable                             | 04h       |            |           |            |            |            |            |            |            |
| BB Management (Swap Blocks)               | A1h       | LBA        | LBA       | PBA        | PBA        |            |            |            |            |
| Read BBM LUT                              | A5h       | Dummy      | LBA0      | LBA0       | PBA0       | PBA0       | LBA1       | LBA1       | PBA1       |
| Last ECC failure Page Address             | A9h       | Dummy      | PA15-8    | PA7-0      |            |            |            |            |            |
| Block Erase                               | D8h       | Dummy      | PA15-8    | PA7-0      |            |            |            |            |            |
| Program Data Load (Reset Buffer)          | 02h       | CA15-8     | CA7-0     | Data-0     | Data-1     | Data-2     | Data-3     | Data-4     | Data-5     |
| Random Program Data Load                  | 84h       | CA15-8     | CA7-0     | Data-0     | Data-1     | Data-2     | Data-3     | Data-4     | Data-5     |
| Quad Program Data Load (Reset Buffer)     | 32h       | CA15-8     | CA7-0     | Data-0 / 4 | Data-1 / 4 | Data-2 / 4 | Data-3 / 4 | Data-4 / 4 | Data-5 / 4 |
| Random Quad Program Data Load             | 34h       | CA15-8     | CA7-0     | Data-0 / 4 | Data-1 / 4 | Data-2 / 4 | Data-3 / 4 | Data-4 / 4 | Data-5 / 4 |
| Program Execute                           | 10h       | Dummy      | PA15-8    | PA7-0      |            |            |            |            |            |
| Page Data Read                            | 13h       | Dummy      | PA15-8    | PA7-0      |            |            |            |            |            |
| Read                                      | 03h       | CA15-8     | CA7-0     | Dummy      | D7-0       | D7-0       | D7-0       | D7-0       | D7-0       |
| Fast Read                                 | 0Bh       | CA15-8     | CA7-0     | Dummy      | D7-0       | D7-0       | D7-0       | D7-0       | D7-0       |
| Fast Read with 4-Byte Address             | 0Cch      | CA15-8     | CA7-0     | Dummy      | Dummy      | Dummy      | D7-0       | D7-0       | D7-0       |
| Fast Read Dual Output                     | 3Bh       | CA15-8     | CA7-0     | Dummy      | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Dual Output with 4-Byte Address | 3Ch       | CA15-8     | CA7-0     | Dummy      | Dummy      | Dummy      | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Quad Output                     | 6Bh       | CA15-8     | CA7-0     | Dummy      | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   |
| Fast Read Quad Output with 4-Byte Address | 6Ch       | CA15-8     | CA7-0     | Dummy      | Dummy      | Dummy      | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   |
| Fast Read Dual I/O                        | BBh       | CA15-8 / 2 | CA7-0 / 2 | Dummy / 2  | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Dual I/O with 4-Byte Address    | BCh       | CA15-8 / 2 | CA7-0 / 2 | Dummy / 2  | Dummy / 2  | Dummy / 2  | D7-0 / 2   | D7-0 / 2   | D7-0 / 2   |
| Fast Read Quad I/O                        | EBh       | CA15-8 / 4 | CA7-0 / 4 | Dummy / 4  | Dummy / 4  | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   | D7-0 / 4   |
| Fast Read Quad I/O with 4-Byte Address    | ECh       | CA15-8 / 4 | CA7-0 / 4 | Dummy / 4  | Dummy / 4  | Dummy / 4  | Dummy / 4  | Dummy / 4  | D7-0 / 4   |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p27_pic1.png)

Logo

## Notes:

1. Output designates data output from the device.
2. Byte Address or Column Address (CA) only requires CA[11:0], CA[15:12] are considered as dummy bits.
3. Page Address (PA) requires 16 bits. PA[15:6] is the address for 128KB blocks (total 1,024 blocks), PA[5:0] is the address for 2KB pages (total 64 pages for each block).
4. Logical and Physical Block Address (LBA &amp; PBA) each consists of 16 bits. LBA[9:0] &amp; PBA[9:0] are effective Block Addresses. LBA[15:14] is used for additional information.
5. Status Register Addresses:

Status Register 1 / Protection Register:

Addr = Axh

Status Register 2 / Configuration Register:

Addr = Bxh

Status Register 3 / Status Register:

Addr = Cxh

6. Dual SPI Address Input (CA15-8 / 2 and CA7-0 / 2) format:

I00 = x, x, CA10, CA8, CA6, CA4, CA2, CA0

IO1 = x, x, CA11, CA9, CA7, CA5, CA3, CA1

7. Dual SPI Data Output (D7-0/2) format:

I00 = D6, D4, D2, D0,...

IO1 = D7, D5, D3, D1,...

8. Quad SPI Address Input (CA15-8 / 4 and CA7-0 / 4) format:

I00 = x, CA8, CA4, CA0

IO1 = x, CA9, CA5, CA1

IO2 = x, CA10, CA6, CA2

IO3 = x, CA11, CA7, CA3

9. Quad SPI Data Input/Output (D7-0/4) format:

I00 = D4, D0, ...

IO1 = D5, D1, ...

IO2 = D6, D2, ...

IO3 = D7, D3, ...

10. All Quad Program/Read commands are disabled when WP-E bit is set to 1 in the Protection Register.
11. For all Read operations in the Continuous Read Mode, once the /CS signal is brought to high to terminate the read operation, the device will still remain busy for ~5us (BUSY=1), and all the data inside the Data buffer will be lost and un-reliable to use. A new Page Data Read instruction must be issued to reload the correct page data into the Data Buffer.
12. For all Read operations in the Buffer Read Mode, as soon as /CS signal is brought to high to terminate the read operation, the device will be ready to accept new instructions and all the data inside the Data Buffer will remain unchanged from the previous Page Data Read instruction.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p28_pic1.png)

Logo

## 8.2 Instruction Descriptions

## 8.2.1 Software Die Select (C2h)

Each stacked die has a pre-assigned 'Die ID#' by the factory, in the sequence of 0x00, 0x01, etc. At any given time, there can only be one Active Die within the W25M package, to communicate with the external SPI controller. After power-up, Die #0 is always the Active Die. Software Die Select (C2h) instruction is used to select a specific die to be active, according to the 8-bit Die ID following the C2h instruction as illustrated in Figure 4.

'Concurrent Operations' can be realized by assigning the current Active Die to perform an Erase/Program operation which requires some amount of time to finish. While the internal Program/Erase operation is on-going, the controller can issue a 'Software Die Select (C2h)' instruction to select another die to be active. Depending on the system requirement, a Read, Program or Erase operation can be performed on the newly selected Active Die. 'Read while Program/Erase' or 'Multi-Die Program/Erase' can be performed in such fashion, to improve system Program/Erase throughput and to avoid constant Program/Erase Suspend and Resume activities in certain applications.

During the device Power-up and Reset time period, it is recommended not to issue 'Software Die Select (C2h)' command to avoid the possible unknown state of the devices. Minimum TVSL (see page 56) and maximum tRST (see page 60) values can be applied to 'Software Die Select (C2h)' command respectively.

In case of a wrong Die ID is sent to the device, both of the stacked W25N01GV dies may become idle. In such case, a new 'Software Die Select (C2h)' command should be issued followed by a correct Die ID (0x00 or 0x01) to re-select the Active Die.

Figure 4. Software Die Select Instruction

![figure](W25M02GV_RevF_artifacts/p28_pic2.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p29_pic1.png)

Logo

## 8.2.2 Device Reset (FFh)

Because of the small package and the limitation on the number of pins, the W25M02GV provide a software Reset instruction instead of a dedicated RESET pin. Once the Reset instruction is accepted, any on-going internal operations will be terminated and the device will return to its default power-on state and lose all the current volatile settings, such as Volatile Status Register bits. Once the Reset command is accepted by the device, the device will take approximately tRST to reset, depending on the current operation the device is performing, tRST can be 5us~500us. During this period, no command will be accepted. Also, 'Software Die Select (C2h)' should not be issued during the maximum tRST (500us) time period to avoid possible die selection confusion due to the reset state of the dies.

Data corruption may happen if there is an on-going internal Erase or Program operation when Reset command sequence is accepted by the device. It is recommended to check the BUSY bit in Status Register before issuing the Reset command.

Figure 5. Device Reset Instruction

![figure](W25M02GV_RevF_artifacts/p29_pic2.png)

Line chart

| Register               | Address   | Bits       | Shipment Default                                         | Power Up after LUT                    | Power Up after OTP area locked   | Power Up after SR1 locked   | After Reset command (FFh)   |
|------------------------|-----------|------------|----------------------------------------------------------|---------------------------------------|----------------------------------|-----------------------------|-----------------------------|
| Protection Register    | Aut       | BPI3:0] T8 | 11111                                                    | 11111                                 | 11111                            | xxx x (locked)              | No Change                   |
| Protection Register    | Aut       | SRP[1:0]   | 0 0                                                      | 0 0                                   | 0 0                              | 1 1 (locked)                | No Change                   |
| Protection Register    | Aut       | WP-E       | 0                                                        | 0                                     | 0 x (locked)                     | No Change                   | No Change                   |
| Configuration Register | Bh        | OTP-L      | 0                                                        | 0                                     | 1                                | 0                           | Clear to 0 before OTP set   |
| Configuration Register | Bh        | OTP-E      | 0                                                        | 0                                     | 0                                | 0                           | 0                           |
| Configuration Register | Bh        | SR1-L      | 0                                                        | 0                                     | 0                                | 1                           | Clear to 0 before OTP set   |
| Configuration Register | Bh        | ECC-E      | 1                                                        | 1                                     | 1                                | 1                           | No Change                   |
| Configuration Register | Bh        | BUF [xi(G) | 1                                                        | 1                                     | 1                                | 1                           | No Change                   |
| Configuration Register | Bh        | BUF [xi(T) | 0                                                        | 0                                     | 0                                | 0                           | No Change                   |
| Status Register        | C:h       | -JUT-F     | 0                                                        | 1                                     | 0                                | 0                           | No Change                   |
| Status Register        | C:h       | ECC-1      | 0                                                        | 0                                     | 0                                | 0                           | 0                           |
| Status Register        | C:h       | ECC-0      | 0                                                        | 0                                     | 0                                | 0                           | 0                           |
| Status Register        | C:h       | P-FAIL     | 0                                                        | 0                                     | 0                                | 0                           | 0                           |
| Status Register        | C:h       | E-FAIL     | 0                                                        | 0                                     | 0                                | 0                           | 0                           |
| Status Register        | C:h       | WEL        | 0                                                        | 0                                     | 0                                | 0                           | 0                           |
| Status Register        | C:h       | BJSY       | 1 during tRST => 0 1 during tRST => 0 1 during tRST => 0 | 1 during tRST => 0 1 during tRST => 0 | 1 during tRST => 0               | 1 during tRST => 0          |                             |

Default values of the Status Registers after power up and Device Reset

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p30_pic1.png)

Logo

## 8.2.3 Read JEDEC ID (9Fh)

The Read JEDEC ID instruction is compatible with the JEDEC standard for SPI compatible serial memories that was adopted in 2003. The instruction is initiated by driving the /CS pin low and shifting the instruction code "9Fh' followed by 8 dummy clocks. The JEDEC assigned Manufacturer ID byte for Winbond (EFh) and two Device ID bytes are then shifted out on the falling edge of CLK with most significant bit (MSB) first as shown in Figure 6. For memory type and capacity values refer to Manufacturer and Device Identification table.

Figure 6. Read JEDEC ID Instruction

![figure](W25M02GV_RevF_artifacts/p30_pic2.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p31_pic1.png)

Logo

## 8.2.4 Read Status Register (0Fh / 05h)

The Read Status Register instructions allow the 8-bit Status Registers to be read. The instruction is entered by driving /CS low and shifting the instruction code "0Fh or 05h" into the DI pin on the rising edge of CLK followed by an 8-bit Status Register Address. The status register bits are then shifted out on the DO pin at the falling edge of CLK with most significant bit (MSB) first as shown in Figure 7. Refer to section 7.1-3 for Status Register descriptions.

The Read Status Register instruction may be used at any time, even while a Program or Erase cycle is in progress. This allows the BUSY status bit to be checked to determine when the cycle is complete and if the device can accept another instruction. The Status Register can be read continuously. The instruction is completed by driving /CS high.

Figure 7. Read Status Register Instruction

![figure](W25M02GV_RevF_artifacts/p31_pic2.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p32_pic1.png)

Logo

## 8.2.5 Write Status Register (1Fh / 01h)

The Write Status Register instruction allows the Status Registers to be written. The writable Status Register bits include: SRP[1:0], TB, BP[3:0] and WP-E bit in Status Register-1; OTP-L, OTP-E, SR1-L, ECC-E and BUF bit in Status Register-2. All other Status Register bit locations are read-only and will not be affected by the Write Status Register instruction.

To write the Status Register bits, the instruction is entered by driving /CS low, sending the instruction code "1Fh or 01h", followed by an 8-bit Status Register Address, and then writing the status register data byte as illustrated in Figure 8.

Refer to section 7.1-3 for Status Register descriptions. After power up, factory default for BP[3:0], TB, ECC-E bits are 1, while other bits are 0.

Figure 8. Write Status Register-1/2/3 Instruction

![figure](W25M02GV_RevF_artifacts/p32_pic2.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p33_pic1.png)

Logo

## 8.2.6 Write Enable (06h)

The Write Enable instruction (Figure 9) sets the Write Enable Latch (WEL) bit in the Status Register to a 1. The WEL bit must be set prior to every Page Program, Quad Page Program, Block Erase and Bad Block Management instruction. The Write Enable instruction is entered by driving /CS low, shifting the instruction code "06h" into the Data Input (DI) pin on the rising edge of CLK, and then driving /CS high.

Figure 9. Write Enable Instruction

![figure](W25M02GV_RevF_artifacts/p33_pic2.png)

Line chart

## 8.2.7 Write Disable (04h)

The Write Disable instruction (Figure 10) resets the Write Enable Latch (WEL) bit in the Status Register to a 0. The Write Disable instruction is entered by driving /CS low, shifting the instruction code "04h" into the DI pin and then driving /CS high. Note that the WEL bit is automatically reset after Power-up and upon completion of the Page Program, Quad Page Program, Block Erase, Reset and Bad Block Management instructions.

Figure 10. Write Disable Instruction

![figure](W25M02GV_RevF_artifacts/p33_pic3.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p34_pic1.png)

Logo

## 8.2.8 Bad Block Management (A1h)

Due to large NAND memory density size and the technology limitation, NAND memory devices are allowed to be shipped to the end customers with certain amount of 'Bad Blocks' found in the factory testing. Up to 2% of the memory blocks can be marked as 'Bad Blocks' upon shipment, which is a maximum of 20 blocks for each of the stacked W25N01GV die. In order to identify these bad blocks, it is recommended to scan the entire memory array for bad block markers set in the factory. A 'Bad Block Marker' is a non-FFh data byte stored at Byte 0 of Page 0 for each bad block. An additional marker is also stored in the first byte of the 64-Byte spare area.

W25M02GV offers a convenient method to manage the bad blocks typically found in NAND flash memory after extensive use. The 'Bad Block Management' command is initiated by shifting the instruction code 'A1h' into the DI pin and followed by the 16-bit 'Logical Block Address' and 16-bit 'Physical Block Address' as illustrated in Figure 11. A Write Enable instruction must be executed before the device will accept the Bad Block Management Instructions (Status Register bit WEL= 1). The logical block address is the address for the 'bad' block that will be replaced by the 'good' block indicated by the physical block address.

Once a Bad Block Management command is successfully executed, the specified LBA-PBA link will be added to the internal Look Up Table (LUT). Up to 20 links can be established in the non-volatile LUT. If all 20 links have been written, the LUT-F bit in the Status Register will become a 1, and no more LBA-PBA links can be established. Therefore, prior to issuing the Bad Block Management command, the LUT-F bit value can be checked or a 'Read BBM Look Up Table' command can be issued to confirm if spare links are still available in the LUT.

To guarantee a continuous read operation on the first 1,000 blocks, the manufacturer may have used some of the BBM LUT entrees. It is advisable for the user to scan all blocks and keep a table of all manufacturer bad blocks prior to first erase/program operation.

Registering the same address in multiple PBAs is prohibited. It may cause unexpected behavior.

Figure 11. Bad Block Management Instruction

![figure](W25M02GV_RevF_artifacts/p34_pic2.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p35_pic1.png)

Logo

## 8.2.9 Read BBM Look Up Table (A5h)

The internal Look Up Table (LUT) consists of 20 Logical-Physical memory block links (from LBA0/PBA0 to LBA19/PBA19). The 'Read BBM Look Up Table' command can be used to check the existing address links stored inside the LUT.

The 'Read BBM Look Up Table' command is initiated by shifting the instruction code 'A5h' into the DI pin and followed by 8-bit dummy clocks, at the falling edge of the 16 th clocks, the device will start to output the 16-bit 'Logical Block Address' and the 16-bit 'Physical Block Address' as illustrated in Figure 12. All block address links will be output sequentially starting from the first link (LBA0 &amp; PBA0) in the LUT. If there are available links that are unused, the output will contain all '00h' data.

The MSB bits LBA[15:14] of each link are used to indicate the status of the link.

|   LBA[15] (Enable) |   LBA[14] (Invalid) | Descriptions                                         |
|--------------------|---------------------|------------------------------------------------------|
|                  0 |                   0 | This link is available to use.                       |
|                  1 |                   0 | This link is enabled and it is a valid link.         |
|                  1 |                   1 | This link was enabled, but it is not valid any more. |
|                  0 |                   1 | Not applicable.                                      |

Figure 12. Read BBM Look Up Table Instruction

![figure](W25M02GV_RevF_artifacts/p35_pic2.png)

Engineering drawing

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p36_pic1.png)

Logo

## 8.2.10 Last ECC Failure Page Address (A9h)

To better manage the data integrity, W25M02GV implements internal ECC correction for the entire memory array. When the ECC-E bit in the Status/Configuration Register is set to 1 (also power up default), the internal ECC algorithm is enabled for all Program and Read operations. During a "Program Execute" command for a specific page, the ECC algorithm will calculate the ECC information based on the data inside the 2K-Byte data buffer and write the ECC data into the extra 64-Byte ECC area in the same physical memory page.

During the Read operations, ECC information will be used to verify the data read out from the physical memory array and possible corrections can be made to limited amount of data bits that contain errors. The ECC Status Bits (ECC-1 &amp; ECC-0) will also be set indicating the result of ECC calculation.

For the "Continuous Read Mode (BUF=0)" operation, multiple pages of main array data can be read out continuously by issuing a single read command. Upon finishing the read operation, the ECC status bits should be check to verify if there's any ECC correction or un-correctable errors existed in the read out data. If ECC-1 &amp; ECC-0 equal to (1, 0) or (1, 1), the previous read out data contain one or more pages that contain ECC un-correctable errors. The failure page address (or the last page address if it's multiple pages) can be obtained by issuing the "Last ECC failure Page Address" command as illustrated in Figure 13. The 16-bit Page Address that contains un-correctable ECC errors will be presented on the DO pin following the instruction code "A9h" and 8-bit dummy clocks on the DI pin.

Figure 13. Last ECC Failure Page Address Instruction

![figure](W25M02GV_RevF_artifacts/p36_pic2.png)

Other

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p37_pic1.png)

Logo

## 8.2.11 128KB Block Erase (D8h)

The 128KB Block Erase instruction sets all memory within a specified block (64-Pages, 128K-Bytes) to the erased state of all 1s (FFh). A Write Enable instruction must be executed before the device will accept the Block Erase Instruction (Status Register bit WEL. must equal 1). The instruction is initiated by driving the /CS pin low and shifting the instruction code 'D8h' followed by 8-bit dummy clocks and the 16-bit page address. The Block Erase instruction sequence is shown in Figure 14.

The /CS pin must be driven high after the eighth bit of the last byte has been latched. If this is not done the Block Erase instruction will not be executed. After /CS is driven high, the self-timed Block Erase instruction will commence for a time duration of tBE (See AC Characteristics). While the Block Erase cycle is in progress, the Read Status Register instruction may still be accessed for checking the status of the BUSY bit. The BUSY bit is a 1 during the Block Erase cycle and becomes a 0 when the cycle is finished and the device is ready to accept other instructions again. After the Block Erase cycle has finished the Write Enable Latch (WEL) bit in the Status Register is cleared to 0. The Block Erase instruction will not be executed if the addressed block is protected by the Block Protect (TB, BP2, BP1, and BPO) bits.

Figure 14. 128KB Block Erase Instruction

![figure](W25M02GV_RevF_artifacts/p37_pic2.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p38_pic1.png)

Logo

## 8.2.12 Load Program Data (02h) / Random Load Program Data (84h)

The Program operation allows from one byte to 2,112 bytes (a page) of data to be programmed at previously erased (FFh) memory locations. A Program operation involves two steps: 1. Load the program data into the Data Buffer. 2. Issue 'Program Execute' command to transfer the data from Data Buffer to the specified memory page.

A Write Enable instruction must be executed before the device will accept the Load Program Data Instructions (Status Register bit WEL= 1). The 'Load Program Data' or 'Random Load Program Data' instruction is initiated by driving the /CS pin low then shifting the instruction code '02h' or '84h' followed by a 16-bit column address (only CA[11:0] is effective) and at least one byte of data into the DI pin. The /CS pin must be held low for the entire length of the instruction while data is being sent to the device. If the number of data bytes sent to the device exceeds the number of data bytes in the Data Buffer, the extra data will be ignored by the device. The Load Program Data instruction sequence is shown in Figure 15.

Both 'Load Program Data' and 'Random Load Program Data' instructions share the same command sequence. The difference is that 'Load Program Data' instruction will reset the unused the data bytes in the Data Buffer to FFh value, while 'Random Load Program Data' instruction will only update the data bytes that are specified by the command input sequence, the rest of the Data Buffer will remain unchanged.

If internal ECC algorithm is enabled, all 2,112 bytes of data will be accepted, but the bytes designated for ECC parity bits in the extra 64 bytes section will be overwritten by the ECC calculation. If the ECC-E bit is set to a 0 to disable the internal ECC, the extra 64 bytes section can be used for external ECC purpose or other usage.

Figure 15. Load / Random Load Program Data Instruction

![figure](W25M02GV_RevF_artifacts/p38_pic2.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p39_pic1.png)

Logo

## 8.2.13 Quad Load Program Data (32h) / Quad Random Load Program Data (34h)

The 'Quad Load Program Data' and 'Quad Random Load Program Data' instructions are identical to the 'Load Program Data' and 'Random Load Program Data' in terms of operation sequence and functionality. The only difference is that 'Quad Load' instructions will input the data bytes from all four IO pins instead of the single DI pin. This method will significantly shorten the data input time when a large amount of data needs to be loaded into the Data Buffer. The instruction sequence is illustrated in Figure 16.

Both 'Quad Load Program Data' and 'Quad Random Load Program Data' instructions share the same command sequence. The difference is that 'Quad Load Program Data' instruction will reset the unused the data bytes in the Data Buffer to FFh value, while 'Quad Random Load Program Data' instruction will only update the data bytes that are specified by the command input sequence, the rest of the Data Buffer will remain unchanged.

When WP-E bit in the Status Register is set to a 1, all Quad SPI instructions are disabled.

Figure 16. Quad Load / Quad Random Load Program Data Instruction

![figure](W25M02GV_RevF_artifacts/p39_pic2.png)

Bar chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p40_pic1.png)

Logo

## 8.2.14 Program Execute (10h)

The Program Execute instruction is the second step of the Program operation. After the program data are loaded into the 2,112-Byte Data Buffer (or 2,048 bytes when ECC is enabled), the Program Execute instruction will program the Data Buffer content into the physical memory page that is specified in the instruction. The instruction is initiated by driving the /CS pin low then shifting the instruction code '10h' followed by 8-bit dummy clocks and the 16-bit Page Address into the DI pin as shown in Figure 17.

After /CS is driven high to complete the instruction cycle, the self-timed Program Execute instruction will commence for a time duration of tpp (See AC Characteristics). While the Program Execute cycle is in progress, the Read Status Register instruction may still be used for checking the status of the BUSY bit. The BUSY bit is a 1 during the Program Execute cycle and becomes a 0 when the cycle is finished and the device is ready to accept other instructions again. After the Program Execute cycle has finished, the Write Enable Latch (WEL) bit in the Status Register is cleared to 0. The Program Execute instruction will not be executed if the addressed page is protected by the Block Protect (TB, BP2, BP1, and BP0) bits. Only 4 partial page program times are allowed on every single page.

The pages within the block have to be programmed sequentially from the lower order page address to the higher order page address within the block. Programming pages out of sequence is prohibited.

Figure 17. Program Execute Instruction

![figure](W25M02GV_RevF_artifacts/p40_pic2.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p41_pic1.png)

Logo

## 8.2.15 Page Data Read (13h)

The Page Data Read instruction will transfer the data of the specified memory page into the 2,112-Byte Data Buffer. The instruction is initiated by driving the /CS pin low then shifting the instruction code '13h' followed by 8-bit dummy clocks and the 16-bit Page Address into the DI pin as shown in Figure 18.

After /CS is driven high to complete the instruction cycle, the self-timed Read Page Data instruction will commence for a time duration of tRD (See AC Characteristics). While the Read Page Data cycle is in progress, the Read Status Register instruction may still be used for checking the status of the BUSY bit. The BUSY bit is a 1 during the Read Page Data cycle and becomes a 0 when the cycle is finished and the device is ready to accept other instructions again.

After the 2,112 bytes of page data are loaded into the Data Buffer, several Read instructions can be issued to access the Data Buffer and read out the data. Depending on the BUF bit setting in the Status Register, either 'Buffer Read Mode' or 'Continuous Read Mode' may be used to accomplish the read operations.

Figure 18. Page Data Read Instruction

![figure](W25M02GV_RevF_artifacts/p41_pic2.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p42_pic1.png)

Logo

## 8.2.16 Read Data (03h)

The Read Data instruction allows one or more data bytes to be sequentially read from the Data Buffer after executing the Read Page Data instruction. The Read Data instruction is initiated by driving the /CS pin low and then shifting the instruction code '03h' followed by the 16-bit Column Address and 8-bit dummy clocks or a 24-bit dummy clocks into the DI pin. After the address is received, the data byte of the addressed Data Buffer location will be shifted out on the DO pin at the falling edge of CLK with most significant bit (MSB) first. The address is automatically incremented to the next higher address after each byte of data is shifted out allowing for a continuous stream of data. The instruction is completed by driving /CS high.

The Read Data instruction sequence is shown in Figure 19a &amp; 19b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

Figure 19a. Read Data Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p42_pic2.png)

Electrical diagram

Figure 19b. Read Data Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p42_pic3.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p43_pic1.png)

Logo

## 8.2.17 Fast Read (0Bh)

The Fast Read instruction allows one or more data bytes to be sequentially read from the Data Buffer after executing the Read Page Data instruction. The Fast Read instruction is initiated by driving the /CS pin low and then shifting the instruction code '0Bh' followed by the 16-bit Column Address and 8-bit dummy clocks or a 32-bit dummy clocks into the DI pin. After the address is received, the data byte of the addressed Data Buffer location will be shifted out on the DO pin at the falling edge of CLK with most significant bit (MSB) first. The address is automatically incremented to the next higher address after each byte of data is shifted out allowing for a continuous stream of data. The instruction is completed by driving /CS high.

The Fast Read instruction sequence is shown in Figure 20a &amp; 20b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

Figure 20a. Fast Read Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p43_pic2.png)

Electrical diagram

Figure 20b. Fast Read Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p43_pic3.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p44_pic1.png)

Logo

## 8.2.18 Fast Read with 4-Byte Address (0Ch)

The Fast Read instruction allows one or more data bytes to be sequentially read from the Data Buffer after executing the Read Page Data instruction. The Fast Read instruction is initiated by driving the /CS pin low and then shifting the instruction code '0Ch' followed by the 16-bit Column Address and 24-bit dummy clocks (when BUF=1) or a 40-bit dummy clocks (when BUF=0) into the DI pin. After the address is received, the data byte of the addressed Data Buffer location will be shifted out on the DO pin at the falling edge of CLK with most significant bit (MSB) first. The address is automatically incremented to the next higher address after each byte of data is shifted out allowing for a continuous stream of data. The instruction is completed by driving /CS high.

The Fast Read instruction sequence is shown in Figure 21a &amp; 21b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

Figure 21a. Fast Read with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p44_pic2.png)

Other

Figure 21b. Fast Read with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p44_pic3.png)

Other

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p45_pic1.png)

Logo

## 8.2.19 Fast Read Dual Output (3Bh)

The Fast Read Dual Output (3Bh) instruction is similar to the standard Fast Read (0Bh) instruction except that data is output on two pins; IO 0 and IO 1. This allows data to be transferred at twice the rate of standard SPI devices.

The Fast Read Dual Output instruction sequence is shown in Figure 22a &amp; 22b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

Figure 22a. Fast Read Dual Output Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p45_pic2.png)

Electrical diagram

Figure 22b. Fast Read Dual Output Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p45_pic3.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p46_pic1.png)

Logo

## 8.2.20 Fast Read Dual Output with 4-Byte Address (3Ch)

The Fast Read Dual Output (3Ch) instruction is similar to the standard Fast Read (0Bh) instruction except that data is output on two pins; $IO_{0}$ and $IO_{1}$ . This allows data to be transferred at twice the rate of standard SPI devices.

The Fast Read Dual Output instruction sequence is shown in Figure 23a &amp; 23b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

Figure 23a. Fast Read Dual Output with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p46_pic2.png)

Bar chart

Figure 23b. Fast Read Dual Output with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p46_pic3.png)

Bar chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p47_pic1.png)

Logo

## 8.2.21 Fast Read Quad Output (6Bh)

The Fast Read Quad Output (6Bh) instruction is similar to the Fast Read Dual Output (3Bh) instruction except that data is output on four pins, IO 3, IO 1, IO 2, and IO 3. The Fast Read Quad Output Instruction allows data to be transferred at four times the rate of standard SPI devices.

The Fast Read Quad Output instruction sequence is shown in Figure 24a &amp; 24b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SopiFlash NOR flash memory command sequence.

## When WP-E bit in the Status Register is set to a 1, this instruction is disabled.

Figure 24a. Fast Read Quad Output Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p47_pic2.png)

Bar chart

Figure 24b. Fast Read Quad Output Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p47_pic3.png)

Bar chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p48_pic1.png)

Logo

## 8.2.22 Fast Read Quad Output with 4-Byte Address (6Ch)

The Fast Read Quad Output (6Ch) instruction is similar to the Fast Read Dual Output (3Bh) instruction except that data is output on four pins, $IO_{3}$ , $IO_{1}$ , $IO_{2}$ , and $IO_{3}$ . The Fast Read Quad Output Instruction allows data to be transferred at four times the rate of standard SPI devices.

The Fast Read Quad Output instruction sequence is shown in Figure 25a &amp; 25b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

When WP-E bit in the Status Register is set to a 1, this instruction is disabled.

Figure 25a. Fast Read Quad Output with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p48_pic2.png)

Electrical diagram

Figure 25b. Fast Read Quad Output with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p48_pic3.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p49_pic1.png)

Logo

## 8.2.23 Fast Read Dual I/O (BBh)

The Fast Read Dual I/O (BBh) instruction allows for improved random access while maintaining two IO pins, IO 0 and IO 1. It is similar to the Fast Read Dual Output (3Bh) instruction but with the capability to input the Column Address or the dummy clocks two bits per clock. This reduced instruction overhead may allow for code execution (XIP) directly from the Dual SPI in some applications.

The Fast Read Quad Output instruction sequence is shown in Figure 26a &amp; 26b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

Figure 26a. Fast Read Dual I/O Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p49_pic2.png)

Electrical diagram

Figure 26b. Fast Read Dual I/O Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p49_pic3.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p50_pic1.png)

Logo

## 8.2.24 Fast Read Dual I/O with 4-Byte Address (BCh)

The Fast Read Dual I/O (BCh) instruction allows for improved random access while maintaining two IO pins, IO 0 and IO 1. It is similar to the Fast Read Dual Output (3Bh) instruction but with the capability to input the Column Address or the dummy clocks two bits per clock. This reduced instruction overhead may allow for code execution (XIP) directly from the Dual SPI in some applications.

The Fast Read Quad Output instruction sequence is shown in Figure 27a &amp; 27b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

Figure 27a. Fast Read Dual I/O with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p50_pic2.png)

Electrical diagram

Figure 27b. Fast Read Dual I/O with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p50_pic3.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p51_pic1.png)

Logo

## 8.2.25 Fast Read Quad I/O (EBh)

The Fast Read Quad I/O (EBh) instruction is similar to the Fast Read Dual I/O (BBh) instruction except that address and data bits are input and output through four pins IO 0, IO 1, IO 2 and IO 3 prior to the data output. The Quad I/O dramatically reduces instruction overhead allowing faster random access for code execution (XIP) directly from the Quad SPI.

The Fast Read Quad Output instruction sequence is shown in Figure 28a &amp; 28b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

When WP-E bit in the Status Register is set to a 1, this instruction is disabled.

Figure 28a. Fast Read Quad I/O Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p51_pic2.png)

Other

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p52_pic1.png)

Logo

Figure 28b. Fast Read Quad I/O Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p52_pic2.png)

Other

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p53_pic1.png)

Logo

## 8.2.26 Fast Read Quad I/O with 4-Byte Address (ECh)

The Fast Read Quad I/O (ECh) instruction is similar to the Fast Read Dual I/O (BBh) instruction except that address and data bits are input and output through four pins IO 0, IO 1, IO 2 and IO 3 prior to the data output. The Quad I/O dramatically reduces instruction overhead allowing faster random access for code execution (XIP) directly from the Quad SPI.

The Fast Read Quad Output instruction sequence is shown in Figure 29a &amp; 29b. When BUF=1, the device is in the Buffer Read Mode. The data output sequence will start from the Data Buffer location specified by the 16-bit Column Address and continue to the end of the Data Buffer. Once the last byte of data is output, the output pin will become Hi-Z state. When BUF=0, the device is in the Continuous Read Mode, the data output sequence will start from the first byte of the Data Buffer and increment to the next higher address. When the end of the Data Buffer is reached, the data of the first byte of next memory page will be following and continues through the entire memory array. This allows using a single Read instruction to read out the entire memory array and is also compatible to Winbond's SpiFlash NOR flash memory command sequence.

When WP-E bit in the Status Register is set to a 1, this instruction is disabled.

Figure 29a. Fast Read Quad I/O with 4-Byte Address Instruction (Buffer Read Mode, BUF=1)

![figure](W25M02GV_RevF_artifacts/p53_pic2.png)

Bar chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p54_pic1.png)

Bar chart

Figure 29b. Fast Read Quad I/O with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)

![figure](W25M02GV_RevF_artifacts/p54_pic2.png)

Other

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p55_pic1.png)

Logo

## 8.2.27 Accessing Unique ID / Parameter / OTP Pages (OTP-E=1)

In addition to the main memory array, each of the stacked W25N01GV die is also equipped with one Unique ID Page, one Parameter Page, and ten OTP Pages.

| Page Address   | Page Name       | Descriptions                  | Data Length   |
|----------------|-----------------|-------------------------------|---------------|
| 00h            | Unique ID Page  | Factory programmed, Read Only | 32-Byte x 16  |
| 01h            | Parameter Page  | Factory programmed, Read Only | 256-Byte x 3  |
| 02h            | OTP Page [0]    | Program Only, OTP lockable    | 2,112-Byte    |
| ...            | OTP Pages [1:8] | Program Only, OTP lockable    | 2,112-Byte    |
| 0Bh            | OTP Page [9]    | Program Only, OTP lockable    | 2,112-Byte    |

To access these additional data pages, the OTP-E bit in Status Register-2 must be set to "1" first. Then, Read operations can be performed on Unique ID and Parameter Pages. Read and Program operations can be performed on the OTP pages if it's not already locked. To return to the main memory array operation, OTP-E bit needs to be to set to 0.

## Read Operations

A "Page Data Read" command must be issued followed by a specific page address shown in the table above to load the page data into the main Data Buffer. After the device finishes the data loading (BUSY=0), all Read commands may be used to read the Data Buffer starting from any specified Column Address. Please note all Read commands must now follow the "Buffer Read Mode" command structure (CA[15:0], number of dummy clocks) regardless the previous BUF bit setting. ECC can also be enabled for the OTP page read operations to ensure the data integrity.

## Program and OTP Lock Operations

OTP pages provide the additional space (2K-Byte x 10) to store important data or security information that can be locked to prevent further modification in the field. These OTP pages are in an erased state set in the factory, and can only be programmed (change data from "1" to "0") until being locked by OTP-L bit in the Configuration/Status Register-2. OTP-E must be first set to "1" to enable the access to these OTP pages, then the program data must be loaded into the main Data Buffer using any "Program Data Load" commands. The "Program Execute" command followed by a specific OTP Page Address is used to initiate the data transfer from the Data Buffer to the OTP page. When ECC is enabled, ECC calculation will be performed during "Program Execute", and the ECC information will be stored into the 64-Byte spare area.

Once the OTP pages are correctly programmed, OTP-L bit can be used to permanently lock these pages so that no further modification is possible. While still in the "OTP Access Mode" (OTP-E=1), user needs to set OTP-L bit in the Configuration/Status Register-2 to "1", and issue a "Program Execute" command(Page address is "don't care"). After the device finishes the OTP lock setting (BUSY=0), the user can set OTP-E to "0" to return to the main memory array operation.

## SR1-L OTP Lock Operation

The Protection/Status Register-1 contains protection bits that can be set to protect either a portion or the entire memory array from being Programmed/Erased or set the device to either Software Write Protection (WP-E=0) or Hardware Write Protection (WP-E=1). Once the BP[3:0], TB, WP-E bits are set correctly, SRP1 and SRP0 should also be set to "1"s as well to allow SR1-L bit being set to "1" to permanently lock the protection settings in the Status Register-1 (SR1). Similar to the OTP-L setting procedure above, in order to set SR1-L lock bit, the device must enter the "OTP Access Mode" (OTP-E=1) first, and SR1-L bit should be set to "1" prior to the "Program Execute" command(Page address is "don't care"). Once SR1-L is set to "1" (BUSY=0), the user can set OTP-E to "0" to return to the main memory array operation.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p56_pic1.png)

Logo

## 8.2.28 Parameter Page Data Definitions

The Parameter Page contains 3 identical copies of the 256-Byte Parameter Data. The table below lists all the key data byte locations. All other unspecified byte locations have 00h data as default.

| Byte Number   | Descriptions                                   | Values                                                                                        |
|---------------|------------------------------------------------|-----------------------------------------------------------------------------------------------|
| 0~3           | Parameter page signature                       | 4Fh, 4Eh, 46h, 49h                                                                            |
| 4~5           | Revision number                                | 00h, 00h                                                                                      |
| 6~7           | Feature supported                              | 00h, 00h                                                                                      |
| 8~9           | Optional command supported                     | 02h, 00h                                                                                      |
| 10~31         | Reserved                                       | All 00h                                                                                       |
| 32~43         | Device manufacturer                            | 57h, 49h, 4Eh, 42h, 4Fh, 44h, 20h, 20h, 20h, 20h                                              |
| 44~63         | Device model                                   | 57h, 32h, 35h, 4Dh, 30h, 32h, 47h, 56h, 20h, 20h, 20h, 20h, 20h, 20h, 20h, 20h, 20h, 20h, 20h |
| 64            | JEDC manufacturer ID                           | EFh                                                                                           |
| 65~66         | Date code                                      | 00h, 00h                                                                                      |
| 67~79         | Reserved                                       | All 00h                                                                                       |
| 80~83         | Number of data bytes per page                  | 00h, 08h, 00h, 00h                                                                            |
| 84~85         | Number of spare bytes per page                 | 40h, 00h                                                                                      |
| 86~91         | Reserved                                       | All 00h                                                                                       |
| 92~95         | Number of pages per block                      | 40h, 00h, 00h, 00h                                                                            |
| 96~99         | Number of blocks per logical unit              | 00h, 04h, 00h, 00h                                                                            |
| 100           | Number of logical units                        | 01h                                                                                           |
| 101           | Number of address bytes                        | 00h                                                                                           |
| 102           | Number of bits per cell                        | 01h                                                                                           |
| 103~104       | Bad blocks maximum per unit                    | 14h, 00h                                                                                      |
| 105~106       | Block endurance                                | 01h, 05h                                                                                      |
| 107           | Guaranteed valid blocks at beginning of target | 01h                                                                                           |
| 108~109       | Block endurance for guaranteed valid blocks    | 00h, 00h                                                                                      |
| 110           | Number of programs per page                    | 04h                                                                                           |
| 111           | Reserved                                       | 00h                                                                                           |
| 112           | Number of ECC bits                             | 00h                                                                                           |
| 113           | Number of plane address bits                   | 00h                                                                                           |
| 114           | Multi-plane operation attributes               | 00h                                                                                           |
| 115~127       | Reserved                                       | All 00h                                                                                       |
| 128           | I/O pin capacitance, maximum                   | 08h                                                                                           |
| 129~132       | Reserved                                       | All 00h                                                                                       |
| 133~134       | Maximum page program time (us)                 | BCh, 02h                                                                                      |
| 135~136       | Maximum block erase time (us)                  | 10h, 27h                                                                                      |
| 137~138       | Maximum page read time (us)                    | 32h, 00h                                                                                      |
| 139~163       | Reserved                                       | All 00h                                                                                       |
| 164~165       | Vendor specific revision number                | 00h, 00h                                                                                      |
| 166~253       | Vendor specific                                | All 00h                                                                                       |
| 254~255       | Integrity CRC                                  | Set at test                                                                                   |
| 256~511       | Value of bytes 0~255                           |                                                                                               |
| 512~767       | Value of bytes 0~255                           |                                                                                               |
| 768+          | Reserved                                       |                                                                                               |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p57_pic1.png)

Logo

## 9. ELECTRICAL CHARACTERISTICS(1)

## 9.1 Absolute Maximum Ratings(2)

| PARAMETERS                      | SYMBOL   | CONDITIONS                         | RANGE             | UNIT   |
|---------------------------------|----------|------------------------------------|-------------------|--------|
| Supply Voltage                  | VCC      |                                    | -0.6 to +4.6      | V      |
| Voltage Applied to Any Pin      | VIO      | Relative to Ground                 | -0.6 to +4.6      | V      |
| Transient Voltage on any Pin    | VIOT     | <20nS Transient Relative to Ground | -2.0V to VCC+2.0V | V      |
| Short Circuit Output Crent, IOs |          |                                    | 5                 | mA     |
| Storage Temperature             | TSTG     |                                    | -65 to +150       | °C     |
| Lead Temperature                | TLEAD    |                                    | See Note (3)      | °C     |
| Electrostatic Discharge Voltage | VESD     | Human Body Model(4)                | -2000 to +2000    | V      |

## Notes:

1. This device has been designed and tested for the specified operation ranges. Proper operation outside of these levels is not guaranteed. Exposure to absolute maximum ratings may affect device reliability. Exposure beyond absolute maximum ratings may cause permanent damage.
2. Compliant with JEDEC Standard J-STD-20C for small body Sn-Pb or Pb-free (Green) assembly and the European directive on restrictions on hazardous substances (RoHS) 2002/95/EU.
3. JEDEC Std JESD22-A114 (C1=100pF, R1=1500 ohms, R2=500 ohms).

## 9.2 Operating Ranges

| PARAMETER                      | SYMBOL   | CONDITIONS   |   SPEC - MIN |   SPEC - MAX | UNIT   |
|--------------------------------|----------|--------------|--------------|--------------|--------|
| Supply Voltage                 | VCC      |              |          2.7 |          3.6 | V      |
| Ambient Temperature, Operating | TA       | Industrial   |          -40 |          +85 | °C     |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p58_pic1.png)

Logo

## 9.3 Power-up Power-down Timing Requirements

| PARAMETER                           | SYMBOL      |   SPEC - MIN |   SPEC - MAX | UNIT   |
|-------------------------------------|-------------|--------------|--------------|--------|
| VCC (min) to /CS Low                | tVSL(1)     |            1 |              | ms     |
| Time Delay Before Write Instruction | tPUW(1)     |            5 |              | ms     |
| Write Inhibit Threshold Voltage     | VW&#124;(1) |          1.0 |          2.0 | V      |

## Note:

1. These parameters are characterized by:

Figure 30a. Power-up Timing and Voltage Levels

![figure](W25M02GV_RevF_artifacts/p58_pic2.png)

Line chart

Figure 30b. Power-up, Power-Down Requirement

![figure](W25M02GV_RevF_artifacts/p58_pic3.png)

Line chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p59_pic1.png)

Logo

## 9.4 DC Electrical Characteristics

| PARAMETER                     | SYMBOL   | CONDITIONS                      | SPEC - MIN   |   SPEC - TYP | SPEC - MAX   | UNIT   |
|-------------------------------|----------|---------------------------------|--------------|--------------|--------------|--------|
| Input Capacitance             | CIN(1)   | VIN = 0V(1)                     |              |              | 12           | pF     |
| Output Capacitance            | Cout(1)  | VOUT = 0V(1)                    |              |              | 16           | pF     |
| Input Leakage                 | ILI      |                                 |              |              | ±4           | μA     |
| I/O Leakage                   | ILO      |                                 |              |              | ±4           | μA     |
| Standby Current               | ICC1     | /CS = VCC, VIN = GND or VCC     |              |           20 | 100          | μA     |
| Read Current                  | ICC2     | C = 0.1 VCC / 0.9 VCC DO = Open |              |           25 | 35           | mA     |
| Current Page Program          | ICC3     | /CS = VCC                       |              |           25 | 35           | mA     |
| Current Block Erase           | ICC4     | /CS = VCC                       |              |           25 | 35           | mA     |
| Current Concurrent Operations | ICC5     | /CS = VCC                       |              |              | 70           | mA     |
| Input Low Voltage             | VIL      |                                 |              |              | VCC x 0.3    | V      |
| Input High Voltage            | VIH      |                                 | VCC x 0.7    |              |              | V      |
| Output Low Voltage            | VOL      | IoL = 2.1mA                     |              |              | 0.4          | V      |
| Output High Voltage           | VOH      | IoH = -400 μA                   | 2.4          |              |              | V      |

## Notes:

1. Tested on sample basis and specified through design and characterization data. TA = 25° C, VCC = 3.0V.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p60_pic1.png)

Logo

## 9.5 AC Measurement Conditions

| PARAMETER                        | SYMBOL   | SPEC - MIN         | SPEC - MAX   | UNIT   |
|----------------------------------|----------|--------------------|--------------|--------|
| Load Capacitance                 | CL       |                    | 30           | pF     |
| Input Rise and Fall Times        | Tr, TF   |                    | 5            | ns     |
| Input Pulse Voltages             | VIN      | 0.1 VCC to 0.9 VCC | V            |        |
| Input Timing Reference Voltages  | IN       | 0.3 VCC to 0.7 VCC | V            |        |
| Output Timing Reference Voltages | OUT      | 0.5 VCC            | V            |        |

Figure 31. AC Measurement I/O Waveform

![figure](W25M02GV_RevF_artifacts/p60_pic2.png)

Other

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p61_pic1.png)

Logo

## 9.6 AC Electrical Characteristics(3)

| DESCRIPTION                                                                             | SYMBOL          | ALT   | SPEC - MIN   | SPEC - TYP   |   SPEC - MAX | UNIT   |
|-----------------------------------------------------------------------------------------|-----------------|-------|--------------|--------------|--------------|--------|
| Clock frequency for all instructions                                                    | F R             | f C1  | D.C.         |              |          104 | MHz    |
| Clock High, Low Time for all instructions                                               | t CLH, t CLL(1) |       | 4            |              |              | ns     |
| Clock Rise Time peak to peak                                                            | t CLCH(2)       |       | 0.1          |              |              | V/ns   |
| Clock Fall Time peak to peak                                                            | t CHCL(2)       |       | 0.1          |              |              | V/ns   |
| /CS Active Setup Time relative to CLK                                                   | t SLCH          | t CSS | 5            |              |              | ns     |
| /CS Not Active Hold Time relative to CLK                                                | t CHSL          |       | 5            |              |              | ns     |
| Data In Setup Time                                                                      | t DVCH          | t DSU | 2            |              |              | ns     |
| Data In Hold Time                                                                       | t CHDX          | t DH  | 3            |              |              | ns     |
| /CS Active Hold Time relative to CLK                                                    | t CHSH          |       | 3            |              |              | ns     |
| /CS Not Active Setup Time relative to CLK                                               | t SHCH          |       | 3            |              |              | ns     |
| /CS Deselect Time (for Array Read → Array Read)                                         | t SHSL1         | t CSH | 10           |              |              | ns     |
| /CS Deselect Time (for Erase, Program or Read Status Registers → Read Status Registers) | t SHSL2         | t CSH | 50           |              |              | ns     |
| Output Disable Time                                                                     | t SHQZ(2)       | t DIS |              |              |            7 | ns     |
| Clock Low to Output Valid                                                               | t CLQV          | t V   |              |              |            7 | ns     |
| Output Hold Time                                                                        | t CLQX          | t HO  | 2            |              |              | ns     |
| /HOLD Active Setup Time relative to CLK                                                 | t HLCH          |       | 5            |              |              | ns     |
| /HOLD Active Hold Time relative to CLK                                                  | t CHHH          |       | 5            |              |              | ns     |

Continued – next page

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p62_pic1.png)

Logo

## AC Electrical Characteristics (cont'd)

| DESCRIPTION                                                                                    | SYMBOL   | ALT   |   SPEC - MIN |   SPEC - TYP | SPEC - MAX   | UNIT   |
|------------------------------------------------------------------------------------------------|----------|-------|--------------|--------------|--------------|--------|
| /HOLD Not Active Setup Time relative to CLK                                                    | tHHCH    |       |            5 |              |              | ns     |
| /HOLD Not Active Hold Time relative to CLK                                                     | tCHHL    |       |            5 |              |              | ns     |
| /HOLD to Output Low-Z                                                                          | tHHQX(2) | tLZ   |              |              | 7            | ns     |
| /HOLD to Output High-Z                                                                         | tHLQZ(2) | tHZ   |              |              | 12           | ns     |
| Write Protect Setup Time Before /CS Low                                                        | tWHSL    |       |           20 |              |              | ns     |
| Write Protect Hold Time After /CS High                                                         | tSHWL    |       |          100 |              |              | ns     |
| Status Register Write Time                                                                     | tW       |       |              |              | 50           | ns     |
| /CS High to next Instruction after Reset during Page Data Read / Program Execute / Block Erase | tRST(2)  |       |              |              | 5/10/500     | μs     |
| Read Page Data Time (ECC disabled)                                                             | tRD1     |       |              |              | 25           | μs     |
| Read Page Data Time (ECC enabled)                                                              | tRD2     |       |              |              | 60           | μs     |
| Page Program, OTP Lock, BBM Management Time                                                    | tPP      |       |              |          250 | 700          | us     |
| Block Erase Time                                                                               | tBE      |       |              |            2 | 10           | ms     |
| Number of partial page programs                                                                | NoP      |       |              |              | 4            | times  |

## Notes:

1. Clock high + Clock low must be less than or equal to 1/c.
2. Value guaranteed by design and/or characterization, not 100% tested in production.
3. Tested on sample basis and specified through design and characterization data. TA = 25° C, VCC = 3.0V.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p63_pic1.png)

Logo

## 9.7 Serial Output Timing

![figure](W25M02GV_RevF_artifacts/p63_pic2.png)

Electrical diagram

## 9.8 Serial Input Timing

![figure](W25M02GV_RevF_artifacts/p63_pic3.png)

Electrical diagram

## 9.9 /HOLD Timing

![figure](W25M02GV_RevF_artifacts/p63_pic4.png)

Electrical diagram

## 9.10 /WP Timing

![figure](W25M02GV_RevF_artifacts/p63_pic5.png)

Electrical diagram

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p64_pic1.png)

Logo

## 10. INVALID BLOCK MANAGEMENT

## 10.1 Invalid blocks

Each stacked W25N01GV die may have initial invalid blocks when it ships from factory. Also, additional invalid blocks may develop during the use of the device. Nvb represents the minimum number of valid blocks in the total number of available blocks (See Table 10.1). An invalid block is defined as blocks that contain one or more bad bits. Block 0, block address 00h is guaranteed to be a valid block at the time of shipment.

| Parameter          | Symbol   |   Min |   Max | Unit   |
|--------------------|----------|-------|-------|--------|
| Valid block number | Nvb      |  1004 |  1024 | blocks |

Table 10.1 Valid Block Number

## 10.2 Initial invalid blocks

Initial invalid blocks are defined as blocks that contain one or more invalid bits when shipped from factory.

Although the device contains initial invalid blocks, a valid block of the device is of the same quality and reliability as all valid blocks in the device with reference to AC and DC specifications. The W25N01GV has internal circuits to isolate each block from other blocks and therefore, the invalid blocks will not affect the performance of the entire device.

Before the device is shipped from the factory, it will be erased and invalid blocks are marked. All initial invalid blocks are marked with non-FFh at the 1st byte of main array and the 1st byte of spare area on the 1st page. The initial invalid block information cannot be recovered if inadvertently erased. Therefore, software should be created to initially check for invalid blocks by reading the marked locations before performing any program or erase operation, and create a table of initial invalid blocks as following flow chart.

Figure 32. Flow chart of create initial invalid block table

![figure](W25M02GV_RevF_artifacts/p64_pic2.png)

Flow chart

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p65_pic1.png)

Logo

## 11. PACKAGE SPECIFICATIONS

## 11.1 8-Pad WSON 8x6-mm (Package Code ZE)

![figure](W25M02GV_RevF_artifacts/p65_pic2.png)

Cad drawing

| Symbol   | Millimeters - Min   | Millimeters - Nom   | Millimeters - Max   | Inches - Min   | Inches - Nom   | Inches - Max   | Inches   |
|----------|---------------------|---------------------|---------------------|----------------|----------------|----------------|----------|
| A        | 0.70                | 0.75                | 0.80                | 0.028          | 0.030          | 0.031          |          |
| A1       | 0.00                | 0.02                | 0.05                | 0.000          | 0.001          | 0.002          |          |
| b        | 0.35                | 0.40                | 0.48                | 0.014          | 0.016          | 0.019          |          |
| C        | ---                 | 0.20 REF            | ---                 | ---            | 0.008 REF      | ---            |          |
| D        | 7.90                | 8.00                | 8.10                | 0.311          | 0.315          | 0.319          |          |
| D2       | 3.35                | 3.40                | 3.45                | 0.132          | 0.134          | 0.136          |          |
| E        | 5.90                | 6.00                | 6.10                | 0.232          | 0.236          | 0.240          |          |
| E2       | 4.25                | 4.30                | 4.35                | 0.167          | 0.169          | 0.171          |          |
| e        | ---                 | 1.27                | ---                 | ---            | 0.050          | ---            |          |
| L        | 0.45                | 0.50                | 0.55                | 0.018          | 0.020          | 0.022          |          |
| y        | 0.00                | ---                 | 0.050               | 0.000          | ---            | 0.002          |          |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p66_pic1.png)

Logo

## 11.2 16-Pin SOIC 300-mil (Package Code SF)

![figure](W25M02GV_RevF_artifacts/p66_pic2.png)

Cad drawing

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p67_pic1.png)

Logo

## 11.3 24-Ball TFBGA 8x6-mm (Package Code TB, 5x5-1 Ball Array)

![figure](W25M02GV_RevF_artifacts/p67_pic2.png)

Cad drawing

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p68_pic1.png)

Logo

## 11.4 24-Ball TFBGA 8x6-mm (Package Code TC, 6x4 Ball Array)

![figure](W25M02GV_RevF_artifacts/p68_pic2.png)

Cad drawing

| Symbol   | Millimeters - Min   | Millimeters - Nom   | Millimeters - Max   | Inches - Min   | Inches - Nom   | Inches - Max   |
|----------|---------------------|---------------------|---------------------|----------------|----------------|----------------|
| A        | ---                 | ---                 | 1.20                | ---            | ---            | 0.047          |
| A1       | 0.25                | 0.30                | 0.35                | 0.010          | 0.012          | 0.014          |
| b        | 0.35                | 0.40                | 0.45                | 0.014          | 0.016          | 0.018          |
| D        | 7.95                | 8.00                | 8.05                | 0.313          | 0.315          | 0.317          |
| D1       | 5.00 BSC            | 5.00 BSC            | 5.00 BSC            | 0.197 BSC      | 0.197 BSC      | 0.197 BSC      |
| E        | 5.95                | 6.00                | 6.05                | 0.234          | 0.236          | 0.238          |
| E1       | 3.00 BSC            | 3.00 BSC            | 3.00 BSC            | 0.118 BSC      | 0.118 BSC      | 0.118 BSC      |
| e        | 1.00 BSC            | 1.00 BSC            | 1.00 BSC            | 0.039 BSC      | 0.039 BSC      | 0.039 BSC      |

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p69_pic1.png)

Logo

## 12. ORDERING INFORMATION

![figure](W25M02GV_RevF_artifacts/p69_pic2.png)

Other

## Notes:

1. The "W" prefix is not included on the part marking.
2. Standard bulk shipments are in tray for WSON and TFBGA packages. For other packing options, please specify when placing orders.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p70_pic1.png)

Logo

## 12.1 Valid Part Numbers and Top Side Marking

The following table provides the valid part numbers for the W25M02GV SpiFlash Memory. Please contact Winbond for specific availability by density and package type. Winbond SpiFlash memories use a 12-digit Product Number for ordering. However, due to limited space, the Top Side Marking on all packages uses an abbreviated 11-digit number.

## Industrial Temperature:

| PACKAGE TYPE                      | DENSITY   | PRODUCT NUMBER   | TOP SIDE MARKING   |
|-----------------------------------|-----------|------------------|--------------------|
| SF                                | 2x1G-bit  | W25M02GVSEIG     | 25M02GVSEIG        |
| SOIC-16 300mil                    | 2x1G-bit  | W25M02GVSEIT     | 25M02GVSEIT        |
| ZE                                | 2x1G-bit  | W25M02GVZEIG     | 25M02GVZEIG        |
| WSON-8 8x6mm                      | 2x1G-bit  | W25M02GVZEIT     | 25M02GVZEIT        |
| TB                                | 2x1G-bit  | W25M02GVTBIG     | 25M02GVTBIG        |
| TFBGA-24 8x6mm (5x5-1 Ball Array) | 2x1G-bit  | W25M02GVTBIT     | 25M02GVTBIT        |
| TC                                | 2x1G-bit  | W25M02GVTCIG     | 25M02GVTCIG        |
| TFBGA-24 8x6mm (6x4 Ball Array)   | 2x1G-bit  | W25M02GVTCIT     | 25M02GVTCIT        |

## Note:

W25M02GVxxI: BUF=1 (Buffer Read Mode) is the default value for both stacked dies after power up. BUF bit can be written to 0 individually.

W25M02GVxxI: BUF=0 (Continuous Read Mode) is the default value for both stacked dies after power up. BUF bit can be written to 1 individually.

## W25M02GV

![figure](W25M02GV_RevF_artifacts/p71_pic1.png)

Logo

## 13. REVISION HISTORY

| VERSION   | DATE       | PAGE                                   | DESCRIPTION                                                                                                                                                                                                                                   |
|-----------|------------|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A         | 03/31/2015 |                                        | New Create Preliminary                                                                                                                                                                                                                        |
| B         | 07/01/2015 | 26. 27 36 56 60 62                     | Updated C2h / FFh command description Updated 02h / 84h command description Updated tVSL power up timing parameter Updated tRD2 in AC parameter table Updated WSON 8x6mm dimensions                                                           |
| C         | 11/28/2016 | 8, 64, 67, 68                          | Added SOIC-16 package, updated order information                                                                                                                                                                                              |
|           |            | 11, 38, 46,47 50~53 33 28 54 55 57 All | Updated Hold Pin description and Quad mode waveforms. Updated instruction description. Updated Device Reset Table. Updated OTP Lock description. Corrected a typo. Modified Power-up Timing and Voltage Levels. Removed Preliminary designer. |
| E         | 02/12/2018 | 15, 22, 32, 33 39 63 57                | Updated about Bad Block Management Added description for page program sequence Added Invalid Block Management Updated tVSL spec                                                                                                               |
| F         | 05/09/2018 | 6                                      | Added note 4. Endurance specification.                                                                                                                                                                                                        |

## Trademarks

Winbond and SpiFlash are trademarks of Winbond Electronics Corporation. All other marks are the property of their respective owner.

## Important Notice

Winbond products are not designed, intended, authorized or warranted for use as components in systems or equipment intended for surgical implantation, atomic energy control instruments, airplane or spaceship instruments, transportation instruments, traffic signal instruments, combustion control instruments, or for other applications intended to support or sustain life. Furthermore, Winbond products are not intended for applications wherein failure of Winbond products could result or lead to a situation wherein personal injury, death or severe property or environmental damage could occur. Winbond customers using or selling these products for use in such applications do so at their own risk and agree to fully indemnify Winbond for any damages resulting from such improper use or sales.

Information in this document is provided solely in connection with Winbond products. Winbond reserves the right to make changes, corrections, modifications or improvements to this document and the products and services described herein at any time, without notice.

\_\_\_

Please note that all data and specifications are subject to change without notice.

All the trademarks of products and companies mentioned in this datasheet belong to their respective owners.
---

## Source notes
- Source: `Winbond/W25M02GV_RevF.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `W25M02GV_RevF_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
Publication Release Date: May 09, 2018
 Featuring
~~~~

### Supplement page 3

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 5

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 7

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 8

~~~~text
Top View
~~~~

### Supplement page 9

~~~~text
Publication Release Date: May 09, 2018
Top View
NC5
~~~~

### Supplement page 11

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 13

~~~~text
Publication Release Date: May 09, 2018
Sector 0
Sector 1
Sector 2
Sector 3
Address 000h  -- 1FFh 200h  -- 3FFh 400h  -- 5FFh 600h  -- 7FFh 800h  -- 80Fh 810h  -- 81Fh 820h  -- 82Fh 830h  -- 83Fh
Sector 0
Address 0123456789ABCDEF
(65,536 Pages)
Address Bits 313029282726252423222120191817161514131211109876543210
SpiFlash (up to 128M‐Bit) XXXXXXXX
SpiFlash (up to 32G‐Bit)
XXXX ExtSerial NAND (1G‐Bit) Page Address (PA) [15:0] Column Address (CA) [11:0] 128KB Block Addr (1024 Blocks) Page Addr (64 Pages) Byte Address (0‐2047 Byte)
64KB Block Addr (256 Blocks) Page Address (256 Pages) Byte Address (0‐255 Byte)
64KB Block Address Page Address (256 Pages) Byte Address (0‐255 Byte)
~~~~

### Supplement page 14

~~~~text
Initialization &
tRD ~50usY
Load Page yy
tRD ~50us
(Page yy)
Initialization &
tRD ~50usY
Load Page yy
tRD ~50us
(Page yy)
W25M02GVxxIG (Die #0) W25M02GVxxIT (Die #0)
~~~~

### Supplement page 15

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 16

~~~~text
adverse command sequence. If needed a pull-up resister on /CS can be used to accomplish this.
~~~~

### Supplement page 17

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 19

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 20

~~~~text
For W25M02GVxxIG part number, the default value of BUF bit after power up is 1 for both stacked dies.
~~~~

### Supplement page 21

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 23

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 25

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 27

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 29

~~~~text
Publication Release Date: May 09, 2018
Mode 3 120 453 67
~~~~

### Supplement page 30

~~~~text
23 3231
Mfr. ID Device ID
~~~~

### Supplement page 31

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 33

~~~~text
Publication Release Date: May 09, 2018
Mode 3 120 453 67
Mode 3 120 453 67
~~~~

### Supplement page 34

~~~~text
2416 32 39
PBALBA
~~~~

### Supplement page 35

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 37

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 38

~~~~text
15 14 1302h / 84h 2 1 0
30 31 32 38 3924
Data-2111
~~~~

### Supplement page 39

~~~~text
Publication Release Date: May 09, 2018
1532h / 34h 0
2111
~~~~

### Supplement page 41

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 43

~~~~text
Publication Release Date: May 09, 2018
38 39 40 46 4731 32
46 47 48 54 5539 40
~~~~

### Supplement page 44

~~~~text
54 55 56 62 6347 48
54 55 56 62 6347 48
~~~~

### Supplement page 45

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 47

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 49

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 51

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 53

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 55

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 57

~~~~text
Publication Release Date: May 09, 2018
Short Circuit Output Crrent, IOs   5 mA
3. JEDEC Std JESD22-A114A (C1=100pF, R1=1500 ohms, R2=500 ohms).
~~~~

### Supplement page 58

~~~~text
during VCC Ramp Up/Down
~~~~

### Supplement page 59

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 60

~~~~text
Timing Reference LevelsInput Levels
~~~~

### Supplement page 61

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 63

~~~~text
Publication Release Date: May 09, 2018
tCLQV tSHQZtCLL
LSB OUT
tSHCHtCHSH
LSB IN
~~~~

### Supplement page 65

~~~~text
Publication Release Date: May 09, 2018
~~~~

### Supplement page 66

~~~~text
A 2.36 2.49 2.64 0.093 0.098 0.104
A1 0.10 --- 0.30 0.004 --- 0.012
A2 --- 2.31 --- --- 0.091 ---
b 0.33 0.41 0.51 0.013 0.016 0.020
C 0.18 0.23 0.28 0.007 0.009 0.011
D 10.08 10.31 10.49 0.397 0.406 0.413
E 10.01 10.31 10.64 0.394 0.406 0.419
E1 7.39 7.49 7.59 0.291 0.295 0.299
L 0.38 0.81 1.27 0.015 0.032 0.050
y --- --- 0.076 --- --- 0.003
~~~~

### Supplement page 67

~~~~text
Publication Release Date: May 09, 2018
A2 --- 0.85 --- --- 0.033 ---
D1 4.00 BSC 0.157 BSC
E1 4.00 BSC 0.157 BSC
Ball land: 0.45mm.   Ball Opening: 0.35mm
PCB ball land suggested <= 0.35mm
~~~~

### Supplement page 68

~~~~text
Ball land: 0.45mm.   Ball Opening: 0.35mm
PCB ball land suggested <= 0.35mm
~~~~

### Supplement page 69

~~~~text
Publication Release Date: May 09, 2018
G = Green Package (Lead-free, RoHS Compliant, Halogen-free (TBBA), Antimony-Oxide-free Sb2O3)
T = Green Package (Lead-free, RoHS Compliant, Halogen-free (TBBA), Antimony-Oxide-free Sb2O3)
~~~~

### Supplement page 70

~~~~text
SOIC-16 300mil 2x1G-bit W25M02GVSFIG W25M02GVSFIT 25M02GVSFIG 25M02GVSFIT
W25M02GVxxIG: BUF=1 (Buffer Read Mode) is the default value for both stacked dies after power up. BUF bit can
~~~~

### Supplement page 71

~~~~text
Publication Release Date: May 09, 2018
Removed Preliminary designator.
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
                         Revision F
3V 2G-BIT (2 x 1G-BIT)
SERIAL SLC NAND FLASH MEMORY WITH
~~~~

### Count supplement page 2

~~~~text
1.  GENERAL DESCRIPTIONS ............................................................................................................. 6
2.  FEATURES ....................................................................................................................................... 6
3.  PACKAGE TYPES AND PIN CONFIGURATIONS .......................................................................... 7
3.1  Pad Configuration WSON 8x6-mm ...................................................................................... 7
3.2  Pad Description WSON 8x6-mm .......................................................................................... 7
3.3  Pin Configuration SOIC 300-mil ........................................................................................... 8
3.4  Pin Description SOIC 300-mil ............................................................................................... 8
3.5  Ball Configuration TFBGA 8x6-mm (5x5 or 6x4 Ball Array) ................................................. 9
3.6  Ball Description TFBGA 8x6-mm ......................................................................................... 9
4.  PIN DESCRIPTIONS ...................................................................................................................... 10
4.1  Serial MCP (SpiStack®) Device Configuration ................................................................... 10
4.2  Chip Select (/CS) ................................................................................................................ 10
4.3  Serial Data Input, Output and IOs (DI, DO and IO0, IO1, IO2, IO3) .................................. 10
4.5  HOLD (/HOLD) ................................................................................................................... 11
4.6  Serial Clock (CLK) .............................................................................................................. 11
5.  SINGLE DIE (W25N01GV) BLOCK DIAGRAM .............................................................................. 12
6.  FUNCTIONAL DESCRIPTIONS ..................................................................................................... 13
6.1  Device Operation Flow ....................................................................................................... 13
6.1.1  Stacked Die Operations ........................................................................................................ 13
6.1.2  Standard SPI Instructions ..................................................................................................... 13
6.1.3  Dual SPI Instructions ............................................................................................................ 14
6.1.4  Quad SPI Instructions ........................................................................................................... 14
6.1.5  Hold Function ........................................................................................................................ 14
6.2  Write Protection .................................................................................................................. 15
7.  PROTECTION, CONFIGURATION AND STATUS REGISTERS .................................................. 16
7.1  Protection Register / Status Register-1 (Volatile Writable, OTP lockable) ......................... 16
7.1.1  Block Protect Bits (BP3, BP2, BP1, BP0, TB) – Volatile Writable, OTP lockable .................. 16
7.1.2  Write Protection Enable Bit (WP-E) – Volatile Writable, OTP lockable ................................. 17
7.1.3  Status Register Protect Bits (SRP1, SRP0) – Volatile Writable, OTP lockable ..................... 17
7.2  Configuration Register / Status Register-2 (Volatile Writable) ........................................... 18
7.2.1  One Time Program Lock Bit (OTP-L) – OTP lockable .......................................................... 18
7.2.2  Enter OTP Access Mode Bit (OTP-E) – Volatile Writable ..................................................... 18
7.2.3  Status Register-1 Lock Bit (SR1-L) – OTP lockable ............................................................. 18
7.2.4  ECC Enable Bit (ECC-E) – Volatile Writable ......................................................................... 19
7.2.5  Buffer Read / Continuous Read Mode Bit (BUF) – Volatile Writable ..................................... 19
7.3  Status Register-3 (Status Only) .......................................................................................... 20
7.3.1  Look-Up Table Full (LUT-F) – Status Only............................................................................ 20
~~~~

### Count supplement page 3

~~~~text
7.3.2  Cumulative ECC Status (ECC-1, ECC-0) – Status Only ....................................................... 20
7.3.3  Program/Erase Failure (P-FAIL, E-FAIL) – Status Only ........................................................ 21
7.3.4  Write Enable Latch (WEL) – Status Only .............................................................................. 21
7.3.5  Erase/Program In Progress (BUSY) – Status Only ............................................................... 21
7.3.6  Reserved Bits – Non Functional ........................................................................................... 21
7.4  Single Die W25N01GV Status Register Memory Protection .............................................. 22
8.  INSTRUCTIONS ............................................................................................................................. 23
8.1  Device ID and Instruction Set Tables ................................................................................. 23
8.1.1  Manufacturer and Device Identification ................................................................................. 23
8.1.2  Instruction Set Table 1 (Continuous Read, BUF = 0, xxIT Default Power Up Mode)(11) ........ 24
8.1.3  Instruction Set Table 2 (Buffer Read, BUF = 1, xxIG Default Power Up Mode)(12) ................ 25
8.2  Instruction Descriptions ...................................................................................................... 27
8.2.1  Software Die Select (C2h) .................................................................................................... 27
8.2.2  Device Reset (FFh) ............................................................................................................... 28
8.2.3  Read JEDEC ID (9Fh) .......................................................................................................... 29
8.2.4  Read Status Register (0Fh / 05h) ......................................................................................... 30
8.2.5  Write Status Register (1Fh / 01h) ......................................................................................... 31
8.2.6  Write Enable (06h) ................................................................................................................ 32
8.2.7  Write Disable (04h) ............................................................................................................... 32
8.2.8  Bad Block Management (A1h) .............................................................................................. 33
8.2.9  Read BBM Look Up Table (A5h) .......................................................................................... 34
8.2.10  Last ECC Failure Page Address (A9h) ............................................................................... 35
8.2.11  128KB Block Erase (D8h) ................................................................................................... 36
8.2.12  Load Program Data (02h) / Random Load Program Data (84h) ......................................... 37
8.2.13  Quad Load Program Data (32h) / Quad Random Load Program Data (34h) ...................... 38
8.2.15  Page Data Read (13h) ........................................................................................................ 40
8.2.16  Read Data (03h) ................................................................................................................. 41
8.2.17  Fast Read (0Bh) ................................................................................................................. 42
8.2.18  Fast Read with 4-Byte Address (0Ch) ................................................................................. 43
8.2.20  Fast Read Dual Output with 4-Byte Address (3Ch)............................................................. 45
8.2.21  Fast Read Quad Output (6Bh) ............................................................................................ 46
8.2.22  Fast Read Quad Output with 4-Byte Address (6Ch) ........................................................... 47
8.2.23  Fast Read Dual I/O (BBh) ................................................................................................... 48
8.2.24  Fast Read Dual I/O with 4-Byte Address (BCh) .................................................................. 49
8.2.25  Fast Read Quad I/O (EBh) ................................................................................................. 50
8.2.26  Fast Read Quad I/O with 4-Byte Address (ECh) ................................................................. 52
8.2.28  Parameter Page Data Definitions ....................................................................................... 55
9.  ELECTRICAL CHARACTERISTICS(1) ............................................................................................ 56
~~~~

### Count supplement page 4

~~~~text
9.1  Absolute Maximum Ratings(2) ............................................................................................. 56
9.2  Operating Ranges .............................................................................................................. 56
9.3  Power-up Power-down Timing Requirements .................................................................... 57
9.4  DC Electrical Characteristics .............................................................................................. 58
9.6  AC Electrical Characteristics(3) ........................................................................................... 60
9.7  Serial Output Timing ........................................................................................................... 62
9.8  Serial Input Timing .............................................................................................................. 62
9.9  /HOLD Timing ..................................................................................................................... 62
10.1  Invalid blocks ...................................................................................................................... 63
11.  PACKAGE SPECIFICATIONS ....................................................................................................... 64
11.1  8-Pad WSON 8x6-mm (Package Code ZE) ....................................................................... 64
11.2  16-Pin SOIC 300-mil (Package Code SF) .......................................................................... 65
11.3  24-Ball TFBGA 8x6-mm (Package Code TB, 5x5-1 Ball Array) ......................................... 66
11.4  24-Ball TFBGA 8x6-mm (Package Code TC, 6x4 Ball Array) ............................................ 67
~~~~

### Count supplement page 5

~~~~text
Figure 1a. W25M02GV Pad Assignments, 8-pad WSON 8x6-mm (Package Code ZE) ............................. 7
Figure 1b. W25M02GV Pin Assignments, 16-pin SOIC 300-mil (Package Code SF) ................................. 8
Figure 1c. W25M02GV Ball Assignments, 24-ball TFBGA 8x6-mm (Package Code TB & TC) .................. 9
Figure 3a. Protection Register / Status Register-1 (Address Axh) ............................................................. 16
Figure 6. Read JEDEC ID Instruction ......................................................................................................... 29
Figure 7. Read Status Register Instruction ................................................................................................. 30
Figure 15. Load / Random Load Program Data Instruction ........................................................................ 37
Figure 16. Quad Load / Quad Random Load Program Data Instruction .................................................... 38
Figure 18. Page Data Read Instruction ...................................................................................................... 40
Figure 19a. Read Data Instruction (Buffer Read Mode, BUF=1) ................................................................ 41
Figure 19b. Read Data Instruction (Continuous Read Mode, BUF=0) ....................................................... 41
Figure 20a. Fast Read Instruction (Buffer Read Mode, BUF=1) ................................................................ 42
Figure 20b. Fast Read Instruction (Continuous Read Mode, BUF=0)........................................................ 42
Figure 21a. Fast Read with 4-Byte Address Instruction (Buffer Read Mode, BUF=1) ............................... 43
Figure 21b. Fast Read with 4-Byte Address Instruction (Continuous Read Mode, BUF=0) ...................... 43
Figure 22a. Fast Read Dual Output Instruction (Buffer Read Mode, BUF=1) ............................................ 44
Figure 22b. Fast Read Dual Output Instruction (Continuous Read Mode, BUF=0) ................................... 44
Figure 23a. Fast Read Dual Output with 4-Byte Address Instruction (Buffer Read Mode, BUF=1) ........... 45
Figure 23b. Fast Read Dual Output with 4-Byte Address Instruction (Continuous Read Mode, BUF=0) .. 45
Figure 24a. Fast Read Quad Output Instruction (Buffer Read Mode, BUF=1) .......................................... 46
~~~~

### Count supplement page 6

~~~~text
Figure 24b. Fast Read Quad Output Instruction (Continuous Read Mode, BUF=0) .................................. 46
Figure 25a. Fast Read Quad Output with 4-Byte Address Instruction (Buffer Read Mode, BUF=1) ......... 47
Figure 25b. Fast Read Quad Output with 4-Byte Address Instruction (Continuous Read Mode, BUF=0) 47
Figure 26a. Fast Read Dual I/O Instruction (Buffer Read Mode, BUF=1) .................................................. 48
Figure 26b. Fast Read Dual I/O Instruction (Continuous Read Mode, BUF=0) ......................................... 48
Figure 27a. Fast Read Dual I/O with 4-Byte Address Instruction (Buffer Read Mode, BUF=1) ................. 49
Figure 27b. Fast Read Dual I/O with 4-Byte Address Instruction (Continuous Read Mode, BUF=0) ........ 49
Figure 28a. Fast Read Quad I/O Instruction (Buffer Read Mode, BUF=1)................................................. 50
Figure 28b. Fast Read Quad I/O Instruction (Continuous Read Mode, BUF=0) ........................................ 51
Figure 29a. Fast Read Quad I/O with 4-Byte Address Instruction (Buffer Read Mode, BUF=1) ............... 52
Figure 29b. Fast Read Quad I/O with 4-Byte Address Instruction (Continuous Read Mode, BUF=0)....... 53
~~~~

### Count supplement page 7

~~~~text
Serial SLC NAND SpiFlash® series by stacking two individual W25N01GV die into a standard 8-pin
factor system designs, and applications that demand high Program/Erase data throughput. All W25N
SpiFlash family devices are offered in space-saving packages which were impossible to use in the past
Clock, Chip Select, Serial Data I/O0 (DI), I/O1 (DO), I/O2 (/WP), and I/O3 (/HOLD). SPI clock frequencies
416MHz (104MHz x 4) for Quad I/O when using the Fast Read Dual/Quad I/O instructions.
The W25M02GV provides a new Continuous Read Mode that allows for efficient access to the entire
Additionally, the device supports JEDEC standard manufacturer and device ID, one 2,048-Byte Unique ID
memory manageability, user configurable internal ECC, bad block management are also available in
– Standard SPI: CLK, /CS, DI, DO, /WP, /Hold
– Dual SPI: CLK, /CS, IO0, IO1, /WP, /Hold
– Quad SPI: CLK, /CS, IO0, IO1, IO2, IO3
– 104MHz Standard/Dual/Quad SPI clocks
 Efficient “Continuous Read Mode”(1)
– Alternative method to the Buffer Read Mode
– Single 2.7 to 3.6V supply
– -40°C to +85°C operating range
– 24-ball TFBGA 8x6-mm
the “Continuous Read Mode” and the “Buffer Read Mode”,
4. Endurance specification is based on the on-chip ECC or
~~~~

### Count supplement page 8

~~~~text
DO (IO1)
GND
VCC
/HOLD (IO3)
DI (IO0)
7
6
1 /CS I Chip Select Input
2 DO (IO1) I/O Data Output (Data Input Output 1)(1)
4 GND  Ground
5 DI (IO0) I/O Data Input (Data Input Output 0)(1)
6 CLK I Serial Clock Input
7 /HOLD (IO3) I/O Hold Input (Data Input Output 3)(2)
8 VCC  Power Supply
 1. IO0 and IO1 are used for Standard and Dual SPI instructions
 2. IO0 – IO3 are used for Quad SPI instructions, /WP & /HOLD functions are only available for Standard/Dual SPI.
~~~~

### Count supplement page 9

~~~~text
DO (IO1)/WP (IO2)
VCC
/HOLD (IO3)
DI (IO0)
NC
NC
NC
NC
NC
NC
NC
6
7
15
1 /HOLD (IO3) I/O Hold Input (Data Input Output 3)(2)
2 VCC  Power Supply
3 N/C  No Connect
4 N/C  No Connect
6 N/C  No Connect
7 /CS I Chip Select Input
8 DO (IO1) I/O Data Output (Data Input Output 1)(1)
15 DI (IO0) I/O Data Input (Data Input Output 0)(1)
 1. IO0 and IO1 are used for Standard and Dual SPI instructions
 2. IO0 – IO3 are used for Quad SPI instructions, /WP & /HOLD functions are only available for Standard/Dual SPI.
~~~~

### Count supplement page 10

~~~~text
3.6 Ball Description TFBGA 8x6-mm
B4 VCC  Power Supply
D2 DO (IO1) I/O Data Output (Data Input Output 1)(1)
D3 DI (IO0) I/O Data Input (Data Input Output 0)(1)
 1. IO0 and IO1 are used for Standard and Dual SPI instructions
 2. IO0 – IO3 are used for Quad SPI instructions, /WP & /HOLD functions are only available for Standard/Dual SPI.
~~~~

### Count supplement page 11

~~~~text
The SPI Chip Select (/CS) pin enables and disables device operation. When /CS is high the device is
deselected and the Serial Data Output (DO, or IO0, IO1, IO2, IO3) pins are at high impedance. When
consumption will increase to active levels and instructions can be written to and data read from the
device. After power-up, /CS must transition from high to low before a new instruction will be accepted.
The /CS input must track the VCC supply level at power-up and power-down (see “Write Protection” and
4.3 Serial Data Input, Output and IOs (DI, DO and IO0, IO1, IO2, IO3)
use the unidirectional DI (input) pin to serially write instructions, addresses or data to the device on the
rising edge of the Serial Clock (CLK) input pin. Standard SPI also uses the unidirectional DO (output) to
~~~~

### Count supplement page 12

~~~~text
conjunction with the Status Register’s Block Protect bits BP[3:0] and Status Register Protect SRP bits
hardware protected. The WP-E bit in the Protection Register (SR-1) controls the functions of the /WP pin.
When WP-E=0, the device is in the Software Protection mode that only SR-1 can be protected. The /WP
Protection function for SR-1. Refer to section 7.1.3 for detail information.
When WP-E=1, the device is in the Hardware Protection mode that /WP becomes a dedicated active low
actively selected. When /HOLD is brought low, while /CS is low, the DO pin will be at high impedance and
signals on the DI and CLK pins will be ignored (don’t care). When /HOLD is brought high, device
(IO3) must be driven high by the host, or an external pull-up resistor must be placed on the PCB, in order
4.6 Serial Clock (CLK)
~~~~

### Count supplement page 13

~~~~text
Structure
(2,112-Byte)
512-Byte
512-Byte
512-Byte
512-Byte
Spare 0
Spare 1
Spare 2
Spare 3
Column
Definition
Marker
User Data
II
Spare
ECC Protected Spare Area (64-Byte)
Byte 4 to Byte D
1,024 Blocks X 64 Pages
Page Address PA[15:0]
XXXX
XXXX ExtSerial NAND (1G‐Bit) Page Address (PA) [15:0] Column Address (CA) [11:0] 128KB Block Addr (1024 Blocks) Page Addr (64 Pages) Byte Address (0‐2047 Byte)
~~~~

### Count supplement page 14

~~~~text
6. FUNCTIONAL DESCRIPTIONS
6.1 Device Operation Flow
(default BUF=1, ECC-E=1)
Default Page Load (00) ~500us
Load Page xx
Start “Buffer Read”  with column address
(Page 00 or Page xx)
page 00?
Start “Continuous Read” from column 0
Default Page Load (00) ~500us
Load Page xx
Start “Continuous Read”  from column 0
(Page 00 or Page xx)
Start “Buffer Read” with column address
W25M02GVxxIG (Die #0) W25M02GVxxIT (Die #0)
inactive/idle die does not accept any other instructions except the “Software Die Select (C2h)” and
(CLK), Chip Select (/CS), Serial Data Input (DI) and Serial Data Output (DO). Standard SPI instructions
~~~~

### Count supplement page 15

~~~~text
use the DI input pin to serially write instructions, addresses or data to the device on the rising edge of
CLK. The DO output pin is used to read data or status from the device on the falling edge of CLK.
SPI bus operation Mode 0 (0,0) and 3 (1,1) are supported. The primary difference between Mode 0 and
rising edges of /CS. For Mode 3, the CLK signal is normally high on the falling and rising edges of /CS.
ideal for quickly downloading code to RAM upon power-up (code-shadowing) or for executing non-speed-
critical code directly from the SPI bus (XIP). When using Dual SPI instructions, the DI and DO pins
become bidirectional I/O pins: IO0 and IO1.
instructions the DI and DO pins become bidirectional IO0 and IO1, and the /WP and /HOLD pins become
Output (DO) is high impedance, and Serial Data Input (DI) and Serial Clock (CLK) are ignored. The Chip
~~~~

### Count supplement page 16

~~~~text
 Device resets when VCC is below threshold
threshold value of VWI, (See Power-up Timing and Voltage Levels and Figure 30a). While reset, all
exceeds VWI, all program and erase related instructions are further disabled for a time delay of tPUW. This
Note that the chip select pin (/CS) must track the VCC supply level at power-up until the VCC-min level
and tVSL time delay is reached, and it must also track the VCC supply level at power-down to prevent
~~~~

### Count supplement page 17

~~~~text
7. PROTECTION, CONFIGURATION AND STATUS REGISTERS
7.1 Protection Register / Status Register-1 (Volatile Writable, OTP lockable)
7.1.1 Block Protect Bits (BP3, BP2, BP1, BP0, TB) – Volatile Writable, OTP lockable
~~~~

### Count supplement page 18

~~~~text
functionality, and Quad SPI operation enable/disable. When WP-E = 0 (default value), the device is in
~~~~

### Count supplement page 19

~~~~text
to execute the programming. Please refer to 8.2.26 for detailed information.
~~~~

### Count supplement page 20

~~~~text
The Buffer Read Mode (BUF=1) requires a Column Address to start outputting the existing data inside the
Data Buffer, and once it reaches the end of the data buffer (Byte 2,111), DO (IO1) pin will become high-Z
The Continuous Read Mode (BUF=0) doesn’t require the starting Column Address. The device will
always start output the data from the first column (Byte 0) of the Data buffer, and once the end of the data
Continuous Read Mode, it is possible to read out the entire memory array using a single read command.
Please refer to respective command descriptions for the dummy cycle requirements for each read
~~~~

### Count supplement page 22

~~~~text
In the Continuous Read Mode, an additional command can be used to read out
There are a few reserved Status Register bits that may be read out as a “0” or “1”. It is recommended to
~~~~

### Count supplement page 23

~~~~text
TB BP3 BP2 BP1 BP0 PROTECTED BLOCK(S) PROTECTED PAGE ADDRESS PA[15:0] PROTECTED DENSITY PROTECTED PORTION
1 0 1 0 0 0 thru 15 0000h - 03FFh 2MB Lower 1/64
~~~~

### Count supplement page 24

~~~~text
initiated with the falling edge of Chip Select (/CS). The first byte of data clocked into the DI input provides
(MSB) first.
bytes, dummy bytes (don’t care), and in some cases, a combination. Instructions are completed with the
Write, Program or Erase must complete on a byte boundary (/CS driven high after a full 8-bits have been
Data Read or OTP locking operations, BUSY bit will be high, and all instructions except for Read Status
Winbond Serial Flash EFh
~~~~

### Count supplement page 25

~~~~text
JEDEC ID 9Fh Dummy EFh ABh 21h
Read BBM LUT A5h Dummy LBA0 LBA0 PBA0 PBA0 LBA1 LBA1 PBA1
Page Address A9h Dummy PA15-8 PA7-0
Block Erase D8h Dummy PA15-8 PA7-0
Program Execute 10h Dummy PA15-8 PA7-0
Page Data Read 13h Dummy PA15-8 PA7-0
Read 03h Dummy Dummy Dummy D7-0 D7-0 D7-0 D7-0 D7-0
Fast Read 0Bh Dummy Dummy Dummy Dummy D7-0 D7-0 D7-0 D7-0
with 4-Byte Address 0Ch Dummy Dummy Dummy Dummy Dummy D7-0 D7-0 D7-0
~~~~

### Count supplement page 26

~~~~text
with 4-Byte Address 0Ch CA15-8 CA7-0 Dummy Dummy Dummy D7-0 D7-0 D7-0
~~~~

### Count supplement page 27

~~~~text
2. Byte Address or Column Address (CA) only requires CA[11:0], CA[15:12] are considered as dummy bits.
3. Page Address (PA) requires 16 bits. PA[15:6] is the address for 128KB blocks (total 1,024 blocks), PA[5:0] is
Block Addresses. LBA[15:14] is used for additional information.
          IO0 =  x,  x,  CA10,  CA8,  CA6,  CA4,  CA2,  CA0
          IO1 =  x,  x,  CA11,  CA9,  CA7,  CA5,  CA3,  CA1
          IO0 =  D6,  D4,  D2,  D0,  ……
          IO1 =  D7,  D5,  D3,  D1,  ……
          IO0 =  x,  CA8,   CA4,   CA0
          IO1 =  x,  CA9,   CA5,   CA1
          IO0 =  D4,  D0,  ……
          IO1 =  D5,  D1,  ……
11. For all Read operations in the Continuous Read Mode, once the /CS signal is brought to high to terminate
12. For all Read operations in the Buffer Read Mode, as soon as /CS signal is brought to high to terminate the
~~~~

### Count supplement page 28

~~~~text
(IO0)
DO
(IO1)
High Impedance
8 9 10 11 12 13 14 15
= MSB*
~~~~

### Count supplement page 29

~~~~text
(IO0)
(IO1)
High Impedance
~~~~

### Count supplement page 30

~~~~text
instruction code “9Fh” followed by 8 dummy clocks. The JEDEC assigned Manufacturer ID byte for
Winbond (EFh) and two Device ID bytes are then shifted out on the falling edge of CLK with most
significant bit (MSB) first as shown in Figure 6. For memory type and capacity values refer to
High Impedance
8 15 16 24 38
Clocks
(IO0)
(IO1)
23 3231
* = MSB* **
~~~~

### Count supplement page 31

~~~~text
of CLK followed by an 8-bit Status Register Address. The status register bits are then shifted out on the
DO pin at the falling edge of CLK with most significant bit (MSB) first as shown in Figure 7. Refer to
is completed by driving /CS high.
High Impedance
8 9 15 16 17
(IO0)
(IO1)
18 19 20 21 22 23
~~~~

### Count supplement page 32

~~~~text
High Impedance
8 9 15 16 17
(IO0)
(IO1)
18 19 20 21 22 23
~~~~

### Count supplement page 33

~~~~text
(IO0)
(IO1)
High Impedance
(IO0)
(IO1)
High Impedance
~~~~

### Count supplement page 34

~~~~text
allowed to be shipped to the end customers with certain amount of “Bad Blocks” found in the factory
High Impedance
8 15 23
(IO0)
~~~~

### Count supplement page 35

~~~~text
and followed by 8-bit dummy clocks, at the falling edge of the 16th clocks, the device will start to output
The MSB bits LBA[15:14] of each link are used to indicate the status of the link.
~~~~

### Count supplement page 36

~~~~text
During the Read operations, ECC information will be used to verify the data read out from the physical
For the “Continuous Read Mode (BUF=0)” operation, multiple pages of main array data can be read out
should be check to verify if there’s any ECC correction or un-correctable errors existed in the read out
data. If ECC-1 & ECC-0 equal to (1, 0) or (1, 1), the previous read out data contain one or more pages
following the instruction code “A9h” and 8-bit dummy clocks on the DI pin.
High Impedance
(IO0)
~~~~

### Count supplement page 38

~~~~text
(IO0)
High Impedance
8 9 21 22 23
1 07 6 1 07 6 7
(IO0)
0 1 07 6
High Impedance
~~~~

### Count supplement page 39

~~~~text
(IO0)
High Impedance
High Impedance
~~~~

### Count supplement page 40

~~~~text
Only 4 partial page program times are allowed on every single page.
~~~~

### Count supplement page 42

~~~~text
significant bit (MSB) first. The address is automatically incremented to the next higher address after each
~~~~

### Count supplement page 43

~~~~text
significant bit (MSB) first. The address is automatically incremented to the next higher address after each
High Impedance
8 9 21 22 23
7 6 1 07 6 7
8 9 21 22 23
7 6 1 07 6 7
~~~~

### Count supplement page 44

~~~~text
7 6 1 07 6 7
7 6 1 07 6 7
~~~~

### Count supplement page 56

~~~~text
0~3 Parameter page signature 4Fh, 4Eh, 46h, 49h
32~43 Device manufacturer 57h, 49h, 4Eh, 42h, 4Fh, 4Eh, 44h, 20h, 20h, 20h, 20h, 20h
~~~~

### Count supplement page 57

~~~~text
PARAMETERS SYMBOL CONDITIONS RANGE UNIT
Supply Voltage VCC  –0.6 to +4.6 V
PARAMETER SYMBOL CONDITIONS
MIN MAX
Operating TA Industrial –40 +85 °C
~~~~

### Count supplement page 58

~~~~text
MIN MAX
VCC (min) to /CS Low  tVSL(1)  1  ms
Write Inhibit Threshold Voltage  VWI(1)  1.0 2.0 V
~~~~

### Count supplement page 59

~~~~text
MIN TYP MAX
~~~~

### Count supplement page 60

~~~~text
MIN MAX
~~~~

### Count supplement page 61

~~~~text
MIN TYP MAX
Clock frequency for all instructions FR fC1 D.C.  104 MHz
tCLH,
tCLL(1)
Clock Rise Time peak to peak  tCLCH(2)  0.1   V/ns
Clock Fall Time peak to peak  tCHCL(2)  0.1   V/ns
/CS Active Setup Time relative to CLK tSLCH tCSS 5   ns
/CS Not Active Hold Time relative to CLK tCHSL  5   ns
Data In Setup Time  tDVCH tDSU 2   ns
Data In Hold Time  tCHDX tDH 3   ns
/CS Active Hold Time relative to CLK tCHSH  3   ns
/CS Not Active Setup Time relative to CLK tSHCH  3   ns
/CS Deselect Time (for Array Read  Array Read)   tSHSL1 tCSH 10   ns
Status Registers  Read Status Registers) tSHSL2 tCSH 50   ns
Output Disable Time tSHQZ(2) tDIS   7 ns
Clock Low to Output Valid tCLQV tV   7 ns
Output Hold Time  tCLQX tHO 2   ns
/HOLD Active Setup Time relative to CLK tHLCH  5   ns
/HOLD Active Hold Time relative to CLK tCHHH  5   ns
~~~~

### Count supplement page 62

~~~~text
AC Electrical Characteristics (cont’d)
MIN TYP MAX
/HOLD Not Active Setup Time relative to CLK tHHCH  5   ns
/HOLD Not Active Hold Time relative to CLK tCHHL  5   ns
/HOLD to Output Low-Z tHHQX(2) tLZ   7 ns
/HOLD to Output High-Z tHLQZ(2) tHZ   12 ns
Write Protect Setup Time Before /CS Low tWHSL  20   ns
Write Protect Hold Time After /CS High tSHWL  100   ns
1. Clock high + Clock low must be less than or equal to 1/fC.
~~~~

### Count supplement page 63

~~~~text
tCLQX
tCLQV
tCLQX
tCLH
tCHSL
tSLCH
tDVCH tCHDX
tCLCH tCHCL
tSHSL
tCHHL tHLCH
tCHHH
~~~~

### Count supplement page 65

~~~~text
Symbol Millimeters Inches Min Nom Max Min Nom Max
A1 0.00 0.02 0.05 0.000 0.001 0.002
b 0.35 0.40 0.48 0.014 0.016 0.019
D 7.90 8.00 8.10 0.311 0.315 0.319
E 5.90 6.00 6.10 0.232 0.236 0.240
e --- 1.27 --- --- 0.050 ---
L 0.45 0.50 0.55 0.018 0.020 0.022
~~~~

### Count supplement page 66

~~~~text
Symbol Millimeters Inches Min Nom Max Min Nom Max
A1 0.10 --- 0.30 0.004 --- 0.012
E 10.01 10.31 10.64 0.394 0.406 0.419
~~~~

### Count supplement page 67

~~~~text
A --- --- 1.20 --- --- 0.047
A1 0.25 0.30 0.35 0.010 0.012 0.014
SE 1.00 TYP 0.039 TYP
SD 1.00 TYP 0.039 TYP
~~~~

### Count supplement page 69

~~~~text
1. The “W” prefix is not included on the part marking.
W(1) 25M  02G  V  xx  I
25M = Serial MCP SpiFlash Memory with SpiStack
02G = 2G-bit (2 x 1G-bit) Serial SLC NAND Flash Memory
V = 2.7V to 3.6V
SF = 16-pin SOIC 300-mil                       ZE = 8-pad WSON 8x6mm
~~~~
