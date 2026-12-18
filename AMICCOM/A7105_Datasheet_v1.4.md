![figure](A7105_Datasheet_v1.4_artifacts/p1_pic1.png)

Logo

## Document Title

A7105 Data Sheet, 2.4GHz FSK/GFSK Transceiver with 2K ~ 500Kbps data rate

## Revision History

|   Rev. No. | History                                                                                                                      | Issue Date     | Remark          |
|------------|------------------------------------------------------------------------------------------------------------------------------|----------------|-----------------|
|        0.0 | Initial issue.                                                                                                               | Dec 27th, 2007 | Preliminary     |
|        0.1 | Modified specification and add section for TX power setting                                                                  | Feb 20th, 2008 | Preliminary     |
|        0.2 | Add top marking info., reflow profile, Carry tape & reel dimensions                                                          | Oct. 9th, 2008 | Preliminary     |
|        0.3 | Modify description of state machine and FIFO mode                                                                            | Jan. 7th, 2009 | Preliminary     |
|            | Rename IRQS1/IRQS2 to GIO1S/GIO2S                                                                                            |                |                 |
|            | Rename GPIO1/GPIO2 to GIO1/GIO2                                                                                              |                |                 |
|            | Add Easy FIFO mode, Segment FIFO mode                                                                                        |                |                 |
|            | Delete thermal sensor function / external voltage measurement                                                                |                |                 |
|            | Delete TWWS function                                                                                                         |                |                 |
|            | Add State diagram of quick/normal/power saving FIFO mode                                                                     |                |                 |
|            | Add State diagram of Direct mode                                                                                             |                |                 |
|            | Rename Master Clock FCSCK to FMCLK                                                                                           |                |                 |
|            | Modify data rate support from 1K~500K to 2K ~ 500K                                                                           |                |                 |
|        1.0 | Revise description of state machine and FIFO mode                                                                            | August, 2009   | Full Production |
|            | Remove un-necessary components of application circuit                                                                        |                |                 |
|            | Add RSSI curve                                                                                                               |                |                 |
|            | Add layout guidance                                                                                                          |                |                 |
|        1.1 | Revise min. operation voltage from 1.9V to 2.0V                                                                              | Feb., 2010     | Full Production |
|            | Revise typical TX current (0dBm) from 19mA to 20mA                                                                           |                |                 |
|        1.2 | Add note 9 in chapter 8, specification.                                                                                      | Nov., 2010     | Full Production |
|            | Fix typo in below pages (51, 52, 57, 62, 66, 78, 79).                                                                        |                |                 |
|        1.3 | Change English Company Name                                                                                                  | Nov. 30, 2010  | Full Production |
|        1.4 | Revise pin description of VDA1, VDA2, VDA3 in Ch5. and modify the tape reel information and the add Shenzhen office address. | Jan., 2011     | Full Production |

## Important Notice :

AMICCOM reserves the right to make changes to its products or to discontinue any integrated circuit product or service without notice. AMICCOM integrated circuit products are not designed, intended, authorized, or warranted to be suitable for use in life-support applications, devices or systems or other critical applications. Use of AMICCOM products in such applications is understood to be fully at the risk of the customer.

![figure](A7105_Datasheet_v1.4_artifacts/p2_pic1.png)

Logo

## Table of Contents

| 1. General Description...                                         |   5 |
|-------------------------------------------------------------------|-----|
| 2. Typical Applications...                                        |   5 |
| 3. Feature...                                                     |   5 |
| 4. Pin Configurations...                                          |   6 |
| 5. Pin Description (I: input; O: output, I/O: input or output)... |   7 |
| 6. Chip Block Diagram...                                          |   8 |
| 7. Absolute Maximum Ratings...                                    |   9 |
| 8. Electrical Specification...                                    |  10 |
| 9. Control Register ...                                           |  12 |
| 9.1 Control register table...                                     |  12 |
| 9.2 Control register description ...                              |  14 |
| 9.2.1 Mode Register (Address: 00h)...                             |  14 |
| 9.2.2 Mode Control Register (Address: 01h)...                     |  14 |
| 9.2.3 Calibration Control Register (Address: 02h)...              |  15 |
| 9.2.4 FIFO Register I (Address: 03h)...                           |  15 |
| 9.2.5 FIFO Register II (Address: 04h)...                          |  15 |
| 9.2.6 FIFO DATA Register (Address: 05h)...                        |  15 |
| 9.2.7 ID DATA Register (Address: 06h)...                          |  15 |
| 9.2.8 RC OSC Register I (Address: 07h)...                         |  16 |
| 9.2.9 RC OSC Register II (Address: 08h)...                        |  16 |
| 9.2.10 RC OSC Register III (Address: 09h)...                      |  16 |
| 9.2.11 CKO Pin Control Register (Address: 0Ah)...                 |  16 |
| 9.2.12 GIO1 Pin Control Register I (Address: 0Bh)...              |  17 |
| 9.2.13 GIO2 Pin Control Register II (Address: 0Ch)...             |  18 |
| 9.2.14 Clock Register (Address: 0Dh)...                           |  19 |
| 9.2.15 Data Rate Register (Address: 0Eh)...                       |  19 |
| 9.2.16 PLL Register I (Address: 0Fh)...                           |  20 |
| 9.2.17 PLL Register II (Address: 10h)...                          |  20 |
| 9.2.18 PLL Register III (Address: 11h)...                         |  20 |
| 9.2.19 PLL Register IV (Address: 12h)...                          |  20 |
| 9.2.20 PLL Register V (Address: 13h)...                           |  20 |
| 9.2.21 TX Register I (Address: 14h)...                            |  21 |
| 9.2.22 TX Register II (Address: 15h)...                           |  21 |
| 9.2.23 Delay Register I (Address: 16h)...                         |  21 |
| 9.2.24 Delay Register II (Address: 17h)...                        |  22 |
| 9.2.25 RX Register (Address: 18h)...                              |  22 |
| 9.2.26 RX Gain Register I (Address: 19h)...                       |  23 |
| 9.2.27 RX Gain Register II (Address: 1Ah)...                      |  23 |
| 9.2.28 RX Gain Register III (Address: 1Bh)...                     |  23 |
| 9.2.29 RX Gain Register IV (Address: 1Ch)...                      |  23 |
| 9.2.30 RSSI Threshold Register (Address: 1Dh)...                  |  24 |
| 9.2.31 ADC Control Register (Address: 1Eh)...                     |  24 |
| 9.2.32 Code Register I (Address: 1Fh)...                          |  24 |
| 9.2.33 Code Register II (Address: 20h)...                         |  25 |
| 9.2.34 Code Register III (Address: 21h)...                        |  25 |
| 9.2.35 IF Calibration Register I (Address: 22h)...                |  25 |
| 9.2.36 IF Calibration Register II (Address: 23h)...               |  25 |
| 9.2.37 VCO current Calibration Register (Address: 24h)...         |  25 |
| 9.2.38 VCO Single band Calibration Register I (Address: 25h)...   |  26 |
| 9.2.39 VCO Single band Calibration Register II (Address: 26h)...  |  26 |
| 9.2.40 Battery detect Register (Address: 27h)...                  |  26 |
| 9.2.41 TX test Register (Address: 28h)...                         |  27 |
| 9.2.42 Rx DEM test Register I (Address: 29h)...                   |  27 |
| 9.2.43 Rx DEM test Register II (Address: 2Ah)...                  |  28 |
| 9.2.44 Charge Pump Current Register (Address: 2Bh)...             |  28 |
| 9.2.45 Crystal test Register (Address: 2Ch)...                    |  28 |

![figure](A7105_Datasheet_v1.4_artifacts/p3_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

| 9.2.46 PLL test Register (Address: 2Dh)...28          |
|-------------------------------------------------------|
| 9.2.47 VCO test Register I (Address: 2Eh)...28        |
| 9.2.48 VCO test Register II (Address: 2Fh)...28       |
| 9.2.49 IFAT Register (Address: 30h)...29              |
| 9.2.50 RScale Register (Address: 31h)...29            |
| 9.2.51 Filter test Register (Address: 32h)...29       |
| 10. SPI...30                                          |
| 10.1 SPI Format...31                                  |
| 10.2 SPI Timing Characteristic...31                   |
| 10.3 SPI Timing Chart...32                            |
| 10.3.1 Timing Chart of 3-wire SPI...32                |
| 10.3.2 Timing Chart of 4-wire SPI...32                |
| 10.4 Strobe Commands...33                             |
| 10.4.1 Strobe Command - Sleep Mode...33               |
| 10.4.2 Strobe Command - Idle Mode...33                |
| 10.4.3 Strobe Command - Standby Mode...34             |
| 10.4.4 Strobe Command - PLL Mode...34                 |
| 10.4.5 Strobe Command - RX Mode...35                  |
| 10.4.6 Strobe Command - TX Mode...35                  |
| 10.4.7 Strobe Command - FIFO Write Pointer Reset...36 |
| 10.4.8 Strobe Command - FIFO Read Pointer Reset...36  |
| 10.5 Reset Command...36                               |
| 10.6 ID Accessing Command...37                        |
| 10.6.1 ID Write Command...37                          |
| 10.6.2 ID Read Command...37                           |
| 10.7 FIFO Accessing Command...38                      |
| 10.7.1 TX FIFO Write Command...38                     |
| 10.7.2 Rx FIFO Read Command...38                      |
| 11. State machine...40                                |
| 11.1 Key states...40                                  |
| 11.1.1 Standby mode...40                              |
| 11.1.2 Sleep mode...41                                |
| 11.1.3 Idle mode...41                                 |
| 11.1.4 PLL mode...41                                  |
| 11.1.5 TX mode...41                                   |
| 11.1.6 RX mode...41                                   |
| 11.1.7 CAL mode...42                                  |
| 11.2 Normal FIFO Mode...43                            |
| 11.3 Quick FIFO Mode...45                             |
| 11.4 Power Saving FIFO Mode...47                      |
| 11.5 Quick Direct Mode...49                           |
| 12 Crystal Oscillator...52                            |
| 12.1 Use External Crystal...52                        |
| 12.2 Use external clock...52                          |
| 13. System Clock...53                                 |
| 13.1 Bypass clock generation...54                     |
| 13.2 Enable clock generation...55                     |
| 14. Transceiver LO Frequency...56                     |
| 14.1 LO Frequency Setting...57                        |
| 14.2 IF Side Band Select...59                         |
| 14.2.1 Auto IF Exchange...60                          |
| 14.2.2 Fast Exchange...61                             |
| 14.3 Frequency Compensation...62                      |
| 15. Calibration...63                                  |
| 15.1 Calibration Procedure...63                       |
| 15.2 IF Filter Bank Calibration...63                  |
| 15.3 VCO Current Calibration...63                     |
| 15.4 VCO Bank Calibration...64                        |
| 16. FIFO (First In First Out)...65                    |
| 16.1 Packet Format...65                               |
| 16.2 Bit Stream Process...66                          |

![figure](A7105_Datasheet_v1.4_artifacts/p4_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

| 16.3 Transmission Time                | ..67   |
|---------------------------------------|--------|
| 16.4 Usage of TX and RX FIFO          | ..67   |
| 16.4.1 Easy FIFO                      | ..69   |
| 16.4.2 Segment FIFO                   | ..69   |
| 16.4.3 FIFO Extension                 | ..72   |
| 17. ADC (Analog to Digital Converter) | ..76   |
| 17.1 RSSI Measurement                 | ..76   |
| 17.2 Carrier Detect                   | ..78   |
| 18. Battery Detect                    | ..79   |
| 19 TX power setting                   | ..80   |
| 20. Application circuit               | ..81   |
| 21. Abbreviations                     | ..82   |
| 21. Abbreviations                     | ..83   |
| 22. Ordering Information              | ..83   |
| 23. Package Information               | ..84   |
| 24. Top Marking Information           | ..84   |
| 25. Reflow Profile                    | ..86   |
| 26. Type Reel Information             | ..87   |
| 27. Product Status                    | ..89   |

![figure](A7105_Datasheet_v1.4_artifacts/p5_pic1.png)

Logo

## 1. General Description

A7105 is a high performance and low cost 2.4GHz ISM band wireless transceiver. This device integrates both high sensitivity receiver (- 95dBm @ 500Kbps) and high efficiency power amplifier (up to 1dBm). In low data rate application, A7105 has special strength for long LOS (line-of-sight) distance because of its ultra high sensitivity (-107 dBm @ 2Kbps, - 104 dBm @ 25Kbps) with no requirement of external LNA or PA. Based on Data Rate Register (0x0E), user can configure on-air data rates from 2Kbps to 500Kbps.

A7105 supports fast settling time (130 us) for frequency hopping system. For packet handling, A7105 has built-in separated 64-bytes TX/RX FIFO (could be extended to 256 bytes) for data buffering and burst transmission, CRC for error detection, FEC for 1-bit data correction per code word, RSSI for clear channel assessment, data whitening for data encryption / decryption. Those functions are very easy to use while developing a wireless system. All features are integrated in a small QFN 4X4 20 pins package.

A7105's control registers can be easily accessed via 3-wire or 4-wire SPI bus. For power saving, A7105 supports sleep mode, idle mode, standby mode. For easy-to-use, A7105 has an unique SPI command set called Strobe command that are used to control internal state machine. Based on Strobe commands via SPI bus, MCU can control everything from power saving, TX delivery, RX receiving, channel monitoring, frequency hopping to auto calibrations. In addition, A7105 supports two general purpose I/O pins, GIO1 and GIO2, to inform MCU its status so that MCU could use either polling or interrupt scheme to do radio control. Hence, it is very easy to monitor radio transmission between MCU and A7105 because of its digital interface.

## 2. Typical Applications

- ■ Wireless keyboard and mice
- ■ Remote control
- ■ Helicopter and airplane radio controller

## 3. Feature

- ■ Small size (QFN4 X4, 20 pins).
- ■ Frequency band: 2400 ~ 2483.5MHz.
- ■ FSK or GFSK modulation
- ■ Low current consumption: RX 16mA, TX 20mA (at 0dBm output power).
- ■ Low sleep current (1.5 uA).
- ■ On chip regulator, support input voltage 2.0 ~ 3.6 V.
- ■ Programmable data rate from 2Kbps to 500Kbps.
- ■ Programmable TX power level from - 20 dBm to 1 dBm.
- ■ Ultra High sensitivity.
- ♦ -95dBm at 500Kbps on-air data rate.
- ♦ -97dBm at 250Kbps on-air data rate
- ♦ -104dBm at 25Kbps on-air data rate
- ♦ -107dBm at 2Kbps on-air data rate
- ■ Fast settling time (130 us) synthesizer for frequency hopping system.
- ■ Built-in Battery Detector.
- ■ Support low cost crystal (6 / 8 /12 / 16 / 20 / 24MHz).
- ■ Support crystal sharing, (1 / 2 / 4 / 8MHz) to MCU.
- ■ Support Frequency Compensation.
- ■ Easy to use.
- ♦ Support 3-wire or 4-wire SPI.
- ♦ Unique Strobe command via SPI.
- ♦ ONE register setting for new channel frequency.
- ♦ 8-bits Digital RSSI for clear channel indication.
- ♦ Fast exchange mode during TRX role switching.
- ♦ Auto RSSI measurement.
- ♦ Auto Calibrations.
- ♦ Auto IF function.
- ♦ Auto CRC Check.
- ♦ Auto FEC by (7, 4) Hamming code (1 bit error correction / code word).

- ■ 2400 ~ 2483.5 MHz ISM system
- ■ Wireless metering and building automation
- ■ Wireless toys and game controllers

![figure](A7105_Datasheet_v1.4_artifacts/p6_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

- ♦ Data Whitening for encryption and decryption.
- ♦ Separated 64 bytes RX and TX FIFO.
- ♦ Easy FIFO / Segment FIFO / FIFO Extension (up to 256 bytes).
- ♦ Support direct mode with recovery clock output to MCU.
- ♦ Support FIF mode with frame sync signal to MCU.

## 4. Pin Configurations

Fig 4-1. A7105 QFN 4x4 Package Top View

![figure](A7105_Datasheet_v1.4_artifacts/p6_pic2.png)

Electrical diagram

![figure](A7105_Datasheet_v1.4_artifacts/p7_pic1.png)

Logo

## 2.4G FSK/GFSK Transceiver

## 5. Pin Description (I: input; O: output, I/O: input or output)

|   Pin No. | Symbol          | I/O   | Function Description                                                                              |
|-----------|-----------------|-------|---------------------------------------------------------------------------------------------------|
|         1 | RSSI            | O     | Connected to a bypass capacitor for RSSI reading.                                                 |
|         2 | BPBG            | O     | Connected to a bypass capacitor for internal Regulator bias point                                 |
|         3 | RFI             | I     | Low noise amplifier input.                                                                        |
|         4 | RFO             | O     | Power amplifier output. (powered by VDA1)                                                         |
|         5 | VDA2            | I/O   | TRX Voltage supply (from IC internal analog regulator), connected to a bypass capacitor.          |
|         6 | VT              | I     | VCO frequency control input, internal connected to PLL charge pump.                               |
|         7 | GND             | G     | Ground                                                                                            |
|         8 | XI              | I     | Crystal oscillator input node                                                                     |
|         9 | XO              | O     | Crystal oscillator output node                                                                    |
|        10 | VDA3            | I     | Voltage supply (from VDA1, pin 20) for PLL part                                                   |
|        11 | SCS             | I     | 3 wire SPI chip select.                                                                           |
|        12 | SCK             | I     | 3 wire SPI clock input pin.                                                                       |
|        13 | DVDD            | I     | TRX Voltage supply (from IC internal digital regulator), Connected to a bypass capacitor.         |
|        14 | SDIO            | I/O   | 3 wire SPI read/write data pin.                                                                   |
|        15 | GND             | G     | Ground                                                                                            |
|        16 | GIO1            | I/O   | Multi-function GIO1 / 4-wire SPI data output.                                                     |
|        17 | GIO2            | I/O   | Multi-function GIO2 / 4-wire SPI data output.                                                     |
|        18 | CKO             | O     | Multi-function clock output.                                                                      |
|        19 | REGI            | I     | Internal Regulator input (External Power Input)                                                   |
|        20 | VDA1            | I/O   | Internal Analog Regulator output to supply RFO (pin 4) and VDA3 (pin 10).                         |
|           | Back side plate | G     | Ground. Back side plate shall be well-solder to ground; otherwise, it will impact RF performance. |

![figure](A7105_Datasheet_v1.4_artifacts/p8_pic1.png)

Logo

## 6. Chip Block Diagram

Fig 6-1 A7105 Block Diagram

![figure](A7105_Datasheet_v1.4_artifacts/p8_pic2.png)

Electrical diagram

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p9_pic1.png)

Logo

## 7. Absolute Maximum Ratings

| Parameter                        | With respect to   | Rating         | Unit   |
|----------------------------------|-------------------|----------------|--------|
| Supply voltage range (VDD)       | GND               | -0.3 ~ 3.6     | V      |
| Digital IO pins range            | GND               | -0.3 ~ VDD+0.3 | V      |
| Voltage on the analog pins range | GND               | -0.3 ~ 2.1     | V      |
| Input RF level                   |                   | 5              | dBm    |
| Storage Temperature range        |                   | -55 ~ 125      | °C     |
| ESD Rating                       | HBM               | ± 2K           | V      |
| ESD Rating                       | MM                | ± 100          | V      |

*Stresses above those listed under 'Absolute Maximum Rating' may cause permanent damage to the device. These are stress ratings only; functional operation of the device at these or any other conditions above those indicated in the operational sections of this specification is not implied. Exposure to absolute-maximum-rated conditions for extended periods may affect device reliability.

*Device is ESD sensitive. Use appropriate ESD precautions. HBM (Human Body Mode) is tested under MIL-STD-883F Method 3015.7. MM (Machine Mode) is tested under JEDEC EIA/JESD22-A115-A. *Device is Moisture Sensitivity Level III (MSL 3).

![figure](A7105_Datasheet_v1.4_artifacts/p9_pic2.png)

Icon

![figure](A7105_Datasheet_v1.4_artifacts/p10_pic1.png)

Logo

## 8. Electrical Specification

(Ta=25°C, VDD=3.0V, data rate= 500Kbps, IF bandwidth = 500KHz, FXTAL =16MHz, with Match Networking and low pass filter, On Chip Regulator = 2.1V, unless otherwise noted.)

| Parameter                                  | Description                               | Min.                          | Type                 | Max.        | Unit        |     |
|--------------------------------------------|-------------------------------------------|-------------------------------|----------------------|-------------|-------------|-----|
| General                                    | General                                   | General                       | General              | General     | General     |     |
| Operating Temperature                      |                                           | -40                           |                      | 85          | °C          |     |
| Supply Voltage (VDD)                       | with internal regulator                   | 2.0                           |                      | 3.6         | V           |     |
| Current Consumption                        | Sleep mode (RC OSC off)                   |                               | 1.5*1                |             | μA          |     |
| Current Consumption                        | Idle Mode (Regulator on)                  |                               | 0.3*1                |             | mA          |     |
| Current Consumption                        | Standby Mode (XOSC on,clock generator on) |                               | 1.9                  |             | mA          |     |
| Current Consumption                        | PLL mode                                  |                               | 9                    |             | mA          |     |
| Current Consumption                        | RX Mode                                   |                               | 16                   |             | mA          |     |
| Current Consumption                        | TX Mode (@0dBm output)                    |                               | 20                   |             | mA          |     |
| Current Consumption                        | TX Mode (@-3dBm output)                   |                               | 16                   |             | mA          |     |
| Current Consumption                        | TX Mode (@-6dBm output)                   |                               | 14.5                 |             | mA          |     |
| Current Consumption                        | TX Mode (@-11dBm output)                  |                               | 13.9                 |             | mA          |     |
| PLL block                                  | PLL block                                 | PLL block                     | PLL block            | PLL block   | PLL block   |     |
| Crystal start up time*2                    |                                           |                               | 0.6                  |             | ms          |     |
| Crystal frequency                          |                                           |                               | 6, 8, 12, 16, 20, 24 |             | MHz         |     |
| Crystal tolerance                          | without FW FC                             |                               | ±10                  |             | ppm         |     |
| Crystal tolerance                          | with FW FC                                |                               | ±20                  |             | ppm         |     |
| Crystal ESR                                |                                           |                               |                      | 80          | ohm         |     |
| VCO Operation Frequency                    |                                           |                               | 2400                 |             | MHz         |     |
| PLL phase noise                            | Offset 10k Offset 100K Offset 1M          |                               | 80 85 90             |             | dBc         |     |
| PLL settling time *3                       | @Loop BW = 500Khz                         |                               | 70                   |             | μS          |     |
| Transmitter                                | Transmitter                               | Transmitter                   | Transmitter          | Transmitter | Transmitter |     |
| Output power range                         |                                           |                               | -20                  | 0           |             | dBm |
| Out Band Spurious Emission *4              |                                           | 30MHz~1GHz                    |                      |             | dBm         |     |
| Out Band Spurious Emission *4              |                                           | 1GHz~12.75GHz                 |                      |             | dBm         |     |
| Out Band Spurious Emission *4              |                                           | 1.8GHz~ 1.9GHz                |                      |             | dBm         |     |
| Out Band Spurious Emission *4              |                                           | 5.15GHz~ 5.3GHz               |                      |             | dBm         |     |
| Frequency deviation *5                     |                                           | Data rate > 50Kbps            |                      | 186K        |             | Hz  |
| Frequency deviation *5                     |                                           | Date rate <=50Kbps            |                      | 124K        |             | Hz  |
| Data rate                                  |                                           |                               | 2K                   |             | 500K        | Bps |
| TX ready time*6 (PLL to WPLL + WPLL to TX) |                                           | @Loop BW = 500 KHz, LO fixed  |                      | 10+60       |             | μS  |
| TX ready time*6 (PLL to WPLL + WPLL to TX) |                                           | @Loop BW = 500 KHz, Hopping   |                      | 70+60       |             | μS  |
| Receiver                                   | Receiver                                  | Receiver                      | Receiver             | Receiver    | Receiver    |     |
| Receiver sensitivity                       |                                           | Data rate 500K (FIF = 500KHz) |                      | -95         |             | dBm |
| @ BER = 0.1%                               |                                           | Data rate 250K (FIF = 500KHz) |                      | -97         |             | dBm |

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p11_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

|                                 | Data rate 25K (FIF = 500KHz)   |                       | -104    |         | dBm   |
|---------------------------------|--------------------------------|-----------------------|---------|---------|-------|
|                                 | Data rate 2K (FIF = 500KHz)    |                       | -107    |         | dBm   |
| IF frequency bandwidth          |                                |                       | 250/500 |         | KHz   |
| IF center frequency             |                                |                       | 250/500 |         | KHz   |
| Interference *7                 | Co-Channel (C/I0)              |                       | 11      |         | dB    |
| Interference *7                 | ±1MHz Adjacent Channel         |                       | - 20    |         | dB    |
| Interference *7                 | ±2MHz Adjacent Channel         |                       | - 30    |         | dB    |
| Interference *7                 | > ±5MHz Adjacent Channel       |                       | - 40    |         | dB    |
| Interference *7                 | Image (C/IIM)                  |                       | - 12    |         | dB    |
| Maximum Operating Input Power   | @RF input (BER=0.1%)           |                       |         | 0       | dBm   |
| Spurious Emission *4            | 30MHz~1GHz                     |                       |         | -57     | dBm   |
| Spurious Emission *4            | 1GHz~12.75GHz                  |                       |         | -47     |       |
| RSSI Range                      | @RF input                      | -105                  |         | -50     | dBm   |
| RX Ready Time*8                 | LO fixed                       | Data rate <= 125 Kbps | 10+40   |         | μS    |
| (PLL to WPLL + WPLL to RX)      | Data rate = 250 Kbps           |                       | 10+100  |         | μS    |
| (PLL to WPLL + WPLL to RX)      | Data rate = 500 Kbps           |                       | 10+60   |         | μS    |
| (PLL to WPLL + WPLL to RX)      | Hopping                        | Data rate <= 125 Kbps | 70+40   |         | μS    |
| (PLL to WPLL + WPLL to RX)      | Hopping                        | Data rate = 250 Kbps  | 70+100  |         | μS    |
| (PLL to WPLL + WPLL to RX)      | Hopping                        | Data rate = 500 Kbps  | 70+60   |         | μS    |
| RX Spurious Emission            | above 1GHz                     |                       |         | -47     | dBm   |
| Regulator                       |                                |                       |         |         |       |
| Regulator settling time         | Pin 2 connected to 1.5 nF      | 500**                 |         | μS      |       |
| Band-gap reference voltage      |                                | 1.23                  |         | V       |       |
| Regulator output voltage        |                                | 1.8                   | 2.1     | 2.3     | V     |
| Line regulation                 | Load current 30mA              | 35                    | 40      |         | dBc   |
| Digital IO DC characteristics   |                                |                       |         |         |       |
| High Level Input Voltage (VIH)  |                                |                       | 0.8*VDD |         | V     |
| Low Level Input Voltage (VIL)   |                                |                       | 0       | 0.2*VDD | V     |
| High Level Output Voltage (VOH) | @IOH= -0.5mA                   | VDD-0.4               |         | VDD     | V     |
| Low Level Output Voltage (VOL)  | @IOL= 0.5mA                    | 0                     |         | 0.4     | V     |

Note 1: When digital I/O pins are configured as input, those pins shall NOT be floating but pull either high or low (SCS shall be pulled high only); otherwise, leakage current will be induced.

Note 2: Refer to Delay Register II (17h) to set up crystal settling delay.

Note 3: Refer to Delay Register I (17h) to set up PDL (PLL settling delay).

Note 4: With external RF filter that provides minimum 17dB of attenuation in the band: 30MHz ~ 2GHz and 3GHz ~12.75GHz.

Note 5: Refer to TX Register II (15h) to set up FD [4:0].

Note 6: Refer to Delay Register I (17h) to set up PDL and TDL delay.

Note 7: The power level of wanted signal is set at sensitivity level +3dB. The modulation data for wanted signal and interferer are PN9 and PN15, respectively. Channel spacing is 500KHz.

Note 8: For 250K/500Kbps, set DCM[1:0]= [10b] by ID, (29h). For &lt;= 125Kbps, set DCM[1:0]= [01b] by Preamble, (29h).

Note 9: When VDD &lt; 2.1V and temperature &lt; -30 degree C, the regulator settling time will arise up to 20ms.

![figure](A7105_Datasheet_v1.4_artifacts/p12_pic1.png)

Logo

## 9. Control Register

A7105 contains 51 x 8-bit control registers. MCU can access those control registers via 3-wire (SCS, SCK, SDIO) or 4-wire (SCS, SCK, SDIO, GIO1/GIO2) SPI interface (support max. SPI data rate up to 10 Mbps). User can refer to chapter 10 for details of SPI timing. A7105 is simply controlled by registers and outputs its status to MCU by GIO1 and GIO2 pins.

## 9.1 Control register table

| Address / Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| 00h Mode         | W     | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  |
| 00h Mode         | R     | --      | FECF    | CRCF    | CER     | XER     | PLLER   | TRSR    | TRER    |
| 01h Mode control | W     | DDPC    | ARSSI   | AIF     | DFCD    | WWSE    | FMT     | FMS     | ADCM    |
| 01h Mode control | R     | DDPC    | ARSSI   | AIF     | CD      | WWSE    | FMT     | FMS     | ADCM    |
| 02h Calc         | R/W   | --      | --      | --      | --      | --      | VCC     | VBC     | FBC     |
| 03h FIFO I       | W     | FEP7    | FEP6    | FEP5    | FEP4    | FEP3    | FEP2    | FEP1    | FEP0    |
| 04h FIFO II      | W     | FPM1    | FPM0    | PSA5    | PSA4    | PSA3    | PSA2    | PSA1    | PSA0    |
| 05h FIFO Data    | R/W   | FIFO7   | FIFO6   | FIFO5   | FIFO4   | FIFO3   | FIFO2   | FIFO1   | FIFO0   |
| 06h ID Data      | R/W   | ID7     | ID6     | ID5     | ID4     | ID3     | ID2     | ID1     | ID0     |
| 07h RC OSC I     | W     | WWS_SL7 | WWS_SL6 | WWS_SL5 | WWS_SL4 | WWS_SL3 | WWS_SL2 | WWS_SL1 | WWS_SL0 |
| 07h RC OSC I     | R     | --      | --      | RCOC5   | RCOC4   | RCOC3   | RCOC2   | RCOC1   | RCOC0   |
| 08h RC OSC II    | W     | WWS_SL9 | WWS_SL8 | WWS_AC5 | WWS_AC4 | WWS_AC3 | WWS_AC2 | WWS_AC1 | WWS_AC0 |
| 09h RC OSC III   | W     | BBCKS1  | BBCKS0  | --      | --      | --      | RCOSC_E | TSEL    | TWS_E   |
| 0Ah CKO Pin      | W     | ECKOE   | CKOS3   | CKOS2   | CKOS1   | CKOS0   | CKOI    | CKOE    | SCKI    |
| 0Bh GPIO1 Pin I  | W     | --      | --      | GIO1S3  | GIO1S2  | GIO1S1  | GIO1S0  | GIO1I   | GIO1OE  |
| 0Ch GPIO2 Pin II | W     | --      | --      | GIO2S3  | GIO2S2  | GIO2S1  | GIO2S0  | GIO2I   | GIO2OE  |
| 0Dh Clock        | R/W   | GRC3    | GRC2    | GRC1    | GRC0    | CSC1    | CSC0    | CGS     | XS      |
| 0Eh Data rate    | R/W   | SDR7    | SDR6    | SDR5    | SDR4    | SDR3    | SDR2    | SDR1    | SDR0    |
| 0Fh PLL I        | R/W   | CHN7    | CHN6    | CHN5    | CHN4    | CHN3    | CHN2    | CHN1    | CHN0    |
| 10h PLL II       | R/W   | DBL     | RRC1    | RRC0    | CHR3    | CHR2    | CHR1    | CHR0    | IP8     |
| 11h PLL III      | R/W   | IP7     | IP6     | IP5     | IP4     | IP3     | IP2     | IP1     | IP0     |
| 12h PLL IV       | W     | FP15    | FP14    | FP13    | FP12    | FP11    | FP10    | FP9     | FP8     |
| 12h PLL IV       | R     | --      | AC14    | AC13    | AC12    | AC11    | AC10    | AC9     | AC8     |
| 13h PLL V        | W     | FP7     | FP6     | FP5     | FP4     | FP3     | FP2     | FP1     | FP0     |
| 13h PLL V        | R     | AC7     | AC6     | AC5     | AC4     | AC3     | AC2     | AC1     | AC0     |
| 14h TX I         | W     | TXSM1   | TXSM0   | TXDI    | TME     | FS      | FDP2    | FDP1    | FDP0    |
| 15h TX II        | W     | --      | PDV1    | PDV0    | FD4     | FD3     | FD2     | FD1     | FD0     |
| 16h Delay I      | W     | DPR2    | DPR1    | DPR0    | TDL1    | TDL0    | PDL2    | PDL1    | PDL0    |
| 17h Delay II     | W     | WSEL2   | WSEL1   | WSEL0   | AGC_D1  | AGC_D0  | RS_DLY2 | RS_DLY1 | RS_DLY0 |

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p13_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

| 18h RX                             | W   | --    | RXSM1   | RXSM0   | FC    | RXDI   | DMG   | BWS   | ULS   |
|------------------------------------|-----|-------|---------|---------|-------|--------|-------|-------|-------|
| 19h RX Gain I                      | R/W | MVGS  | --      | IGC     | MGC1  | MGC0   | LGC2  | LGC1  | LGC0  |
| 1Ah RX Gain II                     | W   | RH7   | RH6     | RH5     | RH4   | RH3    | RH2   | RH1   | RH0   |
| 1Bh RX Gain III                    | W   | RL7   | RL6     | RL5     | RL4   | RL3    | RL2   | RL1   | RL0   |
| 1Ch RX Gain IV                     | W   | ENGC  | --      | --      | --    | MHC    | LHC1  | LHC0  | VGCE  |
| 1Dh RSSI Threshold                 | W   | RTH7  | RTH6    | RTH5    | RTH4  | RTH3   | RTH2  | RTH1  | RTH0  |
| 1Dh RSSI Threshold                 | R   | ADC7  | ADC6    | ADC5    | ADC4  | ADC3   | ADC2  | ADC1  | ADC0  |
| 1Eh ADC                            | W   | RSM1  | RSM0    | ERSS    | FSARS | --     | XADS  | RSS   | CDM   |
| 1Fh Code I                         | W   | --    | MCS     | WHTS    | FECS  | CRCS   | IDL   | PML1  | PML0  |
| 20h Code II                        | W   | --    | DCL2    | DCL1    | DCL0  | ETH1   | ETH0  | PMD1  | PMD0  |
| 21h Code III                       | W   | --    | WS6     | WS5     | WS4   | WS3    | WS2   | WS1   | WS0   |
| 22h IF Calibration I               | W   | --    | --      | --      | MFBS  | MFB3   | MFB2  | MFB1  | MFB0  |
| 22h IF Calibration I               | R   | --    | --      | --      | FBCF  | FB3    | FB2   | FB1   | FB0   |
| 23h IF Calibration II              | R   | --    | --      | --      | FCD4  | FCD3   | FCD2  | FCD1  | FCD0  |
| 24h VCO current Calibration        | W   | --    | --      | VCCS    | MVCS  | VCOC3  | VCOC2 | VCOC1 | VCOC0 |
| 24h VCO current Calibration        | R   | --    | --      | --      | FVC   | VCB3   | VCB2  | VCB1  | VCB0  |
| 25h VCO Single band Calibration I  | W   | --    | --      | --      | --    | MVBS   | MVB2  | MVB1  | MVB0  |
| 25h VCO Single band Calibration I  | R   | --    | --      | DVT1    | DVT0  | VBCF   | VB2   | VB1   | VB0   |
| 26h VCO Single band Calibration II | W   | --    | --      | VTH2    | VTH1  | VTH0   | VTL2  | VTL1  | VTL0  |
| 27h Battery detect                 | W   | RGS   | RGV1    | RGV0    | --    | BVT2   | BVT1  | BVT0  | BDS   |
| 27h Battery detect                 | R   | RGS   | RGV1    | RGV0    | BDF   | BVT2   | BVT1  | BVT0  | BDS   |
| 28h TX test                        | W   | --    | --      | TXCS    | PAC1  | PAC0   | TBG2  | TBG1  | TBG0  |
| 29h Rx DEM test I                  | W   | DMT   | DCM1    | DCM0    | MLP1  | MLP0   | SLF2  | SLF1  | SLF0  |
| 2Ah Rx DEM test II                 | W   | DCV7  | DCV6    | DCV5    | DCV4  | DCV3   | DCV2  | DCV1  | DCV0  |
| 2Bh CPC                            | W   | --    | --      | --      | --    | --     | --    | CPC1  | CPC0  |
| 2Ch Crystal test                   | W   | --    | --      | --      | --    | DBD    | XCC   | XCP1  | XCP0  |
| 2Dh PLL test                       | W   | --    | PME     | PRRC1   | PRRC0 | PRIC1  | PRIC0 | SDPW  | NSDO  |
| 2Eh VCO test I                     | W   | --    | --      | --      | TLB   | TLB    | RLB   | RLB   | VCBS  |
| 2Fh VCO test II                    | W   | --    | --      | --      | --    | RFT3   | RFT2  | RFT1  | RFT0  |
| 30h IFAT                           | W   | IGFI2 | IGFI1   | IGFI0   | IGFQ2 | IGFQ1  | IGFQ0 | IFBC  | LIMC  |
| 31h RScale                         | R/W | RSC7  | RSC6    | RSC5    | RSC4  | RSC3   | RSC2  | RSC1  | RSC0  |
| 32h Filter test                    | W   | FT7   | FT6     | FT5     | FT4   | FT3    | FT2   | FT1   | FT0   |

Legend: -- = unimplemented

![figure](A7105_Datasheet_v1.4_artifacts/p14_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

## 9.2 Control register description

## 9.2.1 Mode Register (Address: 00h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode   | R     | --      | FECF    | CRCF    | CER     | XER     | PLLER   | TRSR    | TRER    |
| Mode   | W     | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  |
| Reset  |       | --      | --      | --      | --      | --      | --      | --      | --      |

RESETN: Write to this register by 0x00 to issue reset command, then it is auto clear

## FECF: FEC flag.

[0]: FEC pass. [1]: FEC error. (FECF is read only, it is updated internally while receiving every packet.)

## CRCF: CRC flag.

[0]: CRC pass. [1]: CRC error. (CRCF is read only, it is updated internally while receiving every packet.)

## CER: RF chip enable status.

[0]: RF chip is disabled. [1]: RF chip is enabled.

## XER: Internal crystal oscillator enabled status.

[0]: Crystal oscillator is disabled. [1]: Crystal oscillator is enabled.

## PLLE: PLL enabled status.

[0]: PLL is disabled. [1]: PLL is enabled.

## TRER: TRX state enabled status.

[0]: TRX is disabled. [1]: TRX is enabled.

## TRSR: TRX Status Register.

[0]: RX state. [1]: TX state.

Serviceable if TRER=1 (TRX is enable).

## 9.2.2 Mode Control Register (Address: 01h)

| Name           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode Control I | R     | DDPC    | ARSSI   | AIF     | DFCD    | WWSE    | FMT     | FMS     | ADCM    |
| Mode Control I | W     | DDPC    | ARSSI   | AIF     | CD      | WWSE    | FMT     | FMS     | ADCM    |
| Reset          |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

DDPC (Direct mode data pin control): In Direct mode, If DDPC=1, MCU delivers / receives raw data of packet via SDIO pin instead of GIO1 or GIO2 pin.

[0]: Disable. [1]: Enable.

## ARSSI: Auto RSSI measurement while entering RX mode.

[0]: Disable. [1]: Enable.

AIF (Auto IF Offset): RF LO frequency will auto offset one IF frequency while entering RX mode.

[0]: Disable. [1]: Enable.

CD / DFDCD: DFDCD (Data Filter by CD): The received packet will be filtered out if CD is inactive.

[0]: Disable. [1]: Enable.

CD (Read only): Carrier detector signal.

[0]: Input power below threshold. [1]: Input power above threshold.

WWSE: Reserved for internal usage only. Shall be set to [0].

FMT: Reserved for internal usage only. Shall be set to [0].

FMS: Direct/FIFO mode select.

[0]: Direct mode. [1]: FIFO mode.

![figure](A7105_Datasheet_v1.4_artifacts/p15_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

## ADCM: ADC measurement enable (Auto clear when done).

[0]: Disable measurement or measurement finished. [1]: Enable measurement.

| ADCM   | A7105 @ Standby mode   | A7105 @ RX mode              |
|--------|------------------------|------------------------------|
| [0]    | Disable ADC            | Disable ADC                  |
| [1]    | No function            | Measure RSSI, carrier detect |

Refer to chapter 17 for details.

## 9.2.3 Calibration Control Register (Address: 02h)

| Name            | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode Control II | R/W   | --      | --      | --      | --      | --      | VCC     | VBC     | FBC     |
| Reset           |       | --      | --      | --      | --      | --      | 0       | 0       | 0       |

VCC: VCO Current calibration enable (Auto clear when done).

[0]: Disable. [1]: Enable.

VBC: VCO Bank calibration enable (Auto clear when done).

[0]: Disable. [1]: Enable.

FBC: IF Filter Bank calibration enable (Auto clear when done).

[0]: Disable. [1]: Enable.

## 9.2.4 FIFO Register I (Address: 03h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| FIFO I | W     | FEP7    | FEP6    | FEP5    | FEP4    | FEP3    | FEP2    | FEP1    | FEP0    |
| Reset  |       | 0       | 0       | 1       | 1       | 1       | 1       | 1       | 1       |

FEP [7:0]: FIFO End Pointer for TX FIFO and Rx FIFO.

Refer to chapter 16 for details.

## 9.2.5 FIFO Register II (Address: 04h)

| Name    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| FIFO II | W     | FPM1    | FPM0    | PSA5    | PSA4    | PSA3    | PSA2    | PSA1    | PSA0    |
| Reset   |       | 0       | 1       | 0       | 0       | 0       | 0       | 0       | 0       |

FPM [1:0]: FIFO Pointer Margin

PSA [5:0]: Used for Segment FIFO.

Refer to chapter 16 for details.

## 9.2.6 FIFO DATA Register (Address: 05h)

| Name      | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| FIFO DATA | R/W   | FIFO7   | FIFO6   | FIFO5   | FIFO4   | FIFO3   | FIFO2   | FIFO1   | FIFO0   |
| Reset     |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

FIFO [7:0]: FIFO data. TX FIFO (Write only) and RX FIFO (Read only).

TX FIFO and RX FIFO share the same address (05h). Refer to chapter 16 for details.

## 9.2.7 ID DATA Register (Address: 06h)

| Name    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| ID DATA | R/W   | ID7     | ID6     | ID5     | ID4     | ID3     | ID2     | ID1     | ID0     |
| Reset   |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

![figure](A7105_Datasheet_v1.4_artifacts/p16_pic1.png)

Logo

## ID [7:0]: ID data.

When this address is accessed, ID Data is input or output sequential (ID Byte 0,1, 2 and 3) corresponding to Write or Read. Recommend to set ID Byte 0 = 5xh or Axh.

Refer to section 10.6 for details.

## 9.2.8 RC OSC Register I (Address: 07h)

| Name     | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RC OSC I | R     |         |         | RCOC5   | RCOC4   | RCOC3   | RCOC2   | RCOC1   | RCOC0   |
| RC OSC I | W     | WWS_SL7 | WWS_SL6 | WWS_SL5 | WWS_SL4 | WWS_SL3 | WWS_SL2 | WWS_SL1 | WWS_SL0 |
| Reset    |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

RCOC [5:0]: Reserved for internal usage only.

## 9.2.9 RC OSC Register II (Address: 08h)

| Name      | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RC OSC II | W     | WWS_SL9 | WWS_SL8 | WWS_AC5 | WWS_AC4 | WWS_AC3 | WWS_AC2 | WWS_AC1 | WWS_AC0 |
| Reset     |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

WWS\_AC [5:0]: Reserved for internal usage only.

WWS\_SL [9:0]: Reserved for internal usage only.

## 9.2.10 RC OSC Register III (Address: 09h)

| Name       | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RC OSC III | W     | BBCKS1  | BBCKS0  | --      | --      | --      | RCOSC_E | TSEL    | TWWS_E  |
| Reset      |       | 0       | 0       | --      | --      | --      | 1       | 0       | 1       |

BBCKS [1:0]: Clock select for internal digital block Recommend BBCKS = [00]

[00]: FSYCK / 8. [01]: FSYCK / 16. [10]: FSYCK / 32. [11]: FSYCK / 64.

RCOSC\_E: RC-oscillator enable. Reserved for internal usage only.

[0]: Disable. [1]: Enable.

TSEL: Timer select for TWWS function. Reserved for internal usage only.

[0]: Use WWS\_AC. [1]: Use WWS\_SL.

TWWS\_E: Enable TWWS function. Reserved for internal usage only.

[0]: Disable. [1]: Enable.

## 9.2.11 CKO Pin Control Register (Address: 0Ah)

| Name            | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| CKO Pin Control | W     | ECKOE   | CKOS3   | CKOS2   | CKOS1   | CKOS0   | CKOI    | CKOE    | SCKI    |
| Reset           |       | 1       | 0       | 1       | 1       | 1       | 0       | 1       | 0       |

ECKOE: External Clock Output Enable for CKOS [3:0]= [0100] ~ [0111].

[0]: Disable. [1]: Enable.

## CKOS [3:0]: CKO pin output select.

[0000]: DCK (TX data clock) in TX mode, RCK (RX recovery clock) in RX mode.

[0001]: DCK (TX data clock) in TX mode, RCK (RX recovery clock) in RX mode.

[0010]: FPF (FIFO pointer flag).

[0011]: EOP, EOVBC, EOFBC, EOADC, EOVCC, OKADC (Internal usage only).

[0100]: External clock output= FSYCK.

[0101]: External clock output / 2= FSYCK / 2.

[0110]: External clock output / 4= FSYCK / 4.

[0111]: External clock output / 8= FSYCK / 8.

[1xxx]: Reserved.

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p17_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

CKOI: CKO pin output signal invert.

[0]: Non-inverted output. [1]: Inverted output.

CKOE: CKO pin Output Enable.

[0]: High Z. [1]: Enable.

SCKI: SPI clock input invert.

[0]: Non-inverted input. [1]: Inverted input.

## 9.2.12 GIO1 Pin Control Register I (Address: 0Bh)

| Name               | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| GIO1 Pin Control I | W     | --      | --      | GIO1S3  | GIO1S2  | GIO1S1  | GIO1S0  | GIO1I   | GIO1OE  |
| Reset              |       | --      | --      | 0       | 0       | 0       | 0       | 0       | 1       |

## GIO1S [3:0]: GIO1 pin function select.

| GIO1S [3:0]   | TX state                                    | RX state                                    |
|---------------|---------------------------------------------|---------------------------------------------|
| [0000]        | WTR (Wait until TX or RX finished)          | WTR (Wait until TX or RX finished)          |
| [0001]        | EOAC (end of access code)                   | FSYNC (frame sync)                          |
| [0010]        | TMEO (TX modulation enable)                 | CD (carrier detect)                         |
| [0011]        | Preamble Detect Output (PMDO)               | Preamble Detect Output (PMDO)               |
| [0100]        | (Reserved.)                                 | (Reserved.)                                 |
| [0101]        | In phase demodulator input (DMII)           | In phase demodulator input (DMII)           |
| [0110]        | SDO (4 wires SPI data out)                  | SDO (4 wires SPI data out)                  |
| [0111]        | TRXD In/Out (Direct mode)                   | TRXD In/Out (Direct mode)                   |
| [1000]        | RXD (Direct mode)                           | RXD (Direct mode)                           |
| [1001]        | TXD (Direct mode)                           | TXD (Direct mode)                           |
| [1010]        | In phase demodulator external input (EXDI0) | In phase demodulator external input (EXDI0) |
| [1011]        | External FSYNC input in RX direct mode      | External FSYNC input in RX direct mode      |
| [11xx]        | (Inhibited.)                                | (Inhibited.)                                |

GIO1I: GIO1 pin output signal invert.

[0]: Non-inverted output. [1]: Inverted output.

GIO1OE: GIO1pin output enable.

[0]: High Z. [1]: Enable.

![figure](A7105_Datasheet_v1.4_artifacts/p18_pic1.png)

Logo

## 9.2.13 GIO2 Pin Control Register II (Address: 0Ch)

| Name                | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| GIO2 Pin Control II | W     | --      | --      | GIO2S3  | GIO2S2  | GIO2S1  | GIO2S0  | GIO2I   | GIO2OE  |
| Reset               |       | --      | --      | 0       | 1       | 0       | 0       | 0       | 1       |

## GIO2S [3:0]: GIO2 pin function select.

| GIO2S   | TX state                                            | RX state                                            |
|---------|-----------------------------------------------------|-----------------------------------------------------|
| [0000]  | WTR (Wait until TX or RX finished)                  | WTR (Wait until TX or RX finished)                  |
| [0001]  | EOAC (end of access code)                           | FSYNC (frame sync)                                  |
| [0010]  | TMEO (TX modulation enable)                         | CD (carrier detect)                                 |
| [0011]  | Preamble Detect Output (PMDO)                       | Preamble Detect Output (PMDO)                       |
| [0100]  | (Reserved.)                                         | (Reserved.)                                         |
| [0101]  | Quadrature phase demodulator input (DMIQ)           | Quadrature phase demodulator input (DMIQ)           |
| [0110]  | SDO (4 wires SPI data out)                          | SDO (4 wires SPI data out)                          |
| [0111]  | TRXD In/Out (Direct mode)                           | TRXD In/Out (Direct mode)                           |
| [1000]  | RXD (Direct mode)                                   | RXD (Direct mode)                                   |
| [1001]  | TXD (Direct mode)                                   | TXD (Direct mode)                                   |
| [1010]  | Quadrature phase demodulator external input (EXDI1) | Quadrature phase demodulator external input (EXDI1) |
| [1011]  | External FSYNC input in RX direct mode              | External FSYNC input in RX direct mode              |
| [11xx]  | (Inhibited.)                                        | (Inhibited.)                                        |

GIO2I: GIO2 pin output signal invert.

[0]: Non-inverted output. [1]: Inverted output.

GIO2OE: GIO2 pin Output Enable.

[0]: High Z. [1]: Enable.

## In TX mode

![figure](A7105_Datasheet_v1.4_artifacts/p18_pic2.png)

Electrical diagram

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p19_pic1.png)

Logo

## In RX mode

![figure](A7105_Datasheet_v1.4_artifacts/p19_pic2.png)

Electrical diagram

## 9.2.14 Clock Register (Address: 0Dh)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Clock  | R/W   | GRC3    | GRC2    | GRC1    | GRC0    | CSC1    | CSC0    | CGS     | XS      |
| Reset  |       | 1       | 1       | 1       | 1       | 0       | 1       | 0       | 1       |

Refer to chapter 14 for details.

## CGS: Clock generator enable. Recommend CGS = [0]

[0]: Disable. [1]: Enable.

| CGS = 0 (recommend)              | CGS = 1        |
|----------------------------------|----------------|
| Disable internal 32MHz PLL clock | FMCLK = 32 MHz |

## XS: Crystal oscillator select. Recommend XS = [1]

[0]: External clock. [1]: Crystal.

## GRC [3:0]: Clock generation reference counter.

| GRC[3:0]                       | Note                   |
|--------------------------------|------------------------|
| Don't care                     | Recommend when CGS = 0 |
| FXTAL x (DBL+1) / (GRC+1) = 2M | When CGS = 1           |

## CSC [1:0]: system clock Fsyck divider select.

| CSC [1:0]      | System Clock FSYCK   | Note                            |
|----------------|----------------------|---------------------------------|
| 00             |                      | FMYCK                           |
| 01 (Recommend) | FMYCK / 2            | FSYCK is used to determine      |
| 10             |                      | 2. ADC clock (1Eh)              |
| 11             |                      | 3. Internal digital clock (09h) |
|                | FMYCK / 4            | 4. CKO pin (0Ah)                |

## 9.2.15 Data Rate Register (Address: 0Eh)

| Name      | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Data Rate | R/W   | SDR7    | SDR6    | SDR5    | SDR4    | SDR3    | SDR2    | SDR1    | SDR0    |
| Reset     |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

SDR [7:0]: Data rate division selection.

Data rate = FSYCK / 32 / (SDR [7:0]+1). Refer to chapter 13 for details.

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p20_pic1.png)

Logo

## 9.2.16 PLL Register I (Address: 0Fh)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL I  | R/W   | CHN7    | CHN6    | CHN5    | CHN4    | CHN3    | CHN2    | CHN1    | CHN0    |
| Reset  |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

CHN [7:0]: LO channel number select.

Refer to chapter 14 for details.

## 9.2.17 PLL Register II (Address: 10h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL II | R     | DBL     | RRC1    | RRC0    | CHR3    | CHR2    | CHR1    | CHR0    | IP8     |
| PLL II | W     | DBL     | RRC1    | RRC0    | CHR3    | CHR2    | CHR1    | CHR0    | BIP8    |
| Reset  |       | 1       | 0       | 0       | 1       | 1       | 1       | 1       | 0       |

DBL: Crystal frequency doubler selection. Recommend DBL = [1]

[0]: Disable. FXREF = FXTAL. Enable. FXREF =2 * FXTAL.

RRC [1:0]: RF PLL reference counter setting.

CHR [3:0]: PLL channel step setting.

Refer to chapter 14 for details.

## 9.2.18 PLL Register III (Address: 11h)

| Name    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL III | R     | IP7     | IP6     | IP5     | IP4     | IP3     | IP2     | IP1     | IP0     |
| PLL III | W     | BIP7    | BIP6    | BIP5    | BIP4    | BIP3    | BIP2    | BIP1    | BIP0    |
| Reset   |       | 0       | 1       | 0       | 0       | 1       | 0       | 1       | 1       |

BIP [8:0]: LO base frequency integer part setting. Recommend BIP[8:0] = [0x04B]

BIP [8:0] are from address (0Fh) and (10h),

IP [8:0]: LO frequency integer part value.

IP [8:0] are from address (0Fh) and (10h),

Refer to chapter 14 for details.

## 9.2.19 PLL Register IV (Address: 12h)

| Name   | R/W   | Bit 7    | Bit 6     | Bit 5     | Bit 4    | Bit 3      | Bit 2     | Bit 1   | Bit 0   |
|--------|-------|----------|-----------|-----------|----------|------------|-----------|---------|---------|
| PLL IV | R     | ---/FP15 | AC14/FP14 | AC13/FP13 | AC12/P12 | AC11/ FP11 | AC10/FP10 | AC9/FP9 | AC8/FP8 |
| PLL IV | W     | BFP15    | BFP14     | BFP13     | BFP12    | BFP11      | BFP10     | BFP9    | BFP8    |
| Reset  |       | 0        | 0         | 0         | 0        | 0          | 0         | 0       | 0       |

## 9.2.20 PLL Register V (Address: 13h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL V  | R     | AC7/FP7 | AC6/FP6 | AC5/FP5 | AC4/FP4 | AC3/FP3 | AC2/FP2 | AC1/FP1 | AC0/FP0 |
| PLL V  | W     | BFP7    | BFP6    | BFP5    | BFP4    | BFP3    | BFP2    | BFP1    | BFP0    |
| Reset  |       | 0       | 0       | 0       | 0       | 0       | 0       | 1       | 1       |

BFP [15:0]: LO base frequency fractional part setting. Recommend BFP[15:0] = [0x0002]

BFP [15:0] are from address (11h) and (12h),

AC [14:0] (Read): Auto Frequency compensation value (if FC (18h) =1).

FP [15:0] (Read): LO frequency fractional part setting.

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p21_pic1.png)

Logo

Refer to chapter 14 for details.

## 9.2.21 TX Register I (Address: 14h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| TX I   | W     | TXSM1   | TXSM0   | TXDI    | TME     | FS      | FDP2    | FDP1    | FDP0    |
| Reset  |       | 0       | 0       | 0       | 1       | 0       | 1       | 1       | 0       |

TXSM [1:0]: Moving average for non-filter select. Recommend TXSM = [00]

[00]: not average. [01]: 2 bit average. [10]: 4 bit average. [11]: 8 bit average

TXDI: TX data invert. Recommended TXDI = [0].

[0]: Non-invert. [1]: Invert.

TIME: TX modulation enable.

[0]: Disable. [1]: Enable.

FS: Filter select. Recommend FS = [0]

Gaussian filter (BT=0.7).

[0]: disable. [1]: enable.

FDP [2:0]: Frequency deviation power setting. Refer to control register (15h). Recommend FDP = [110].

## 9.2.22 TX Register II (Address: 15h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| TX II  | W     | --      | PDV1    | PDV0    | FD4     | FD3     | FD2     | FD1     | FD0     |
| Reset  |       | --      | 0       | 0       | 0       | 1       | 0       | 1       | 1       |

PDV [1:0]: Reserved for internal usage only. Shall be set to [01].

FD [4:0]: Frequency deviation setting.

FDEV= FPFD x 127 x (FD [4:0] + 1) x 2 (FDP [2:0]) / 2 24.

Where FPFD= FXTAL * (DBL+1) / (RRC [1:0]+1), PLL comparison frequency.

| Data Rate (Kbps)   | FPFD   | FDP [2:0]   | PDV [1:0]   | FD[4:0]        | Fdev (KHz)   |
|--------------------|--------|-------------|-------------|----------------|--------------|
| <= 50Kbps          | 12MHz  | 110b        | 01b         | 10110b (0x16)  | 122          |
| <= 50Kbps          | 16MHz  | 110b        | 01b         | 0111b (0x0F)   | 124          |
| <= 50Kbps          | 24MHz  | 110b        | 01b         | 0101b (0x0A)   | 127          |
| <= 50Kbps          | 32MHz  | 110b        | 01b         | 00111b (0x07)  | 124          |
| Data Rate (Kbps)   | FPFD   | FDP [2:0]   | PDV [1:0]   | FD[4:0]        | Fdev (KHz)   |
| > 50Kbps           | 16MHz  | 110b        | 01b         | 10111b (0x17)  | 186          |
| > 50Kbps           | 24MHz  | 110b        | 01b         | 0111b (0x0F)   | 186          |
| > 50Kbps           | 32MHz  | 110b        | 01b         | 0101l b (0x0B) | 186          |

## 9.2.23 Delay Register I (Address: 16h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Delay  | W     | DPR2    | DPR1    | DPR0    | TDL1    | TDL0    | PDL2    | PDL1    | PDL0    |
| Reset  |       | 0       | 0       | 0       | 1       | 0       | 0       | 1       | 0       |

DPR [2:0]: Delay scale. Recommend DPR = [000].

TDL [1:0]: Delay for TX settling from WPLL to TX.

Delay= 20 * (TDL [1:0]+1)*(DPR [2:0]+1) us.

|   DPR [2:0] |   TDL [1:0] | WPLL to TX   | Note      |
|-------------|-------------|--------------|-----------|
|         000 |          00 | 20 us        |           |
|         000 |          01 | 40 us        |           |
|         000 |          10 | 60 us        | Recommend |
|         000 |          11 | 80 us        |           |

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p22_pic1.png)

Logo

## PDL [2:0]: Delay for TX settling from PLL to WPLL.

Delay= 10+20 * (PDL [2:0]+1)*(DPR [2:0]+1) us.

|   DPR [2:0] |   PDL [2:0] | PLL to WPLL (LO freq. fixed)   | PLL to WPLL (LO freq changed)   | Note   |
|-------------|-------------|--------------------------------|---------------------------------|--------|
|         000 |         001 | 10 us                          | 50 us                           |        |
|         000 |         010 | 10 us                          | 70 us                           |        |
|         000 |         011 | 10 us                          | 90 us                           |        |
|         000 |         100 | 10 us                          | 110 us                          |        |

![figure](A7105_Datasheet_v1.4_artifacts/p22_pic2.png)

Engineering drawing

## 9.2.24 Delay Register II (Address: 17h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Delay  | W     | WSEL2   | WSEL1   | WSEL0   | AGC_D1  | AGC_D0  | RS_DLY2 | RS_DLY1 | RS_DLY0 |
| Reset  |       | 0       | 1       | 0       | 0       | 0       | 0       | 0       | 1       |

WSEL [2:0]: XTAL settling delay setting (200us ~ 2.5ms). Recommend WSEL = [010].

[000]: 200us. [001]: 400us. [010]: 600us. [011]: 800us.

[100]: 1ms. [101]: 1.5ms. [110]: 2ms. [111]: 2.5ms.

![figure](A7105_Datasheet_v1.4_artifacts/p22_pic3.png)

Electrical diagram

AGC\_D [1:0]: AGC delay settling Recommend AGC\_D[1:0] = [00].

[00]: 10us. [01]: 20us. [10]: 30us. [11]: 40us.

RS\_DLY [2:0]: RSSI measurement delay (10us ~ 80us), Recommend RS\_DLY = [000].

[000]: 10us. [001]: 20us. [010]: 30us. [011]: 40us.

[100]: 50us. [101]: 60us. [110]: 70us. [111]: 80us.

## 9.2.25 RX Register (Address: 18h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RX     | W     | --      | RXSM1   | RXSM0   | FC      | RXDI    | DMG     | BWS     | ULS     |
| Reset  |       | --      | 1       | 0       | 0       | 0       | 0       | 1       | 0       |

RXSM0: Reserved for internal usage only. Shall be set to [1].

RXSM1: Reserved for internal usage only. Shall be set to [1].

FC: Frequency compensation select.

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p23_pic1.png)

Logo

[0]: Disalbe . [1]: Enable.

Refer to section 14.4 for details.

RXDI: RX data output invert. Recommend RXDI = [0].

[0]: Non-inverted output. [1]: Inverted output.

DMG: Reserved for internal usage only. Shall be set to [0].

BWS: BPF bandwidth select. Recommend BWS = [1].

[0]: 250KHz. [1]: 500KHz.

| Data Rate (Kbps)   |   BWS | Note           |
|--------------------|-------|----------------|
| 2~ 500             |     1 | F_{IF}= 500KHz |

ULS: RX Up/Low side band select.

[0]: Up side band, [1]: Low side band.

Refer to section 14.2 for details.

## 9.2.26 RX Gain Register I (Address: 19h)

| Name      | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RX Gain I | R/W   | MVGS    | --      | IGC     | MGC1    | MGC0    | LGC2    | LGC1    | LGC0    |
| Reset     |       | 0       | --      | 1       | 0       | 0       | 0       | 0       | 0       |

MVGS: Manual VGA calibrate. Recommend MVGS = [1].

[0]: Auto. [1]: Manual

IGC: Reserved for internal usage only. Shall be set to [0].

MGS [1:0]: Mixer gain. Recommend MGS = [00].

[00]: 24dB. [01]: 18dB. [10]: 12dB. [11]: 6dB.

LGS [2:0]: LNA gain. Recommend LGS = [000].

[000]: 24dB. [001]: 18dB. [010]: 12dB. [011]: 6dB. [1XX]: 0dB.

## 9.2.27 RX Gain Register II (Address: 1Ah)

| Name       | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RX Gain II | R/W   | RH7     | RH6     | RH5     | RH4     | RH3     | RH2     | RH1     | RH0     |
| Reset      |       | 0       | 0       | 0       | 0       | 1       | 0       | 1       | 0       |

RH [7:0]: Reserved for internal usage only.

## 9.2.28 RX Gain Register III (Address: 1Bh)

| Name        | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RX Gain III | W     | RL7     | RL6     | RL5     | RL4     | RL3     | RL2     | RL1     | RL0     |
| Reset       |       | 1       | 0       | 1       | 1       | 0       | 1       | 0       | 0       |

RL [7:0]: Reserved for internal usage only.

## 9.2.29 RX Gain Register IV (Address: 1Ch)

| Name        | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RX Gain III | W     | ENGC    |         |         |         | MHC     | LHC1    | LHC0    | VGCE    |
| Reset       |       | 1       |         |         |         | 1       | 1       | 1       | 0       |

ENGC: Reserved for internal usage only. Shall be set to [0]

MHC: Reserved for internal usage only. Shall be set to [1].

LHC: Reserved for internal usage only. Shall be set to [01].

VGCE: Reserved for internal usage only. Shall be set to [0]

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p24_pic1.png)

Logo

## 9.2.30 RSSI Threshold Register (Address: 1Dh)

| Name           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RSSI Threshold | R     | ADC7    | ADC6    | ADC5    | ADC4    | ADC3    | ADC2    | ADC1    | ADC0    |
| RSSI Threshold | W     | RTH7    | RTH6    | RTH5    | RTH4    | RTH3    | RTH2    | RTH1    | RTH0    |
| Reset          |       | 1       | 0       | 0       | 1       | 0       | 0       | 0       | 1       |

RTH [7:0]: Carrier detect threshold.

Refer to Chapter 17 for details.

ADC [7:0]: ADC output value for RSSI measurement.

ADC input voltage= 1.2 * ADC [7:0] / 256 V. Refer to chapter 17 for details.

9.2.31 ADC Control Register (Address: 1Eh)

| Name        | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| ADC Control | W     | RSM1    | RSM0    | ERSS    | FSARS   | --      | XADS    | RSS     | CDM     |
| Reset       |       | 0       | 1       | 0       | 1       | --      | 0       | 1       | 1       |

RSM [1:0]: RSSI margin = RTH - RTL. Recommend RSM = [11].

[00]: 5. [01]: 10. [10]: 15. [11]: 20.

Refer to Chapter 17 for details.

ERSS: End for RSSI measurement

[0]: RSSI measurement continues until leave off RX mode.

[1]: RSSI measurement will end when carrier detected and ID code word received.

FSARS: ADC clock select. Recommend FSARS = [0].

[0]: 4MHz. [1]: 8MHz.

XADS: ADC input signal select.

[0]: Convert RSS signal. [1]: Reserved for internal usage.

RSSI: RSSI measurement select.

[0]: Reserved for internal usage. [1]: RSSI or carrier-detect measurement.

CDM: RSSI measurement mode.

[0]: Single mode. [1]: Continuous mode.

9.2.32 Code Register I (Address: 1Fh)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Code I | W     | --      | MCS     | WHTS    | FECS    | CRCS    | IDL     | PML1    | PML0    |
| Reset  |       | --      | 0       | 0       | 0       | 0       | 1       | 1       | 1       |

WHTS: Data whitening (Data Encryption) select.

[0]: Disable. [1]: Enable.

FECS: FEC select.

[0]: Disable. [1]: Enable.

CRCS: CRC select.

[0]: Disable. [1]: Enable.

IDL: ID code length select. Recommend IDL= [1].

[0]: 2 bytes. [1]: 4 bytes.

PML [1:0]: Preamble length select. Recommend PML= [11].

[00]: 1 byte. [01]: 2 bytes. [10]: 3 bytes. [11]: 4 bytes.

Refer to chapter 16 for details.

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p25_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

## 9.2.33 Code Register II (Address: 20h)

| Name    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Code II | W     | --      | DCL2    | DCL1    | DCL0    | ETH1    | ETH0    | PMD1    | PMD0    |
| Reset   |       | --      | 1       | 1       | 1       | 0       | 1       | 1       | 1       |

DCL [2:0]: Demodulator DC estimation average mode. Recommend DCL[2:0] = [001]

ETH [1:0]: ID code error tolerance. Recommend ETH = [01].

[00]: 0 bit, [01]: 1 bit. [10]: 2 bits. [11]: 3 bits.

PMD [1:0]: Preamble pattern detection length.

[00]: 0bit. [01]: 4bits. [10]: 8bits. [11]: 16bits.

| Data Rate (Kbps)   |   PMD[1:0] | Note                    |
|--------------------|------------|-------------------------|
| 2 ~ 125            |         11 | Also refer to addr. 29h |
| 250 / 500          |         10 |                         |

Refer to chapter 16 for details.

## 9.2.34 Code Register III (Address: 21h)

| Name     | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Code III | W     | --      | WS6     | WS5     | WS4     | WS3     | WS2     | WS1     | WS0     |
| Reset    |       | --      | 0       | 1       | 0       | 1       | 0       | 1       | 0       |

WS [6:0]: Data Whitening seed setting (data encryption key).

Refer to chapter 16 for details.

## 9.2.35 IF Calibration Register II (Address: 22h)

| Name             | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| IF Calibration I | R     |         |         |         | FBCF    | FB3     | FB2     | FB1     | FB0     |
|                  | W     | --      | --      | --      | MFBS    | MFB3    | MFB2    | MFB1    | MFB0    |
| Reset            |       | --      | --      | --      | 0       | 0       | 1       | 1       | 0       |

MFBS: IF filter calibration value select. Recommend MFBS = [0].

[0]: Auto calibration value. [1]: Manual calibration value.

MFB [3:0]: IF filter manual calibration value.

FBCF: IF filter auto calibration flag.

[0]: Pass. [1]: Fail.

FB [3:0]: IF filter calibration value.

MFBS= 0: Auto calibration value (AFB),

MFBS= 1: Manual calibration value (MFB).

Refer to chapter 15 for details.

## 9.2.36 IF Calibration Register II (Address: 23h)

| Name              | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| IF Calibration II | R     | --      | --      |         | FCD4    | FCD3    | FCD2    | FCD1    | FCD0    |
| Reset             |       | --      | --      | --      | --      | --      | --      | --      | --      |

FCD [4:0]: IF filter calibration deviation from goal (Read only).

## 9.2.37 VCO current Calibration Register (Address: 24h)

| Name                    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO current Calibration | R     |         |         |         | FVCC    | VCB3    | VCB2    | VCB1    | VCB0    |
| VCO current Calibration | W     | --      | --      | VCCS    | MVCS    | VOC3    | VCOC2   | VCOC1   | VCOC0   |

![figure](A7105_Datasheet_v1.4_artifacts/p26_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

| Reset   | --   | --   | 0   | 0   | 1   | 0   | 0   | 0   |
|---------|------|------|-----|-----|-----|-----|-----|-----|

VCCS: Reserved for internal usage only. Shall be set [0].

MVCS: VCO current calibration value select. Recommend MVCS = [1].

[0]: Auto calibration value. [1]: Manual calibration value.

VCOC [3:0]: VCO current manual calibration value. Recommend VCOC = [011].

FVCC: VCO current auto calibration flag.

[0]: Pass. [1]: Fail.

VCB [3:0]: VCO current calibration value.

MVCS= 0: Auto calibration value (VCB).

MVCS= 1: Manual calibration value (VCOC).

Refer to chapter 15 for details.

## 9.2.38 VCO Single band Calibration Register I (Address: 25h)

| Name                          | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO Single band Calibration I | R     | --      | --      | DVT1    | DVT0    | VBCF    | VB2     | VB1     | VB0     |
| VCO Single band Calibration I | W     | --      | --      | --      | --      | MVBS    | MVB2    | MVB1    | MVB0    |
| Reset                         |       | --      | --      | --      | --      | 0       | 1       | 0       | 0       |
| Reset                         |       | --      | --      | --      | --      | 0       | 1       | 0       | 0       |

MVBS: VCO bank calibration value select. Recommend MVBS = [0].

[0]: Auto calibration value. [1]: Manual calibration value.

MVB [2:0]: VCO band manual calibration value.

DVT [1:0]: digital VCO tuning voltage output.

[00]: VT&lt;VTL&lt;VTH. [01]: VTL&lt;VT&lt;VTH. [10]: No used. [11]: VTL&lt;VTH&lt;VT.

VBCF: VCO band auto calibration flag.

[0]: Pass. [1]: Fail.

VB [2:0]: VCO bank calibration value.

MVBS= 0: Auto calibration value (AVB).

MVBS= 1: Manual calibration value (MVB).

Refer to chapter 15 for details.

## 9.2.39 VCO Single band Calibration Register II (Address: 26h)

| Name                           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------------------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO Single band Calibration II | W     | --      | --      | VTH2    | VTH1    | VTH0    | VTL2    | VTL1    | VTL0    |
| Reset                          |       | --      | --      | 1       | 1       | 1       | 0       | 1       | 1       |

VTH [2:0]: VCO tuning voltage upper threshold level setting. Recommend VTH = [111].

[000]: VDD\_A - 0.6V. [001]: VDD\_A - 0.7V. [010]: VDD\_A - 0.8V. [011]: VDD\_A - 0.9V

[100]: VDD\_A - 1.0V. [101]: VDD\_A - 1.1V. [110]: VDD\_A - 1.2V. [111]: VDD\_A - 1.3V

VDD\_A is on chip analog regulator output voltage

VTL [2:0]: VCO tuning voltage lower threshold level setting. Recommend VTL = [011].

[000]: 0.1V. [001]: 0.2V. [010]: 0.3V. [011]: 0.4V.

[100]: 0.5V. [101]: 0.6V. [110]: 0.7V. [111]: 0.8V

## 9.2.40 Battery detect Register (Address: 27h)

| Name           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Battery detect | R     | --      | --      | --      | BDF     | --      | --      | --      | --      |
|                | W     | RGS     | RGV1    | RGV0    | --      | BVT2    | BVT1    | BVT0    | BDS     |

![figure](A7105_Datasheet_v1.4_artifacts/p27_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

| Reset   | 0   | 0   | 0   | --   | 0   | 1   | 1   | 0   |
|---------|-----|-----|-----|------|-----|-----|-----|-----|

RGS: VDD\_D voltage setting in Sleep mode.

[0]: 3/5 * REGI. [1]: 3/4 * REGI.

RGV [1:0]: VDD\_D and VDD\_A voltage setting in non-Sleep mode. Recommend RGV = [00].

[00]: 2.1V. [01]: 2.0V. [10]: 1.9V. [11]: 1.8V.

BVT [2:0]: Battery voltage detect threshold.

[000]: 2.0V. [001]: 2.1V. [010]: 2.2V. [011]: 2.3V.

[100]: 2.4V. [101]: 2.5V. [110]: 2.6V. [111]: 2.7V.

BDS: Battery detect select.

[0]: Disable. [1]: Enable. It will be clear after battery detection done.

BDF: Battery detection flag.

[0]: Battery voltage less than threshold. [1]: Battery voltage greater than threshold.

Refer to chapter 18 for details.

## 9.2.41 TX test Register (Address: 28h)

| Name    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| TX test | W     | --      | --      | TXCS    | PAC1    | PAC0    | TBG2    | TBG1    | TBG0    |
| Reset   |       | --      | --      | 0       | 1       | 0       | 1       | 1       | 1       |

TXCS: TX Current Setting. [0]

PAC [1:0]: PA Current Setting. [10]

TBG [2:0]: TX Buffer Setting. [111]

|   Typical Output Power (dBm) |   Recommended setting - TXCS |   Recommended setting - TBG |   Recommended setting - PAC |   Typical TX current (mA) |
|------------------------------|------------------------------|-----------------------------|-----------------------------|---------------------------|
|                            1 |                            0 |                           7 |                           3 |                        21 |
|                            0 |                            0 |                           7 |                           1 |                        19 |
|                          -10 |                            0 |                           3 |                           1 |                        14 |
|                          -20 |                            0 |                           1 |                           0 |                        13 |

Refer to chapter 19 and A7105 App. Note for more settings.

## 9.2.42 Rx DEM test Register I (Address: 29h)

| Name          | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Rx DEM test I | W     | DMT     | DCM1    | DCM0    | MLP1    | MLP0    | SLF2    | SLF1    | SLF0    |
| Reset         |       | 0       | 1       | 1       | 0       | 0       | 1       | 0       | 0       |

DMT: Reserved for internal usage only. Shall be set to [0].

DCM [1:0]: Demodulator DC estimation mode.

[00]: Fix mode (For testing only). DC level is set by DCV [7:0].

[01]: Preamble hold mode. DC level is preamble average value.

[10]: Average and hold mode. DC level is the average value hold about 8 bit data rate later if preamble is detected.

[11]: Payload average mode (For internal usage). DC level is payload data average.

|   DCM [1:0] | Data Rate (Kbps)   |   DCL[2:0] (20h) | Note        |
|-------------|--------------------|------------------|-------------|
|          01 | 2 ~ 125            |              001 | By Preamble |
|          10 | 250 / 500          |              001 | By ID       |

MLP [1:0]: Reserved for internal usage only. Shall be set to [00].

SLF [2:0]: Reserved for internal usage only. Shall be set to [111].

![figure](A7105_Datasheet_v1.4_artifacts/p28_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

## 9.2.43 Rx DEM test Register II (Address: 2Ah)

| Name           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Rx DEM test II | W     | DCV7    | DCV6    | DCV5    | DCV4    | DCV3    | DCV2    | DCV1    | DCV0    |
| Reset          |       | 1       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

DCV [7:0]: Demodulator fix mode DC value. Recommend DCV = [0x80].

## 9.2.44 Charge Pump Current Register (Address: 2Bh)

| Name                | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Charge Pump Current | W     | --      | --      | --      | --      | --      | --      | CPC1    | CPC0    |
| Reset               |       | --      | --      | --      | --      | --      | --      | 0       | 1       |

CPC [1:0]: Charge pump current setting. Recommend CPC = [11].

[00]: 0.5mA. [01]: 1.0mA. [10]: 1.5mA. [11]: 2.0mA

## 9.2.45 Crystal test Register (Address: 2Ch)

| Name         | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Crystal test | W     | --      | --      | --      | --      | DBD     | XCC     | XCP1    | XCP0    |
| Reset        |       | --      | --      | --      | --      | 0       | 1       | 0       | 1       |

DBD: Reserved for internal usage only. Shall be set to [0].

XCC: Reserved for internal usage only. Shall be set to [0].

XCP [1:0]: Reserved for internal usage only. Shall be set to [01].

## 9.2.46 PLL test Register (Address: 2Dh)

| Name     | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL test | W     | --      | PMPE    | PRRC1   | PRRC0   | PRIC1   | PRIC0   | SDPW    | NSDO    |
| Reset    |       | --      | 1       | 1       | 0       | 1       | 0       | 0       | 0       |

PMPE: Reserved for internal usage only. Shall be set to [1].

PRRC [1:0]: Reserved for internal usage only. Shall be set to [00].

PRIC [1:0]: Reserved for internal usage only. Shall be set to [01].

SDPW: Reserved for internal usage only. Shall be set to [0].

NSDO: Reserved for internal usage only. Shall be set to [1].

9.2.47 VCO test Register I (Address: 2Eh)

| Name       | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO test I | W     | --      | --      | --      | TLB1    | TLB0    | RLB1    | RLB0    | VCBS    |
| Reset      |       | --      | --      | --      | 1       | 1       | 0       | 1       | 0       |

TLB [1:0]: Reserved for internal usage only. Shall be set to [11].

RLB [1:0]: Reserved for internal usage only. Shall be set to [00].

VCBS: Reserved for internal usage only. Shall be set to [0].

## 9.2.48 VCO test Register II (Address: 2Fh)

| Name        | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO test II | W     | --      | --      | --      | --      | RFT3    | RFT2    | RFT1    | RFT0    |
| Reset       |       | --      | --      | --      | --      | 0       | 0       | 0       | 0       |

![figure](A7105_Datasheet_v1.4_artifacts/p29_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

RFT [3:0]: RF analog pin configuration for testing. Recommend RFT= [0000].

## 9.2.49 IFAT Register (Address: 30h)

| Name        | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO test II | W     | IGFI2   | IGFI1   | IGFI0   | IGFQ2   | IGFQ1   | IGFQ0   | IFBC    | LIMC    |
| Reset       |       | 1       | 0       | 0       | 1       | 0       | 0       | 1       | 1       |

IGFI [2:0]: Reserved for internal usage only. Shall be set to [000].

IGFQ [2:0]: Reserved for internal usage only. Shall be set to [000].

IFBC: Reserved for internal usage only. Shall be set to [0].

LIMC: Reserved for internal usage only. Shall be set to [1].

## 9.2.50 RScale Register (Address: 31h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Rscale | W     | RSC7    | RSC6    | RSC5    | RSC4    | RSC3    | RSC2    | RSC1    | RSC0    |
| Reset  |       | 0       | 0       | 0       | 0       | 1       | 1       | 1       | 1       |

RSC [7:0]: Reserved for internal usage only. Shall be set to = [0x0F].

## 9.2.51 Filter test Register (Address: 32h)

| Name        | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Filter test | W     | FT7     | FT6     | FT5     | FT4     | FT3     | FT2     | FT1     | FT0     |
| Reset       |       |         |         |         |         |         |         |         |         |

FT [7:0]: Reserved for internal usage only. Shall be set to = [0x00].

![figure](A7105_Datasheet_v1.4_artifacts/p30_pic1.png)

Logo

## 10. SPI

A7105 only supports one SPI interface with maximum data rate up to 10Mbps. MCU should assert SCS pin low (SPI chip select) to active accessing of A7105. Via SPI interface, user can access control registers and issue Strobe command. Figure 10.1 gives an overview of SPI access manners.

3-wire SPI (SCS, SCK and SDIO) or 4-wire SPI (SCS, SCK, SDIO and GIO1/GIO2) configuration is provided. For 3-wire SPI, SDIO pin is configured as bi-direction to be data input and output. For 4-wire SPI, SDIO pin is data input and GIO1 (or GIO2) pin is data output. In such case, GIO1S (0bh) or GIO2S (0ch) should be set to [0110].

For SPI write operation, SDIO pin is latched into A7105 at the rising edge of SCK. For SPI read operation, if input address is latched by A7105, data output is aligned at falling edge of SCK. Therefore, MCU can latch data output at the rising edge of SCK.

To control A7105's internal state machine, it is very easy to send Strobe command via SPI interface. The Strobe command is a unique command set with total 8 commands. See section 10.3, 10.4 and 10.5 for details.

|            | SPI chip select   | Data In   | Data Out                              |
|------------|-------------------|-----------|---------------------------------------|
| 3-Wire SPI | SCS pin = 0       | SDIO pin  | SDIO pin                              |
| 4-Wire SPI | SCS pin = 0       | SDIO pin  | GIO1 (GIO1S=0110) / GIO2 (GIO2S=0110) |

![figure](A7105_Datasheet_v1.4_artifacts/p30_pic2.png)

Flow chart

Figure 10.1 SPI Access Manners

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p31_pic1.png)

Logo

## 10.1 SPI Format

The first bit (A7) is critical to indicate A7105 the following instruction is 'Strobe command' or 'control register'. See Table 10.1 for SPI format. Based on Table 10.1, To access control registers, just set A7=0, then A6 bit is used to indicate read (A6=1) or write operation (A6=0). See Figure 10.2 (3-wire SPI) and Figure 10.3 (4-wire SPI) for details.

| Address Byte (8 bits) - CMD   | Address Byte (8 bits) - R/W   | Address Byte (8 bits) - Address   | Address Byte (8 bits) - Address   | Address Byte (8 bits) - Address   | Address Byte (8 bits) - Address   | Address Byte (8 bits) - Address   | Data Byte (8 bits) - Data   |   Data Byte (8 bits) - Data |   Data Byte (8 bits) - Data |   Data Byte (8 bits) - Data |   Data Byte (8 bits) - Data |
|-------------------------------|-------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| A7                            | A6                            | A5                                | A4                                | A3                                | A2                                | A1                                | A0                          |                           7 |                           6 |                           5 |                           4 |

Table 10.1 SPI Format

## Address byte:

## Bit 7: Command bit

[0]: Control registers.

[1]: Strobe command.

## Bit 6: R/W bit

[0]: Write data to control register.

[1]: Read data from control register.

Bit [5:0]: Address of control register

## Data Byte:

Bit [7:0]: SPI input or output data, see Figure 10.2 and Figure 10.3 for details.

## 10.2 SPI Timing Characteristic

No matter 3-wire or 4-wire SPI interface is configured, the maximum SPI data rate is 10 Mbps. To active SPI interface, SCS pin must be set to low. For correct data latching, user has to take care hold time and setup time between SCK and SDIO. See Table 10.2 for SPI timing characteristic.

Table 10.2 SPI Timing Characteristic

![figure](A7105_Datasheet_v1.4_artifacts/p31_pic2.png)

Electrical diagram

| Parameter   | Description           |   Min. |   Max. | Unit   |
|-------------|-----------------------|--------|--------|--------|
| F C         | FIFO clock frequency. |        |     10 | MHz    |
| T SE        | Enable setup time.    |     50 |        | ns     |
| T HE        | Enable hold time.     |     50 |        | ns     |
| T SW        | TX Data setup time.   |     50 |        | ns     |
| T HW        | TX Data hold time.    |     50 |        | ns     |
| T DR        | RX Data delay time.   |      0 |     50 | ns     |

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p32_pic1.png)

Logo

## 10.3 SPI Timing Chart

In this section, 3-wire and 4-wire SPI interface read / write timing are described.

## 10.3.1 Timing Chart of 3-wire SPI

Figure 10.2 Read/Write Timing Chart of 3-Wire SPI

![figure](A7105_Datasheet_v1.4_artifacts/p32_pic2.png)

Electrical diagram

## 10.3.2 Timing Chart of 4-wire SPI

Figure 10.3 Read/Write Timing Chart of 4-Wire SPI

![figure](A7105_Datasheet_v1.4_artifacts/p32_pic3.png)

Electrical diagram

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p33_pic1.png)

Logo

## 10.4 Strobe Commands

A7105 supports 8 Strobe commands to control internal state machine for chip's operations. Table 10.3 is the summary of Strobe commands.

Be notice, Strobe command could be defined by 4-bits (A7~A4) or 8-bits (A7~A0). If 8-bits Strobe command is selected, A3 ~ A0 are don't care conditions. In such case, SCS pin can be remaining low for asserting next commands.

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Description - A1   | A0   |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|------|
|                     1 |                     0 |                     0 |                     0 | x                     | X                     | x                  | x    |
|                     1 |                     0 |                     0 |                     1 | x                     | X                     | x                  | x    |
|                     1 |                     0 |                     1 |                     0 | x                     | X                     | x                  | x    |
|                     1 |                     0 |                     1 |                     1 | x                     | X                     | x                  | x    |
|                     1 |                     1 |                     0 |                     0 | x                     | X                     | x                  | x    |
|                     1 |                     1 |                     0 |                     1 | x                     | X                     | x                  | x    |
|                     1 |                     1 |                     1 |                     0 | x                     | X                     | x                  | x    |
|                     1 |                     1 |                     1 |                     1 | x                     | X                     | x                  | x    |

Table 10.3 Strobe Commands by SPI interface

## 10.4.1 Strobe Command - Sleep Mode

Refer to Table 10.3 user can issue 4 bits (1000) Strobe command directly to set A7105 into Sleep mode. Below are the Strobe command table and timing chart.

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Description - A1   | A0   |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|------|
|                     1 |                     0 |                     0 |                     0 | X                     | X                     | x                  | X    |

![figure](A7105_Datasheet_v1.4_artifacts/p33_pic2.png)

Other

Figure 10.4 Sleep mode Command Timing Chart

## 10.4.2 Strobe Command - Idle Mode

Refer to Table 10.3, user can issue 4 bits (1001) Strobe command directly to set A7105 into Idle mode. Below is the Strobe command table and timing chart.

## Strobe Command

| Strobe Command   | Description   |
|------------------|---------------|

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p34_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

|   A7 |   A6 |   A5 |   A4 | A3   | A2   | A1   | A0   |
|------|------|------|------|------|------|------|------|
|    1 |    0 |    0 |    1 | x    | X    | x    | x    |

SCS

SCS

SCK

SCK

SDIO

A7

A6

A5

A4

SDIO

A7

A6

A5

A4

A3

A2

A1

A0

Idle mode Idle mode

Figure 10.5 Idle mode Command Timing Chart

## 10.4.3 Strobe Command - Standby Mode

Refer to Table 10.3, user can issue 4 bits (1010) Strobe command directly to set A7105 into Standby mode. Below is the Strobe command table and timing chart.

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Description - A1   | A0   |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|------|
|                     1 |                     0 |                     1 |                     0 | x                     | X                     | x                  | x    |

SCS

SCS

SCK

SCK

SDIO

A7

A6

A5

A4

SDIO

A7

A6

A5

A4

A3

A2

A1

A0

Standby mode

Standby mode

Figure 10.6 Standby mode Command Timing Chart

## 10.4.4 Strobe Command - PLL Mode

Refer to Table 10.3, user can issue 4 bits (1011) Strobe command directly to set A7105 into PLL mode. Below are the Strobe command table and timing chart.

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Description - A1   | A0   |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|------|
|                     1 |                     0 |                     1 |                     1 | x                     | X                     | x                  | x    |

![figure](A7105_Datasheet_v1.4_artifacts/p35_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

Figure 10.7 PLL mode Command Timing Chart

![figure](A7105_Datasheet_v1.4_artifacts/p35_pic2.png)

Electrical diagram

## 10.4.5 Strobe Command - RX Mode

Refer to Table 10.3, user can issue 4 bits (1100) Strobe command directly to set A7105 into RX mode. Below are the Strobe command table and timing chart.

## Strobe Command

| Strobe Command - A7   | Strobe Command - A6   | Strobe Command - A5   | Strobe Command - A4   | Strobe Command - A3   | Strobe Command - A2   | Strobe Command - A1   | Description - A0   |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|
| 1                     | 1                     | 0                     | 0                     | x                     | X                     | x                     | RX mode            |
| SCS                   |                       |                       |                       |                       |                       | SCS                   |                    |
| SCK                   |                       |                       |                       |                       |                       | SCK                   |                    |
| SDIO                  | A7                    | A6                    | A5                    | A4                    |                       | SDIO                  | A7                 |
|                       |                       |                       |                       |                       |                       |                       | A5                 |
|                       |                       |                       |                       |                       |                       |                       | A4                 |

Figure 10.8 RX mode Command Timing Chart

## 10.4.6 Strobe Command - TX Mode

Refer to Table 10.3, user can issue 4 bits (1101) Strobe command directly to set A7105 into TX mode. Below are the Strobe command table and timing chart.

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Strobe Command - A1   | Description - A0   |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|
|                     1 |                     1 |                     0 |                     1 | x                     | x                     | x                     | TX mode            |

SCS

SCS

SCK

SCK

SDIO

A7

A6

A5

A4

SDIO

A7

A6

TX mode

Figure 10.9 TX mode Command Timing Chart

![figure](A7105_Datasheet_v1.4_artifacts/p36_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

## 10.4.7 Strobe Command - FIFO Write Pointer Reset

Refer to Table 10.3, user can issue 4 bits (1110) Strobe command directly to reset A7105 FIFO write pointer. Below is the Strobe command table and timing chart.

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Description - A1   | A0                       |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|--------------------------|
|                     1 |                     1 |                     1 |                     0 | x                     | x                     | x                  | FIFO write pointer reset |

![figure](A7105_Datasheet_v1.4_artifacts/p36_pic2.png)

Electrical diagram

Figure 10.10 FIFO write pointer reset Command Timing Chart

## 10.4.8 Strobe Command - FIFO Read Pointer Reset

Refer to Table 10.3, user can issue 4 bits (1111) Strobe command directly to reset A7105 FIFO read pointer. Below are the Strobe command table and timing chart.

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Description - A1   | A0                      |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|-------------------------|
|                     1 |                     1 |                     1 |                     1 | x                     | x                     | x                  | FIFO read pointer reset |

Figure 10.11 FIFO read pointer reset Command Timing Chart

![figure](A7105_Datasheet_v1.4_artifacts/p36_pic3.png)

Electrical diagram

## 10.5 Reset Command

In addition to power on reset (POR), MCU could issue software reset to A7105 by setting Mode Register (00h) through SPI interface as shown below. As long as 8-bits address (A7~A0) are delivered zero and data (D7~D0) are delivered zero, A7105 is informed to generate internal signal "RESETN" to initial itself. After reset command, A7105 is in standby mode and calibration procedure shall be issued again.

![figure](A7105_Datasheet_v1.4_artifacts/p37_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

Figure 10.12 Reset Command Timing Chart

![figure](A7105_Datasheet_v1.4_artifacts/p37_pic2.png)

Electrical diagram

## 10.6 ID Accessing Command

A7105 has built-in 32-bits ID Registers for customized identification code. It is accessed via SPI interface. ID length is recommended to be 32 bits by setting IDL (1Fh). Therefore, user can toggle SCS pin to high to terminate ID accessing command when ID data is output completely.

Figure 10.13 and 10.14 are timing charts of 32-bits ID accessing via 3-wire SPI.

## 10.6.1 ID Write Command

User can refer to Figure 10.2 for SPI write timing chart in details. Below is the procedure of ID write command.

Step1: Deliver A7~A0 = 00000110 (A6=0 for write, A5~A0 = 000110 for ID addr, 06h).

Step2: By SDIO pin, deliver 32-bits ID into A7105 in sequence by Data Byte 0 (recommend 5xh or Axh), 1, 2 and 3.

Step3: Toggle SCS pin to high when step2 is completed.

Figure 10.13 ID Write Command Timing Chart

![figure](A7105_Datasheet_v1.4_artifacts/p37_pic3.png)

Electrical diagram

## 10.6.2 ID Read Command

User can refer to Figure 10.2 for SPI read timing chart in details. Below is the procedure of ID read command.

Step1: Deliver A7~A0 = 00000110 (A6=1 for read, A5~A0 = 000110 for ID addr, 06h).

Step2: SDIO pin outputs 32-bits ID in sequence by Data Byte 0, 1, 2 and 3.

Step3: Toggle SCS pin to high when step2 is completed.

![figure](A7105_Datasheet_v1.4_artifacts/p38_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

Figure 10.14 ID Read Command Timing Chart

![figure](A7105_Datasheet_v1.4_artifacts/p38_pic2.png)

Flow chart

## 10.7 FIFO Accessing Command

To use A7105's FIFO mode, enable FMS (01h) =1 via SPI interface. Before TX delivery, just write wanted data into TX FIFO (05h) then issue TX Strobe command. Similarly, user can read RX FIFO (05h) once payload data is received.

MCU can use polling or interrupt scheme to do FIFO accessing. FIFO status can output to GIO1 (or GIO2) pin by setting GIO1S (0Bh) or GIO2S (0Ch).

Figure 10.15 and 10.16 are timing charts of FIFO accessing via 3-wire SPI.

## 10.7.1 TX FIFO Write Command

User can refer to Figure 10.2 for SPI write timing chart in details. Below is the procedure of TX FIFO write command.

Step1: Deliver A7~A0 = 00000101 (A6=0 for write control register and issue FIFO A [5:0] = 05h).

Step2: By SDIO pin, deliver (n+1) bytes TX data into TX FIFO in sequence by Data Byte 0, 1, 2 to n.

Step3: Toggle SCS pin to high when step2 is completed.

Step4: Send Strobe command of TX mode (Figure 10.9) to do TX delivery.

![figure](A7105_Datasheet_v1.4_artifacts/p38_pic3.png)

Flow chart

Figure 10.15 TX FIFO Write Command Timing Chart

## 10.7.2 Rx FIFO Read Command

User can refer to Figure 10.2 for SPI read timing chart in details. Below is the procedure of RX FIFO read command.

Step1: Deliver A7~A0 = 010000101 (A6=1 for read control register and issue FIFO at address 05h).

Step2: SDIO pin outputs RX data from RX FIFO in sequence by Data Byte 0, 1, 2 to n.

Step3: Toggle SCS pin to high when RX FIFO is read completely.

![figure](A7105_Datasheet_v1.4_artifacts/p39_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p39_pic2.png)

Bar chart

Figure 10.16 RX FIFO Read Command Timing Chart

![figure](A7105_Datasheet_v1.4_artifacts/p40_pic1.png)

Logo

## 11. State machine

In chapter 9 and chapter 10, user can not only learn A7105's control registers but also know how to issue Strobe command. From section 10.2 ~ 10.6, it is clear to know configurations of 3-wire SPI and 4-wire SPI, Strobe command, software reset, and how to access ID Registers as well as TX/RX FIFO.

Section 11.1 introduces 7 states of built-in state machine. Combined with Strobe command and accessing control registers, section 11.2, 11.3 and 11.4 demonstrate 3 state diagrams to explain how transitions of A7105's operation.

From accessing data point of view, if FMS=1 (01h), FIFO mode is enabled, otherwise, A7105 is in direct mode. If FMS=1 and FIFO Read/Write in Standby mode, we call it Normal FIFO mode. Otherwise, If FMS=1 and FIFO Read/Write in PLL mode, we called it Quick FIFO mode due to the time reduction of PLL settling. If FMS=1 and FIFO Read/Write in IDLE mode, we called it Power Saving FIFO mode due to the reduction of average current.

|            | SPI chip select   | Data In   | Data Out                              | Operation Mode              | Clock Recovery for Direct Mode   |
|------------|-------------------|-----------|---------------------------------------|-----------------------------|----------------------------------|
| 3-Wire SPI | SCS pin = 0       | SDIO pin  | SDIO pin                              | FIFO (FMS=1) Direct (FMS=0) | CKO pin (CKOS = 0001)            |
| 4-Wire SPI | SCS pin = 0       | SDIO pin  | GIO1 (GIO1S=0110) / GIO2 (GIO2S=0110) | FIFO (FMS=1) Direct (FMS=0) | CKO pin (CKOS = 0001)            |

- (1) Normal FIFO Mode
- (2) Quick FIFO Mode
- (3) Power Saving FIFO Mode
- (4) Quick Direct Mode

(FMS=1 and FIFO R/W @ Standby mode)

(FMS=1 and FIFO R/W @ PLL mode)

(FMS=0 and FIFO R/W @ IDLE mode) read packet @ RX mode)

## 11.1 Key states

A7105 supports 7 key operation states. Those are,

- (1) Standby mode
- (2) Sleep mode
- (3) Idle mode
- (4) PLL mode
- (5) TX mode
- (6) RX mode
- (7) CAL mode

After power on reset or software reset, A7105 is in standby mode. User has to do calibration process because all control registers are in initial values. The calibration process is very easy, user only needs to issue Strobe commands and enable calibration registers. Then, check the calibration flag because it is done automatic by internal state machine. Refer to 11.2, 11.3, 11.4 and chapter 15 for details. After calibration, A7105 is ready to do TX and RX operation.

## 11.1.1 Standby mode

If Standby Strobe command is issued, A7105 enters standby mode automatically. Internal power management is listed below. Be notice, A7105 is in standby mode once power on reset or software reset occurs.

| Standby mode - On Chip Regulator   | Standby mode - Crystal Oscillator   | Standby mode - VCO   | Standby mode - PLL   | Standby mode - RX Circuitry   | Strobe Command - TX Circuitry   |
|------------------------------------|-------------------------------------|----------------------|----------------------|-------------------------------|---------------------------------|
| ON                                 | ON                                  | OFF                  | OFF                  | OFF                           | 1010xxxxb See Figure 10.6       |

![figure](A7105_Datasheet_v1.4_artifacts/p41_pic1.png)

Logo

## 11.1.2 Sleep mode

If Sleep Strobe command is issued, A7105 enters sleep mode automatically. In sleep mode, A7105 still can accept MCU's commands via SPI interface. But, NOT support to Read/Write FIFO. Internal power management is listed below.

| Sleep mode - On Chip Regulator   | Sleep mode - Crystal Oscillator   | Sleep mode - VCO   | Sleep mode - PLL   | Sleep mode - RX Circuitry   | Sleep mode - TX Circuitry   | Strobe Command            |
|----------------------------------|-----------------------------------|--------------------|--------------------|-----------------------------|-----------------------------|---------------------------|
| OFF                              | OFF                               | OFF                | OFF                | OFF                         | OFF                         | 1000xxxxb See Figure 10.4 |

## 11.1.3 Idle mode

If Idle Strobe command is issued, A7105 enters idle mode automatically. In idle mode, A7105 can accept MCU's commands via SPI interface as well as supporting Read/Write FIFO. Internal power management is listed below.

| Idle mode - On Chip Regulator   | Idle mode - Crystal Oscillator   | Idle mode - VCO   | Idle mode - PLL   | Idle mode - RX Circuitry   | Idle mode - TX Circuitry   | Strobe Command            |
|---------------------------------|----------------------------------|-------------------|-------------------|----------------------------|----------------------------|---------------------------|
| ON                              | OFF                              | OFF               | OFF               | OFF                        | OFF                        | 1001xxxxb See Figure 10.5 |

## 11.1.4 PLL mode

If PLL Strobe command is issued, A7105 enters PLL mode automatically. In PLL mode, internal PLL and VCO are both turned on to generate LO (local oscillator) frequency before TX and RX operation. Internal power management is listed below. According to PLL Register I, II, III, IV and V, PLL circuitry is easy to be controlled by user's definition.

| PLL mode - On Chip Regulator   | PLL mode - Crystal Oscillator   | PLL mode - VCO   | PLL mode - PLL   | PLL mode - RX Circuitry   | PLL mode - TX Circuitry   | Strobe Command            |
|--------------------------------|---------------------------------|------------------|------------------|---------------------------|---------------------------|---------------------------|
| ON                             | ON                              | ON               | ON               | OFF                       | OFF                       | 1011xxxxb See Figure 10.7 |

## 11.1.5 TX mode

If TX Strobe command is issued, A7105 enters TX mode automatically for data delivery. Internal power management is listed below.

(1) In FIFO mode, once TX data packet (Preamble + ID + Payload) is delivered, A7105 supports auto-back function to previous state for next delivered packet.

(2) In Direct mode, once TX data packet is delivered, A7105 stays in TX mode. User has to issue Strobe command to back to previous state.

| TX mode - On Chip Regulator   | TX mode - Crystal Oscillator   | TX mode - VCO   | TX mode - PLL   | TX mode - RX Circuitry   | TX mode - TX Circuitry   | Strobe Command              |
|-------------------------------|--------------------------------|-----------------|-----------------|--------------------------|--------------------------|-----------------------------|
| ON                            | ON                             | ON              | ON              | OFF                      | ON                       | (1101xxxx)b See Figure 10.9 |

## 11.1.6 RX mode

If RX Strobe command is issued, A7105 enters RX mode automatically for data receiving. Internal power management is listed below.

![figure](A7105_Datasheet_v1.4_artifacts/p42_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

(1) In FIFO mode, once RX data packet (Preamble + ID + Payload) is received completely, A7105 supports auto-back function to previous state for next receiving packet.

(2) In Direct mode, once RX data packet is received, A7105 stays in RX mode. User has to issue Strobe command to back to previous state.

| RX mode - On Chip Regulator   | RX mode - Crystal Oscillator   | RX mode - VCO   | RX mode - PLL   | RX mode - RX Circuitry   | RX mode - TX Circuitry   | RX mode - Strobe Command    |
|-------------------------------|--------------------------------|-----------------|-----------------|--------------------------|--------------------------|-----------------------------|
| ON                            | ON                             | ON              | ON              | ON                       | OFF                      | (1101xxxx)b See Figure 10.9 |

## 11.1.7 CAL mode

Calibration process shall be done after power on reset or software reset. Calibration items include VCO and IF Filter. It is easy to implement calibration process by Strobe command and enable CALC (02h) control register. See chapter 15 for details.

Be notice, VCO Calibration is only executable in PLL mode. However, IF Filter Calibration can be executed in Standby or PLL mode.

![figure](A7105_Datasheet_v1.4_artifacts/p43_pic1.png)

Logo

## 11.2 Normal FIFO Mode

This mode is suitable for requirement of general purpose applications. After calibration flow, user can issue Strobe command to enter standby mode where write TX FIFO or read RX FIFO. From standby mode to packet transmission, only one Strobe command is needed. Once transmission is done, A7105 is auto back to standby mode. If all packets are finished and deeper power saving is necessary, user can issue Strobe command to ask A7105 staying in sleep mode. Figure 11.1 is the state diagram of Normal FIFO mode.

![figure](A7105_Datasheet_v1.4_artifacts/p43_pic2.png)

Flow chart

- Refer to chapter 16 for definition of RX FIFO Full and TX FIFO Empty.
- See Table 11.3 (next page) for RX-PRDY.

Figure 11.1 State diagram of Normal FIFO Mode

![figure](A7105_Datasheet_v1.4_artifacts/p44_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

From Figure 11.1, when ST5 command is issued for TX operation, see Figure 11.2 for detailed timing. A7105 status can be represented to GIO1 or GIO2 pin to MCU for timing control.

T0-T1: Auto Delay by Register setting

![figure](A7105_Datasheet_v1.4_artifacts/p44_pic2.png)

Electrical diagram

| LO Freq.   | Standby to WPLL   | WPLL to TX   | TX Ready Time   |
|------------|-------------------|--------------|-----------------|
| Changed    | 70 us             | 60 us        | 130 us          |
| No Changed | 70 us             | 60 us        | 130 us          |

Figure 11.2 Transmitting Timing Chart of Normal FIFO Mode

From Figure 11.1, when ST5 command is issued for RX operation, see Figure 11.3 for detailed timing. A7105 status can be represented to GIO1 or GIO2 pin to MCU for timing control.

T0-T1: Delay by MCU

![figure](A7105_Datasheet_v1.4_artifacts/p44_pic3.png)

Electrical diagram

T1-T2: RX is ready, Wait for valid packet

| LO Freq.        | Date Rate (bps)   | DCM[1:0] (29h)    | Standby to WPLL   | WPLL to RX (RX-PRDY)   | RX Ready Time (Delay by MCU)   |
|-----------------|-------------------|-------------------|-------------------|------------------------|--------------------------------|
| Changed / Fixed | <=125K            | By preamble (01b) | 70 us             | 40 us                  | 110 us                         |
| Changed /Fixed  | 250K              | By ID (10b)       | 70 us             | 100 us                 | 170 us                         |
| Changed / Fixed | 500K              | By ID (10b)       | 70 us             | 60 us                  | 130 us                         |

Figure 11.3 Receiving Timing Chart of Normal FIFO Mode

![figure](A7105_Datasheet_v1.4_artifacts/p45_pic1.png)

Logo

## 11.3 Quick FIFO Mode

This mode is suitable for requirement of fast transceiving. After calibration flow, user can issue Strobe command to enter PLL mode where write TX FIFO or read RX FIFO. From PLL mode to packet data transceiving, only one Strobe command is needed. Once transceiving is finished, A7105 is auto back to PLL mode.

When packets are finished and deeper power saving is necessary, user can issue Strobe command to ask A7105 staying in sleep mode. Figure 11.4 is the state diagram of Quick FIFO mode.

![figure](A7105_Datasheet_v1.4_artifacts/p45_pic2.png)

Flow chart

- Refer to chapter 16 for definition of RX FIFO Full and TX FIFO Empty.
- See Table 11.6 (next page) for RX-PRDY.
- From PLL to WPLL, it is either 70 us (LO frequency changed) or 10 us (LO frequency NOT changed)

Figure 11.4 State diagram of Quick FIFO Mode

![figure](A7105_Datasheet_v1.4_artifacts/p46_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

From Figure 11.4, when ST5 command is issued for TX operation, see Figure 11.5 for detailed timing. A7105 status can be represented to GIO1 or GIO2 pin to MCU for timing control.

T0-T1: Auto Delay by Register setting

![figure](A7105_Datasheet_v1.4_artifacts/p46_pic2.png)

Electrical diagram

| LO Freq.   | PLL to WPLL   | WPLL to TX   | TX Ready Time   |
|------------|---------------|--------------|-----------------|
| Changed    | 70 us         | 60 us        | 130 us          |
| No Changed | 10 us         | 60 us        | 70 us           |

Figure 11.5 Transmitting Timing Chart of Quick FIFO Mode

From Figure 11.4, when ST5 command is issued for RX operation, see Figure 11.6 for detailed timing. A7105 status can be represented to GIO1 or GIO2 pin to MCU for timing control.

T0-T1: Delay by MCU T1-T2: RX is ready, Wait for valid packet

![figure](A7105_Datasheet_v1.4_artifacts/p46_pic3.png)

Electrical diagram

| LO Freq.   | Date Rate (bps)   | DCM[1:0] (29h)    | PLL to WPLL   | WPLL to RX (RX-PRDY)   | RX Ready Time (Delay by MCI)   |
|------------|-------------------|-------------------|---------------|------------------------|--------------------------------|
| Changed    | <=125K            | By preamble (01b) | 70 us         | 40 us                  | 110 us                         |
| Changed    | 250K              | By ID (10b)       | 70 us         | 100 us                 | 170 us                         |
| Changed    | 500K              | By ID (10b)       | 70 us         | 60 us                  | 130 us                         |
| Fixed      | <=125K            | By preamble (01b) | 10 us         | 40 us                  | 50 us                          |
| Fixed      | 250K              | By ID (10b)       | 10 us         | 100 us                 | 110 us                         |
| Fixed      | 500K              | By ID (10b)       | 10 us         | 60 us                  | 70 us                          |

Figure 11.6 Receiving Timing Chart of Quick FIFO Mode

![figure](A7105_Datasheet_v1.4_artifacts/p47_pic1.png)

Logo

## 11.4 Power Saving FIFO Mode

This mode is suitable for requirement of low power consumption. After calibration flow, user can issue Strobe command to enter idle mode where write TX FIFO or read RX FIFO. From idle mode to packet data transceiving, only one Strobe command is needed. Once transmission is done, A7105 is auto back to idle mode.

When packets are finished and deeper power saving is necessary, user can issue Strobe command to ask A7105 staying in sleep mode. Figure 11.7 is the state diagram of Power Saving FIFO mode.

![figure](A7105_Datasheet_v1.4_artifacts/p47_pic2.png)

Flow chart

- Refer to chapter 16 for definition of RX FIFO Full and TX FIFO Empty.
- See Table 11.9 (next page) for RX-PRDY..

Figure 11.7 State diagram of Power Saving FIFO Mode

![figure](A7105_Datasheet_v1.4_artifacts/p48_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

From Figure 11.7, when ST5 command is issued for TX operation, see Figure 11.8 for detailed timing. A7105 status can be represented to GIO1 or GIO2 pin to MCU for timing control.

![figure](A7105_Datasheet_v1.4_artifacts/p48_pic2.png)

Electrical diagram

T0-T1: Auto Delay by Register setting

| LO Freq.   | IDLE to WPLL   | WPLL to TX   | TX Ready Time   |
|------------|----------------|--------------|-----------------|
| Changed    | 970 us         | 60 us        | 1030 us         |
| No Changed | 970 us         | 60 us        | 1030 us         |

Figure 11.8 Transmitting Timing Chart of Power Saving FIFO Mode

From Figure 11.7, when ST5 command is issued for RX operation, see Figure 11.9 for detailed timing. A7105 status can be represented to GIO1 or GIO2 pin to MCU for timing control.

![figure](A7105_Datasheet_v1.4_artifacts/p48_pic3.png)

Electrical diagram

T0-T1: Delay by MCU

T1-T2: RX is ready, Wait for valid packet

| LO Freq.        | Date Rate (bps)   | DCM[1:0] (29h)    | IDLE to WPLL   | WPLL to RX (RX-PRDY)   | RX Ready Time (Delay by MCU)   |
|-----------------|-------------------|-------------------|----------------|------------------------|--------------------------------|
| Changed / Fixed | <=125K            | By preamble (01b) | 970 us         | 40 us                  | 1010 us                        |
| Changed / Fixed | 250K              | By ID (10b)       | 970 us         | 100 us                 | 1080 us                        |
| Changed / Fixed | 500K              | By ID (10b)       | 970 us         | 60 us                  | 1030 us                        |

Figure 11.9 Receiving Timing Chart of Power Saving FIFO Mode

![figure](A7105_Datasheet_v1.4_artifacts/p49_pic1.png)

Logo

## 11.5 Quick Direct Mode

This mode is suitable for fast transceiving. After calibration flow, for every state transition, user has to issue Strobe command to A7105.This mode is also suitable for the requirement of versatile packet format. Noted that user needs to take care the transition time by MCU's timer.

When packets are finished and deeper power saving is necessary, user can issue Strobe command to ask A7105 staying in idle mode (or sleep mode). Figure 11.3 is the state diagram of Quick Direct mode.

![figure](A7105_Datasheet_v1.4_artifacts/p49_pic2.png)

Flow chart

- See Table 11.12 (next page) for RX-PRDY..
- From PLL to WPLL, it is either 70 us (LO frequency changed) or 10 us (LO frequency NOT changed)

Figure 11.10 State diagram of Quick Direct Mode

![figure](A7105_Datasheet_v1.4_artifacts/p50_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

From Figure 11.10, After A7105 enters TX mode, MCU should immediately deliver preamble. Therefore, user can send dummy preamble since WTR goes high or plus a delay loop to make sure dummy preamble is 10 bits at least before DCK is active. See below figure for detail timing.

| A7105 Data Rate   | Dummy Preamble   | Packet - Preamble   | Packet - ID (06h)   | Packet - Max Payload   | Note                     |
|-------------------|------------------|---------------------|---------------------|------------------------|--------------------------|
| 2K~500Kbps        | ≥10 bits         | 32 bits             | 32 bits             | 512 bytes              | Total Preamble = 42 bits |

Table 11.2 Format of dummy preamble and packet.

![figure](A7105_Datasheet_v1.4_artifacts/p50_pic2.png)

Electrical diagram

T0-T1: MCU delay loop

T1-T2: Dummy Preamble.

T2: TMEO (TX Modulation Enable) is auto triggered

T2-T3: Transmitting Time

| LO Freq.   | PLL to WPLL   | WPLL to TX   | TX Ready Time   |
|------------|---------------|--------------|-----------------|
| Changed    | 70 us         | 60 us        | 130 us          |
| No Changed | 10 us         | 60 us        | 70 us           |

Figure 11.11 Transmitting Timing Chart of Quick Direct Mode

From Figure 11.10, in RX mode, A7105 will check received ID compared to ID register (06h). If ID is matched, FSYNC will be output. MCU can decode received ID and payload from GIO1 pin (TRXD) via rising edge of RCK (recovery clock). Then, GIO2 pin can be used to inform MCU reference timing by PMDO (Preamble Detect Output) or FSYNC (Frame Sync).

![figure](A7105_Datasheet_v1.4_artifacts/p51_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p51_pic2.png)

Electrical diagram

| LO Freq.   | Date Rate (bps)   | DCM[1:0] (29h)    | PLL to WPLL   | WPLL to RX (RX-PRDY)   | RX Ready Time (Delay by MCU)   |
|------------|-------------------|-------------------|---------------|------------------------|--------------------------------|
| Changed    | <=125K            | By preamble (01b) | 70 us         | 40 us                  | 110 us                         |
| Changed    | 250K              | By ID (10b)       | 70 us         | 100 us                 | 170 us                         |
| Changed    | 500K              | By ID (10b)       | 70 us         | 60 us                  | 130 us                         |
| No Changed | <=125K            | By preamble (01b) | 10 us         | 40 us                  | 50 us                          |
| No Changed | 250K              | By ID (10b)       | 10 us         | 100 us                 | 110 us                         |
| No Changed | 500K              | By ID (10b)       | 10 us         | 60 us                  | 70 us                          |

Figure 11.12 Receiving Timing Chart of Quick Direct Mode

![figure](A7105_Datasheet_v1.4_artifacts/p52_pic1.png)

Logo

## 12 Crystal Oscillator

A7105 needs external crystal or external clock that is either 6 or 8/12/16/20/24 MHz to generate internal wanted clock. Be noted if external clock is equal or lower than 8MHz, A7105 only supports data rate up to 250K.

## Relative Control Register

Clock Register (Address: 0Dh)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Clock  | R/W   | GRC3    | GRC2    | GRC1    | GRC0    | CSC1    | CSC0    | CGS     | XS      |
| Reset  |       | 1       | 1       | 1       | 1       | 0       | 1       | 0       | 1       |

## 12.1 Use External Crystal

Figure 12.1 shows the connection of crystal network between XI and XO pins. C1 and C2 capacitance are used to adjust different crystal loading. A7105 supports crystal accuracy within ±20 ppm under firmware frequency compensation. Be noted that crystal accuracy requirement includes initial tolerance, temperature drift, aging and crystal loading.

| A7105             | Crystal Accuracy   | Crystal ESR   |
|-------------------|--------------------|---------------|
| Firmware FC = On  | ±20 ppm            | ≤ 80 ohm      |
| Firmware FC = Off | ±10 ppm            | ≤ 80 ohm      |

Fig12.1 Crystal oscillator circuit, refer to A7105 App. Note for C1 and C2.

![figure](A7105_Datasheet_v1.4_artifacts/p52_pic2.png)

Electrical diagram

## 12.2 Use external clock

A7105 has built-in AC couple capacitor to support external clock input. Figure 12.2 shows how to connect. In such case, XI pin is left opened. XS shall be low (0Dh) for selecting external clock. The frequency accuracy of external clock shall be controlled within ± 20 ppm, and the amplitude of external clock shall be within 1.2 ~ 1.8 V peak-to-peak.

![figure](A7105_Datasheet_v1.4_artifacts/p52_pic3.png)

Electrical diagram

Fig12.2 External clock source. R is used to tune Vpp = 1.2~1.8V

![figure](A7105_Datasheet_v1.4_artifacts/p53_pic1.png)

Logo

## 13. System Clock

A7105 supports different crystal frequency by programmable 'Clock Register' (0Dh). Based on this, three important internal clocks FCGR, FDR and FSYCK are generated.

- (1) FXTAL: Crystal frequency.
- (2) FXREF: Crystal Ref. Clock = FXTAL * (DBL+1).
- (3) FCGR: Clock Generation Reference = 2MHz = FXREF / (GRC+1), where FCGR is used to generate 32M PLL.
- (4) FMCLK: Master Clock is either FXREF: or 32M PLL, where FMCLK is used to generate FSYCK.
- (5) FSYCK: System Clock = 16MHz=FMCLK / CSC= 32 * FIF, where FIF is recommended to set 500KHz.
- (6) FDR: Data Rate Clock = FIF / (SDR+1).
- (7) FFPD: VCO Compared Clock = = FXREF / (RRC+1).

## Relative Control Register

## Clock Register (Address: 0Dh)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Clock  | R/W   | GRC3    | GRC2    | GRC1    | GRC0    | CSC1    | CSC0    | CGS     | XS      |
| Reset  |       | 1       | 1       | 1       | 1       | 0       | 1       | 0       | 1       |

## Data Rate Register (Address: 0Eh)

| Name      | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Data Rate | R/W   | SDR7    | SDR6    | SDR5    | SDR4    | SDR3    | SDR2    | SDR1    | SDR0    |
| Reset     |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

## PLL Register II (Address: 10h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL II | W     | DBL     | RRC1    | RRC0    | CHR3    | CHR2    | CHR1    | CHR0    | BIP8    |
| PLL II | R     | DBL     | RRC1    | RRC0    | CHR3    | CHR2    | CHR1    | CHR0    | IP8     |
| Reset  |       | 1       | 0       | 0       | 1       | 1       | 1       | 1       | 0       |

Fig13.1 System clock block diagram

![figure](A7105_Datasheet_v1.4_artifacts/p53_pic2.png)

Electrical diagram

As show in Fig 13.1, FMCLK, the master clock either come from FXREF (CGS = 0) or PLL 32MHz (CGS = 1). The relation between FSYCK (the system clock) and FMCLK (master clock) show in table 13.1

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p54_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

| FSYCK (Master Clock)   | FSYCK (Master Clock) - CGS = 0   | FSYCK (Master Clock) - CGS = 1   |
|------------------------|----------------------------------|----------------------------------|
| DBL=0                  | FXTAL                            | 32 MHz                           |
| DBL=1                  | 2 * FXTAL (Recommend)            | 32 MHz                           |

|   CSC [1:0] | FSYCK (system clock)   | Note                            |
|-------------|------------------------|---------------------------------|
|          00 | FMLCK                  | FSYCK is used to determine      |
|          01 | FMLCK /2               | 1. Data rate clock (0Eh)        |
|          10 | FMLCK /2               | 2. ADC clock (1Eh)              |
|          11 | FMLCK /4               | 3. Internal digital clock (09h) |
|             |                        | 4. CKO pin (0Ah)                |

Table 13.1 System clock and master clock

## 13.1 Bypass clock generation

If crystal frequency is multiplier of 8MHz, the clock generator block can be turned off by setting CGS = 0.The relation between FXTAL (crystal frequency) and data rate show below:

$$F_{XREF} = F_{XTAL}^{*}$$

$$F_{PFD} = F_{XREF} / (RRC [1:0]+1)$$

$$F_{DR} = F_{XREF} / (CSC [1:0]+1) / 32 / (SDR+1)$$

Fig13.2 By pass clock generator to get system clock

![figure](A7105_Datasheet_v1.4_artifacts/p54_pic2.png)

Electrical diagram

For various data rate application, list some examples below.

For more data rate options, please contact AMICCOM FAE team.

## Data rate 500Kbps

| Crystal source   |   CGS (0Dh) |   DBL (10h) |   CSC[1:0] (0Dh) | GRC [3:0] (0Dh)   |   FIF (KHz) |   BWS (18h) |   RRC [1:0] (10h) |   FPFD (MHz) |   CHR [3:0] (10h) |   FCHSP (MHz) | SDR [7:0]   |
|------------------|-------------|-------------|------------------|-------------------|-------------|-------------|-------------------|--------------|-------------------|---------------|-------------|
| 16MHz            |           0 |           1 |               01 | Don't care        |         500 |           1 |                00 |           32 |              1111 |           0.5 | 0x00        |

## Data rate = 250K / 125K / 100K / 500K / 25K / 10K / 2Kbps

| Crystal source   |   CGS (0Dh) |   DBL (10h) |   CSC[1:0] (0Dh) | GRC [3:0] (0Dh)   |   FIF (KHz) |   BWS (18h) |   RRC [1:0] (10h) |   FPFD (MHz) |   CHR [3:0] (10h) |   FCHSP (MHz) | SDR [7:0]      |
|------------------|-------------|-------------|------------------|-------------------|-------------|-------------|-------------------|--------------|-------------------|---------------|----------------|
| 8MHz             |           0 |           1 |               01 | Don't care        |         500 |           1 |                00 |           16 |              0111 |           0.5 | See next table |
| 16MHz            |             |             |                  |                   |             |             |                   |           32 |              1111 |               |                |

![figure](A7105_Datasheet_v1.4_artifacts/p55_pic1.png)

Logo

## SDR Table

|           | 250Kbps   | 125Kbps   | 100Kbps   | 50Kbps   | 25Kbps   | 10Kbps   | 2Kbps   |
|-----------|-----------|-----------|-----------|----------|----------|----------|---------|
| SDR [7:0] | 0x01      | 0x03      | 0x04      | 0x09     | 0x13     | 0x31     | 0xF9    |

## 13.2 Enable clock generation

If crystal frequency is the multiplier of 2MHz and larger than 6MHz, set CGS = 1 to enable F syck- 32MHz (internal 32MHz PL L). The comparison frequency of clock generator FCGR shall be 2MHz by setting GRC[3:0] to meets the below equations.

FCRG = FXTAL * (1+DBL) / (GRC+1) = 2MHz. FDR = FSYCK / 32 / (SDR+1).

Fig13.3 Enable clock generator to get system clock

![figure](A7105_Datasheet_v1.4_artifacts/p55_pic2.png)

Electrical diagram

For various data rate application, list some examples below. For more data rate options, please contact AMICCOM FAE team.

## Data rate 500Kbps

| Crystal source   |   CGS (0Dh) |   DBL (10h) |   CSC[1:0] (0Dh) |   GRC [3:0] (0Dh) |   FIF (KHz) |   BWS (18h) |   RRC [1:0] (10h) |   FPFD (MHz) |   CHR [3:0] (10h) |   FCHSP (MHz) | SDR [7:0]   |
|------------------|-------------|-------------|------------------|-------------------|-------------|-------------|-------------------|--------------|-------------------|---------------|-------------|
| 12MHz            |           1 |           1 |               01 |              1011 |         500 |           1 |                00 |           24 |              1011 |           0.5 | 0x00        |
| 16MHz            |           1 |           1 |               01 |              1111 |         500 |           1 |                00 |           32 |              1111 |           0.5 | 0x00        |
| 24MHz            |           1 |           0 |               01 |              1011 |         500 |           1 |                00 |           24 |              1011 |           0.5 | 0x00        |

## Data rate = 250K / 125K / 100K / 50K / 25K / 10K / 2Kbps

| Crystal source   |   CGS (0Dh) |   DBL (10h) |   CSC[1:0] (0Dh) |   GRC [3:0] (0Dh) |   FIF (KHz) |   BWS (18h) |   RRC [1:0] (10h) |   FPFD (MHz) |   CHR [3:0] (10h) |   FCHSP (MHz) | SDR [7:0]      |
|------------------|-------------|-------------|------------------|-------------------|-------------|-------------|-------------------|--------------|-------------------|---------------|----------------|
| 6MHz             |           1 |           1 |               01 |              0101 |         500 |           1 |                00 |           12 |              0101 |           0.5 | See next table |
| 8MHz             |           1 |           1 |               01 |              0111 |         500 |           1 |                00 |           16 |              0111 |           0.5 | See next table |
| 12MHz            |           1 |           1 |               01 |              1011 |         500 |           1 |                00 |           24 |              1011 |           0.5 | See next table |
| 16MHz            |           1 |           1 |               01 |              1111 |         500 |           1 |                00 |           32 |              1111 |           0.5 | See next table |
| 24MHz            |           1 |           0 |               01 |              1011 |         500 |           1 |                00 |           24 |              1011 |           0.5 | See next table |

## SDR Table

|           | 250Kbps   | 125Kbps   | 100Kbps   | 50Kbps   | 25Kbps   | 10Kbps   | 2Kbps   |
|-----------|-----------|-----------|-----------|----------|----------|----------|---------|
| SDR [7:0] | 0x01      | 0x03      | 0x04      | 0x09     | 0x13     | 0x31     | 0xF9    |

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p56_pic1.png)

Logo

## 14. Transceiver LO Frequency

A7105 is a half-duplex transceiver with embedded PA and LNA. For TX or RX frequency setting, user just needs to set up LO (Local Oscillator) frequency for two ways radio transmission.

To target full range of 2.4GHz ISM band (2400 MHz to 2483.5 MHz), A7105 applies offset concept by LO frequency $F_{LO}=F_{LO\text{BASE}}+F_{OFFSET}$ . Therefore, this device is easy to implement frequency hopping and multi-channels by just ONE register setting, PLL Register I (CHN [7:0], OEh).

Below is the LO frequency block diagram.

Fig14.1 Frequency synthesizer block diagram

![figure](A7105_Datasheet_v1.4_artifacts/p56_pic2.png)

Electrical diagram

## Relative Control Register

PLL Register I (Address: 0Fh)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL I  | R/W   | CHN7    | CHN6    | CHN5    | CHN4    | CHN3    | CHN2    | CHN1    | CHN0    |
| Reset  |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

## PLL Register II (Address: 10h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL II | W     | DBL     | RRC1    | RRC0    | CHR3    | CHR2    | CHR1    | CHR0    | BIP8    |
| PLL II | R     | DBL     | RRC1    | RRC0    | CHR3    | CHR2    | CHR1    | CHR0    | IP8     |
| Reset  |       | 1       | 0       | 0       | 1       | 1       | 1       | 1       | 0       |

## PLL Register III (Address: 11h)

| Name    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| PLL III | W     | BIP7    | BIP6    | BIP5    | BIP4    | BIP3    | BIP2    | BIP1    | BIP0    |
| PLL III | R     | IP7     | IP6     | IP5     | IP4     | IP3     | IP2     | IP1     | IP0     |
| Reset   |       | 0       | 1       | 0       | 0       | 1       | 0       | 1       | 1       |

## PLL Register IV (Address: 12h)

| Name   | R/W   | Bit 7   | Bit 6     | Bit 5     | Bit 4    | Bit 3      | Bit 2     | Bit 1   | Bit 0   |
|--------|-------|---------|-----------|-----------|----------|------------|-----------|---------|---------|
| PLL IV | W     | BFP15   | BFP14     | BFP13     | BFP12    | BFP11      | BFP10     | BFP9    | BFP8    |
| PLL IV | R     | --/FP15 | AC14/FP14 | AC13/FP13 | AC12/P12 | AC11/ FP11 | AC10/FP10 | AC9/FP9 | AC8/FP8 |
| Reset  |       | 0       | 0         | 0         | 0        | 0          | 0         | 0       | 0       |

## PLL Register V (Address: 13h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p57_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

| PLL V   | W - R   |   BFP7 - AC7/FP7 |   BFP6 - AC6/FP6 |   BFP5 - AC5/FP5 |   BFP4 - AC4/FP4 |   BFP3 - AC3/FP3 |   BFP2 - AC2/FP2 |   BFP1 - AC1/FP1 |   BFP0 - AC0/FP0 |
|---------|---------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| Reset   |         |                0 |                0 |                0 |                0 |                0 |                0 |                1 |                1 |

RX Register (Address: 18h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RX     | W     | --      | RXSM1   | RXSM0   | FC      | RXDI    | DMG     | BWS     | ULS     |
| Reset  |       | --      | 1       | 0       | 0       | 0       | 0       | 1       | 0       |

Mode Control Register (Address: 01h)

| Name           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode Control I | W     | R       | DDPC    | ARSSI   | AIF     | CD      | WWSE    | FMT     | FMS     |
| Mode Control I | R     | W       | DDPC    | ARSSI   | AIF     | DFCD    | WWSE    | FMT     | FMS     |
| Reset          |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

## 14.1 LO Frequency Setting

From Figure 14.1, F LO is not only for TX radio frequency but also to be RX LO frequency. To set up F LO, it is easy to implement by below 4 steps.

1. Set the base frequency (F LO\_BASE) by PLL Register II, III, IV and V (10h, 11h, 12h and 13h). Recommend to set F LO\_BASE ~ 2400.001MHz.
2. Set the channel step (F CHSP) by PLL Register II (10h). F CHSP = F XTAL * (DBL+1) / 4 / (CHR+1), Recommend F CHSP = 500 KHz.
3. Set CHN [7:0] to get offset frequency by PLL Register I (0Fh). F OFFSET = CHN [7:0] x F CHSP
4. LO frequency is equal to base frequency plus offset frequency. F LO = F LO\_BASE + F OFFSET

![figure](A7105_Datasheet_v1.4_artifacts/p57_pic2.png)

Other

F LO\_BASE

$$F_{LO_{BASE}}=F_{PFD}\cdot(BIP[8:0]+\frac{BFP[15:0]}{2^{16}})=(DBL+1)\cdot\frac{F_{XTAL}}{RRC[1:0]+1}\cdot(BIP[8:0]+\frac{BFP[15:0]}{2^{16}})$$

Base on the above formula, for example, if F XTAL = 16 MHz and set channel step F CHSP = 500 KHz, to get F LO\_BASE and F LO, see Table 14.1, 14.2, and Figure 14.2 for details.

|   STEP | ITEMS     | VALUE         | NOTE                            |
|--------|-----------|---------------|---------------------------------|
|      1 | F XTAL    | 16 MHz        | Crystal Frequency               |
|      2 | DBL       | 1             | Enable double function          |
|      3 | RRC       | 0             | If so, F PFD = 32MHz            |
|      4 | BIP       | 0x4B          | To get F LO_BASE =2400 MHz      |
|      5 | BFP       | 0x0002        | To get F LO_BASE ~ 2400.001 MHz |
|      6 | F LO_BASE | ~2400.001 MHz | LO Base frequency               |

Table 14.1 How to set F LO\_BASE

![figure](A7105_Datasheet_v1.4_artifacts/p58_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

How to set $F_{TXRF}$ = $F_{LO}$ = $F_{LO\text{BASE}}$ + $F_{OFFSET}$ ~ 2405.001 MHz

|   STEP | ITEMS                 | VALUE         | NOTE                                      |
|--------|-----------------------|---------------|-------------------------------------------|
|      1 | $$F_{LO\text{BASE}}$$ | ~2400.001 MHz | After set up BIP and BFP                  |
|      2 | CHR                   | 0x0F          | To get $F_{CHSP}=500\text{KHz}$           |
|      3 | $$F_{CHSP}$$          | 500 KHz       | Channel step = 500KHz                     |
|      4 | CHN                   | 0x0A          | Set channel number = 10                   |
|      5 | $$F_{OFFSET}$$        | 5 MHz         | $F_{OFFSET}=500\text{KHz}$ * (CHN) = 5MHz |
|      6 | $$F_{LO}$$            | -2405.001 MHz | Get $F_{LO\text{BASE}}$ + $F_{OFFSET}$    |
|      7 | $$F_{TXRF}$$          | -2405.001 MHz | $$F_{TXRF}=F_{LO}$$                       |

Table 14.2 How to set $F_{TXRF}$

![figure](A7105_Datasheet_v1.4_artifacts/p58_pic2.png)

Electrical diagram

Figure 14.2 Block Diagram of set up $F_{LO}$ ~ 2405.001 MHz

For different crystal frequency, 24MHz / 16MHz / 12 MHz / 8MHz / 6MHz, below are calculation details for $F_{FPD}$ and $F_{CHSP}$

$$F_{PFD}=\frac{(DBL+1)\cdot f_{XTAL}}{RRC[1:0]+1}$$

|   FXTAL (MHz) |   DBL |   RRC |   FPFD (MHz) | Note               |
|---------------|-------|-------|--------------|--------------------|
|            24 |     0 |     0 |           24 |                    |
|            16 |     1 |     0 |           32 | (reference design) |
|            12 |     1 |     0 |           24 |                    |
|             8 |     1 |     0 |           16 |                    |
|             6 |     1 |     0 |           12 |                    |

$$F_{CHSP}=\frac{F_{PFD}}{4\cdot(CHR[3:0]+1)}$$

|   FXTAL (MHz) |   FPFD (MHz) |   CHR [3:0] |   FCHSP (KHz) | CHN [7:0]   | FOFFSET (MHz)   | FLO (MHz)   |
|---------------|--------------|-------------|---------------|-------------|-----------------|-------------|
|            24 |           24 |        1011 |           500 | 0x00 ~ 0xA8 | 0 ~ 84          | 2400 ~ 2484 |
|            16 |           32 |        1111 |           500 | 0x00 ~ 0xA8 | 0 ~ 84          | 2400 ~ 2484 |
|            12 |           24 |        1011 |           500 | 0x00 ~ 0xA8 | 0 ~ 84          | 2400 ~ 2484 |
|             8 |           16 |        0111 |           500 | 0x00 ~ 0xA8 | 0 ~ 84          | 2400 ~ 2484 |
|             6 |           12 |        0101 |           500 | 0x00 ~ 0xA8 | 0 ~ 84          | 2400 ~ 2484 |

![figure](A7105_Datasheet_v1.4_artifacts/p59_pic1.png)

Logo

## 14.2 IF Side Band Select

In two ways radio, both master and slave have two roles, TX and RX. In general, slave usually has to reply an ACK-packet or status update. In such case, A7105 offers two methods to set up F LO while TRX exchanging.

(1) Auto IF exchange

(2) Fast exchange

## Relative Control Register

Mode Control Register (Address: 01h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | R     | DDPC    | ARSSI   | AIF     | CD      | WWSE    | FMT     | FMS     | ADCM    |
| Name  | W     | DDPC    | ARSSI   | AIF     | DFCD    | WWSE    | FMT     | FMS     | ADCM    |
| Reset |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

RX Register (Address: 18h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | W     | --      | RXSM1   | RXSM0   | FC      | RXDI    | DMG     | BWS     | ULS     |
| Reset |       | --      | 1       | 0       | 0       | 0       | 0       | 1       | 0       |

| Register Setting   | AIF Function    | AIF Function              | F R X L O Formula   | F R X L O Formula   |
|--------------------|-----------------|---------------------------|---------------------|---------------------|
| ULS=0              | Disable (AIF=0) | FR X L O = F L O          |                     |                     |
| ULS=1              | Disable (AIF=0) | FR X L O = F L O          |                     |                     |
| ULS=0              | Enable (AIF=1)  | FR X L O = F L O - 500KHz |                     |                     |
| ULS=1              | Enable (AIF=1)  | FR X L O = F L O + 500Kz  |                     |                     |

Table 14.3 F RX L O Formula

![figure](A7105_Datasheet_v1.4_artifacts/p60_pic1.png)

Logo

## 14.2.1 Auto IF Exchange

A7105 supports Auto IF offset function (AIF, 01h). If AIF is enabled, only one on-air occupied frequency (Fcarrier). In this case, user has no need to change $F_{RXLO}$ while TRX exchanging because $F_{RXLO}$ is auto shifted $F_{IF}$ . See below Figures and Table 14.4 for details.

## &lt;Master&gt;

AIF=1 and ULS=0, $F_{RXLO}$ is auto shifted lower than $F_{TXLO}$ for 500KHz ( $F_{IF}$ ).

![figure](A7105_Datasheet_v1.4_artifacts/p60_pic2.png)

Other

## &lt;Slave&gt;

AIF=1 and ULS=0, $F_{RXLO}$ is auto shifted lower than $F_{TXLO}$ for 500KHz ( $F_{IF}$ ).

![figure](A7105_Datasheet_v1.4_artifacts/p60_pic3.png)

Other

| Item   | Role   |   AIF |   ULS |   CHN[7:0] |   F CHSP (KHz) | F TXLO (KHz)   | F RXLO (MHz)   | NOTE                                |
|--------|--------|-------|-------|------------|----------------|----------------|----------------|-------------------------------------|
| Master | TX     |     1 |     0 |         10 |            500 | 2405.001       | -              |                                     |
|        | RX     |     1 |     0 |         10 |            500 | -              | 2404.501       | Up side band F RXLO is auto shifted |
| Slave  | TX     |     1 |     0 |         10 |            500 | 2405.001       | -              |                                     |
|        | RX     |     1 |     0 |         10 |            500 | -              | 2404.501       | Up side band F RXLO is auto shifted |

Table 14.4 AIF function while TRX exchanging

![figure](A7105_Datasheet_v1.4_artifacts/p61_pic1.png)

Logo

## 14.2.2 Fast Exchange

To reduce PLL settling time, user can disable AIF function. If AIF is disabled, two On-air frequency (F Carrier (master), F Carrier (slave)) are occupied. In this case, user has to control ULS =0 (Master side) and ULS = 1 (Slave side) for fast exchange in two-way radio. See below Figures and Table 14.5 for details.

## &lt;Master&gt;

AIF=0 and ULS=0, Master is set Up side band.

![figure](A7105_Datasheet_v1.4_artifacts/p61_pic2.png)

Electrical diagram

| Item   | Role   |   AIF |   ULS |   CHN[7:0] |   F CHSP (KHz) | F TXLO (KHz)   | F RXLO (MHz)   | NOTE          |
|--------|--------|-------|-------|------------|----------------|----------------|----------------|---------------|
| Master | TX     |     0 |     0 |         10 |            500 | 2405.001       | -              |               |
|        | RX     |     0 |     0 |         10 |            500 | -              | 2405.001       | Up side band  |
| Slave  | TX     |     0 |     1 |         14 |            500 | 2405.501       | -              |               |
|        | RX     |     0 |     1 |         14 |            500 | -              | 2405.501       | Low side band |

Table 14.5 Fast exchange function while TRX exchanging

![figure](A7105_Datasheet_v1.4_artifacts/p62_pic1.png)

Logo

## 14.3 Frequency Compensation

Frequency Compensation function (FC) supports low accuracy crystal (±20 ppm) without sensitivity degradation. The FC concept is to fine tune RX LO frequency (F RXLO). MCU can read AC[14:0], (12h) and (13h), to executes frequency drift calculation and update new setting to PLL IV (12h) and PLL V (13h) to adjust the best RX LO frequency (F RXLO).

Figure 14.3 Block Diagram of enabling FC function

![figure](A7105_Datasheet_v1.4_artifacts/p62_pic2.png)

Flow chart

## Relative Control Register

RX Register (Address: 18h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | W     | --      | RXSM1   | RXSM0   | FC      | RXDI    | DMG     | RAW     | ULS     |
| Reset |       | --      | 1       | 0       | 0       | 0       | 0       | 1       | 0       |

PLL Register IV (Address: 12h)

| Bit   | R/W   | Bit 7   | Bit 6     | Bit 5     | Bit 4    | Bit 3      | Bit 2     | Bit 1   | Bit 0   |
|-------|-------|---------|-----------|-----------|----------|------------|-----------|---------|---------|
| Name  | R     | --/FP15 | AC14/FP14 | AC13/FP13 | AC12/P12 | AC11/ FP11 | AC10/FP10 | AC9/FP9 | AC8/FP8 |
| Name  | W     | BFP15   | BFP14     | BFP13     | BFP12    | BFP11      | BFP10     | BFP9    | BFP8    |
| Reset |       | 0       | 0         | 0         | 0        | 0          | 0         | 0       | 0       |

PLL Register V (Address: 13h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | R     | AC7/FP7 | AC6/FP6 | AC5/FP5 | AC4/FP4 | AC3/FP3 | AC2/FP2 | AC1/FP1 | AC0/FP0 |
| Name  | W     | BFP7    | BFP6    | BFP5    | BFP4    | BFP3    | BFP2    | BFP1    | BFP0    |
| Reset |       | 0       | 0       | 0       | 0       | 0       | 1       | 0       | 0       |

For Frequency Compensation procedure, please refer to AMICCOM's reference code and contact AMICCOM FAE team for details.

![figure](A7105_Datasheet_v1.4_artifacts/p63_pic1.png)

Logo

## 15. Calibration

A7105 needs calibration process after power on reset or software reset by 3 calibration items, they are, VCO Current, VCO Bank, and IF Filter Bank.

1. VCO Current Calibration (Standby or PLL mode) is used to find adequate VCO current.
2. VCO Bank Calibration (PLL mode) is used to select best VCO frequency bank for the calibrated frequency.
3. IF Filter Bank Calibration (Standby or PLL mode) is used to calibrate IF filter bandwidth and center frequency.

## 15.1 Calibration Procedure

1. Initialize all control registers (refer to A7105 reference code).
2. Select calibration mode (set MFBS=0, MVCS =1, MVBS = 0).
3. Set A7105 in PLL mode.
4. Enable IF Filter Bank (set FBC = 1), VCO Current (VCC = 1), and VCO Bank (VBC = 1).
5. After calibration done, FBC, VCC and VBC is auto clear.
6. Check pass or fail by reading calibration flag. (FBCF) and (VCCF, VBCF).

## 15.2 IF Filter Bank Calibration

## Relative Control Register

Calibration Control Register (Address: 02h)

| Name            | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode Control II | W/R   | --      | --      | --      | --      | --      | VCC     | VBC     | FBC     |
| Reset           |       | --      | --      | --      | --      | --      | 0       | 0       | 0       |

IF Calibration Register I (Address: 22h)

| Name             | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| IF Calibration I | R     |         |         |         | FBCF    | FB3     | FB2     | FB1     | FB0     |
| IF Calibration I | W     | --      | --      | --      | MFBS    | MFB3    | MFB2    | MFB1    | MFB0    |
| Reset            |       | --      | --      | --      | 0       | 0       | 1       | 1       | 0       |

1. Initialize all control registers (refer to A7105 reference code).
2. Set MFBS = 0 for auto calibration.
3. Set A7105 in PLL mode.
4. Set FBC= 1 (02h).
5. The maximum calibration time for this calibration is about 256us.
6. FBC is auto clear after calibration done.
7. User can read calibration flag (FBCF, 22h) to check pass or fail.
8. User can read FB [3:0] (22h) to get the auto calibration value.

## 15.3 VCO Current Calibration

## Relative Control Register

Calibration Control Register (Address: 02h)

| Name            | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode Control II | W/R   | --      | --      | --      | --      | --      | VCC     | VBC     | FBC     |
| Reset           |       | --      | --      | --      | --      | --      | 0       | 0       | 0       |

VCO current Calibration Register (Address: 24h)

![figure](A7105_Datasheet_v1.4_artifacts/p64_pic1.png)

Logo

## 2.4G FSK/GFSK Transceiver

| Name                    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO current Calibration | R     |         |         |         | FVCC    | VCB3    | VCB2    | VCB1    | VCB0    |
| VCO current Calibration | W     | --      | --      | VCCS    | MVCS    | VOC3    | VOC2    | VOC1    | VOC0    |
| Reset                   |       | --      | --      | 0       | 0       | 1       | 0       | 0       | 0       |

1. Initialize all control registers (refer to A7105 reference code).
2. Set MVCS= 1 for manual calibration.
3. Set VCOC[3:0] = [0011] (24h).

## 15.4 VCO Bank Calibration

## Relative Control Register

Calibration Control Register (Address: 02h)

| Name            | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode Control II | W/R   | --      | --      | --      | --      | --      | VCC     | VBC     | FBC     |
| Reset           |       | --      | --      | --      | --      | --      | 0       | 0       | 0       |

VCO Single band Calibration Register I (Address: 25h)

| Name                          | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO Single band Calibration I | R     | --      | --      | DVT1    | DVT0    | VBCF    | VB2     | VB1     | VB0     |
| VCO Single band Calibration I | W     | --      | --      | --      | --      | MVBS    | MVB2    | MVB1    | MVB0    |
| Reset                         |       | --      | --      | --      | --      | 0       | 1       | 0       | 0       |

VCO Single band Calibration Register II (Address: 26h)

| Name                           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------------------------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| VCO Single band Calibration II | W     | --      | --      | VTH2    | VTH1    | VTH0    | VTL2    | VTL1    | VTL0    |
| Reset                          |       | --      | --      | 1       | 1       | 1       | 0       | 1       | 1       |

1. Initialize all control registers (refer to A7105 reference code).
2. Set MVBS= 0 for auto calibration.
3. Set A7105 in PLL mode.
4. Set VBC= 1 (02h). Set VCO tuning upper threshold voltage VH and lower threshold voltage VL. The recommended voltage is VTH [2:0] = [111], VTL[2:0] = [011].
5. The maximum calibration time for VCO Bank Calibration is about 240 us (4 * PLL settling time).
6. VBC is auto clear after calibration done.
7. User can read calibration flag (VBCF, 25h) to check pass or fail.
8. User can read VB [2:0] (25h) to get the auto calibration value.

![figure](A7105_Datasheet_v1.4_artifacts/p65_pic1.png)

Logo

## 16. FIFO (First In First Out)

A7105 supports separated 64-bytes TX and RX FIFO by enabling FMS =1 (01h). For FIFO accessing, TX FIFO (write-only) and RX FIFO (read-only) share the same register address 05h. TX FIFO represents transmitted payload. On the other hand, once RX circuitry synchronizes ID Code, received payload is stored into RX FIFO.

In chapter 10 and 11, user can also find listed FIFO information below.

(1) Figure 10.15 and 10.16 for FIFO accessing via 3-wire SPI.

(2) Section 10.4.7 and 10.4.8 for FIFO pointer reset command.

(3) Figure 11.2 and Figure 11.3 for Normal/Quick FIFO mode.

## 16.1 Packet Format

Figure 16.1 Packet Format of FIFO mode

![figure](A7105_Datasheet_v1.4_artifacts/p65_pic2.png)

Flow chart

![figure](A7105_Datasheet_v1.4_artifacts/p65_pic3.png)

Table

Figure 16.2 ID Code Format

## Preamble:

The packet is led by preamble composed of alternate 0 and 1. If the first bit of ID code is 0, preamble shall be 0101...0101. In the contrast, if the first bit of ID code is 1, preamble shall be 1010...1010.

Preamble length is recommended to set 4 bytes by PML [1:0] (1Fh).

## ID code:

ID code is recommended to set 4 bytes by IDL=1 (1Fh). ID Code is sequenced by Byte 0, 1, 2 and 3 (Recommend to set ID Byte 0 = 5xh or Axh). If RX circuitry checks the ID code correct, received payload will be stored into RX FIFO. In special case, ID code could be set error tolerance (0~ 3bit error) by ETH [1:0] (20h) for ID synchronization check.

## Payload:

Payload length is programmable by FEP [7:0] (03h) from 1 byte to 64 bytes. The physical FIFO depth is 64 bytes. A7105 also supports logical FIFO extension up to 256 bytes. See section 16.4.3 for details.

## CRC (option):

In FIFO mode, if CRC is enabled (CRCS=1, 1Fh), 2-bytes of CRC value is transmitted automatically after payload. In the same way, RX circuitry will check CRC value and show the result to CRC Flag (00h).

![figure](A7105_Datasheet_v1.4_artifacts/p66_pic1.png)

Logo

## Relative Control Register

Mode Register (Address: 00h)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Mode   | R     | --      | FECF    | CRCF    | CER     | XER     | PLLER   | TRSR    | TRER    |
| Mode   | W     | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  | RESETN  |
| Reset  |       | --      | --      | --      | --      | --      | --      | --      | --      |

FIFO Register I (Address: 03h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | W     | FEP7    | FEP6    | FEP5    | FEP4    | FEP3    | FEP2    | FEP1    | FEP0    |
| Reset |       | 0       | 0       | 1       | 1       | 1       | 1       | 1       | 1       |

Code Register I (Address: 1Fh)

| Name   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|--------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Code I | W     | --      | MCS     | WHTS    | FECS    | CRCS    | IDL     | PML1    | PML0    |
| Reset  |       | --      | 0       | 0       | 0       | 0       | 1       | 1       | 1       |

Code Register II (Address: 20h)

| Name    | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|---------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Code II | W     | --      | DCL2    | DCL1    | DCL0    | ETH1    | ETH0    | PMD1    | PMD0    |
| Reset   |       | --      | 1       | 1       | 1       | 0       | 1       | 1       | 1       |

Code Register III (Address: 21h)

| Name     | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Code III | W     | --      | WS6     | WS5     | WS4     | WS3     | WS2     | WS1     | WS0     |
| Reset    |       | --      | 0       | 1       | 0       | 1       | 0       | 1       | 0       |

## 16.2 Bit Stream Process

A7105 supports 3 optional bit stream process for payload, they are,

(1) CCITT-16 CRC (x 16 + x 15 + x 2 + 1)

(2) (7, 4) Hamming FEC

(3) Data Whitening by XOR PN7 (7-bits Pseudo Random Sequence).

## CRC (Cyclic Redundancy Check):

1. CRC is enabled by CRCS= 1 (1Fh). TX circuitry calculates the CRC value of payload (preamble, ID code excluded) and transmits 2-bytes CRC value after payload.
2. RX circuitry checks CRC value and shows the result to CRC Flag (00h). If CRCF=0, received payload is correct, else error occurred. (CRCF is read only, it is revised internally while receiving every packet.)

## FEC (Forward Error Correction):

1. FEC is enabled by FECS= 1 (1Fh). Payload and CRC value (if CRCS=1) are encoded by (7, 4) Hamming code.
2. Each 4-bits (nibble) of payload is encoded into 7-bits code word as well as delivered out automatically.

(ex. 64 bytes payload will be encoded to 128 code words, each code word is 7 bits.)

3. RX circuitry decodes received code words automatically. FEC supports 1-bit error correction each code word. Once 1-bit error occurred, FEC flag=1 (00h). (FECF is read only, it is revised internally while receiving every packet.)

## Data Whitening :

1. Data whitening is enabled by WHTS= 1 (1Fh). The initial seed of PN7 is WS [6:0] (21h). Payload is always encrypted by bit XOR operation with PN7. CRC and/or FEC are also encrypted if CRCS=1 and/or if FECS=1.
2. RX circuitry decrypts received payload and 2-bytes CRC (if CRCS=1) automatically. Be notice, user shall set the same WS [6:0] (21h) to TX and RX.

![figure](A7105_Datasheet_v1.4_artifacts/p67_pic1.png)

Logo

## 16.3 Transmission Time

Based on CRC and FEC options, the transmission time are different. See table 16.1 for details.

## Data Rate = 500 Kbps

|   Preamble (bits) |   ID Code (bits) |   Payload (bits) | CRC (bits)   | FEC         | Transmission Time / Packet   |
|-------------------|------------------|------------------|--------------|-------------|------------------------------|
|                32 |               32 |              512 | Disable      | Disable     | 576 bit X 2 us = 1.152 ms    |
|                32 |               32 |              512 | 16 bits      | Disable     | 592 bit X 2 us = 1.184 ms    |
|                32 |               32 |              512 | Disable      | 512 x 7 / 4 | 960 bit X 2 us = 1.920 ms    |
|                32 |               32 |              512 | 16 x 7 / 4   | 512 x 7 / 4 | 988 bit X 2 us = 1.976 ms    |

## Data Rate = 250 Kbps

|   Preamble (bits) |   ID Code (bits) |   Payload (bits) | CRC (bits)   | FEC         | Transmission Time / Packet   |
|-------------------|------------------|------------------|--------------|-------------|------------------------------|
|                32 |               32 |              512 | Disable      | Disable     | 576 bit X 4 us = 2.304 ms    |
|                32 |               32 |              512 | 16 bits      | Disable     | 592 bit X 4 us = 2.368 ms    |
|                32 |               32 |              512 | Disable      | 512 x 7 / 4 | 960 bit X 4 us = 3.840 ms    |
|                32 |               32 |              512 | 16 x 7 / 4   | 512 x 7 / 4 | 988 bit X 4 us = 3.952 ms    |

## Data Rate = 125 Kbps

|   Preamble (bits) |   ID Code (bits) |   Payload (bits) | CRC (bits)   | FEC         | Transmission Time / Packet   |
|-------------------|------------------|------------------|--------------|-------------|------------------------------|
|                32 |               32 |              512 | Disable      | Disable     | 576 bit X 8 us = 4.608 ms    |
|                32 |               32 |              512 | 16 bits      | Disable     | 592 bit X 8 us = 4.736 ms    |
|                32 |               32 |              512 | Disable      | 512 x 7 / 4 | 960 bit X 8 us = 7.580 ms    |
|                32 |               32 |              512 | 16 x 7 / 4   | 512 x 7 / 4 | 988 bit X 8 us = 7.904 ms    |

## Data Rate = 50 Kbps

|   Preamble (bits) |   ID Code (bits) |   Payload (bits) | CRC (bits)   | FEC         | Transmission Time / Packet   |
|-------------------|------------------|------------------|--------------|-------------|------------------------------|
|                32 |               32 |              512 | Disable      | Disable     | 576 bit X 20 us = 11.52 ms   |
|                32 |               32 |              512 | 16 bits      | Disable     | 592 bit X 20 us = 11.84 ms   |
|                32 |               32 |              512 | Disable      | 512 x 7 / 4 | 960 bit X 20 us = 19.20 ms   |
|                32 |               32 |              512 | 16 x 7 / 4   | 512 x 7 / 4 | 988 bit X 20 us = 19.76 ms   |

## Data Rate = 2 Kbps

|   Preamble (bits) |   ID Code (bits) |   Payload (bits) | CRC (bits)   | FEC         | Transmission Time / Packet   |
|-------------------|------------------|------------------|--------------|-------------|------------------------------|
|                32 |               32 |              512 | Disable      | Disable     | 576 bit X 0.5 ms = 0.288 s   |
|                32 |               32 |              512 | 16 bits      | Disable     | 592 bit X 0.5 ms = 0.296 s   |
|                32 |               32 |              512 | Disable      | 512 x 7 / 4 | 960 bit X 0.5 ms = 0.480 s   |
|                32 |               32 |              512 | 16 x 7 / 4   | 512 x 7 / 4 | 988 bit X 0.5 ms = 0.494 s   |

Table 16.1 Transmission time

## 16.4 Usage of TX and RX FIFO

In application points of view, A7105 supports 3 options of FIFO arrangement.

(1) Easy FIFO

(2) Segment FIFO

(3) FIFO Extension

For FIFO operation, A7105 supports Strobe command to reset TX and RX FIFO pointer as shown below. User can refer to section 10.5 for FIFO write pointer reset and FIFO read pointer reset.

![figure](A7105_Datasheet_v1.4_artifacts/p68_pic1.png)

Logo

## Strobe Command

|   Strobe Command - A7 |   Strobe Command - A6 |   Strobe Command - A5 |   Strobe Command - A4 | Strobe Command - A3   | Strobe Command - A2   | Description - A1   | A0   |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------|------|
|                     1 |                     1 |                     1 |                     0 | x                     | x                     | X                  | x    |
|                     1 |                     1 |                     1 |                     1 | x                     | x                     | X                  | x    |

## FIFO Register I (Address: 03h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | W     | FEP7    | FEP6    | FEP5    | FEP4    | FEP3    | FEP2    | FEP1    | FEP0    |
| Reset |       | 0       | 0       | 1       | 1       | 1       | 1       | 1       | 1       |

## FIFO Register II (Address: 04h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | W     | FPM1    | FPM0    | PSA5    | PSA4    | PSA3    | PSA2    | PSA1    | PSA0    |
| Reset |       | 0       | 1       | 0       | 0       | 0       | 0       | 0       | 0       |

## FIFO DATA Register (Address: 05h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | R/W   | FIFO7   | FIFO6   | FIFO5   | FIFO4   | FIFO3   | FIFO2   | FIFO1   | FIFO0   |
| Reset |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p69_pic1.png)

Logo

## 16.4.1 Easy FIFO

In Easy FIFO, max FIFO length is 64 bytes. FIFO length is equal to (FEP [7:0] +1). User just needs to control FEP [7:0] (03h) and disable PSA and FPM as shown below.

Register setting

|   TX - FIFO Length (byte) |   RX - FIFO Length (byte) | Control Registers - FEP[7:0] (03h)   |   Control Registers - PSA [5:0] (04h) |   Control Registers - FPM [1:0] (04h) | Control Registers   |
|---------------------------|---------------------------|--------------------------------------|---------------------------------------|---------------------------------------|---------------------|
|                         1 |                         1 | 0x00                                 |                                     0 |                                     0 |                     |
|                         8 |                         8 | 0x07                                 |                                     0 |                                     0 |                     |
|                        16 |                        16 | 0x0F                                 |                                     0 |                                     0 |                     |
|                        32 |                        32 | 0x1F                                 |                                     0 |                                     0 |                     |
|                        64 |                        64 | 0x3F                                 |                                     0 |                                     0 |                     |

Table 16.2 Control registers of Easy FIFO

## Procedures of TX FIFO Transmitting

1. Initialize all control registers (refer to A7105 reference code).
2. Set FEP [7:0] = 0x3F for 64-bytes FIFO.
3. Refer to section 11.2 ~ 11.4.
4. Send Strobe command - TX FIFO write pointer reset.
5. MCU writes 64-bytes data to TX FIFO.
6. Send TX Strobe Command.
7. Done.

## Procedures of RX FIFO Reading

1. When RX FIFO is full, WTR (or FSYNC) can be used to trigger MCU for RX FIFO reading.
2. Send Strobe command - RX FIFO read pointer reset.
3. MCU read 64-bytes from RX FIFO.
4. Done

Figure 16.3 Easy FIFO

![figure](A7105_Datasheet_v1.4_artifacts/p69_pic2.png)

Electrical diagram

16.4.2 Segment FIFO

![figure](A7105_Datasheet_v1.4_artifacts/p70_pic1.png)

Logo

## 2.4G FSK/GFSK Transceiver

In Segment FIFO, TX FIFO length is equal to (FEP [7:0] - PSA [5:0] + 1). FPM [1:0] should be zero. This function is very useful for button applications. In such case, each button is used to transmit fixed code (data) every time. During initialization, each fixed code is written into corresponding segment FIFO once and for all. Then, if button is triggered, MCU just assigns corresponding segment FIFO (PSA [5:0] and FEP [7:0]) and issues TX strobe command.

If TX FIFO is arranged into 8 segments, each TX segment and RX FIFO length are 8 bytes

|   TX - Segment | TX - PSA   | TX - FEP   |   TX - FIFO | Control Registers - PSA[5:0] (04h)   | Control Registers - FEP[7:0] (03h)   |   Control Registers - FPM[1:0] (04h) | Control Registers   |
|----------------|------------|------------|-------------|--------------------------------------|--------------------------------------|--------------------------------------|---------------------|
|              1 | PSA1       | FEP1       |           8 | 0x00                                 | 0x07                                 |                                    0 |                     |
|              2 | PSA2       | FEP2       |           8 | 0x08                                 | 0x0F                                 |                                    0 |                     |
|              3 | PSA3       | FEP3       |           8 | 0x10                                 | 0x17                                 |                                    0 |                     |
|              4 | PSA4       | FEP4       |           8 | 0x18                                 | 0x1F                                 |                                    0 |                     |
|              5 | PSA5       | FEP5       |           8 | 0x20                                 | 0x27                                 |                                    0 |                     |
|              6 | PSA6       | FEP6       |           8 | 0x28                                 | 0x2F                                 |                                    0 |                     |
|              7 | PSA7       | FEP7       |           8 | 0x30                                 | 0x37                                 |                                    0 |                     |
|              8 | PSA8       | FEP8       |           8 | 0x38                                 | 0x3F                                 |                                    0 |                     |

|   RX - FIFO Length (byte) |   Control Registers - PSA [5:0] (04h) | Control Registers - FEP [7:0] (03h)   |   Control Registers - FPM[1:0] (04h) |
|---------------------------|---------------------------------------|---------------------------------------|--------------------------------------|
|                         8 |                                     0 | 0x07                                  |                                    0 |

Table 16.3 Segment FIFO is arranged into 8 segments

## Procedures of TX FIFO Transmitting

1. Initialize all control registers (refer to A7105 reference code).
2. Refer to section 11.2 ~ 11.4.
3. Send strobe command - TX FIFO write pointer reset.
4. MCU writes fixed code into corresponding segment FIFO once and for all.
5. To consign Segment 1, set PSA = 0x00 and FEP= 0x07

To consign Segment 2, set PSA = 0x08 and FEP= 0x0F

To consign Segment 3, set PSA = 0x10 and FEP= 0x17

To consign Segment 4, set PSA = 0x18 and FEP= 0x1F

To consign Segment 5, set PSA = 0x20 and FEP= 0x27

To consign Segment 6, set PSA = 0x28 and FEP= 0x2F

To consign Segment 7, set PSA = 0x30 and FEP= 0x37

To consign Segment 8, set PSA = 0x38 and FEP= 0x3F

6. Send TX strobe Command.
7. Done.

## Procedures of RX FIFO Reading

1. When RX FIFO is full, WTR (or FSYNC) is used to trigger MCU for RX FIFO reading.
2. Send strobe command - RX FIFO read pointer reset.
3. MCU read 8-bytes from RX FIFO.
4. Done.

![figure](A7105_Datasheet_v1.4_artifacts/p71_pic1.png)

Logo

## Definitions

DP : Deliver Pointer

RP : Received Pointer

TX FIFO Empty = DP reaches FEP[7:0] RX FIFO FULL = RP reaches FEP[7:0]

Figure 16.4 Segment FIFO Mode

![figure](A7105_Datasheet_v1.4_artifacts/p71_pic2.png)

Cad drawing

![figure](A7105_Datasheet_v1.4_artifacts/p72_pic1.png)

Logo

## 16.4.3 FIFO Extension

In FIFO Extension, payload is programmable up to 256 bytes. In this mode, SPI data rate is important to prevent error operation of FIFO extension. Therefore, MCU's SPI data rate shall be faster than A105 on-air data rate. Then, FPM [1:0] is used to set FIFO Pointer Flag (FPF) to inform MCU correct timing to write TX-FIFO or read RX-FIFO. FIFO pointer Flag (FPF) is output to pin CKO by set CKOS = [0010] (0AH).

## Procedures of TX FIFO Extension

1. Initialize all control registers (refer to A7105 reference code).
2. Set FEP [7:0] = 0xFF for 256-bytes FIFO extension.
3. Set FPM [1:0] = 11 for FFP trigger condition.
4. Refer to section 11.2 ~ 11.4.
5. Send Strobe command - TX FIFO write pointer reset.
6. MCU writes 1 st 64-bytes TX FIFO.
7. Send TX Strobe command.
8. MCU monitors FFP from A7105.
9. FFP triggers MCU to write 2 nd 48-bytes TX FIFO.
10. MCU monitors FFP from A7105.
11. FFP triggers MCU to write 3 rd 48-bytes TX FIFO.
12. MCU monitors FFP from A7105.
13. FFP triggers MCU to write 4 th 48-bytes TX FIFO.
14. MCU monitors FFP from A7105.
15. FFP triggers MCU to write 5 th 48-bytes TX FIFO.
16. Done.

Figure 16.5 Reference timing of TX FIFO Extension

![figure](A7105_Datasheet_v1.4_artifacts/p72_pic2.png)

Flow chart

In TX mode, when the result of WTX (write TX pointer) subtracting DP (deliver pointer) is equal or less than the value set by FPM [1:0], FFP is 1. Otherwise FFP is 0.

![figure](A7105_Datasheet_v1.4_artifacts/p73_pic1.png)

Logo

## TX Mode

| FPM [1:0]   |   Bytes in TX FIFO | FPF = 1 (CKO pin)   | Note                              |
|-------------|--------------------|---------------------|-----------------------------------|
| [00]        |                  4 | WTX - DP <= 4       | FPF=1, when delivering 60 th byte |
| [01]        |                  8 | WTX - DP <= 8       | FPF=1, when delivering 56 th byte |
| [10]        |                 12 | WTX - DP <= 12      | FPF=1, when delivering 52 th byte |
| [11]        |                 16 | WTX - DP <= 16      | FPF=1, when delivering 48 th byte |

## Definitions

DP : Deliver Pointer

RP : Received Pointer

WTX : Write TX FIFO Pointer

Delta : WTX-DP+1 = 16 if FPM=11

TX FIFO Empty = DP reaches FEP[7:0]

RX FIFO FULL = RP reaches FEP[7:0]

Figure 16.6 TX FIFO Extension

![figure](A7105_Datasheet_v1.4_artifacts/p73_pic2.png)

Electrical diagram

![figure](A7105_Datasheet_v1.4_artifacts/p74_pic1.png)

Logo

## Procedures of RX FIFO Reading

1. Initialize all control registers (refer A7105 reference code).
2. Set FEP [7:0] = 0xFF for 256-bytes FIFO extension.
3. Set FPM [1:0] = 11b for FFP trigger condition.
4. Set CKO Register = 0x12
5. Send Strobe command - RX FIFO read pointer reset.
6. Send RX Strobe command.
7. MCU monitors FFP from A7105's CKO pin.
8. FFP triggers MCU to read 1 st 48-bytes RX FIFO.
9. Monitor FFP.
10. FFP triggers MCU to read 2 nd 48-bytes RX FIFO.
11. Monitor FFP.
12. FFP triggers MCU to read 3 rd 48-bytes RX FIFO.
13. Monitor FFP.
14. FFP triggers MCU to read 4 th 48-bytes RX FIFO.
15. Monitor FFP.
16. FFP triggers MCU to read 5 th 48-bytes RX FIFO.
17. Monitor WTR falling edge or WTR = low, read the rest 16-bytes RX FIFO
18. Done.

Figure 16.7 Reference timing of RX FIFO Extension

![figure](A7105_Datasheet_v1.4_artifacts/p74_pic2.png)

Bar chart

In RX mode, when the result of RP (received pointer) subtracting RRX (read RX pointer) is larger than the value set by FPM [1:0], FFP is 1. Otherwise FFP is 0.

![figure](A7105_Datasheet_v1.4_artifacts/p75_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

## RX Mode

| FPM [1:0]   |   Bytes in RX FIFO | FPF = 1 (CKO pin)   | Note                            |
|-------------|--------------------|---------------------|---------------------------------|
| [00]        |                 60 | RP - RRX > 60       | FPF=1, when receiving 60th byte |
| [01]        |                 56 | RP - RRX > 56       | FPF=1, when receiving 56th byte |
| [10]        |                 52 | RP - RRX > 52       | FPF=1, when receiving 52th byte |
| [11]        |                 48 | RP - RRX > 48       | FPF=1, when receiving 48th byte |

## Definitions

DP : Deliver Pointer

RP : Received Pointer

RRX : Read FIFO Pointer

Delta : RP-RRX+1 = 48 if FPM=11

TX FIFO Empty = DP reaches FEP[7:0]

RX FIFO FULL = RP reaches FEP[7:0]

Figure 16.8 RX FIFO Extension Mode

![figure](A7105_Datasheet_v1.4_artifacts/p75_pic2.png)

Electrical diagram

![figure](A7105_Datasheet_v1.4_artifacts/p76_pic1.png)

Logo

## 17. ADC (Analog to Digital Converter)

A7105 has built-in 8-bits ADC do RSSI measurement as well as carrier detection function. User can set FSARS (1Eh) to select 4MHz or 8MHz ADC clock (FADC). The ADC converting time is 20 x ADC clock periods.

| Bit   | Mode   | Mode    | Mode                  |
|-------|--------|---------|-----------------------|
| XADS  | RSS    | Standby | RX                    |
| 0     | 1      | None    | RSSI / Carrier detect |

Table 17.1 Setting of ADC function

## Relative Control Register

Mode Control Register (Address: 01h)

| Bit   | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Name  | R     | DDPC    | ARSSI   | AIF     | CD      | WWSE    | FMT     | FMS     | ADCM    |
| Name  | W     | DDPC    | ARSSI   | AIF     | DFCD    | WWSE    | FMT     | FMS     | ADCM    |
| Reset |       | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |

RSSI Threshold Register (Address: 1 Dh)

| Name           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| RSSI Threshold | R     | ADC7    | ADC6    | ADC5    | ADC4    | ADC3    | ADC2    | ADC1    | ADC0    |
| RSSI Threshold | W     | RTH7    | RTH6    | RTH5    | RTH4    | RTH3    | RTH2    | RTH1    | RTH0    |
| Reset          |       | 1       | 0       | 0       | 1       | 0       | 0       | 0       | 1       |

ADC Control Register (Address: 1Eh)

| Name        | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|-------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| ADC Control | W     | RSM1    | RSM0    | ERSS    | FSARS   | --      | XADS    | RSS     | CDM     |
| Reset       |       | 0       | 1       | 0       | 1       | --      | 0       | 1       | 1       |

## 17.1 RSSI Measurement

A7105 supports 8-bits digital RSSI to detect RF signal strength. RSSI value is stored in ADC [7:0] (1Dh). Fig 17.1 shows a typical plot of RSSI reading as a function of input power. This curve is base on the current gain setting of A7105 reference code. A7105 automatically averages 8-times ADC conversion a RSSI measurement until AT7105 exits RX mode. Therefore, each RSSI measuring time is (8 x 20 x FADC). For quick RSSI measurement, recommend to set FSARS = 1 (FADC =8MHz, 20 us measuring time). For power saving, recommend to set FSARS = 0 (FADC =4MHz, 40 us measuring time). Be aware RSSI accuracy is about ± 6dBm.

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p77_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

Figure 17.1 Typical RSSI characteristic.

![figure](A7105_Datasheet_v1.4_artifacts/p77_pic2.png)

Line chart

## Auto RSSI measurement for TX Power:

1. Set wanted F RXLO (Refer to chapter 14).
2. Set RSS= 1 (1Eh), FSARS= 0 (1Eh, 4MHz ADC clock).
3. Enable ARSSI= 1 (01h).
4. Send RX Strobe command.
5. In RX mode, 8-times average a RSSI measurement periodically.
6. Exit RX mode, user can read digital RSSI value from ADC [7:0] (1Dh) for TX power.

In step 6, if A7105 is set in direct mode, MCU shall let A7105 exit RX mode within 40 us to prevent RSSI inaccuracy.

Figure 17.2 RSSI Measurement of TX Power.

![figure](A7105_Datasheet_v1.4_artifacts/p77_pic3.png)

Electrical diagram

## Auto RSSI measurement for Background Power:

1. Set wanted F RXLO (Refer to chapter 14).
2. Set RSS= 1 (1Eh), FSARS= 0 (1Eh, 4MHz ADC clock).

![figure](A7105_Datasheet_v1.4_artifacts/p78_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

3. Enable ARSSI= 1 (01h).
4. Send RX Strobe command.
5. MCU delays min. 140us.
6. Read digital RSSI value from ADC [7:0] (1Dh) to get background power.
7. Send other Strobe command to let A7105 exit RX mode.

Figure 17.3 RSSI Measurement of Background Power.

![figure](A7105_Datasheet_v1.4_artifacts/p78_pic2.png)

Electrical diagram

## 17.2 Carrier Detect

Base on RSSI measurement, user can extend its application to do carrier detect (CD). In Carrier Detect mode, RSSI is refresh every 5 us without 8-times average. If RSSI level is below threshold level (RTH), CD is output high to GIO1 or GIO2 pin to inform MCU that current channel is busy.

Below is a reference procedure:

1. Set RTH (1Dh) for absolute RSSI threshold level (ex. RTH = 80d).
2. Set GIO2S = [0010] (0Ch) for Carrier Detect to GIO2 pin.
3. (2-1) Set wanted $FR_{XLO}$ (Refer to chapter 14).
4. (2-2) Set RSS= 1 (1Eh), FSARS= 0 (1Eh, 4MHz ADC clock), RSM= [11] (1Eh, hysteresis, 20d).
5. (2-3) Enable ARSSI= 1 (01h).
6. (2-4) Send RX Strobe command.
7. (2-5) MCU enables a timer delay (min. 100 us).
3. MCU checks GIO2 pin.
9. (3-1) If ADC ≧ (RTH+RSM), GIO2 = 0.
10. (3-2) If ADC ≧ (RTH), GIO2 = 1.
11. (3-3) If ADC locates in hysteresis zone, GIO2 = previous state.
4. Exit RX mode.

![figure](A7105_Datasheet_v1.4_artifacts/p79_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p79_pic2.png)

Line chart

Figure 17.4 Carrier Detect Zone, a reference setting only.

## 18. Battery Detect

A7105 has a built-in battery detector to check supply voltage (REGI pin). The detecting range is 2.0V ~ 2.7V in 8 levels.

## Relative Control Register

Battery detect Register (Address: 27h)

| Name           | R/W   | Bit 7   | Bit 6   | Bit 5   | Bit 4   | Bit 3   | Bit 2   | Bit 1   | Bit 0   |
|----------------|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| Battery detect | R     | --      | --      | --      | BDF     | --      | --      | --      | --      |
|                | W     | RGS     | RGV1    | RGV0    | --      | BVT2    | BVT1    | BVT0    | BDS     |
| Reset          |       | 0       | 0       | 0       | --      | 0       | 1       | 1       | 0       |

BVT [2:0]: Battery voltage detect threshold.

[000] 2.0V. [001]: 2.1V. [010]: 2.2V. [011]: 2.3V.

[100] 2.4V. [101]: 2.5V. [110]: 2.6V. [111]: 2.7V.

Below is the procedure to detect low voltage input (ex. below 2.1V):

1. Set A7105 in standby or PLL mode.
2. Set BVT (27h) = [001] and enable BDS (27h) = 1.
3. After 5 us, BDS is auto clear.
4. MCU reads BDF (27h).

If REGI pin &gt; 2.1V,

BDF = 1 (battery high). Else, BDF = 0 (battery low).

![figure](A7105_Datasheet_v1.4_artifacts/p80_pic1.png)

Logo

## 19 TX power setting

A7105 supports programmable TX power from – 20dBm ~ 1 dBm by TX test register (28h). User can configures PAC[1:0] and TBG[2:0] for different TX power level. The following tables show the typical TX power vs. current in different settings..

## For PAC = 3:

| TBG             |     0 |     1 |     2 |    3 |    4 |    5 |    6 |     7 |
|-----------------|-------|-------|-------|------|------|------|------|-------|
| TX output (dBm) | -17.6 | -14.5 |   -10 | -7.2 | -5.1 | -3.5 | -0.5 |   1.3 |
| Current (mA)    |  17.6 |  17.7 | 17.78 | 18.1 | 18.2 | 18.5 | 19.5 | 21.25 |

## For PAC = 2:

| TBG             |     0 |     1 |    2 |     3 |     4 |     5 |    6 |   7 |
|-----------------|-------|-------|------|-------|-------|-------|------|-----|
| TX output (dBm) | -18.7 | -15.2 |  -12 | -8.54 | -6.84 | -4.77 | -1.5 | 0.1 |
| Current (mA)    |  15.3 |  15.4 | 15.5 |  15.8 |  16.1 |  16.5 | 17.6 |  19 |

## For PAC = 1:

| TBG             |     0 |     1 |     2 |     3 |    4 |    5 |    6 |    7 |
|-----------------|-------|-------|-------|-------|------|------|------|------|
| TX output (dBm) | -20.7 | -16.9 | -13.8 | -10.4 | -8.3 | -6.3 | -3.4 | -0.5 |
| Current (mA)    |  13.4 |  13.5 |  13.7 |  13.9 | 14.3 | 14.5 | 15.9 |   18 |

## For PAC = 0:

| TBG             |     0 |     1 |     2 |     3 |     4 |    5 |    6 |    7 |
|-----------------|-------|-------|-------|-------|-------|------|------|------|
| TX output (dBm) | -23.3 | -19.2 | -16.6 | -13.2 | -10.9 | -8.9 | -4.8 | -2.0 |
| Current (mA)    |  12.4 |  12.5 |  12.6 |  12.9 |  13.3 | 13.3 | 14.9 | 16.9 |

For 0 dBm TX output power, the register setting: PAC = 2 and TBG = 7 are recommended. For -10 dBm TX output power (low current requirement), PAC = 1 and TBG = 3 is recommended.

![figure](A7105_Datasheet_v1.4_artifacts/p81_pic1.png)

Logo

## 20. Application circuit

Below are AMICCOM's ref. design module, MD7105-A06, circuit example and its PCB layout.

## MD7105-A06-07

![figure](A7105_Datasheet_v1.4_artifacts/p81_pic2.png)

Electrical diagram

1. A7105 schematic for RF layouts with single ended 50Ω RF output.
2. C14 and C15 must be matched to the crystal's load capacitance (Cload). Y1 is a 16MHz crystal with 18 pF Cload, max 80ohm ESR and 20 ppm tolerance. Please see application note for detail.

![figure](A7105_Datasheet_v1.4_artifacts/p82_pic1.png)

Logo

## A7105

## 2.4G FSK/GFSK Transceiver

MD7105-A06 which size is 12.3mm x 23.3mm with PCB antenna is suitable for small form factor application. MD7105-A06 is based on a design by a double-sided FR-4 board of 0.8mm thickness. All passive components are 0402 size. This PCB has a ground plane on the bottom layer. Additionally, there are ground areas on the component side of the board to ensure sufficient grounding of critical components. Keep sufficient via holes to connect the top layer ground areas to the bottom layer ground plane. Be notice, IC back side plate shall be well-solder to ground; otherwise, it will impact RF performance.

To get a good RF performance, a well designed PCB is necessary. A poor layout can lead to loss of RF performance especially on matching networks as well as VDD bypass capacitors. PCB layout of critical traces shall follow AMICCOM's recommended values and layout placement. Long power supply lines on the PCB should be avoided. Keep GND via holes as close as possible to A7105's GND pad and IC back side plate (GND).

![figure](A7105_Datasheet_v1.4_artifacts/p82_pic2.png)

Cad drawing

## Be Notice,

1. IC Back side plate shall be well-solder to ground (U1 area) for good RF performance.
2. Need at least 9 GND via holes at U1 area

![figure](A7105_Datasheet_v1.4_artifacts/p83_pic1.png)

Logo

## 21. Abbreviations

| ADC   | Analog to Digital Converter        |
|-------|------------------------------------|
| AIF   | Auto IF                            |
| FC    | Frequency Compensation             |
| AGC   | Automatic Gain Control             |
| BER   | Bit Error Rate                     |
| BW    | Bandwidth                          |
| CD    | Carrier Detect                     |
| CHSP  | Channel Step                       |
| CRC   | Cyclic Redundancy Check            |
| DC    | Direct Current                     |
| FEC   | Forward Error Correction           |
| FIFO  | First in First out                 |
| FSK   | Frequency Shift Keying             |
| ID    | Identifier                         |
| IF    | Intermediate Frequency             |
| ISM   | Industrial, Scientific and Medical |
| LO    | Local Oscillator                   |
| MCU   | Micro Controller Unit              |
| PFD   | Phase Frequency Detector for PLL   |
| PLL   | Phase Lock Loop                    |
| POR   | Power on Reset                     |
| RX    | Receiver                           |
| RXLO  | Receiver Local Oscillator          |
| RSSI  | Received Signal Strength Indicator |
| SPI   | Serial to Parallel Interface       |
| SYCK  | System Clock for digital circuit   |
| TX    | Transmitter                        |
| TXRF  | Transmitter Radio Frequency        |
| VCO   | Voltage Controlled Oscillator      |
| XOSC  | Crystal Oscillator                 |
| XREF  | Crystal Reference frequency        |
| XTAL  | Crystal                            |

## 22. Ordering Information

| Part No.     | Package                                    | Units Per Reel / Tray   |
|--------------|--------------------------------------------|-------------------------|
| A71X05AQFI/Q | QFN20L, Pb Free, Tape & Reel, -40°C ~ 85°C | 3K                      |
| A71X05AQFI   | QFN20L, Pb Free, Tray, -40°C ~ 85°C        | 490EA                   |
| A71X05BH     | Die form, -40°C ~ 85°C                     | 100EA                   |

## A7105

## 2.4G FSK/GFSK Transceiver

![figure](A7105_Datasheet_v1.4_artifacts/p84_pic1.png)

Logo

## 23. Package Information

QFN 20L (4 X 4 X 0.8mm) Outline Dimensions

![figure](A7105_Datasheet_v1.4_artifacts/p84_pic2.png)

Cad drawing

| Symbol   | Dimensions in inches - Min   | Dimensions in inches - Nom   | Dimensions in inches - Max   | Dimensions in mm - Min   | Dimensions in mm - Nom   | Dimensions in mm - Max   |
|----------|------------------------------|------------------------------|------------------------------|--------------------------|--------------------------|--------------------------|
| A        | 0.028                        | 0.030                        | 0.032                        | 0.70                     | 0.75                     | 0.80                     |
| A1       | 0.000                        | 0.001                        | 0.002                        | 0.00                     | 0.02                     | 0.05                     |
| A3       | 0.008 REF                    | 0.008 REF                    | 0.008 REF                    | 0.203 REF                | 0.203 REF                | 0.203 REF                |
| b        | 0.007                        | 0.010                        | 0.012                        | 0.18                     | 0.25                     | 0.30                     |
| D        | 0.154                        | 0.158                        | 0.161                        | 3.90                     | 4.00                     | 4.10                     |
| D2       | 0.075                        | 0.079                        | 0.083                        | 1.90                     | 2.00                     | 2.10                     |
| E        | 0.154                        | 0.158                        | 0.161                        | 3.90                     | 4.00                     | 4.10                     |
| E2       | 0.075                        | 0.079                        | 0.083                        | 1.90                     | 2.00                     | 2.10                     |
| e        | 0.020 BSC                    | 0.020 BSC                    | 0.020 BSC                    | 0.50 BSC                 | 0.50 BSC                 | 0.50 BSC                 |
| L        | 0.012                        | 0.016                        | 0.020                        | 0.30                     | 0.40                     | 0.50                     |
| y        | 0.003                        | 0.003                        | 0.003                        | 0.08                     | 0.08                     | 0.08                     |

## 24. Top Marking Information

unit: inches/mm

![figure](A7105_Datasheet_v1.4_artifacts/p85_pic1.png)

Logo

A7105

2.4G FSK/GFSK Transceiver

## A71X05AQF

▪ Part No. : 71X05AQFI

▪ Pin Count : 20

▪ Package Type : QFN

▪ Dimension : 4*4 mm

▪ Mark Method : Laser Mark

▪ Character Type : Arial

![figure](A7105_Datasheet_v1.4_artifacts/p85_pic2.png)

Engineering drawing

A : 0.55

B : 0.36

C1 : 0.25

C2 : 0.3

C3 : 0.2

D : 0.03

A1 : 0.75

B2 : 0.7

![figure](A7105_Datasheet_v1.4_artifacts/p85_pic3.png)

Line chart

DATECODE

PKG HOUSE ID

LOT NO.

(max. 9 characters)

F=G

I=J

K=L

![figure](A7105_Datasheet_v1.4_artifacts/p85_pic4.png)

Line chart

## 25. Reflow Profile

LEAD FREE (GREEN) PROFILE :

![figure](A7105_Datasheet_v1.4_artifacts/p86_pic1.png)

Line chart

Actual Measurement Graph

![figure](A7105_Datasheet_v1.4_artifacts/p86_pic2.png)

Line chart

![figure](A7105_Datasheet_v1.4_artifacts/p87_pic1.png)

Logo

## 26. Type Reel Information

## Cover / Carrier Tape Dimension

![figure](A7105_Datasheet_v1.4_artifacts/p87_pic2.png)

Cad drawing

| TYPE            |   P |   A0 |   B0 |   P0 |   P1 |   D0 | D1   |    E |   F |   W |
|-----------------|-----|------|------|------|------|------|------|------|-----|-----|
| 20 QFN 4*4      |   8 | 4.35 | 4.35 |  4.0 |  2.0 |  1.5 | 1.5  | 1.75 | 5.5 |  12 |
| 24 QFN 4*4      |   8 |  4.4 |  4.4 |  4.0 |  2.0 |  1.5 | 1.5  | 1.75 | 5.5 |  12 |
| 32 QFN 5*5      |   8 | 5.25 | 5.25 |  4.0 |  2.0 |  1.5 | 1.5  | 1.75 | 5.5 |  12 |
| QFN3*3 / DFN-10 |   4 |  3.2 |  3.2 |  4.0 |  2.0 |  1.5 | -    | 1.75 | 1.9 |   8 |
| 20 SSOP         |  12 |  8.2 |  7.5 |  4.0 |  2.0 |  1.5 | 1.5  | 1.75 | 7.5 |  16 |
| 24 SSOP         |  12 |  8.2 |  8.8 |  4.0 |  2.0 |  1.5 | 1.5  | 1.75 | 7.5 |  16 |

![figure](A7105_Datasheet_v1.4_artifacts/p87_pic3.png)

Cad drawing

| TYPE            |   K0 |    t |   COVER TAPE WIDTH |
|-----------------|------|------|--------------------|
| 20 QFN (4X4)    |  1.1 |  0.3 |                9.2 |
| 24 QFN (4X4)    |  1.4 |  0.3 |                9.2 |
| 32 QFN (5X5)    |  1.1 |  0.3 |                9.2 |
| QFN3*3 / DFN-10 | 0.75 | 0.25 |                  8 |
| 20 SSOP         |  2.5 |  0.3 |               13.3 |
| 24 SSOP         |  2.1 |  0.3 |               13.3 |

![figure](A7105_Datasheet_v1.4_artifacts/p88_pic1.png)

Logo

## REEL DIMENSIONS

![figure](A7105_Datasheet_v1.4_artifacts/p88_pic2.png)

Cad drawing

Unit: mm

| TYPE                                                  | G                     | N         | T         | M             | D             | K               | L               |    R |
|-------------------------------------------------------|-----------------------|-----------|-----------|---------------|---------------|-----------------|-----------------|------|
| 20 QFN(4X4) 24 QFN(4X4) 32 QFN(5X5) QFN(3X3) / DFN-10 | 12.8+0.6/-0.4 100 REF | 18.2(MAX) | 1.75±0.25 | 13.0+0.5/-0.2 | 2.0±0.5       | 330 + 0.00/-1.0 | 20.2            |      |
| 20 SSOP 24 SSOP                                       | 16.4+2.0/-0.0         | 100 REF   | 22.4(MAX) | 1.75±0.25     | 13.0+0.2/-0.2 | 1.9±0.4         | 330 + 0.00/-1.0 | 20.2 |

![figure](A7105_Datasheet_v1.4_artifacts/p89_pic1.png)

Logo

## 27. Product Status

| Data Sheet Identification   | Product Status                           | Definition                                                                                                                                                                                                                                  |
|-----------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Objective                   | Planned or Under Development             | This data sheet contains the design specifications for product development. Specifications may change in any manner without notice.                                                                                                         |
| Preliminary                 | Engineering Samples and First Production | This data sheet contains preliminary data, and supplementary data will be published at a later date. AMICCOM reserves the right to make changes at any time without notice in order to improve design and supply the best possible product. |
| No Identification           | Noted Full Production                    | This data sheet contains the final specifications. AMICCOM reserves the right to make changes at any time without notice in order to improve design and supply the best possible product.                                                   |
| Obsolete                    | Not In Production                        | This data sheet contains specifications on a product that has been discontinued by AMICCOM. The data sheet is printed for reference information only.                                                                                       |

![figure](A7105_Datasheet_v1.4_artifacts/p89_pic2.png)

Logo

## Headquarter

A3, 1F, No.1, Li-Hsin Rd. 1, Hsinchu Science Park,

Taiwan 30078

Tel: 886-3-5785818

## Shenzhen Office

Rm., 2003, DongFeng Building, No. 2010,

Shennan Zhonglu Rd., Futian Dist., Shenzhen, China

Post code: 518031

## Web Site

http://www.amiccom.com.tw

![figure](A7105_Datasheet_v1.4_artifacts/p89_pic3.png)

Logo

![figure](A7105_Datasheet_v1.4_artifacts/p89_pic4.png)

Logo
---

## Source notes
- Source: `AMICCOM/A7105_Datasheet_v1.4.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `A7105_Datasheet_v1.4_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
Jan. 2011, Version 1.4                     1 AMICCOM Electronics Corporation
~~~~

### Supplement page 2

~~~~text
Jan. 2011, Version 1.4                      2 AMICCOM Electronics Corporation
~~~~

### Supplement page 3

~~~~text
Jan. 2011, Version 1.4                      3 AMICCOM Electronics Corporation
~~~~

### Supplement page 4

~~~~text
Jan. 2011, Version 1.4                      4 AMICCOM Electronics Corporation
~~~~

### Supplement page 5

~~~~text
Jan. 2011, Version 1.4                      5 AMICCOM Electronics Corporation
~~~~

### Supplement page 6

~~~~text
Jan. 2011, Version 1.4                      6 AMICCOM Electronics Corporation
~~~~

### Supplement page 7

~~~~text
Jan. 2011, Version 1.4                      7 AMICCOM Electronics Corporation
~~~~

### Supplement page 8

~~~~text
Jan. 2011, Version 1.4                      8 AMICCOM Electronics Corporation
161719 1820
data packet handle
data packet handle
IFAMP
~~~~

### Supplement page 9

~~~~text
Jan. 2011, Version 1.4                      9 AMICCOM Electronics Corporation
~~~~

### Supplement page 10

~~~~text
Jan. 2011, Version 1.4                      10 AMICCOM Electronics Corporation
10+60 mSTX ready time*6
Data rate 500K (FIF = 500KHz) -95 dBmReceiver sensitivity
~~~~

### Supplement page 11

~~~~text
Jan. 2011, Version 1.4                      11 AMICCOM Electronics Corporation
Data rate = 250 Kbps 10+100 msLO fixed
~~~~

### Supplement page 12

~~~~text
Jan. 2011, Version 1.4                      12 AMICCOM Electronics Corporation
W WWS_SL7 WWS_SL6 WWS_SL5 WWS_SL4 WWS_SL3 WWS_SL2 WWS_SL1 WWS_SL007h
W FP15 FP14 FP13 FP12 FP11 FP10 FP9 FP812h
W FP7 FP6 FP5 FP4 FP3 FP2 FP1 FP013h
~~~~

### Supplement page 13

~~~~text
Jan. 2011, Version 1.4                      13 AMICCOM Electronics Corporation
W -- -- -- MFBS MFB3 MFB2 MFB1 MFB022h
W -- -- VCCS MVCS VCOC3 VCOC2 VCOC1 VCOC024h
W -- -- -- -- MVBS MVB2 MVB1 MVB025h
~~~~

### Supplement page 14

~~~~text
Jan. 2011, Version 1.4                      14 AMICCOM Electronics Corporation
~~~~

### Supplement page 15

~~~~text
Jan. 2011, Version 1.4                      15 AMICCOM Electronics Corporation
~~~~

### Supplement page 16

~~~~text
Jan. 2011, Version 1.4                      16 AMICCOM Electronics Corporation
~~~~

### Supplement page 17

~~~~text
Jan. 2011, Version 1.4                      17 AMICCOM Electronics Corporation
~~~~

### Supplement page 18

~~~~text
Jan. 2011, Version 1.4                      18 AMICCOM Electronics Corporation
No Command Required
Preamble + ID Code + PayloadRF Port
GIO2 Pin - TMOE
~~~~

### Supplement page 19

~~~~text
Jan. 2011, Version 1.4                      19 AMICCOM Electronics Corporation
No Command Required
Preamble + ID Code + PayloadRF Port
~~~~

### Supplement page 20

~~~~text
Jan. 2011, Version 1.4                      20 AMICCOM Electronics Corporation
~~~~

### Supplement page 21

~~~~text
Jan. 2011, Version 1.4                      21 AMICCOM Electronics Corporation
FDEV= FPFD x 127 x (FD [4:0] + 1) x 2(FDP [2:0] ) / 224.
16MHz 01111b (0x0F) 124
24MHz 01010b (0x0A) 127
24MHz 01111b (0x0F)
01011b (0x0B)
~~~~

### Supplement page 22

~~~~text
Jan. 2011, Version 1.4                      22 AMICCOM Electronics Corporation
300 us WSEL
~~~~

### Supplement page 23

~~~~text
Jan. 2011, Version 1.4                      23 AMICCOM Electronics Corporation
~~~~

### Supplement page 24

~~~~text
Jan. 2011, Version 1.4                      24 AMICCOM Electronics Corporation
~~~~

### Supplement page 25

~~~~text
Jan. 2011, Version 1.4                      25 AMICCOM Electronics Corporation
~~~~

### Supplement page 26

~~~~text
Jan. 2011, Version 1.4                      26 AMICCOM Electronics Corporation
~~~~

### Supplement page 27

~~~~text
Jan. 2011, Version 1.4                      27 AMICCOM Electronics Corporation
Recommend settingTypical
~~~~

### Supplement page 28

~~~~text
Jan. 2011, Version 1.4                      28 AMICCOM Electronics Corporation
~~~~

### Supplement page 29

~~~~text
Jan. 2011, Version 1.4                      29 AMICCOM Electronics Corporation
~~~~

### Supplement page 30

~~~~text
Jan. 2011, Version 1.4                      30 AMICCOM Electronics Corporation
ADDRreg DataByte ADDRreg ADDRreg
ADDRFIFO DataByte0 DataByte1 DataByte2 DataByte3
ADDRID DataByte0 DataByte1 DataByte2 DataByte3
DataByten
CommandSTBY Mode
STBY Mode
~~~~

### Supplement page 31

~~~~text
Jan. 2011, Version 1.4                      31 AMICCOM Electronics Corporation
~~~~

### Supplement page 32

~~~~text
Jan. 2011, Version 1.4                      32 AMICCOM Electronics Corporation
A7 DW7A0A1A2A3A4A5A6 DW0DW5DW6 DW1
A7 DR7A0A1A2A3A4A5A6 DR0DR5DR6 DR1SDIO
A7 DW7A0A1A2A3A4A5A6 DW0DW5DW6 DW1
GIOx DR7 DR1DR0DR5DR6 DR2
SDI A7 A0A1A2A3A4A5A6 x
~~~~

### Supplement page 33

~~~~text
Jan. 2011, Version 1.4                      33 AMICCOM Electronics Corporation
~~~~

### Supplement page 34

~~~~text
Jan. 2011, Version 1.4                      34 AMICCOM Electronics Corporation
A7 A4A5A6
A7 A4A5A6 A3 A0A1A2
~~~~

### Supplement page 35

~~~~text
Jan. 2011, Version 1.4                      35 AMICCOM Electronics Corporation
~~~~

### Supplement page 36

~~~~text
Jan. 2011, Version 1.4                      36 AMICCOM Electronics Corporation
~~~~

### Supplement page 37

~~~~text
Jan. 2011, Version 1.4                      37 AMICCOM Electronics Corporation
A7 DW7A0A1A2A3A4A5A6 DW0DW5DW6 DW1
Step1:  Deliver A7~A0 = 01000110 (A6=1 for read, A5~A0 = 000110 for ID addr, 06h).
~~~~

### Supplement page 38

~~~~text
Jan. 2011, Version 1.4                      38 AMICCOM Electronics Corporation
Step1:  Deliver A7~A0 = 01000101 (A6=1 for read control register and issue FIFO at address 05h).
~~~~

### Supplement page 39

~~~~text
Jan. 2011, Version 1.4                      39 AMICCOM Electronics Corporation
~~~~

### Supplement page 40

~~~~text
Jan. 2011, Version 1.4                      40 AMICCOM Electronics Corporation
(4) Quick Direct Mode (FMS=0 and FIFO ignored, write packet @ TX mode, read packet @ RX mode)
~~~~

### Supplement page 41

~~~~text
Jan. 2011, Version 1.4                      41 AMICCOM Electronics Corporation
~~~~

### Supplement page 42

~~~~text
Jan. 2011, Version 1.4                      42 AMICCOM Electronics Corporation
~~~~

### Supplement page 43

~~~~text
Jan. 2011, Version 1.4                      43 AMICCOM Electronics Corporation
ST3 1000b Enter to SLEEP 10.4.1
ST5-TX 1101b Enter to TX 10.4.6
ST5-RX 1100b Enter to RX 10.4.5
RST-CMD 00000000b Software Reset 10.5
~~~~

### Supplement page 44

~~~~text
Jan. 2011, Version 1.4                      44 AMICCOM Electronics Corporation
No Command Required
Preamble + ID Code + PayloadRF In/Out Pin
No Command Required
Preamble + ID Code + PayloadRF In/Out Pin
~~~~

### Supplement page 45

~~~~text
Jan. 2011, Version 1.4                      45 AMICCOM Electronics Corporation
ST3 1000b Enter to SLEEP 10.4.1
ST5-TX 1101b Enter to TX 10.4.6
ST5-RX 1100b Enter to RX 10.4.5
RST-CMD 00000000b Software Reset 10.5
~~~~

### Supplement page 46

~~~~text
Jan. 2011, Version 1.4                      46 AMICCOM Electronics Corporation
No Command Required
Preamble + ID Code + PayloadRF In/Out Pin
No Command Required
Preamble + ID Code + PayloadRF In/Out Pin
~~~~

### Supplement page 47

~~~~text
Jan. 2011, Version 1.4                      47 AMICCOM Electronics Corporation
ST3 1000b Enter to SLEEP 10.4.1
ST5-TX 1101b Enter to TX 10.4.6
ST5-RX 1100b Enter to RX 10.4.5
RST-CMD 00000000b Software Reset 10.5
~~~~

### Supplement page 48

~~~~text
Jan. 2011, Version 1.4                      48 AMICCOM Electronics Corporation
No Command Required
Preamble + ID Code + PayloadRF In/Out Pin
900 us
No Command Required
Preamble + ID Code + PayloadRF In/Out Pin
900 us
~~~~

### Supplement page 49

~~~~text
Jan. 2011, Version 1.4                      49 AMICCOM Electronics Corporation
ST3 1000b Enter to SLEEP 10.4.1
ST5-TX 1101b Enter to TX 10.4.6
ST5-RX 1100b Enter to RX 10.4.5
RST-CMD 00000000b Software Reset 10.5
~~~~

### Supplement page 50

~~~~text
Jan. 2011, Version 1.4                      50 AMICCOM Electronics Corporation
PacketA7105
T0 T3T2
(GPIO2S[3:0]=0000)
(GPIO2S[3:0]=0010)
(GPIO1S[3:0]=0111)
~~~~

### Supplement page 51

~~~~text
Jan. 2011, Version 1.4                      51 AMICCOM Electronics Corporation
T0 T4T3T2
(GPIO2S[3:0]=0011)
Partial premable + Received ID + Payload
Payload Output32-bits ID Sync
(GPIO2S[3:0]=0001)
(GPIO1S[3:0]=0111)
~~~~

### Supplement page 52

~~~~text
Jan. 2011, Version 1.4                      52 AMICCOM Electronics Corporation
~~~~

### Supplement page 53

~~~~text
Jan. 2011, Version 1.4                      53 AMICCOM Electronics Corporation
~~~~

### Supplement page 54

~~~~text
Jan. 2011, Version 1.4                      54 AMICCOM Electronics Corporation
~~~~

### Supplement page 55

~~~~text
Jan. 2011, Version 1.4                      55 AMICCOM Electronics Corporation
~~~~

### Supplement page 56

~~~~text
Jan. 2011, Version 1.4                      56 AMICCOM Electronics Corporation
AC[14:0]/ 216
AFC
BFP[15:0]/ 216
~~~~

### Supplement page 57

~~~~text
Jan. 2011, Version 1.4                      57 AMICCOM Electronics Corporation
W BFP7 BFP6 BFP5 BFP4 BFP3 BFP2 BFP1 BFP0PLL V R AC7/FP7 AC6/FP6 AC5/FP5 AC4/FP4 AC3/FP3 AC2/FP2 AC1/FP1 AC0/FP0
)2 ]0:15[]0:8[(1]0:1[)1()2 ]0:15[]0:8[( 1616PFDLO_BASE BFPBIPRRC FDBLBFPBIPFF XTAL +×+×+=+×=
~~~~

### Supplement page 58

~~~~text
Jan. 2011, Version 1.4                      58 AMICCOM Electronics Corporation
AFC
FLO=240 5.001 M
240 5.001 M
×+= RRC fDBLF XTAL
~~~~

### Supplement page 59

~~~~text
Jan. 2011, Version 1.4                      59 AMICCOM Electronics Corporation
~~~~

### Supplement page 60

~~~~text
Jan. 2011, Version 1.4                      60 AMICCOM Electronics Corporation
~~~~

### Supplement page 61

~~~~text
Jan. 2011, Version 1.4                      61 AMICCOM Electronics Corporation
~~~~

### Supplement page 62

~~~~text
Jan. 2011, Version 1.4                      62 AMICCOM Electronics Corporation
AC[14:0]/ 216
BFP[15:0]/ 216
~~~~

### Supplement page 63

~~~~text
Jan. 2011, Version 1.4                      63 AMICCOM Electronics Corporation
~~~~

### Supplement page 64

~~~~text
Jan. 2011, Version 1.4                      64 AMICCOM Electronics Corporation
~~~~

### Supplement page 65

~~~~text
Jan. 2011, Version 1.4                      65 AMICCOM Electronics Corporation
ID codePreamble Payload (CRC)
4 bytes 4 bytes 2 bytesMax. 256 bytes
FEC encoded/decoded(optional)
~~~~

### Supplement page 66

~~~~text
Jan. 2011, Version 1.4                      66 AMICCOM Electronics Corporation
~~~~

### Supplement page 67

~~~~text
Jan. 2011, Version 1.4                      67 AMICCOM Electronics Corporation
~~~~

### Supplement page 68

~~~~text
Jan. 2011, Version 1.4                      68 AMICCOM Electronics Corporation
~~~~

### Supplement page 69

~~~~text
Jan. 2011, Version 1.4                      69 AMICCOM Electronics Corporation
SPIMCU
~~~~

### Supplement page 70

~~~~text
Jan. 2011, Version 1.4                      70 AMICCOM Electronics Corporation
~~~~

### Supplement page 71

~~~~text
Jan. 2011, Version 1.4                      71 AMICCOM Electronics Corporation
SPIMCU
~~~~

### Supplement page 72

~~~~text
Jan. 2011, Version 1.4                      72 AMICCOM Electronics Corporation
TXRFO Pin
Tx 48 bytesSettling
~~~~

### Supplement page 73

~~~~text
Jan. 2011, Version 1.4                      73 AMICCOM Electronics Corporation
~~~~

### Supplement page 74

~~~~text
Jan. 2011, Version 1.4                      74 AMICCOM Electronics Corporation
~~~~

### Supplement page 75

~~~~text
Jan. 2011, Version 1.4                      75 AMICCOM Electronics Corporation
~~~~

### Supplement page 76

~~~~text
Jan. 2011, Version 1.4                      76 AMICCOM Electronics Corporation
~~~~

### Supplement page 77

~~~~text
Jan. 2011, Version 1.4                      77 AMICCOM Electronics Corporation
120
160
(GPIO1S[3:0]=0000)
(GPIO2S[3:0]=0001)
~~~~

### Supplement page 78

~~~~text
Jan. 2011, Version 1.4                      78 AMICCOM Electronics Corporation
(3-3) If ADC locates in hysteresis zone, GIO2 = previouse state.
T0-T1:  MCU Delay Loop from PLL to RX mode for RSSI measurment
T1      :  Auto RSSI Measurment is done by 8-times average.
(GPIO1S[3:0]=0000)
(GPIO2S[3:0]=0001)
~~~~

### Supplement page 79

~~~~text
Jan. 2011, Version 1.4                      79 AMICCOM Electronics Corporation
120
160
~~~~

### Supplement page 80

~~~~text
Jan. 2011, Version 1.4                      80 AMICCOM Electronics Corporation
Current (mA) 12.4 12.5 12.6 12.9 13.3 13.6 14.9 16.9
~~~~

### Supplement page 81

~~~~text
Jan. 2011, Version 1.4                      81 AMICCOM Electronics Corporation
680pF
10nF C15
33pF
C7 120pF
27pF
2.2uFC10 22pF
4.7nH
1.2nH
C6 10pF
R EGOA
100pF
10pF
0.1uF
R EGOA
R EGOA
2.2uF
BPBG2
RFI3
RFO4
VDA25
VT6
XI8
XO9
VDA310
A710 5PKG
C2 2.2uF
C16
1pF
1pF
3.1nH
C17
1pF
~~~~

### Supplement page 82

~~~~text
Jan. 2011, Version 1.4                      82 AMICCOM Electronics Corporation
~~~~

### Supplement page 83

~~~~text
Jan. 2011, Version 1.4                      83 AMICCOM Electronics Corporation
~~~~

### Supplement page 84

~~~~text
Jan. 2011, Version 1.4                      84 AMICCOM Electronics Corporation
e b C0.10 M A B
0.10// C
Seating Plane
Dimensions in inches Dimensions in mmSymbol
~~~~

### Supplement page 85

~~~~text
Jan. 2011, Version 1.4                      85 AMICCOM Electronics Corporation
~~~~

### Supplement page 86

~~~~text
Jan. 2011, Version 1.4                      86 AMICCOM Electronics Corporation
~~~~

### Supplement page 87

~~~~text
Jan. 2011, Version 1.4                      87 AMICCOM Electronics Corporation
~~~~

### Supplement page 88

~~~~text
Jan. 2011, Version 1.4                      88 AMICCOM Electronics Corporation
~~~~

### Supplement page 89

~~~~text
Jan. 2011, Version 1.4                      89 AMICCOM Electronics Corporation
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
A7105 Data Sheet, 2.4GHz FSK/GFSK Transceiver with 2K ~ 500Kbps data rate
0.1 Modified specification and add section for TX power setting Feb 20th, 2008 Preliminary
0.2 Add top marking info., reflow profile, Carry tape & reel dimensions Oct. 9 th, 2008 Preliminary
0.3 Modify description of state machine and FIFO mode
Rename IRQS1/IRQS2 to GIO1S/GIO2S
Rename GPIO1/GPIO2 to GIO1/GIO2
Add Easy FIFO mode, Segment FIFO mode
Delete thermal sensor function / external voltage measurement
Delete TWWS function
Add State diagram of quick/normal/power saving FIFO mode
Add State diagram of Direct mode
Rename Master Clock FCSCK to FMCLK
Modify data rate support from 1K~500K to 2K ~ 500K
1.0 Revise description of state machine and FIFO mode
Remove un-necessary components of application circuit
Add RSSI curve
1.1 Revise min. operation voltage from 1.9V to 2.0V
Revise typical TX current (0dBm) from 19mA to 20mA
1.2 Add note 9 in chapter 8, specification.
1.3 Change English Company Name Nov. 30, 2010 Full
1.4 Revise pin description of VDA1, VDA2, VDA3 in Ch5. and modify
the tape reel information and the add Shenzhen office address.
AMICCOM reserves the right to make changes to its products or to discontinue any integrated circuit product or service
use in life-support applications, devices or systems or other critical applications. Use of AMICCOM products in such
applications is understood to be fully at the risk of the customer.
~~~~

### Count supplement page 2

~~~~text
Table of Contents
4. Pin Configurations......................................................................................................................................................... 6
5. Pin Description (I: input; O: output, I/O: input or output)................................................................................................... 7
6. Chip Block Diagram....................................................................................................................................................... 8
8. Electrical Specification..................................................................................................................................................10
9. Control Register ...........................................................................................................................................................12
9.2 Control register description ..................................................................................................................................14
9.2.1 Mode Register  (Address: 00h)..................................................................................................................14
9.2.3 Calibration Control Register  (Address: 02h)..............................................................................................15
9.2.4 FIFO Register I  (Address: 03h).................................................................................................................15
9.2.5 FIFO Register II  (Address: 04h)................................................................................................................15
9.2.6 FIFO DATA Register  (Address: 05h).........................................................................................................15
9.2.7 ID DATA Register (Address: 06h)................................................................................................................15
9.2.10 RC OSC Register III (Address: 09h)..........................................................................................................16
9.2.11 CKO Pin Control Register (Address: 0Ah) .................................................................................................16
9.2.12 GIO1 Pin Control Register I (Address: 0Bh)...............................................................................................17
9.2.13 GIO2 Pin Control Register II (Address: 0Ch) .............................................................................................18
9.2.14 Clock Register (Address: 0Dh)..................................................................................................................19
9.2.15 Data Rate Register (Address: 0Eh)...........................................................................................................19
9.2.16 PLL Register I (Address: 0Fh)...................................................................................................................20
9.2.17 PLL Register II (Address: 10h)..................................................................................................................20
9.2.18 PLL Register III (Address: 11h) .................................................................................................................20
9.2.19 PLL Register IV (Address: 12h).................................................................................................................20
9.2.20 PLL Register V  (Address: 13h)...............................................................................................................20
9.2.21 TX Register I (Address: 14h).....................................................................................................................21
9.2.22 TX Register II (Address: 15h)....................................................................................................................21
9.2.23 Delay Register I (Address: 16h)................................................................................................................21
9.2.24 Delay Register II (Address: 17h) ...............................................................................................................22
9.2.25 RX Register (Address: 18h)......................................................................................................................22
9.2.30 RSSI Threshold Register (Address: 1Dh) ..................................................................................................24
9.2.31 ADC Control Register (Address: 1Eh) .......................................................................................................24
9.2.32 Code Register I (Address: 1Fh) ................................................................................................................24
9.2.37 VCO current Calibration Register (Address: 24h).......................................................................................25
9.2.38 VCO Single band Calibration Register I (Address: 25h) .............................................................................26
9.2.39 VCO Single band Calibration Register II (Address: 26h) ............................................................................26
9.2.40 Battery detect Register (Address: 27h)......................................................................................................26
9.2.41 TX test Register (Address: 28h)................................................................................................................27
9.2.45 Crystal test Register (Address: 2Ch) .........................................................................................................28
~~~~

### Count supplement page 3

~~~~text
9.2.47 VCO test Register I (Address: 2Eh)...........................................................................................................28
9.2.48 VCO test Register II (Address: 2Fh)..........................................................................................................28
9.2.51 Filter test Register (Address: 32h).............................................................................................................29
10. SPI.............................................................................................................................................................................30
10.1 SPI Format........................................................................................................................................................31
10.2 SPI Timing Characteristic...................................................................................................................................31
10.3 SPI Timing Chart................................................................................................................................................32
10.3.1 Timing Chart of 3-wire SPI........................................................................................................................32
10.3.2 Timing Chart of 4-wire SPI........................................................................................................................32
10.4 Strobe Commands.............................................................................................................................................33
10.4.1 Strobe Command - Sleep Mode................................................................................................................33
10.4.2 Strobe Command - ldle Mode ...................................................................................................................33
10.4.3 Strobe Command - Standby Mode ............................................................................................................34
10.4.4 Strobe Command - PLL Mode...................................................................................................................34
10.4.5 Strobe Command - RX Mode....................................................................................................................35
10.4.6 Strobe Command - TX Mode ....................................................................................................................35
10.4.7 Strobe Command – FIFO Write Pointer Reset ...........................................................................................36
10.4.8 Strobe Command – FIFO Read Pointer Reset...........................................................................................36
10.6 ID Accessing Command.....................................................................................................................................37
10.6.1 ID Write Command...................................................................................................................................37
10.6.2 ID Read Command ..................................................................................................................................37
10.7 FIFO Accessing Command.................................................................................................................................38
10.7.1 TX FIFO Write Command.........................................................................................................................38
10.7.2 Rx FIFO Read Command.........................................................................................................................38
11. State machine.............................................................................................................................................................40
11.1 Key states..........................................................................................................................................................40
11.1.1 Standby mode..........................................................................................................................................40
11.1.3 ldle mode.................................................................................................................................................41
11.1.7 CAL mode................................................................................................................................................42
11.2 Normal FIFO Mode ............................................................................................................................................43
11.3 Quick FIFO Mode...............................................................................................................................................45
11.4 Power Saving FIFO Mode ..................................................................................................................................47
12 Crystal Oscillator .........................................................................................................................................................52
12.1 Use External Crystal ..........................................................................................................................................52
12.2 Use external clock .............................................................................................................................................52
13. System Clock .............................................................................................................................................................53
13.1 Bypass clock generation ....................................................................................................................................54
13.2 Enable clock generation.....................................................................................................................................55
14. Transceiver LO Frequency..........................................................................................................................................56
14.2 IF Side Band Select ...........................................................................................................................................59
14.2.1 Auto IF Exchange.....................................................................................................................................60
15. Calibration..................................................................................................................................................................63
15.1 Calibration Procedure ........................................................................................................................................63
15.2 IF Filter Bank Calibration....................................................................................................................................63
15.3 VCO Current Calibration ....................................................................................................................................63
15.4 VCO Bank Calibration........................................................................................................................................64
16. FIFO (First In First Out)...............................................................................................................................................65
16.1 Packet Format ...................................................................................................................................................65
~~~~

### Count supplement page 4

~~~~text
16.3 Transmission Time.............................................................................................................................................67
16.4 Usage of TX and RX FIFO .................................................................................................................................67
16.4.2 Segment FIFO .........................................................................................................................................69
17. ADC (Analog to Digital Converter)...............................................................................................................................76
17.1 RSSI Measurement............................................................................................................................................76
19 TX power setting .........................................................................................................................................................80
~~~~

### Count supplement page 5

~~~~text
A7105 is a high performance and low cost 2.4GHz ISM band wireless transceiver. This device integrates both high sensitivity
special strength for long LOS (line-of-sight) distance because of its ultra high sensitivity (-107 dBm @ 2Kbps, - 104 dBm @
25Kbps) with no requirement of external LNA or PA. Based on Data Rate Register (0x0E), user can configure on-air data
A7105 supports fast settling time (130 us) for frequency hopping system. For packet handling, A7105 has built-in separated
64-bytes TX/RX FIFO (could be extended to 256 bytes) for data buffering and burst transmission, CRC for error detection,
FEC for 1-bit data correction per code word, RSSI for clear channel assessment, data whitening for data encryption /
decryption. Those functions are very easy to use while developing a wireless system. All features are integrated in a small
A7105’s control registers can be easily accessed via 3-wire or 4-wire SPI bus. For power saving, A7105 supports sleep mode,
idle mode, standby mode. For easy-to-use, A7105 has an unique SPI command set called Strobe command that are used to
control internal state machine. Based on Strobe commands via SPI bus, MCU can control everything from power saving, TX
delivery, RX receiving, channel monitoring, frequency hopping to auto calibrations. In addition, A7105 supports two general
purpose I/O pins, GIO1 and GIO2, to inform MCU its status so that MCU could use either polling or interrupt scheme to do
radio control. Hence, it is very easy to monitor radio transmission between MCU and A7105 because of its digital interface.
n Wireless keyboard and mice
n Remote control
n Helicopter and airplane radio controller
n 2400 ~ 2483.5 MHz ISM system
n Wireless metering and building automation
n Wireless toys and game controllers
n Small size (QFN4 X4, 20 pins).
n Frequency band: 2400 ~ 2483.5MHz.
n FSK or GFSK modulation
n Low current consumption:  RX 16mA, TX 20mA (at 0dBm output power).
n Low sleep current (1.5 uA).
n On chip regulator, support input voltage 2.0 ~ 3.6 V.
n Programmable data rate from 2Kbps to 500Kbps.
n Programmable TX power level from – 20 dBm to 1 dBm.
n Ultra High sensitivity:
u -95dBm at 500Kbps on-air data rate.
u -97dBm at 250Kbps on-air data rate
u -104dBm at 25Kbps on-air data rate
u -107dBm at 2Kbps on-air data rate
n Fast settling time (130 us) synthesizer for frequency hopping system.
n Built-in Battery Detector.
n Support low cost crystal (6 / 8 /12 / 16 / 20 / 24MHz).
n Support crystal sharing, (1 / 2 / 4 / 8MHz) to MCU.
n Support Frequency Compensation.
n Easy to use.
u Support 3-wire or 4-wire SPI.
u Unique Strobe command via SPI.
u ONE register setting for new channel frequency.
u 8-bits Digital RSSI for clear channel indication.
u Fast exchange mode during TRX role switching.
u Auto RSSI measurement.
u Auto Calibrations.
u Auto IF function.
u Auto CRC Check.
u Auto FEC by (7, 4) Hamming code (1 bit error correction / code word).
~~~~

### Count supplement page 6

~~~~text
u Data Whitening for encryption and decryption.
u Separated 64 bytes RX and TX FIFO.
u Easy FIFO / Segment FIFO / FIFO Extension (up to 256 bytes).
u Support direct mode with recovery clock output to MCU.
u Support FIF mode with frame sync signal to MCU.
4. Pin Configurations
DVDD
15
SDIO
SCS
BPBG
RFI
RFO
VDA2
GIO1
GIO2
CKO
VT
GND
VDA3
XI
XO
SCK
GND
REGI
VDA1
Fig 4-1. A7105 QFN 4x4 Package Top View
~~~~

### Count supplement page 7

~~~~text
5. Pin Description (I: input; O: output, I/O: input or output)
Pin No. Symbol I/O Function Description
2 BPBG O Connected to a bypass capacitor for internal Regulator bias point
3 RFI I Low noise amplifier input.
4 RFO O Power amplifier output. (powered by VDA1)
5 VDA2 I/O TRX Voltage supply (from IC internal analog regulator), connected to a bypass
6 VT I VCO frequency control input, internal connected to PLL charge pump.
7 GND G Ground
8 XI I Crystal oscillator input node
9 XO O Crystal oscillator output node
10 VDA3 I Voltage supply (from VDA1, pin 20) for PLL part
11 SCS I 3 wire SPI chip select.
12 SCK I 3 wire SPI clock input pin.
13 DVDD I TRX Voltage supply (from IC internal digital regulator), Connected to a bypass capacitor.
14 SDIO I/O 3 wire SPI read/write data pin.
15 GND G Ground
16 GIO1 I/O Multi-function GIO1 / 4-wire SPI data output.
17 GIO2 I/O Multi-function GIO2 / 4-wire SPI data output.
18 CKO O Multi-function clock output.
19 REGI I Internal Regulator input (External Power Input)
20 VDA1 I/O Internal Analog Regulator output to supply RFO (pin 4) and VDA3 (pin 10).
Back side plate G Ground. Back side plate shall be well-solder to ground; otherwise, it will impact RF performance.
~~~~

### Count supplement page 8

~~~~text
SDIO
15
BPBG
BPF
RFI
RFO
GIO1
REGI
GND
XO
SCS
DVDD
CKO
& RC OSC.VCO_CAL
GIO2
SCK
XI
& temp
BPF_CAL ADC
TX modulator
fractional-N
~~~~

### Count supplement page 9

~~~~text
Parameter With respect to Rating Unit
Supply voltage range (VDD) GND -0.3 ~ 3.6 V
Digital IO pins range GND -0.3 ~ VDD+0.3 V
Input RF level 5 dBm
Storage Temperature range -55 ~ 125 °C
HBM  ± 2K VESD Rating
MM  ± 100 V
stress ratings only; functional operation of the device at these or any other conditions above those indicated in the operational
~~~~

### Count supplement page 10

~~~~text
(Ta=25℃, VDD=3.0V, data rate= 500Kbps, IF bandwidth = 500KHz, FXTAL =16MHz, with Match Networking and low pass
filter, On Chip Regulator = 2.1V, unless otherwise noted.)
Operating Temperature -40 85 °C
Sleep mode (RC OSC off) 1.5*1 mA
(XOSC on,clock generator on)
TX Mode (@-20dBm output) 12.5 mA
Crystal start up time*2 0.6 ms
without FW FC ±10 ppmCrystal tolerance
with FW FC ±20 ppm
Crystal ESR 80 ohm
VCO Operation Frequency 2400 2483.5 MHz
90
PLL settling time *3 @Loop BW = 500Khz 70 mS
Data rate > 50Kbps 186K HzFrequency deviation*5
10+60 mSTX ready time*6
70+60 mS
Data rate 500K (FIF = 500KHz) -95 dBmReceiver sensitivity
@ BER = 0.1% Data rate 250K (FIF = 500KHz) -97 dBm
~~~~

### Count supplement page 11

~~~~text
Data rate 25K (FIF = 500KHz) -104 dBm
Data rate 2K (FIF = 500KHz) -107 dBm
Co-Channel (C/I0) 11 dB
±2MHz Adjacent Channel - 30 dB
> ±5MHz Adjacent Channel - 40 dB
Maximum Operating Input Power @RF input (BER=0.1%) 0 dBm
RSSI Range @RF input -105 -50 dBm
Data rate < = 125 Kbps 10+40 ms
Data rate = 250 Kbps 10+100 msLO fixed
Data rate = 500 Kbps 10+60 ms
Data rate < = 125 Kbps 70+40 ms
Data rate = 250 Kbps 70+100 ms
RX Ready Time*8
Data rate = 500 Kbps 70+60 ms
Regulator settling time Pin 2 connected to 1.5 nF 500*9 ms
Band-gap reference voltage 1.23 V
Note 1: When digital I/O pins are configured as input, those pins shall NOT be floating but pull either high or low (SCS shall
       be pulled high only); otherwise, leakage current will be induced.
Note 2: Refer to Delay Register II (17h) to set up crystal settling delay.
Note 3: Refer to Delay Register I (17h) to set up PDL (PLL settling delay).
Note 4: With external RF filter that provides minimum 17dB of attenuation in the band: 30MHz ~ 2GHz and 3GHz ~12.75GHz.
Note 6: Refer to Delay Register I (17h) to set up PDL and TDL delay.
Note 8: For 250K/500Kbps, set DCM[1:0]= [10b] by ID, (29h). For <= 125Kbps, set DCM[1:0]= [01b] by Preamble, (29h).
Note 9: When VDD < 2.1V and temperature < -30 degree C, the regulator settling time will arise up to 20ms.
~~~~

### Count supplement page 12

~~~~text
A7105 contains 51 x 8-bit control registers. MCU can access those control registers via 3-wire (SCS, SCK, SDIO) or 4-wire
(SCS, SCK, SDIO, GIO1/GIO2) SPI interface (support max. SPI data rate up to 10 Mbps). User can refer to chapter 10 for
details of SPI timing. A7105 is simply controlled by registers and outputs its status to MCU by GIO1 and GIO2 pins.
W RESETN RESETN RESETN RESETN RESETN RESETN RESETN RESETN00h
W DDPC ARSSI AIF DFCD WWSE FMT FMS ADCM01h
Mode control R DDPC ARSSI AIF CD WWSE FMT FMS ADCM
Calc R/W -- -- -- -- -- VCC VBC FBC
FIFO II W FPM1 FPM0 PSA5 PSA4 PSA3 PSA2 PSA1 PSA0
ID Data R/W ID7 ID6 ID5 ID4 ID3 ID2 ID1 ID0
RC OSC III W BBCKS1 BBCKS0 -- -- -- RCOSC_E TSEL TWWS_E
CKO Pin W ECKOE CKOS3 CKOS2 CKOS1 CKOS0 CKOI CKOE SCKI
GPIO1 Pin I W -- -- GIO1S3 GIO1S2 GIO1S1 GIO1S0 GIO1I GIO1OE
GPIO2 Pin II W -- -- GIO2S3 GIO2S2 GIO2S1 GIO2S0 GIO2I GIO2OE
Clock R/W GRC3 GRC2 GRC1 GRC0 CSC1 CSC0 CGS XS
0Eh
PLL II R/W DBL RRC1 RRC0 CHR3 CHR2 CHR1 CHR0 IP8
TX I W TXSM1 TXSM0 TXDI TME FS FDP2 FDP1 FDP0
Delay I W DPR2 DPR1 DPR0 TDL1 TDL0 PDL2 PDL1 PDL0
~~~~

### Count supplement page 13

~~~~text
RX W -- RXSM1 RXSM0 FC RXDI DMG BWS ULS
W RTH7 RTH6 RTH5 RTH4 RTH3 RTH2 RTH1 RTH01Dh
ADC W RSM1 RSM0 ERSS FSARS -- XADS RSS CDM
W -- -- VCCS MVCS VCOC3 VCOC2 VCOC1 VCOC024h
Calibration R -- -- -- FVCC VCB3 VCB2 VCB1 VCB0
W RGS RGV1 RGV0 -- BVT2 BVT1 BVT0 BDS27h
PLL test W -- PMPE PRRC1 PRRC0 PRIC1 PRIC0 SDPW NSDO
~~~~

### Count supplement page 14

~~~~text
R -- FECF CRCF CER XER PLLER TRSR TRERMode W RESETN RESETN RESETN RESETN RESETN RESETN RESETN RESETN
RESETN: Write to this register by 0x00 to issue reset command, then it is auto clear
[0]: FEC pass. [1]: FEC error. (FECF is read only, it is updated internally while receiving every packet.)
CRCF: CRC flag.
[0]: CRC pass. [1]: CRC error. (CRCF is read only, it is updated internally while receiving every packet.)
CER: RF chip enable status.
[0]: RF chip is disabled. [1]: RF chip is enabled.
R DDPC ARSSI AIF DFCD WWSE FMT FMS ADCMMode Control I W DDPC ARSSI AIF CD WWSE FMT FMS ADCM
DDPC (Direct mode data pin control): In Direct mode, If DDPC=1, MCU delivers / receives raw data of packet via SDIO
pin instead of GIO1 or GIO2 pin.
ARSSI: Auto RSSI measurement while entering RX mode.
AIF (Auto IF Offset): RF LO frequency will auto offset one IF frequency while entering RX mode.
CD / DFCD: DFCD (Data Filter by CD): The received packet will be filtered out if CD is inactive.
CD (Read only): Carrier detector signal.
~~~~

### Count supplement page 15

~~~~text
ADCM: ADC measurement enable (Auto clear when done).
[0] Disable ADC Disable ADC
VCC: VCO Current calibration enable (Auto clear when done).
FEP [7:0]: FIFO End Pointer for TX FIFO and Rx FIFO.
PSA [5:0]: Used for Segment FIFO.
FIFO [7:0]: FIFO data. TX FIFO (Write only) and RX FIFO (Read only).
9.2.7 ID DATA Register (Address: 06h)
ID DATA R/W ID7 ID6 ID5 ID4 ID3 ID2 ID1 ID0
~~~~

### Count supplement page 16

~~~~text
ID [7:0]: ID data.
When this address is accessed, ID Data is input or output sequential (ID Byte 0,1, 2 and 3) corresponding to Write or Read.
Recommend to set ID Byte 0 = 5xh or Axh.
Refer to section 10.6 for details.
R RCOC5 RCOC4 RCOC3 RCOC2 RCOC1 RCOC0RC OSC I W WWS_SL7 WWS_SL6 WWS_SL5 WWS_SL4 WWS_SL3 WWS_SL2 WWS_SL1 WWS_SL0
WWS_AC [5:0]: Reserved for internal usage only.
BBCKS [1:0]: Clock select for internal digital block Recommend BBCKS = [00]
[00]: FSYCK / 8. [01]: FSYCK / 16. [10]: FSYCK / 32. [11]: FSYCK / 64.
TSEL: Timer select for TWWS function. Reserved for internal usage only.
9.2.11 CKO Pin Control Register (Address: 0Ah)
CKO Pin Control W ECKOE CKOS3 CKOS2 CKOS1 CKOS0 CKOI CKOE SCKI
ECKOE: External Clock Output Enable for CKOS [3:0]= [0100] ~ [0111].
CKOS [3:0]: CKO pin output select.
[0000]: DCK (TX data clock) in TX mode, RCK (RX recovery clock) in RX mode.
[0001]: DCK (TX data clock) in TX mode, RCK (RX recovery clock) in RX mode.
[0010]: FPF (FIFO pointer flag).
~~~~

### Count supplement page 17

~~~~text
CKOI: CKO pin output signal invert.
CKOE: CKO pin Output Enable.
9.2.12 GIO1 Pin Control Register I (Address: 0Bh)
GIO1 Pin Control I W -- -- GIO1S3 GIO1S2 GIO1S1 GIO1S0 GIO1I GIO1OE
GIO1S [3:0]: GIO1 pin function select.
GIO1S [3:0] TX state RX state
[0000] WTR (Wait until TX or RX finished)
[0001] EOAC (end of access code) FSYNC (frame sync)
[0010] TMEO (TX modulation enable) CD (carrier detect)
[0011] Preamble Detect Output (PMDO)
[0111] TRXD In/Out (Direct mode)
[1011] External FSYNC input in RX direct mode
GIO1I: GIO1 pin output signal invert.
~~~~

### Count supplement page 18

~~~~text
9.2.13 GIO2 Pin Control Register II (Address: 0Ch)
GIO2 Pin Control II W -- -- GIO2S3 GIO2S2 GIO2S1 GIO2S0 GIO2I GIO2OE
GIO2S [3:0]: GIO2 pin function select.
[0000] WTR (Wait until TX or RX finished)
[0011] Preamble Detect Output (PMDO)
(SCS,SCK,SDIO)
T1
T2
GIO1 Pin - WTR
(GIO1S[3:0]=0000)
PDL+TDL
Next Instruction
Auto Back
(dummy bits)
T3
T0
< 1us
~~~~

### Count supplement page 19

~~~~text
(SCS,SCK,SDIO)
T1
T2
GIO1 Pin - WTR
(GIO1S[3:0]=0000)
PDL+TDL
Next Instruction
Auto Back
T0
< 1us
ID-Matched
Clock R/W GRC3 GRC2 GRC1 GRC0 CSC1 CSC0 CGS XS
CGS: Clock generator enable. Recommend CGS = [0]
Disable internal 32MHz PLL
FMCLK = 32 MHz
GRC [3:0]: Clock generation reference counter.
GRC[3:0] Note
FXTAL x (DBL+1) / (GRC+1) = 2M When CGS = 1
CSC [1:0]: system clock FSYCK divider select.
CSC [1:0] System Clock FSYCK Note
00 FMCLK
01 (Recommend) FMCLK / 2
10 FMCLK / 2
11 FMCLK / 4
9.2.15 Data Rate Register (Address: 0Eh)
SDR [7:0]: Data rate division selection.
Data rate = FSYCK / 32 / (SDR [7:0]+1). Refer to chapter 13 for details.
~~~~

### Count supplement page 20

~~~~text
CHN [7:0]: LO channel number select.
R DBL RRC1 RRC0 CHR3 CHR2 CHR1 CHR0 IP8PLL II W DBL RRC1 RRC0 CHR3 CHR2 CHR1 CHR0 BIP8
DBL: Crystal frequency doubler selection. Recommend DBL = [1]
[0]: Disable. FXREF = FXTAL. [1]: Enable. FXREF =2 * FXTAL.
RRC [1:0]: RF PLL reference counter setting.
CHR [3:0]: PLL channel step setting.
R IP7 IP6 IP5 IP4 IP3 IP2 IP1 IP0PLL III W BIP7 BIP6 BIP5 BIP4 BIP3 BIP2 BIP1 BIP0
BIP [8:0]: LO base frequency integer part setting. Recommend BIP[8:0] = [0x04B]
IP [8:0]: LO frequency integer part value.
R --/FP15 AC14/FP14 AC13/FP13 AC12/P12 AC11/ FP11 AC10/FP10 AC9/FP9 AC8/FP8PLL IV W BFP15 BFP14 BFP13 BFP12  BFP11 BFP10 BFP9 BFP8
R AC7/FP7 AC6/FP6 AC5/FP5 AC4/FP4 AC3/FP3 AC2/FP2 AC1/FP1 AC0/FP0PLL V W BFP7 BFP6 BFP5 BFP4 BFP3 BFP2 BFP1 BFP0
BFP [15:0]: LO base frequency fractional part setting. Recommend BFP[15:0] = [0x0002]
AC [14:0] (Read): Auto Frequency compensation value (if FC (18h) =1).
~~~~

### Count supplement page 21

~~~~text
FDP [2:0]: Frequency deviation power setting. Refer to control register (15h). Recommend FDP = [110].
FDEV= FPFD x 127 x (FD [4:0] + 1) x 2(FDP [2:0] ) / 224.
Where FPFD= FXTAL * (DBL+1) / (RRC [1:0]+1), PLL comparison frequency.
Data Rate (Kbps) FPFD FDP [2:0] PDV [1:0] FD[4:0] Fdev (KHz)
32MHz
Data Rate (Kbps) FPFD FDP [2:0] PDV [1:0] FD[4:0] Fdev (KHz)
TDL [1:0]: Delay for TX settling from WPLL to TX.
Delay= 20 * (TDL [1:0]+1)*(DPR [2:0]+1) us.
000 00 20 us
000 01 40 us
000 10 60 us Recommend
000 11 80 us
~~~~

### Count supplement page 22

~~~~text
Delay= 10+20 * (PDL [2:0]+1)*(DPR [2:0]+1) us.
000 001 10 us 50 us
000 011 10 us 90 us
000 100 10 us 110 us
GIO 1 Pin
(WTR)
TX ModePLL Mode
GIO1 Pin
(WTR)
O scillator
Id le
TX or RX Strobe Cm d
Packet (Preamble + ID + Payload)RFO Pin
AGC_D [1:0]: AGC delay settling Recommend AGC_D[1:0] = [00].
[100]: 50us. [101]: 60us. [110]: 70us. [111]: 80us.
~~~~

### Count supplement page 23

~~~~text
Refer to section 14.4 for details.
2~ 500 1 FIF= 500KHz
Refer to section 14.2 for details.
~~~~

### Count supplement page 24

~~~~text
R ADC7 ADC6 ADC5 ADC4 ADC3 ADC2 ADC1 ADC0RSSI Threshold W RTH7 RTH6 RTH5 RTH4 RTH3 RTH2 RTH1 RTH0
RTH [7:0]: Carrier detect threshold.
ADC [7:0]: ADC output value for RSSI measurement.
[1]: RSSI measurement will end when carrier detected and ID code word received.
IDL: ID code length select. Recommend IDL= [1].
[0]: 2 bytes. [1]: 4 bytes.
[00]: 1 byte. [01]: 2 bytes. [10]: 3 bytes. [11]: 4 bytes.
~~~~

### Count supplement page 25

~~~~text
MFBS: IF filter calibration value select. Recommend MFBS = [0].
[0]: Auto calibration value. [1]: Manual calibration value.
MFB [3:0]: IF filter manual calibration value.
FB [3:0]: IF filter calibration value.
MFBS= 0: Auto calibration value (AFB),
MFBS= 1: Manual calibration value (MFB).
R FVCC VCB3 VCB2 VCB1 VCB0VCO current
~~~~

### Count supplement page 26

~~~~text
MVCS: VCO current calibration value select. Recommend MVCS = [1].
[0]: Auto calibration value. [1]: Manual calibration value.
R -- -- DVT1 DVT0 VBCF VB2 VB1 VB0VCO Single band
~~~~

### Count supplement page 27

~~~~text
[0]: Disable. [1]: Enable. It will be clear after battery detection done.
[11]: Payload average mode (For internal usage). DC level is payload data average.
~~~~

### Count supplement page 28

~~~~text
9.2.48 VCO test Register II (Address: 2Fh)
~~~~

### Count supplement page 29

~~~~text
RFT [3:0]: RF analog pin configuration for testing. Recommend RFT= [0000].
~~~~

### Count supplement page 30

~~~~text
A7105 only supports one SPI interface with maximum data rate up to 10Mbps. MCU should assert SCS pin low (SPI chip
select) to active accessing of A7105. Via SPI interface, user can access control registers and issue Strobe command.
3-wire SPI (SCS, SCK and SDIO) or 4-wire SPI (SCS, SCK, SDIO and GIO1/GIO2) configuration is provided. For 3-wire SPI,
SDIO pin is configured as bi-direction to be data input and output. For 4-wire SPI, SDIO pin is data input and GIO1 (or GIO2)
pin is data output. In such case, GIO1S (0bh) or GIO2S (0ch) should be set to [0110].
For SPI write operation, SDIO pin is latched into A7105 at the rising edge of SCK. For SPI read operation, if input address is
latched by A7105, data output is aligned at falling edge of SCK. Therefore, MCU can latch data output at the rising edge of
SCK.
a unique command set with total 8 commands. See section 10.3, 10.4 and 10.5 for details.
3-Wire SPI SCS pin = 0 SDIO pin SDIO pin
4-Wire SPI SCS pin = 0 SDIO pin GIO1 (GIO1S=0110) /
ADDRreg DataByte ADDRreg ADDRreg
CommandSleep Mode
Read/Write ID
Read/Write RF
Read/Write register
SCS
DataByte DataByte
CommandIdle Mode
CommandPLL Mode
CommandRX Mode
CommandTX Mode
CommandFIFO Write Reset
FIFO Write Reset
CommandFIFO Read   Reset
~~~~

### Count supplement page 31

~~~~text
The first bit (A7) is critical to indicate A7105 the following instruction is “Strobe command” or “control register”. See Table 10.1
write operation (A6=0). See Figure 10.2 (3-wire SPI) and Figure 10.3 (4-wire SPI) for details.
CMD R/W Address Data
[0]: Write data to control register.
No matter 3-wire or 4-wire SPI interface is configured, the maximum SPI data rate is 10 Mbps. To active SPI interface, SCS
pin must be set to low. For correct data latching, user has to take care hold time and setup time between SCK and SDIO. See
TSE Enable setup time. 50 ns
TSW TX Data setup time. 50 ns
THW TX Data hold time. 50 ns
TDR RX Data delay time. 0 50 ns
~~~~

### Count supplement page 32

~~~~text
In this section, 3-wire and 4-wire SPI interface read / write timing are described.
SCS
SCK
SCK
RF IC will latch address bit at
rising edge of SCK
RF IC will latch data bit at
the rising edge of SCK
RF IC will latch address bit at
rising edge of SCK
3-Wire serial interface - Write operation
3-Wire serial interface - Read operation
RF IC will change the data
when falling edge of SCK
MCU can latch data at rising
edge of SCK
Figure 10.2 Read/Write Timing Chart of 3-Wire SPI
SCK
SCK
RF IC will latch address bit at
rising edge of SCK
RF IC will latch data bit at  rising
edge of SCK
RF IC will latch address bit at
rising edge of SCK
4-Wire serial interface - Write operation
4-Wire serial interface - Read operation
MCU can latch data at the
~~~~

### Count supplement page 33

~~~~text
~ A0 are don’t care conditions. In such case, SCS pin can be remaining low for asserting next commands.
10.4.2 Strobe Command - ldle Mode
~~~~

### Count supplement page 36

~~~~text
In addition to power on reset (POR), MCU could issue software reset to A7105 by setting Mode Register (00h) through SPI
~~~~

### Count supplement page 38

~~~~text
MCU can use polling or interrupt scheme to do FIFO accessing. FIFO status can output to GIO1 (or GIO2) pin by setting
GIO1S (0Bh) or GIO2S (0Ch).
~~~~

### Count supplement page 40

~~~~text
From section 10.2 ~ 10.6, it is clear to know configurations of 3-wire SPI and 4-wire SPI, Strobe command, software reset,
Section 11.1 introduces 7 states of built-in state machine. Combined with Strobe command and accessing control registers,
From accessing data point of view, if FMS=1 (01h), FIFO mode is enabled, otherwise, A7105 is in direct mode. If FMS=1 and
(7) CAL mode
calibration registers. Then, check the calibration flag because it is done automatic by internal state machine. Refer to 11.2,
11.3, 11.4 and chapter 15 for details. After calibration, A7105 is ready to do TX and RX operation.
If Standby Strobe command is issued, A7105 enters standby mode automatically. Internal power management is listed below.
~~~~

### Count supplement page 41

~~~~text
11.1.3 ldle mode
ldle mode
(1) In FIFO mode, once TX data packet (Preamble + ID + Payload) is delivered, A7105 supports auto-back function to
previous state for next delivered packet.
(2) In Direct mode, once TX data packet is delivered, A7105 stays in TX mode. User has to issue Strobe command to back
If RX Strobe command is issued, A7105 enters RX mode automatically for data receiving. Internal power management is
~~~~

### Count supplement page 42

~~~~text
(1) In FIFO mode, once RX data packet (Preamble + ID + Payload) is received completely, A7105 supports auto-back
(2) In Direct mode, once RX data packet is received, A7105 stays in RX mode. User has to issue Strobe command to back
11.1.7 CAL mode
easy to implement calibration process by Strobe command and enable CALC (02h) control register. See chapter 15 for
~~~~

### Count supplement page 43

~~~~text
to enter standby mode where write TX FIFO or read RX FIFO. From standby mode to packet transmission, only one Strobe
CAL CMD CMD Value Calibration Section
AK CALC.0=1, IF Filter 15.2
CALC.1=1, VCO Band 15.3
CALC.2=1, VCO Current 15.4
Strobe CMD Value Note Section
ST1 1011b Enter to PLL 10.4.4
ST2 1010b Enter to Standby 10.4.3
ST3 1000b Enter to SLEEP 10.4.1
ST4 1001b Enter to IDLE 10.4.2
ST5-TX 1101b Enter to TX 10.4.6
ST5-RX 1100b Enter to RX 10.4.5
RST-CMD 00000000b Software Reset 10.5
l See Table 11.3 (next page) for RX-PRDY.
~~~~

### Count supplement page 44

~~~~text
From Figure 11.1, when ST5 command is issued for TX operation, see Figure 11.2 for detailed timing. A7105 status can be
Strobe CMD
T0 T2
T0-T1: Auto Delay by Register setting
T1
ST5
GIO1 Pin - WTR
(GIO1S[3:0]=0000)
Next Instruction
Transmitting Time
LO Freq. Standby to WPLL WPLL to TX TX Ready Time
Figure 11.2 Transmitting Timing Chart of Normal FIFO Mode
From Figure 11.1, when ST5 command is issued for RX operation, see Figure 11.3 for detailed timing. A7105 status can be
Strobe CMD
T0 T3
T0-T1: Delay by MCU
T2
ST5
GIO1 Pin - WTR
(GIO1S[3:0]=0000)
RX_PRDY
Next Instruction
T1-T2: RX is ready, Wait for valid packet
T1
Ready
RX Ready Time
~~~~

### Count supplement page 45

~~~~text
This mode is suitable for requirement of fast transceiving. After calibration flow, user can issue Strobe command to enter PLL
CAL CMD CMD Value Calibration Section
AK CALC.0=1, IF Filter 15.2
CALC.1=1, VCO Band 15.3
CALC.2=1, VCO Current 15.4
Strobe CMD Value Note Section
ST1 1011b Enter to PLL 10.4.4
ST2 1010b Enter to Standby 10.4.3
ST3 1000b Enter to SLEEP 10.4.1
ST4 1001b Enter to IDLE 10.4.2
ST5-TX 1101b Enter to TX 10.4.6
ST5-RX 1100b Enter to RX 10.4.5
RST-CMD 00000000b Software Reset 10.5
~~~~

### Count supplement page 46

~~~~text
Strobe CMD
T0 T2
T0-T1: Auto Delay by Register setting
T1
GIO1 Pin - WTR
(GIO1S[3:0]=0000)
Next Instruction
Transmitting Time
Figure 11.5 Transmitting Timing Chart of Quick FIFO Mode
Strobe CMD
T0 T3
T0-T1: Delay by MCU
T2
GIO1 Pin - WTR
Next Instruction
T1-T2: RX is ready, Wait for valid packet
T1
~~~~

### Count supplement page 47

~~~~text
CAL CMD CMD Value Calibration Section
AK CALC.0=1, IF Filter 15.2
CALC.1=1, VCO Band 15.3
CALC.2=1, VCO Current 15.4
Strobe CMD Value Note Section
ST1 1011b Enter to PLL 10.4.4
ST2 1010b Enter to Standby 10.4.3
ST4 1001b Enter to IDLE 10.4.2
RST-CMD 00000000b Software Reset 10.5
~~~~

### Count supplement page 48

~~~~text
Strobe CMD
T0 T2
T0-T1: Auto Delay by Register setting
T1
GIO1 Pin - WTR
1030 us (auto delay)
Next Instruction
Strobe CMD
T0 T3
T0-T1: Delay by MCU
T2
GIO1 Pin - WTR
T1-T2: RX is ready, Wait for valid packet
~~~~

### Count supplement page 49

~~~~text
CAL CMD CMD Value Calibration Section
AK CALC.0=1, IF Filter 15.2
Strobe CMD Value Note Section
ST1 1011b Enter to PLL 10.4.4
ST2 1010b Enter to Standby 10.4.3
ST4 1001b Enter to IDLE 10.4.2
~~~~

### Count supplement page 50

~~~~text
dummy preamble since WTR goes high or plus a delay loop to make sure dummy preamble is 10 bits at least before DCK is
From Figure 11.10, in RX mode, A7105 will check received ID compared to ID register (06h). If ID is matched, FSYNC will be
T1-T2:  Dummy Preamble.
T2-T3:  Transmitting Time
GIO2 Pin - WTR
130us / 70us (MCU delay)
ST1
~~~~

### Count supplement page 51

~~~~text
T2-T3:  Check 32-bits ID
T3-T4:  Payload Output
ST1
~~~~

### Count supplement page 52

~~~~text
Figure 12.1 shows the connection of crystal network between XI and XO pins. C1 and C2 capacitance are used to adjust
~~~~

### Count supplement page 53

~~~~text
clocks FCGR , FDR and FSYCK are generated.
(1) FXTAL: Crystal frequency.
(2) FXREF: Crystal Ref. Clock = FXTAL * (DBL+1).
(3) FCGR: Clock Generation Reference = 2MHz = FXREF / (GRC+1), where FCGR is used to generate 32M PLL.
(4) FMCLK: Master Clock is either FXREF: or 32M PLL, where FMCLK is used to generate FSYCK.
(5) FSYCK: System Clock = 16MHz=FMCLK / CSC= 32 * FIF, where FIF is recommended to set 500KHz.
(6) FDR: Data Rate Clock = FIF / (SDR+1).
(7) FFPD: VCO Compared Clock = = FXREF / (RRC+1).
W DBL RRC1 RRC0 CHR3 CHR2 CHR1 CHR0 BIP8PLL II R DBL RRC1 RRC0 CHR3 CHR2 CHR1 CHR0 IP8
CE
CE
CE
(SDR+1)
 SDR[7:0]
÷ RRC+1
 RRC[1:0]
FPFD
FDR
FXTAL
FMCLK
As show in Fig 13.1, FMCLK, the master clock either come from FXREF (CGS = 0) or PLL 32MHz (CGS = 1). The relation between
~~~~

### Count supplement page 54

~~~~text
DBL=0 FXTAL 32 MHz
FPFD = FXREF / (RRC [1:0]+1)
FDR = FXREF / (CSC [1:0]+1) / 32 / (SDR+1)
CE
CE
CE
÷ RRC+1
 RRC[1:0]
FPFD
CHR [3:0]
FCHSP
Data rate = 250K / 125K / 100K / 50K / 25K / 10K / 2Kbps
CHR [3:0]
FCHSP
~~~~

### Count supplement page 55

~~~~text
CE
CHR [3:0]
FCHSP
FCHSP
~~~~

### Count supplement page 56

~~~~text
To target full range of 2.4GHz ISM band (2400 MHz to 2483.5 MHz), A7105 applies offset concept by LO frequency FLO =
FLO_BASE + FOFFSET. Therefore, this device is easy to implement frequency hopping and multi-channels by just ONE register
setting, PLL Register I (CHN [7:0], 0Eh).
Divider
CHN / [4*(CHR+1)]
FPFD FLO
FLO
FLO_BASE
FOFFSET
W DBL RRC1 RRC0 CHR3 CHR2 CHR1 CHR0 BIP8PLL II R DBL RRC1 RRC0 CHR3 CHR2 CHR1 CHR0 IP8
W BIP7 BIP6 BIP5 BIP4 BIP3 BIP2 BIP1 BIP0PLL III R IP7 IP6 IP5 IP4 IP3 IP2 IP1 IP0
W BFP15 BFP14 BFP13 BFP12  BFP11 BFP10 BFP9 BFP8PLL IV R --/FP15 AC14/FP14 AC13/FP13 AC12/P12 AC11/ FP11 AC10/FP10 AC9/FP9 AC8/FP8
~~~~

### Count supplement page 57

~~~~text
W R DDPC ARSSI AIF CD WWSE FMT FMSMode Control I R W DDPC ARSSI AIF DFCD WWSE FMT FMS
From Figure 14.1, FLO is not only for TX radio frequency but also to be RX LO frequency. To set up FLO, it is easy to implement
1. Set the base frequency (FLO_BASE) by PLL Register II, III, IV and V (10h, 11h, 12h and 13h).
Recommend to set FLO_BASE ~ 2400.001MHz.
2. Set the channel step (FCHSP) by PLL Register II (10h).
FCHSP = FXTAL * (DBL+1) / 4 / (CHR+1), Recommend FCHSP = 500 KHz.
3. Set CHN [7:0] to get offset frequency by PLL Register I (0Fh).
FOFFSET = CHN [7:0] x FCHSP
FLO = FLO_BASE + FOFFSET
FLO_BASE
Base on the above formula, for example, if FXTAL = 16 MHz and set channel step FCHSP = 500 KHz, to get FLO_BASE and FLO, see
STEP ITEMS VALUE NOTE
4 BIP 0x4B To get FLO_BASE =2400 MHz
5 BFP 0x0002 To get FLO_BASE ~ 2400.001 MHz
6 FLO_BASE ~2400.001 MHz LO Base frequency
Table 14.1 How to set FLO_BASE
FOFFSET
FLO_BASE
FLO
~~~~

### Count supplement page 58

~~~~text
How to set FTXRF = FLO = FLO_BASE + FOFFSET ~ 2405.001 MHz
STEP ITEMS VALUE NOTE
1 FLO_BASE ~2400.001 MHz After set up BIP and BFP
2 CHR 0x0F To get FCHSP= 500 KHz
3 FCHSP 500 KHz Channel step = 500KHz
5 FOFFSET 5 MHz FOFFSET= 500 KHz * (CHN) = 5MHz
6 FLO ~2405.001 MHz Get FLO= FLO_BASE + FOFFSET
7 FTXRF ~2405.001 MHz FTXRF = FLO
Table 14.2 How to set FTXRF
Divider
FXTAL =16M
FLO_BASE = 2400.001M
FOFFSET = 5M
FLO=240 5.001 M
FLO=
Figure 14.2 Block Diagram of set up FLO ~ 2405.001 MHz
For different crystal frequency, 24MHz / 16MHz / 12 MHz / 8MHz / 6MHz, below are calculation details for FFPD and FCHSP
[]( )10:34 +×=CHR FF PFD CHSP
FXTAL (MHz) FPFD (MHz) CHR [3:0] FCHSP (KHz) CHN [7:0] FOFFSET (MHz) FLO (MHz)
~~~~

### Count supplement page 59

~~~~text
In two ways radio, both master and slave have two roles, TX and RX. In general, slave usually has to reply an ACK-packet or
status update. In such case, A7105 offers two methods to set up FLO while TRX exchanging.
R DDPC ARSSI AIF CD WWSE FMT FMS ADCMName W DDPC ARSSI AIF DFCD WWSE FMT FMS ADCM
Register Setting AIF Function FRXLO Formula
ULS=0 FRXLO = FLO
(AIF=0) FRXLO = FLO
ULS=0 FRXLO = FLO － 500KHz
(AIF=1) FRXLO = FLO ＋ 500Kz
Table 14.3 FRXLO Formula
~~~~

### Count supplement page 60

~~~~text
A7105 supports Auto IF offset function (AIF, 01h). If AIF is enabled, only one on-air occupied frequency (Fcarrier). In this case,
user has no need to change FRXLO while TRX exchanging because FRXLO is auto shifted FIF. See below Figures and Table 14.4
AIF=1 and ULS=0, FRXLO is auto shifted lower than FTXLO for 500KHz (FIF).
<Slave>
AIF=1 and ULS=0, FRXLO is auto shifted lower than FTXLO for 500KHz (FIF).
FTXLO
FRXLO
FRXLO is auto shifted
FRXLO is auto shifted
FOFFSET =5MHz FIF
FRXLOFLO_BASE
FTXLO = FLO = FCarrier
FOFFSET =5MHz FIF
FRXLOFLO_BASE
FTXLO = FLO = FCarrier
~~~~

### Count supplement page 61

~~~~text
To reduce PLL settling time, user can disable AIF function. If AIF is disabled, two On-air frequency (FCarrier (master), FCarrier (slave))
FTXLO
FRXLO
FRXLO
FOFFSET =5.5MHz
FLO_BASE
FRXLO
FLO_BASE
FTXLO = FLO = FCarrier (Master)
FOFFSET =5MHz
FTXLO= FLO = FCarrier (Slave)
~~~~

### Count supplement page 62

~~~~text
concept is to fine tune RX LO frequency (FRXLO). MCU can read AC[14:0], (12h) and (13h), to executes frequency drift
calculation and update new setting to PLL IV (12h) and PLL V (13h) to adjust the best RX LO frequency (FRXLO).
FPFD FLO
R --/FP15 AC14/FP14 AC13/FP13 AC12/P12 AC11/ FP11 AC10/FP10 AC9/FP9 AC8/FP8Name W BFP15 BFP14 BFP13 BFP12  BFP11 BFP10 BFP9 BFP8
R AC7/FP7 AC6/FP6 AC5/FP5 AC4/FP4 AC3/FP3 AC2/FP2 AC1/FP1 AC0/FP0Name W BFP7 BFP6 BFP5 BFP4 BFP3 BFP2 BFP1 BFP0
~~~~

### Count supplement page 63

~~~~text
R FBCF FB3 FB2 FB1 FB0IF Calibration I W -- -- -- MFBS MFB3 MFB2 MFB1 MFB0
~~~~

### Count supplement page 64

~~~~text
R FVCC VCB3 VCB2 VCB1 VCB0VCO current
R -- -- DVT1 DVT0 VBCF VB2 VB1 VB0VCO Single band
~~~~

### Count supplement page 65

~~~~text
CRC -16 calculation(optional)
FEC encoded/decoded(optional)
Payload length is programmable by FEP [7:0] (03h) from 1 byte to 64 bytes. The physical FIFO depth is 64 bytes. A7105 also
~~~~

### Count supplement page 66

~~~~text
R -- FECF CRCF CER XER PLLER TRSR TRERMode W RESETN RESETN RESETN RESETN RESETN RESETN RESETN RESETN
(1) CCITT-16 CRC (x16 + x15 + x2 + 1)
(ex. 64 bytes payload will be encoded to 128 code words, each code word is 7 bits.)
~~~~

### Count supplement page 69

~~~~text
64 64 0x3F 0 0
~~~~

### Count supplement page 70

~~~~text
8 PSA8 FEP8 8 0x38 0x3F 0
~~~~

### Count supplement page 71

~~~~text
FE P1
FE P8
FE P2
(Step 5)
~~~~

### Count supplement page 72

~~~~text
FIFO Pointer Flag (FPF) to inform MCU correct timing to write TX-FIFO or read RX-FIFO. FIFO pointer Flag (FPF) is output to
3. Set FPM [1:0] = 11 for FPF trigger condition.
6. MCU writes 1st 64-bytes TX FIFO.
8. MCU monitors FPF from A7105.
9. FPF triggers MCU to write 2nd 48-bytes TX FIFO.
10. MCU monitors FPF from A7105.
11. FPF triggers MCU to write 3rd 48-bytes TX FIFO.
12. MCU monitors FPF from A7105.
13. FPF triggers MCU to write 4th 48-bytes TX FIFO.
14. MCU monitors FPF from A7105.
15. FPF triggers MCU to write 5th 48-bytes TX FIFO.
Step 8:
Pin CKO - FPF
Step 6:
Step 7:
StrobeCommand TX
Step 9:
Pin CKO - FPF
Pin CKO - FPF
Pin CKO - FPF
FPF
FPF
FPF
FPF
FPM [1:0], FPF is 1. Otherwise FPF is 0.
~~~~

### Count supplement page 73

~~~~text
FPM [1:0] Bytes in TX FIFO FPF = 1 (CKO pin) Note
[00] 4 WTX – DP <= 4 FPF=1, when delivering 60th byte
[01] 8 WTX – DP <= 8 FPF=1, when delivering 56th byte
[10] 12 WTX – DP <= 12 FPF=1, when delivering 52th byte
[11] 16 WTX – DP <= 16 FPF=1, when delivering 48th byte
~~~~

### Count supplement page 74

~~~~text
3. Set FPM [1:0] = 11b for FPF trigger condition.
7. MCU monitors FPF from A7105’s CKO pin.
8. FPF triggers MCU to read 1st 48-bytes RX FIFO.
9. Monitor FPF.
10. FPF triggers MCU to read 2nd 48-bytes RX FIFO.
12. FPF triggers MCU to read 3rd 48-bytes RX FIFO.
14. FPF triggers MCU to read 4th 48-bytes RX FIFO.
16. FPF triggers MCU to read 5th 48-bytes RX FIFO.
~~~~

### Count supplement page 76

~~~~text
R DDPC ARSSI AIF CD WWSE FMT FMS ADCMName W DDPC ARSSI AIF DFCD WWSE FMT FMS ADCM
R ADC7 ADC6 ADC5 ADC4 ADC3 ADC2 ADC1 ADC0RSSI Threshold W RTH7 RTH6 RTH5 RTH4 RTH3 RTH2 RTH1 RTH0
~~~~

### Count supplement page 77

~~~~text
1. Set wanted FRXLO (Refer to chapter 14).
6. Exit RX mode, user can read digital RSSI value from ADC [7:0] (1Dh) for TX power.
1. Set wanted FRXLO (Refer to chapter 14).
140
T2-T3:  Receiving Packet
T3      : Exit RX mode automatically in FIFO mode
T3-T4:  MCU read RSSI value @ ADC [7:0]
T4
~~~~

### Count supplement page 78

~~~~text
Base on RSSI measurement, user can extend its application to do carrier detect (CD). In Carrier Detect mode, RSSI is refresh
1. Set RTH (1Dh) for absolute RSSI threshold level (ex. RTH = 80d).
(2-1) Set wanted FRXLO (Refer to chapter 14).
(2-2) Set RSS= 1 (1Eh), FSARS= 0 (1Eh, 4MHz ADC clock), RSM= [11] (1Eh, hysteresis, 20d).
(3-3) If ADC locates in hysteresis zone, GIO2 = previouse state.
Min. 140 us
MCU reads 8-bits RSSI value that  is refresh every 40 us
~~~~

### Count supplement page 79

~~~~text
140
ex. RTH = 80d
ADC ≧ 100d
RSB=11b
~~~~

### Count supplement page 81

~~~~text
C9
R2
200
C13
C14
C4
L2
L3
VIN
C8 1.5nF
C12
C11
NC
C5
R1
NC
V DPLL
RSSI1
G ND7
C KO 18
U1
Y1
A NT
C18
L4
~~~~

### Count supplement page 82

~~~~text
ground plane on the bottom layer. Additionally, there are ground areas on the component side of the board to ensure sufficient
~~~~

### Count supplement page 84

~~~~text
D2
E2
y C
~~~~

### Count supplement page 89

~~~~text
RF ICs AMICCOM
~~~~
