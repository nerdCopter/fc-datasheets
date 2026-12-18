![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p1_pic1.png)

Icon

## MAX-M10S

## Standard precision GNSS module Professional grade

Data sheet

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p1_pic2.png)

Other

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p1_pic3.png)

Other

## Abstract

This data sheet describes the MAX-M10S module, an ultra-low-power GNSS receiver for high-performance asset-tracking applications.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p1_pic4.png)

Logo

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p2_pic1.png)

Logo

## Document information

| Title                  | MAX-M10S                       |
|------------------------|--------------------------------|
| Subtitle               | Standard precision GNSS module |
| Document type          | Data sheet                     |
| Document number        | UBX-20035208                   |
| Revision and date      | R08 30-Jan-2026                |
| Disclosure restriction | C1-Public                      |

| Product status                                                   | Corresponding content status                                                                                        |
|------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Functional sample                                                | Draft For functional testing. Revised and supplementary data will be published later.                               |
| In development / prototype                                       | Objective specification Target values. Revised and supplementary data will be published later.                      |
| Engineering sample                                               | Advance information Data based on early testing. Revised and supplementary data will be published later.            |
| Initial production                                               | Early production information Data from product verification. Revised and supplementary data may be published later. |
| Mass production / Not recommended for new designs* / End of life | Production information Document contains the final product specification.                                           |

* In the not recommended for new designs (NRND) status, the product is still in production, but it is not recommended for new designs. For the latest product statuses, see the product website or contact u-blox.

This document applies to the following products:

| Product name   | Type number      | FW version   | IN/PCN reference       | Product status     |
|----------------|------------------|--------------|------------------------|--------------------|
| MAX-M10S       | MAX-M10S-00B-01  | ROM SPG 5.10 | UBXDOC-963802114-12186 | Mass production    |
| MAX-M10S       | MAX-M10S-00B1-01 | ROM SPG 5.10 | UBXDOC-304424225-20651 | Initial production |

u-blox or third parties may hold intellectual property rights in the products, names, logos and designs included in this document. Copying, reproduction, or modification of this document or any part thereof is only permitted with the express written permission of u-blox. Disclosure to third parties is permitted for clearly public documents only.

The information contained herein is provided "as is" and u-blox assumes no liability for its use. No warranty, either express or implied, is given, including but not limited to, with respect to the accuracy, correctness, reliability and fitness for a particular purpose of the information. This document may be revised by u-blox at any time without notice. For the most recent documents and product statuses, visit www.u-blox.com.

Copyright © 2026, u-blox AG.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p3_pic1.png)

Logo

## Contents

| Document information                       |   2 |
|--------------------------------------------|-----|
| Contents                                   |   3 |
| 1 Functional description                   |   4 |
| 1.1 Overview                               |   4 |
| 1.2 Performance                            |   4 |
| 1.3 Supported GNSS constellations          |   5 |
| 1.4 Supported protocols                    |   6 |
| 1.5 Firmware features                      |   6 |
| 2 Block diagram                            |   8 |
| 3 Pin definition                           |   9 |
| 3.1 Pin assignment                         |   9 |
| 3.2 Pin state                              |  10 |
| 4 Electrical specifications                |  11 |
| 4.1 Absolute maximum ratings               |  11 |
| 4.2 Operating conditions                   |  11 |
| 4.3 Indicative power requirements          |  12 |
| 5 Communication interfaces                 |  14 |
| 5.1 UART                                   |  14 |
| 5.2 I2C                                    |  14 |
| 5.3 Default interface settings             |  16 |
| 6 Mechanical specifications                |  17 |
| 7 Qualifications and approvals             |  18 |
| 8 Product handling                         |  19 |
| 8.1 Packaging                              |  19 |
| 8.1.1 Reels                                |  19 |
| 8.1.2 Tapes                                |  19 |
| 8.2 Soldering                              |  19 |
| 9 Product marking and ordering information |  20 |
| 9.1 Product marking                        |  20 |
| 9.2 Product identifiers                    |  20 |
| 9.3 Ordering codes                         |  21 |
| Related documents                          |  22 |
| Revision history                           |  23 |
| Contact                                    |  24 |

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p4_pic1.png)

Logo

## 1 Functional description

## 1.1 Overview

MAX-M10S module features the u-blox M10 standard precision GNSS platform and provides exceptional sensitivity and acquisition time for all L1 GNSS signals.

The M10 platform supports concurrent reception of four GNSSs (GPS, GLONASS, Galileo, and BeiDou). The high number of visible satellites enables the receiver to select the best signals. This maximizes the position availability, in particular under challenging conditions such as in deep urban canyons.

u-blox Super-Signal (Super-S) technology offers great RF sensitivity and can improve the dynamic position accuracy with small antennas or in non-line-of-sight scenarios.

The extremely low power consumption of 25 mW in continuous tracking mode allows great power autonomy for all battery-operated devices, such as asset trackers, without compromising on GNSS performance.

For maximum sensitivity in passive antenna designs, MAX-M10S integrates an LNA followed by a SAW filter in the RF path.

MAX-M10S offers backwards pin-to-pin compatibility with products from the previous u-blox generations, which saves the designer's effort and reduces costs when upgrading designs to the advanced low-power u-blox M10 GNSS technology.

## 1.2 Performance

| Parameter                      | Specification   | Value                                         |
|--------------------------------|-----------------|-----------------------------------------------|
| Receiver type                  |                 | u-blox M10 receiver                           |
| Accuracy of time pulse signal  | RMS             | 30 ns                                         |
| Accuracy of time pulse signal  | 99%             | 60 ns                                         |
| Frequency of time pulse signal |                 | Default 1PPS (0.25 Hz to 10 MHz configurable) |
| Operational limits 1           | Dynamics        | ≤ 4 g                                         |
| Operational limits 1           | Altitude        | 80,000 m                                      |
| Operational limits 1           | Velocity        | 500 m/s                                       |
| Velocity accuracy 2            |                 | 0.05 m/s                                      |
| Dynamic heading accuracy 2     |                 | 0.3 deg                                       |

Table 1: MAX-M10S specifications

| Parameter                    |                    | GPS+GAL   | GPS+GAL +GLO   | GPS+GAL +BDS B1I (default)   | GPS+GAL +BDS B1C   | GPS+GAL +BDS B1C +GLO   |
|------------------------------|--------------------|-----------|----------------|------------------------------|--------------------|-------------------------|
| Max navigation update rate 3 | Default            | 10 Hz     | 6 Hz           | 3 Hz                         | 8 Hz               | 4 Hz                    |
| Max navigation update rate 3 | High performance 4 | 20 Hz     | 16 Hz          | 12 Hz                        | 16 Hz              | 10 Hz                   |

1 Assuming Airborne 4 g platform.

2 50% at 30 m/s for dynamic operation.

3 Minimum 98% fix rate under typical conditions.

4 Configuration required.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p5_pic1.png)

Logo

| Parameter                        |                              | GPS+GAL   | GPS+GAL +GLO   | GPS+GAL +BDS B1I (default)   | GPS+GAL +BDS B1C   | GPS+GAL +BDS B1C +GLO   |
|----------------------------------|------------------------------|-----------|----------------|------------------------------|--------------------|-------------------------|
| Position accuracy (CEP) 5, 6     | Position accuracy (CEP) 5, 6 | 1.5 m     | 1.5 m          | 1.5 m                        | 1.5 m              | 1.5 m                   |
| Time To First Fix (TTFF) 5, 7, 8 | Cold start                   | 28 s      | 23 s           | 27 s                         | 28 s               | 23 s                    |
| Time To First Fix (TTFF) 5, 7, 8 | Hot start                    | 1 s       | 1 s            | 1 s                          | 1 s                | 1 s                     |
| Time To First Fix (TTFF) 5, 7, 8 | AssistNow Online 9           | 1 s       | 1 s            | 1 s                          | 1 s                | 1 s                     |
| Time To First Fix (TTFF) 5, 7, 8 | AssistNow Offline 10         | 2 s       | 2 s            | 3 s                          | 2 s                | 2 s                     |
| Time To First Fix (TTFF) 5, 7, 8 | AssistNow Autonomous 11      | 3 s       | 4 s            | 4 s                          | 4 s                | 4 s                     |
| Sensitivity 12                   | Tracking and navigation      | -167 dBm  | -167 dBm       | -167 dBm                     | -167 dBm           | -167 dBm                |
| Sensitivity 12                   | Reacquisition                | -160 dBm  | -160 dBm       | -160 dBm                     | -160 dBm           | -160 dBm                |
| Sensitivity 12                   | Cold Start                   | -148 dBm  | -148 dBm       | -148 dBm                     | -148 dBm           | -148 dBm                |
| Sensitivity 12                   | Hot start 7                  | -159 dBm  | -159 dBm       | -159 dBm                     | -159 dBm           | -159 dBm                |

Table 2: MAX-M10S typical performance in multi-constellation GNSS modes.

| Parameter                        |                              | GPS      | GLONASS   | BDS B1I   | GALILEO   | BDS B1C   |
|----------------------------------|------------------------------|----------|-----------|-----------|-----------|-----------|
| Max navigation update rate 3     | Default                      | 18 Hz    | 18 Hz     | 18 Hz     | 18 Hz     | 18 Hz     |
| Max navigation update rate 3     | High performance 4           | 25 Hz    | 25 Hz     | 25 Hz     | 25 Hz     | 25 Hz     |
| Position accuracy (CEP) 5, 6     | Position accuracy (CEP) 5, 6 | 1.5 m    | 4 m       | 2 m       | 3 m       | 2 m       |
| Time To First Fix (TTFF) 5, 7, 8 | Cold start                   | 29 s     | 27 s      | 30 s      | 41 s      | 56 s      |
| Time To First Fix (TTFF) 5, 7, 8 | Hot start                    | 1 s      | 1 s       | 1 s       | 1 s       | 1 s       |
| Time To First Fix (TTFF) 5, 7, 8 | AssistNow Online 9           | 1 s      | 1 s       | 1 s       | 5 s       | N/A       |
| Sensitivity 12                   | Tracking and navigation      | -167 dBm | -166 dBm  | -160 dBm  | -161 dBm  | -163 dBm  |
| Sensitivity 12                   | Reacquisition                | -160 dBm | -158 dBm  | -158 dBm  | -154 dBm  | -156 dBm  |
| Sensitivity 12                   | Cold Start                   | -148 dBm | -147 dBm  | -146 dBm  | -141 dBm  | -136 dBm  |
| Sensitivity 12                   | Hot start 7                  | -159 dBm | -159 dBm  | -159 dBm  | -155 dBm  | -157 dBm  |

Table 3: MAX-M10S typical performance in single-GNSS modes

## 1.3 Supported GNSS constellations

MAX-M10S is a concurrent GNSS receiver that can receive and track multiple GNSS systems. To achieve lower power consumption, the receiver can be configured for a subset of GNSS constellations.

The default configuration on MAX-M10S is concurrent reception of GPS, Galileo, and BeiDou B11 with QZSS and SBAS enabled.

The following GNSS and their signals are supported:

5 GPS is always in combination with SBAS and QZSS.

6 CEP, 50%, 24 hours static, -130 dBm, &gt; 6 SVs for each GNSS system.

7 Commanded starts.

8 All satellites at -130 dBm. Measured at room temperature.

9 Dependent on the speed and latency of the aiding data connection, commanded starts.

10 Using seven days old AssistNow Offline data. External memory may be required.

11 Using two days old orbital predicted data. External memory may be required.

12 Demonstrated with a good external LNA. Measured at room temperature.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p6_pic1.png)

Logo

| System     | Signals                                         |
|------------|-------------------------------------------------|
| GPS / QZSS | L1C/A (1575.42 MHz)                             |
| Galileo    | E1-B/C (1575.42 MHz)                            |
| GLONASS    | L1OF (1602 MHz + k*562.5 kHz, k = -7,..., 5, 6) |
| BeiDou 13  | B11 (1561.098 MHz), B1C (1575.42 MHz)           |

Table 4: Supported GNSS and signals on MAX-M10S

The following GNSS assistance services are supported:

| Service                     | Support                                                     |
|-----------------------------|-------------------------------------------------------------|
| AssistNow Live Orbits       | GPS L1C/A, Galileo E1, QZSS L1C/A, GLONASS L1OF, BeiDou B1I |
| AssistNow Predictive Orbits | GPS L1C/A, Galileo E1, GLONASS L1OF                         |
| AssistNow Autonomous        | GPS L1C/A, Galileo E1, GLONASS L1OF, QZSS L1C/A, BeiDou B1I |

Table 5: Supported Assisted GNSS (A-GNSS) services

The following augmentation systems are supported:

| System   | Support                                      |
|----------|----------------------------------------------|
| SBAS     | EGNOS, GAGAN, MSAS, WAAS, KASS, and SouthPAN |
| QZSS     | L1S (SLAS)                                   |

Table 6: Supported augmentation systems

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p6_pic2.png)

Icon

The SBAS and QZSS augmentation systems can be enabled only if GPS operation is also enabled.

## 1.4 Supported protocols

MAX-M10S supports the following interface protocols:

| Protocol                                             | Type                                     |
|------------------------------------------------------|------------------------------------------|
| UBX                                                  | Input/output, binary, u-blox proprietary |
| NMEA versions 2.1, 2.3, 4.0, 4.10 and 4.11 (default) | Input/output, ASCII                      |

Table 7: Supported protocols

## 1.5 Firmware features

| Feature                      | Description                                                                                |
|------------------------------|--------------------------------------------------------------------------------------------|
| Antenna supervisor 14        | Antenna supervisor for active antenna control and short detection                          |
| CloudLocate GNSS             | Extends the life of energy-constrained IoT applications. Small payload messages supported. |
| Assisted GNSS                | AssistNow Live Orbits, AssistNow Predictive Orbits, and AssistNow Autonomous               |
| Backup modes                 | Hardware backup mode and software standby mode                                             |
| Power save modes             | On/off, cyclic tracking                                                                    |
| Super-S                      | Improved accuracy with small antennas                                                      |
| Galileo return link messages | Galileo search and rescue (SAR) return link messages (RLM) via Galileo satellite signal    |

13 BeiDou B11 cannot be enabled simultaneously with BeiDou B1C or GLONASS L1OF.

14 External components required, some pins need to be reconfigured.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p7_pic1.png)

Logo

| Feature       | Description                                                                                 |
|---------------|---------------------------------------------------------------------------------------------|
| Data batching | Stores position/velocity/time information over up to 10 min in RAM without host interaction |
| Odometer      | Measures traveled distance with support for different user profiles                         |

Table 8: Firmware features

| Feature                | Description                                         |
|------------------------|-----------------------------------------------------|
| Anti-jamming           | RF interference and jamming detection and reporting |
| Anti-spoofing          | Spoofing detection and reporting                    |
| Configuration lockdown | Receiver configuration can be locked by command     |
| Message integrity      | All messages can be cryptographically signed        |
| Secure boot            | Only signed firmware images are executed            |

Table 9: Security features

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p8_pic1.png)

Logo

## 2 Block diagram

Figure 1: MAX-M10S block diagram

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p8_pic2.png)

Electrical diagram

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p9_pic1.png)

Logo

## 3 Pin definition

## 3.1 Pin assignment

Figure 2: MAX-M10S pin assignment

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p9_pic2.png)

Flow chart

|   Pin no. | Name       | PIO no.   | I/O   | Description                                                                                        |
|-----------|------------|-----------|-------|----------------------------------------------------------------------------------------------------|
|         1 | GND        | -         | -     | Connect to GND                                                                                     |
|         2 | TXD        | 1         | O     | UART TX. Leave open if not used.                                                                   |
|         3 | RXD        | 0         | I     | UART RX. Leave open if not used.                                                                   |
|         4 | TIMEPULSE  | 4         | O     | Time pulse signal (shared with SAFEBOOT_N pin) 15                                                  |
|         5 | EXTINT     | 5         | I     | External interrupt. Leave open if not used.                                                        |
|         6 | V_BCKP     | -         | I     | Backup voltage supply                                                                              |
|         7 | V_IO       | -         | I     | IO voltage supply                                                                                  |
|         8 | VCC        | -         | I     | Main voltage supply                                                                                |
|         9 | RESET_N    | -         | I     | System reset (active low). Has to be low for at least 1 ms to trigger a reset.                     |
|        10 | GND        | -         | -     | Connect to GND                                                                                     |
|        11 | RF_IN      | -         | I     | GNSS signal input                                                                                  |
|        12 | GND        | -         | -     | Connect to GND                                                                                     |
|        13 | LNA_EN     | -         | O     | On/Off external LNA or active antenna                                                              |
|        14 | VCC_RF     | -         | O     | Output voltage RF section                                                                          |
|        15 | VIO_SEL    | -         | I     | Voltage selector for V_IO supply. Connect to GND for 1.8 V supply, or leave open for 3.3 V supply. |
|        16 | SDA        | 2         | I/O   | I2C data. Leave open if not used                                                                   |
|        17 | SCL        | 3         | I     | I2C clock. Leave open if not used.                                                                 |
|        18 | SAFEBOOT_N | -         | I     | Safeboot mode (active low). Leave open if not used. 15                                             |

Table 10: MAX-M10S pin assignment

15 The receiver enters safeboot mode if this pin is low at start up. The SAFEBOOT\_N pin is internally connected to TIMEPULSE pin through a 1 kΩ series resistor.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p10_pic1.png)

Logo

## 3.2 Pin state

Table 11 defines the state of the PIOs and RESET\_N pins in different modes. The functions of the PIOs are as defined in the default configuration.

| PIO no.   |   Pin no. | Default function   | Continuous mode   | Software standby mode   | Safe boot mode   |
|-----------|-----------|--------------------|-------------------|-------------------------|------------------|
| 0         |         3 | RXD                | Input pull-up     | Input pull-up           | Input pull-up    |
| 1         |         2 | TXD                | Output            | Input pull-up           | Output           |
| 2         |        16 | SDA                | Input pull-up     | Input pull-up           | Input pull-up    |
| 3         |        17 | SCL                | Input pull-up     | Input pull-up           | Input pull-up    |
| 4 15      |        18 | SAFEBOOT_N         | Output            | Input pull-up           | Output (low)     |
| 4 15      |         4 | TIMEPULSE          | Output            | Input pull-up           | Output (low)     |
| 5         |         5 | EXTINT             | Input pull-up     | Input pull-up           | Input pull-up    |
| 7         |        13 | LNA_EN             | Output (high)     | Input pull-down         | Input pull-up    |
| -         |         9 | RESET_N            | Input pull-up     | Input pull-up           | Input pull-up    |

Table 11: Pin state

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p10_pic2.png)

Icon

In reset mode (RESET\_N = low), all PIOs are configured as input pull-up.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p10_pic3.png)

Icon

In hardware backup mode (VCC = 0 V and V\_IO = 0 V), PIOs must not be driven.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p11_pic1.png)

Logo

## 4 Electrical specifications

## 4.1 Absolute maximum ratings

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p11_pic2.png)

Icon

CAUTION. Risk of device damage. Exceeding the absolute maximum ratings may affect the lifetime and reliability of the device or permanently damage it. Do not exceed the absolute maximum ratings.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p11_pic3.png)

Icon

This product is not protected against overvoltage or reversed voltages. Use appropriate protection to avoid device damage from voltage spikes exceeding the specified boundaries.

| Symbol    | Parameter                                  |   Min | Max                   | Unit   |
|-----------|--------------------------------------------|-------|-----------------------|--------|
| VCC       | Main supply voltage                        |  -0.3 | 3.6                   | V      |
| V_IO      | IO supply voltage, VIO_SEL = GND           |  -0.3 | VCC + 0.3 (max 1.98)  | V      |
|           | IO supply voltage, VIO_SEL = open          |  -0.3 | VCC + 0.3 (max 3.6)   | V      |
|           | Voltage ramp on V_IO 16                    |    25 | 35000                 | µs/V   |
| V_BCKP    | Backup supply voltage                      |  -0.3 | 3.6                   | V      |
| V_PIO     | Input voltage on RESET_N and digital pins  |  -0.3 | V_IO + 0.3 (max 1.98) | V      |
|           | VIO_SEL = GND                              |       |                       |        |
|           | Input voltage on RESET_N and digital pins  |  -0.3 | V_IO + 0.3 (max 3.6)  | V      |
| I_PIO     | Max source / sink current, digital pins 17 |   -10 | 10                    | mA     |
| ICC_RF    | Max source current, VCC_RF                 |       | 250                   | mA     |
| V_DC_rfin | DC voltage at RF_IN                        |  -5.5 | +5.5                  | V      |
| P_rfin    | RF input power at RF_IN 18                 |       | 0                     | dBm    |
| T_amb     | Ambient temperature                        |   -40 | +85                   | °C     |
| T s       | Storage temperature                        |   -40 | +85                   | °C     |

Table 12: Absolute maximum ratings

## 4.2 Operating conditions

Table 13 shows the general operating conditions. Table 14 shows the electrical parameters for digital I/O.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p11_pic4.png)

Icon

The V\_IO voltage range is selected with the VIO\_SEL pin.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p11_pic5.png)

Icon

For designs with 1.8 V supply at V\_IO and V\_BCKP supplied, switch off the V\_IO supply 100 ms before VCC when transitioning to the hardware backup mode. Alternatively, put the receiver to software standby mode by sending the UBX-RXM-PMREQ message before switching off V\_IO and VCC. For designs with 3 V supplies, both supplies can be switched off simultaneously. Alternatively, switch off V\_IO before VCC.

| Symbol   | Parameter           |   Min | Typical   |   Max | Unit   |
|----------|---------------------|-------|-----------|-------|--------|
| VCC      | Main supply voltage |  1.76 | 1.8, 3.3  |   3.6 | V      |

16 Exceeding the voltage ramp speed may permanently damage the device.

17 The SAFEBOOT\_N pin has an internal 1 kΩ series resistor.

18 Test conditions: source impedance = 50 Ω, continuous wave.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p12_pic1.png)

Logo

| Symbol      | Parameter                                                                                     |   Min | Typical   | Max            | Unit   |
|-------------|-----------------------------------------------------------------------------------------------|-------|-----------|----------------|--------|
| V_IO        | IO supply voltage, VIO_SEL = GND                                                              |  1.76 | 1.8       | VCC (max 1.98) | V      |
| V_IO        | IO supply voltage, VIO_SEL = open                                                             |   2.7 | 3.3       | VCC (max 3.6)  | V      |
| V_BCKP      | Supply voltage, backup domain                                                                 |  1.65 |           | 3.6            | V      |
| V_IO_SWITCH | V_IO voltage threshold to switch an internal supply for the backup domain from V_IO to V_BCKP |  1.45 |           |                | V      |
| VCC_RF      | VCC_RF output voltage                                                                         |       | VCC - 0.1 |                | V      |
| ICC_RF      | VCC_RF output current                                                                         |       |           | 50             | mA     |
| z_in 19     | Input impedance at RF_IN                                                                      |    50 |           |                | Ω      |
| NF_tot      | Receiver chain noise figure                                                                   |   1.5 |           |                | dB     |
| Ext_gain 20 | External gain at RF_IN, low gain mode (default)                                               |       |           | 30             | dB     |
| Ext_gain 20 | External gain at RF_IN, bypass mode                                                           |    10 | 25        | 40             | dB     |
| T_opr       | Operating temperature                                                                         |   -40 |           | +85            | °C     |

Table 13: General operating conditions

| Symbol          | Parameter                                          | Min         |   Typical | Max   | Unit   |
|-----------------|----------------------------------------------------|-------------|-----------|-------|--------|
| I_leak          | Leakage current input pins 21                      |             |        25 |       | nA     |
| Vin             | Input pin voltage range                            | 0           |           | V_IO  | V      |
| Vil             | Low-level input voltage                            |             |           | 0.63  | V      |
| Vih             | High-level input voltage                           | 0.68 x V_IO |           |       | V      |
| Vol             | Low-level output voltage, lout = -2 mA 22          |             |           | 0.4   | V      |
| Voh             | High-level output voltage, lout = 2 mA 22          | V_IO - 0.4  |           |       | V      |
| Rpui, io        | Pull-up resistance, Digital IO 23, VIO_SEL = GND   | 6           |        17 | 72    | kΩ     |
| Rpui, io        | Pull-up resistance, Digital IO 23 . VIO_SEL = open | 8           |        18 | 40    | kΩ     |
| Rpdi, io        | Pull-down resistance, Digital IO                   | 21          |        80 | 180   | kΩ     |
| Rpui, SAFEBOT_N | Pull-up resistance, SAFEBOT_N 24                   | 6           |        17 | 72    | kΩ     |
| Rpui, RESET_N   | Pull-up resistance, RESET_N                        | 7           |        10 | 13    | kΩ     |

Table 14: Digital IO

## 4.3 Indicative power requirements

This section provides examples of typical current requirements. They are characterized by samples using a cold start command. The actual power requirements may vary depending on the firmware version used, the external circuitry, the number of satellites tracked, the signal strength, the type and time of start, duration, internal LNA gain mode, and the test conditions.

All values in Table 15, Table 16, and Table 17 have been measured at 25 °C ambient temperature with the default configuration unless otherwise stated. SBAS and QZSS are active in all measurements.

19 The RF\_IN input integrates a built-in DC block.

20 The internal LNA gain is configurable.

21 Vin = V\_IO, at room temperature.

22 TIMEPULSE (PIO4) has 4 mA current drive/sink capability.

23 TXD, RXD, TIMEPULSE, EXTINT, SCL, SDA, and LNA\_EN.

24 The SAFEBOOT\_N pin has an additional 1 kΩ series resistor.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p13_pic1.png)

Logo

Table 15 shows indicative current consumption for VCC and V\_IO with a 3.0 V supply.

| Symbol (Parameter)            | Conditions                                 |   GPS |   GPS+GAL +GLO |   GPS+GAL +BDS B1I (default) |   GPS+GAL +BDS B1C +GLO | GPS+GAL +BDS B1C +GLO   | Unit   |    |
|-------------------------------|--------------------------------------------|-------|----------------|------------------------------|-------------------------|-------------------------|--------|----|
| I V C 25, 26 (Current at VCC) | Acquisition 27                             |     8 |             10 |                           12 |                    11.5 | 11                      | 13     | mA |
| I V C 25, 26 (Current at VCC) | Tracking (Continuous mode)                 |   7.5 |              8 |                            9 |                     9.5 | 8.5                     | 10     | mA |
| I V C 25, 26 (Current at VCC) | Tracking (Power save mode) 28              |   4.5 |              5 |                            5 |                       5 | -                       | -      | mA |
| I V_IO 25 (Current at V_IO)   | Acquisition and Tracking (Continuous mode) |   2.1 |            2.2 |                          2.3 |                     2.3 | 2.2                     | 2.3    | mA |
| I V_IO 25 (Current at V_IO)   | Tracking (Power save mode) 28              |     2 |              2 |                            2 |                       2 | -                       | -      | mA |

Table 15: Typical currents for 3.0 V supply at VCC and V\_IO

Table 16 shows indicative current consumption for VCC and V\_IO with a 1.8 V supply.

| Symbol (Parameter)            | Conditions                                 |   GPS |   GPS+GAL +GLO |   GPS+GAL +BDS B1I (default) |   GPS+GAL +BDS B1C +GLO | GPS+GAL +BDS B1C +GLO   | Unit   |    |
|-------------------------------|--------------------------------------------|-------|----------------|------------------------------|-------------------------|-------------------------|--------|----|
| I V C 25, 26 (Current at VCC) | Acquisition 27                             |  10.5 |           15.5 |                         17.5 |                    16.5 | 16                      | 18.5   | mA |
| I V C 25, 26 (Current at VCC) | Tracking (Continuous mode)                 |   9.5 |             11 |                         12.5 |                      13 | 11.5                    | 14     | mA |
| I V C 25, 26 (Current at VCC) | Tracking (Power save mode) 28              |   5.5 |            6.0 |                          6.5 |                     6.5 | -                       | -      | mA |
| I V_IO 25 (Current at V_IO)   | Acquisition and Tracking (Continuous mode) |   2.1 |            2.1 |                          2.2 |                     2.2 | 2.1                     | 2.2    | mA |
| I V_IO 25 (Current at V_IO)   | Tracking (Power save mode) 28              |     2 |              2 |                            2 |                       2 | -                       | -      | mA |

Table 16: Typical currents for 1.8 V supply at VCC and V\_IO

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p13_pic2.png)

Icon

The inrush current can go up to 100 mA at startup. Ensure that the external power supply is able to deliver up to 100 mA.

Table 17 shows current consumption for the backup modes.

| Symbol      | Parameter                             | Conditions                       |   Typ. | Unit   |
|-------------|---------------------------------------|----------------------------------|--------|--------|
| I V_BCKP 29 | Total current in hardware backup mode | V_BCKP = 3.3 V, V_IO = VCC = 0 V |     28 | μA     |
| I V_IO      | V_IO current in software standby mode | V_IO = 1.8 V                     |     37 | μA     |
| I V_IO      | V_IO = 3.3 V                          | V                                |     46 | μA     |
| I VCC       | VCC current in software standby mode  | VCC = 3.3 V                      |    120 | nA     |

Table 17: Backup currents

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p13_pic3.png)

Icon

Extreme operating temperatures can significantly impact the specified values. If an application operates near the min or max temperature limits, ensure the specified values are not exceeded.

25 1 Hz navigation update rate.

26 Internal LNA set to low gain. Simulated signal using power levels of -130 dBm.

27 Average current from start-up until the first fix.

28 Cyclic tracking operation. BeiDou B1C is not supported in this mode.

29 I V\_BCKP current in normal operation (V\_BCKP = 3.3 V, V\_IO = VCC = 3.3V) is ~3 μA.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p14_pic1.png)

Logo

## 5 Communication interfaces

The receiver supports communication over the UART and I2C interfaces.

All the inputs have an internal pull-up resistor in normal operation and can be left open if not used. The voltage level at the PIO pins is related to the V\_IO supply voltage.

## 5.1 UART

The UART interface supports configurable baud rates. Hardware flow control is not supported. UART specifications are described in Table 18.

| Symbol   | Parameter              | Min   | Max    | Unit   |
|----------|------------------------|-------|--------|--------|
| R u      | Baud rate              | 9600  | 921600 | bit/s  |
| Δ I x    | Tx baud rate accuracy  | -1 %  | +1 %   | -      |
| Δ Rx     | Rx baud rate tolerance | -2.5% | +2.5%  | -      |

Table 18: UART specifications

## 5.2 I2C

An I2C interface is available for communication with an external host CPU in the I2C Fast-mode. Backwards compatibility with the Standard-mode I2C bus operation is not supported. The interface can be operated only in the peripheral mode with a maximum clock frequency of 400 kHz 30.

The interface can make use of clock stretching by holding the SCL line LOW to pause a transaction. In this case, the bit transfer rate is reduced. The maximum clock stretching time is 20 ms.

30 External pull-up resistors may be needed to achieve 400 kbit/s communication speed, as the internal pull-up resistance can be very large.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p15_pic1.png)

Logo

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p15_pic2.png)

Cad drawing

V IL = 0.3 V DD

V HI = 0.7 V DD

Figure 3: 12C peripheral specification

| Symbol   | Parameter                                        | I2C Fast-mode - Min   | I2C Fast-mode - Max   | I2C Fast-mode - Unit   | Unit   |
|----------|--------------------------------------------------|-----------------------|-----------------------|------------------------|--------|
| f SCL    | SCL clock frequency                              | 0                     | 400                   | kHz                    |        |
| t HD;STA | Hold time (repeated) START condition             | 0.6                   | -                     | μs                     |        |
| t LOW    | Low period of the SCL clock                      | 1.3                   | -                     | μs                     |        |
| t HIGH   | High period of the SCL clock                     | 0.6                   | -                     | μs                     |        |
| t SU;STA | Setup time for a repeated START condition        | 0.6                   | -                     | μs                     |        |
| t HD;DAT | Data hold time                                   | 0 31                  | - 32                  | μs                     |        |
| t SU;DAT | Data setup time                                  | 100                   |                       | ns                     |        |
| t r      | Rise time of both SDA and SCL signals            | -                     | 300 (for C = 400pF)   | ns                     |        |
| t f      | Fall time of both SDA and SCL signals            | -                     | 300 (for C = 400pF)   | ns                     |        |
| t SU;STO | Setup time for STOP condition                    | 0.6                   | -                     | μs                     |        |
| t BUF    | Bus-free time between a STOP and START condition | 1.3                   | -                     | μs                     |        |
| t Vd;DAT | Data valid time                                  | -                     | 0.9 32                | μs                     |        |
| t Vd;ACK | Data valid acknowledge time                      | -                     | 0.9 32                | μs                     |        |
| V nL     | Noise margin at the low level                    | 0.1 V_IO              | -                     | V                      |        |

31 External device must provide a hold time of at least one transition time (max 300 ns) for the SDA signal (with respect to the min Vih of the SCL signal) to bridge the undefined region of the falling edge of SCL.

32 The maximum t HD;DAT must be less than the maximum t Vd;DAT or t Vd;ACK with a maximum of 0.9 μs by a transition time. This maximum must only be met if the device does not stretch the LOW period (tLOW) of the SCL signal. If the clock stretches the SCL, the data must be valid by the set-up time before it releases the clock.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p16_pic1.png)

Logo

| Symbol   | Parameter                      | I2C Fast-mode - Min   | I2C Fast-mode - Max   | I2C Fast-mode - Unit   |
|----------|--------------------------------|-----------------------|-----------------------|------------------------|
| VnH      | Noise margin at the high level | 0.2 V_IO              | -                     | V                      |

Table 19: MAX-M10S I2C peripheral timing and specifications

## 5.3 Default interface settings

| Interface   | Settings                                                                                                                                      |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| UART        | • 9600 baud, 8 bits, no parity bit, 1 stop bit. • Input messages: NMEA and UBX • Output messages: NMEA GGA, GLL, GSA, GSV33, RMC, VTG and TXT |
| I2C         | • 7-bit I2C address (0x42). • Input messages: NMEA and UBX • Output messages: NMEA GGA, GLL, GSA, GSV33, RMC, VTG and TXT                     |

Table 20: Default interface settings

33 In the default configuration, the NMEA-GSV messages are sent at 5-second intervals to avoid overflow in the TX buffer.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p17_pic1.png)

Logo

## 6 Mechanical specifications

Figure 4: MAX-M10S mechanical drawing

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p17_pic2.png)

Cad drawing

| Symbol   | Min (mm)   |   Typical (mm) | Max (mm)   |
|----------|------------|----------------|------------|
| A        | 10.0       |           10.1 | 10.7       |
| B        | 9.6        |            9.7 | 9.8        |
| C        | 2.2        |            2.5 | 2.7        |
| D        | 0.55       |           0.65 | 0.95       |
| E        | 1.0        |            1.1 | 1.2        |
| F        | -          |           0.76 | -          |
| G        | 0.3        |            0.4 | 0.5        |
| H        | 0.9        |            1.0 | 1.1        |
| K        | 0.6        |            0.7 | 0.8        |
| M        | 0.7        |            0.8 | 0.9        |
| P        | 0.0        |            0.3 | 0.6        |
| Weight   | 0.5 g      |                |            |

Table 21: MAX-M10S mechanical dimensions

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p17_pic3.png)

Icon

The mechanical picture of the de-paneling residual tab (P) is an approximate representation, shape and position may vary.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p17_pic4.png)

Icon

Take the size of the de-paneling residual tabs into account when designing the component keepout area.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p17_pic5.png)

Icon

The width (K) applies to all four corner pins.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p17_pic6.png)

Icon

The pitch (E) applies to all pins.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p18_pic1.png)

Logo

## 7 Qualifications and approvals

| Type                                    | Description                                                                       |
|-----------------------------------------|-----------------------------------------------------------------------------------|
| Quality and reliability                 | Quality and reliability                                                           |
| Product qualification                   | Qualified according to u-blox qualification policy, based on a subset of AEC-Q104 |
| Manufacturing                           | Manufactured at IATF 16949 certified sites                                        |
| Environmental                           | Environmental                                                                     |
| RoHS compliance                         | Yes                                                                               |
| Moisture sensitivity level (MSL) 34, 35 | 4                                                                                 |
| Type approvals                          | Type approvals                                                                    |
| European RED certification (CE)         | Declaration of Conformity (DoC) is available on the u-blox website.               |
| UK conformity assessment (UKCA)         | Yes                                                                               |

Table 22: Qualifications and approvals

34 For MSL standard see IPC/JEDEC J-STD-020 and J-STD-033 [5].

35 For more information regarding moisture sensitivity levels, labeling, storage, and drying, see the Product packaging reference guide [4].

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p19_pic1.png)

Logo

## 8 Product handling

## 8.1 Packaging

The MAX-M10S modules are delivered as hermetically sealed, reeled tapes to enable efficient production, production lot set-up and tear-down. For more information, see the Product packaging reference guide [4].

## 8.1.1 Reels

MAX-M10S-00B modules are deliverable in quantities of 500 pieces, and MAX-M10S-00B1 in quantities of 1000 pieces on a reel. They are shipped on reel types B1 and A3 respectively, as specified in the Product packaging reference guide [4].

## 8.1.2 Tapes

Figure 5 shows the feed direction, orientation and dimensions of the MAX-M10S modules on the tape (measurements in mm).

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p19_pic2.png)

Cad drawing

SECTION A - A

A0 = 10.30

B0 = 10.90

K0 = 3.20

Measurements in mm.

Tolerances unless noted: 1PI ±.2 2PI ±.10

Notes:

- 1. 10 procket hole pitch cumulative tollerance ± 0.2
- 2. Pocket position relative to sprocket hole measured as true position of pocket, not pocket hole
- 3 Ao and Bo are calculated on a plane at a distance "R" above the bottom of the pocket.

Figure 5: Tape specification

## 8.2 Soldering

Reflow soldering is described in the IPC/JEDEC J-STD-020 standard [5].

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p20_pic1.png)

Logo

## 9 Product marking and ordering information

This section provides information about product marking and ordering.

## 9.1 Product marking

The product marking provides information on MAX-M10S and its revision, as in Figure 6. For a description of the product marking, see Table 23

Figure 6: Example of MAX-M10S product marking

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p20_pic2.png)

Qr code

| Code   | Meaning               | Example                                                |
|--------|-----------------------|--------------------------------------------------------|
| PPP    | Form factor           | MAX                                                    |
| TGG    | Platform              | M10 = u-blox M10                                       |
| V      | Variant               | S = Standard precision, ROM, TCXO, LNA, and SAW filter |
| NN     | Major product version | 00, 01, 02, ...                                        |
| Q      | Product grade         | A = Automotive, B = Professional                       |
| (R)    | Production site       | No character = global variant, 1 = regional variant    |
| XX     | Revision              | Hardware and firmware versions                         |

Table 23: Description of product marking

## 9.2 Product identifiers

The MAX-M10S marking features three product identifiers: product name, ordering code and type number. The product name identifies all u-blox products, independent of packaging and product grade, and it is used in documentation such as this data sheet. The ordering code includes the major product version and product grade, while the type number additionally includes the hardware and firmware versions.

Table 24 describes the three different product identifiers used in the MAX-M10S module product marking.

| Identifier    | Format          | Example       |
|---------------|-----------------|---------------|
| Product name  | PPP-TGGV        | MAX-M10S      |
| Ordering code | PPP-TGGV-NNQ    | MAX-M10S-00B  |
| Ordering code | PPP-TGGV-NNQ(R) | MAX-M10S-00B1 |

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p21_pic1.png)

Logo

| Identifier   | Format             | Example          |
|--------------|--------------------|------------------|
| Type number  | PPP-TGGV-NNQ-XX    | MAX-M10S-00B-01  |
| Type number  | PPP-TGGV-NNQ(R)-XX | MAX-M10S-00B1-01 |

Table 24: Product identifiers

## 9.3 Ordering codes

| Ordering code   | Product                                             | Remark           |
|-----------------|-----------------------------------------------------|------------------|
| MAX-M10S-00B    | u-blox M10 GNSS receiver module, professional grade | Global variant   |
| MAX-M10S-00B1   | u-blox M10 GNSS receiver module, professional grade | Regional variant |

Table 25: Product ordering codes

u-blox provides information on product changes affecting the form factor, size or function of the product. For the Product change notifications (PCNs), see our website at: https://www.u-blox.com/ en/product-resources.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p22_pic1.png)

Logo

## Related documents

- [1] MAX-M10S Integration manual, UBX-200538088
- [2] u-blox M10 SPG 5.10 Interface description, UBX-21035062
- [3] u-blox M10 SPG 5.10 Release notes, UBX-22001426
- [4] Product packaging reference guide, UBX-14001652
- [5] Joint IPC/JEDEC standard, www.jedec.org

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p22_pic2.png)

Icon

For regular updates to u-blox documentation and to receive product change notifications please register on our homepage https://www.u-blox.com.

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p23_pic1.png)

Logo

## Revision history

| Revision   | Date        | Status / comments                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|------------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R01        | 21-Dec-2020 | Objective specification                                                                                                                                                                                                                                                                                                                                                                                                                            |
| R02        | 20-Apr-2021 | Advance information. Updated Firmware features, Pin assignment, Absolute maximum ratings, Operating conditions, Indicative power requirements, and Product labeling. Minor revision.                                                                                                                                                                                                                                                               |
| R03        | 28-Jun-2022 | New product type number for MAX-M10S-00B-01 with ROM SPG 5.10 firmware. Updated Document information, Pin definition, Performance figures and Indicative power requirements with new GNSS configurations. Updated Electrical specifications, Operating conditions, and Absolute maximum ratings. Added configuration lock and power save modes features, maximum I2C clock stretching time, MSL specification and Reliability tests and approvals. |
| R04        | 16-May-2023 | Updated maximum navigation update rate in section Performance. ICC RF in section Absolute maximum ratings, VCC and V_IO supply timing requirements in Operating conditions, and section Mechanical specifications. Added 1 Hz navigation update rate footnote in section Indicative power requirements.                                                                                                                                            |
| R05        | 28-Mar-2024 | Mass production Updated sections • Supported GNSS constellations: Supported Assisted GNSS (A-GNSS) services • Pin assignment • Pin state • Absolute maximum ratings: V_IO for VIO_SEL = GND • Communication interfaces • Mechanical specifications: module weight • Qualifications and approvals Change in document structure • Moisture sensitivity level (MSL) included in chapter Qualifications and approvals                                  |
| R06        | 08-Apr-2024 | Added section • Product handling: Soldering Updated sections • Qualifications and approvals                                                                                                                                                                                                                                                                                                                                                        |
| R07        | 29-Oct-2025 | Added section • Product handling: Packaging Updated sections • Document information: added regional variant (MAX-M10S-00B1) • Product handling: updated tape specification figure with pin 1, sprocket hole and feed direction markings • Product marking and ordering information: updated MAX-M10S product marking figure and description table, product identifiers and ordering codes                                                          |
| R08        | 30-Jan-2026 | Updated sections • Document information: Updated product status of regional variant (MAX-M10S-00B1) to initial production. • Supported GNSS constellations: correction in documentation - removed BDSAS from supported augmentation systems. • Firmware features: Assisted GNSS. Legacy AssistNow services Online and Offline are replaced with the corresponding new services Live Orbits and Predictive Orbits.                                  |

![figure](MAX-M10S_DataSheet_UBX-20035208_artifacts/p24_pic1.png)

Logo

## Contact

u-blox AG

Address: Zürcherstrasse 68

8800 Thalwil

Switzerland

For further support and contact information, visit us at www.u-blox.com/support.
---

## Source notes
- Source: `u-blox/MAX-M10S_DataSheet_UBX-20035208.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `MAX-M10S_DataSheet_UBX-20035208_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 10

~~~~text
415
~~~~

### Supplement page 12

~~~~text
Vol Low-level output voltage, Iout = -2 mA  22 0.4 V
Voh High-level output voltage, Iout = 2 mA 22 V_IO - 0.4 V
~~~~

### Supplement page 13

~~~~text
(Continuous mode) 7.5 8 9 9.5 8.5 10 mAIVCC   25,  26
(Continuous mode) 9.5 11 12.5 13 11.5 14 mAIVCC 25,  26
~~~~

### Supplement page 22

~~~~text
[1] MAX-M10S Integration manual, UBX-20053088
~~~~

### Supplement page 23

~~~~text
• Supported GNSS constellations: correction in documentation - removed BDSBAS from
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
 C1-Public www.u-blox.com
~~~~

### Count supplement page 2

~~~~text
Document information
Revision and date R08 30-Jan-2026
Product status Corresponding content status
Functional sample Draft For functional testing. Revised and supplementary data will be published
Engineering sample Advance information Data based on early testing. Revised and supplementary data will be
Initial production Early production information Data from product veriﬁcation. Revised and supplementary data may be
End of life
Production information Document contains the ﬁnal product speciﬁcation.
document. Copying, reproduction, or modiﬁcation of this document or any part thereof is only permitted with the express
written permission of u-blox. Disclosure to third parties is permitted for clearly public documents only.
particular purpose of the information. This document may be revised by u-blox at any time without notice. For the most recent
Document information Page 2 of 24
~~~~

### Count supplement page 3

~~~~text
Contents
1 Functional description......................................................................................................... 4
2 Block diagram......................................................................................................................... 8
3 Pin deﬁnition........................................................................................................................... 9
3.1 Pin assignment........................................................................................................................................ 9
4 Electrical speciﬁcations.................................................................................................... 11
5 Communication interfaces...............................................................................................14
5.3 Default interface settings...................................................................................................................16
6 Mechanical speciﬁcations................................................................................................ 17
7 Qualiﬁcations and approvals........................................................................................... 18
8 Product handling................................................................................................................. 19
9 Product marking and ordering information................................................................ 20
9.1 Product marking....................................................................................................................................20
9.3 Ordering codes...................................................................................................................................... 21
Related documents................................................................................................................ 22
Revision history....................................................................................................................... 23
Contact.......................................................................................................................................24
Contents Page 3 of 24
~~~~

### Count supplement page 4

~~~~text
1 Functional description
The M10 platform supports concurrent reception of four GNSSs (GPS, GLONASS, Galileo, and
BeiDou). The high number of visible satellites enables the receiver to select the best signals. This
position accuracy with small antennas or in non-line-of-sight scenarios.
The extremely low power consumption of 25 mW in continuous tracking mode allows great power
Accuracy of time pulse signal RMS
Frequency of time pulse signal Default 1PPS (0.25 Hz to 10 MHz
Operational limits1 Dynamics ≤ 4 g
Table 1: MAX-M10S speciﬁcations
Parameter GPS+GAL GPS+GAL +GLO GPS+GAL +BDS B1I (default) GPS+GAL +BDS B1C GPS+GAL +BDS B1C +GLO
Default 10 Hz 6 Hz 3 Hz 8 Hz 4 HzMax navigation
1 Functional description Page 4 of 24
~~~~

### Count supplement page 5

~~~~text
Parameter GPS+GAL GPS+GAL +GLO GPS+GAL +BDS B1I (default) GPS+GAL +BDS B1C GPS+GAL +BDS B1C +GLO
Parameter GPS GLONASS BDS B1I GALILEO BDS B1C
Default 18 Hz 18 Hz 18 Hz 18 Hz 18 HzMax navigation
To achieve lower power consumption, the receiver can be conﬁgured for a subset of GNSS
The default conﬁguration on MAX-M10S is concurrent reception of GPS, Galileo, and BeiDou B1I with
6 CEP, 50%, 24 hours static, –130 dBm, > 6 SVs for each GNSS system.
9 Dependent on the speed and latency of the aiding data connection, commanded starts.
1 Functional description Page 5 of 24
~~~~

### Count supplement page 6

~~~~text
BeiDou13 B1I (1561.098 MHz), B1C (1575.42 MHz)
Antenna supervisor14 Antenna supervisor for active antenna control and short detection
CloudLocate GNSS Extends the life of energy-constrained IoT applications. Small payload messages
1 Functional description Page 6 of 24
~~~~

### Count supplement page 7

~~~~text
1 Functional description Page 7 of 24
~~~~

### Count supplement page 8

~~~~text
2 Block diagram Page 8 of 24
~~~~

### Count supplement page 9

~~~~text
3 Pin deﬁnition
2 TXD 1 O UART TX. Leave open if not used.
4 TIMEPULSE 4 O Time pulse signal (shared with SAFEBOOT_N pin)15
15 VIO_SEL - I Voltage selector for V_IO supply. Connect to GND for 1.8 V supply, or leave
18 SAFEBOOT_N - I Safeboot mode (active low). Leave open if not used.15
3 Pin deﬁnition Page 9 of 24
~~~~

### Count supplement page 10

~~~~text
3 Pin deﬁnition Page 10 of 24
~~~~

### Count supplement page 11

~~~~text
4 Electrical speciﬁcations
VV_PIO
V_DCrﬁn DC voltage at RF_IN –5.5 +5.5 V
Prﬁn RF input power at RF_IN  18 0 dBm
Tamb Ambient temperature –40 +85 °C
Ts Storage temperature –40 +85 °C
4 Electrical speciﬁcations Page 11 of 24
~~~~

### Count supplement page 12

~~~~text
VV_IO
V_IOSWITCH V_IO voltage threshold to switch an internal supply for
Zin 19 Input impedance at RF_IN 50 Ω
NFtot Receiver chain noise ﬁgure 1.5 dB
Topr Operating temperature -40 +85 °C
Ileak Leakage current input pins  21 25 nA
Rpu, IO Pull-up resistance, Digital IO  23. VIO_SEL = GND 6 17 72 kΩ
Rpu, IO Pull-up resistance, Digital IO 23 . VIO_SEL = open 8 18 40 kΩ
Rpd, IO Pull-down resistance, Digital IO 21 80 180 kΩ
Rpu, SAFEBOOT_N Pull-up resistance, SAFEBOOT_N  24 6 17 72 kΩ
Rpu, RESET_N Pull-up resistance, RESET_N 7 10 13 kΩ
24 The SAFEBOOT_N pin has an additional 1 kΩ series resistor.
4 Electrical speciﬁcations Page 12 of 24
~~~~

### Count supplement page 13

~~~~text
(Continuous mode) 2.1 2.2 2.3 2.3 2.2 2.3 mA IV_IO 25
(Continuous mode) 2.1 2.1 2.2 2.2 2.1 2.2 mA IV_IO 25
IV_BCKP  29 Total current in hardware backup mode V_BCKP = 3.3 V, V_IO = VCC = 0 V 28 µA
IV_IO V_IO current in software standby mode V_IO = 3.3 V 46 µA
IVCC VCC current in software standby mode VCC = 3.3 V 120 nA
29 IV_BCKP current in normal operation (V_BCKP = 3.3 V, V_IO = VCC = 3.3V) is ~3 µA.
4 Electrical speciﬁcations Page 13 of 24
~~~~

### Count supplement page 14

~~~~text
5 Communication interfaces
The receiver supports communication over the UART and I2C interfaces.
Ru Baud rate 9600 921600 bit/s
can be operated only in the peripheral mode with a maximum clock frequency of 400 kHz30.
5 Communication interfaces Page 14 of 24
~~~~

### Count supplement page 15

~~~~text
fSCL SCL clock frequency 0 400 kHz
tHD;STA Hold time (repeated) START condition 0.6 - µs
tLOW Low period of the SCL clock 1.3 - µs
tHIGH High period of the SCL clock 0.6 - µs
tSU;STA Setup time for a repeated START condition 0.6 - µs
tHD;DAT Data hold time 0 31 - 32 µs
tSU;DAT Data setup time 100 ns
tr Rise time of both SDA and SCL signals - 300 (for C = 400pF) ns
tf Fall time of both SDA and SCL signals - 300 (for C = 400pF) ns
tSU;STO Setup time for STOP condition 0.6 - µs
tBUF Bus-free time between a STOP and START
tVD;DAT Data valid time - 0.9 32 µs
tVD;ACK Data valid acknowledge time - 0.9 32 µs
VnL Noise margin at the low level 0.1 V_IO - V
32 The maximum tHD;DAT must be less than the maximum tVD;DAT or tVD;ACK with a maximum of 0.9 µs by a transition time.
5 Communication interfaces Page 15 of 24
~~~~

### Count supplement page 16

~~~~text
5 Communication interfaces Page 16 of 24
~~~~

### Count supplement page 17

~~~~text
6 Mechanical speciﬁcations Page 17 of 24
~~~~

### Count supplement page 18

~~~~text
7 Qualiﬁcations and approvals Page 18 of 24
~~~~

### Count supplement page 19

~~~~text
8 Product handling Page 19 of 24
~~~~

### Count supplement page 20

~~~~text
Table 24 describes the three diﬀerent product identiﬁers used in the MAX-M10S module product
Page 20 of 24
~~~~
