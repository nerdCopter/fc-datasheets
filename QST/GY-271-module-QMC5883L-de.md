![Image](GY-271-module-QMC5883L-de_artifacts/image_000000_ebf993a737deac8a51ac4da8a745714d10cf7be8af129575d1bef6cada557964.png)

![Image](GY-271-module-QMC5883L-de_artifacts/image_000001_2518376270cc897ba4e8d0eb2c9acc18dbce68d63e99659724dbbb24a04e8d2a.png)

![Image](GY-271-module-QMC5883L-de_artifacts/image_000002_231a94d33fd82a91933e8732c45f74f6e46fcd4afbba153d82a203e4219782b0.png)

## Contents:

1. Overview
2. Features
3. Benefit
4. Internal Schematic Diagram
5. Specifications and I/O Characteristics
6. Package Pin Configurations
7. External Connection
8. Basic Device Operation
9. Modes Of Operation
10. Application Examples
11. I²C Communication Protocol
12. Registers
13. Caution

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000003_f6b12fef50f3ec6999690f42d0218647d861038151bf0d1883ac1e66b8792a0a.png)

## 1. Overview

The QMC5883L is a multi-chip three-axis magnetic sensor. This surface -mount, small sized chip has integrated magnetic sensors with signal condition ASIC, targeted for high precision applications such as compassing, navigation and gaming in drone, robot, mobile and personal hand-held devices. The QMC5883L is based on high resolution, magneto-resistive technology licensed from Honeywell AMR technology. Along with custom-designed 16-bit ADC ASIC, it offers the advantages of low noise, high accuracy, low power consumption, offset cancellation and temperature compensation. QMC5883L enables 1° to 2° compass heading accuracy. The I²C serial bus allows for easy interface.

The QMC5883L is in a 3 mm x 3 mm x 0.9 mm surface mount 16-pin land grid array (LGA) package.

## 2. Features

- 3-Axis Magneto-Resistive Sensors in a 3 mm x 3 mm x0.9 mm Land Grid Array Package (LGA), guaranteed to operate over an extended temperature range of -40 °C to +85 °C
- 16 Bit ADC With Low Noise AMR Sensors Achieves 5 Milli-Gauss Field Resolution
- Wide Magnetic Field Range (±8 Gauss)
- Temperature Compensated Data Output and Temperature Output
- I²C Interface with Standard and Fast Modes
- Wide Range Operation Voltage (2.16V To 3.6V) and Low Power Consumption (75µA)
- Lead Free Package Construction
- Software And Algorithm Support Available

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000004_5c0a0de22397fcf004314a90287a8b6be6db7ed647acccb7216fa1abea94bd5c.png)

## 3. Benefit

- Small Size for Highly Integrated Products. Signals Have Been Digitized And Calibrated
- Enables 1° To 2° Degree Compass Heading Accuracy , Allows for Navigation and LBS Applications
- Maximizes Sensor's Full Dynamic Range and Resolution
- Automatically Maintains Sensor's Sensitivity Under Wide Operating Temperature Range
- High-Speed Interfaces for Fast Data Communications. Maximum 200Hz Data Output Rate
- Compatible with Battery Powered Applications
- RoHS Compliance
- Compassing Heading, Hard Iron, Soft Iron, and Auto Calibration Libraries Available

## 4. Internal Schematic Diagram

## 4.1 Internal Schematic Diagram

Figure 1. Block Diagram

![Image](GY-271-module-QMC5883L-de_artifacts/image_000005_26efa3df5a98fd287ed1d2dfae6c2c5c9df9c41a9c2bab23bea52ff8c0181831.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000006_6dd73254665bebbc24ecc28a04bb386fb489add7665f9a1f2b6e4fb2b11601e6.png)

## Table 1. Block Function

| Block               | Function                                                                                 |
|---------------------|------------------------------------------------------------------------------------------|
| AMR Bridge          | 3 axis magnetic sensor                                                                   |
| MUX                 | Multiplexer for sensor channels                                                          |
| PGA                 | Programmable gain amplifier for sensor signals                                           |
| ADC                 | 16 bit Analog-to-Digital converter                                                       |
| Signal Conditioning | Digital blocks for magnetic signal calibration and compensation                          |
| I 2 C               | Interface logic data I/O                                                                 |
| NVM                 | Non-Volatile memory for calibrated parameters                                            |
| SET/RST Driver      | Internal driver to initialize magnetic sensor                                            |
| Reference           | Voltage/Current reference for internal biasing                                           |
| Clock Gen.          | Internal oscillator for internal operation                                               |
| POR                 | Power on reset                                                                           |
| Temperature Sensor  | Temperature sensor for internal sensitivity /offset compensation, and temperature output |

![Image](GY-271-module-QMC5883L-de_artifacts/image_000007_590e03e133a090b7d0b0ec522c1c24ba4637d58ed2c7434e5bbfa8e8a05daa3c.png)

## 5. Specifications and I/O Characteristics

## 5.1 Product Specifications

Table 2. Specifications (* Tested and specified at 25°C except stated otherwise.)

| Parameter                         | Conditions                                       | Conditions                                       | Min   | Typ     | Max   | Unit         |
|-----------------------------------|--------------------------------------------------|--------------------------------------------------|-------|---------|-------|--------------|
| Supply Voltage                    | VDD                                              | VDD                                              | 2.16  |         | 3.6   | V            |
| I/O Voltage                       | VDDIO                                            | VDDIO                                            | 1.65  |         | 3.6   | V            |
| Standby Current                   | Total Current on VDD and VDDIO                   | Total Current on VDD and VDDIO                   |       | 3       |       | μA           |
|                                   | Low/Hig h Power Mode                             | ODR = 10Hz                                       |       | 75/100  |       | μA           |
| Continuous Mode Current           | Low/Hig h Power Mode                             | ODR = 50Hz                                       |       | 150/250 |       | μA           |
|                                   | Low/Hig h Power Mode                             | (OSR=6 ODR = 100Hz                               |       | 250/450 |       | μA           |
| 4 or                              | Low/Hig h Power Mode                             | 512) ODR = 200Hz                                 |       | 450/850 |       | μA           |
| Peak Current in Active State      | Peak Current on VDD and VDDIO During Measurement | Peak Current on VDD and VDDIO During Measurement |       | 2.6     |       | mA           |
| Sensor Field Range                | Full Scale                                       | Full Scale                                       | -8    |         | +8    | Gauss        |
| Dynamic Output Field Range        | Programmable with 2 options                      | Programmable with 2 options                      | ±2    |         | ±8    | Gauss        |
| Sensitivity [1]                   | Field Range = ±2G                                | Field Range = ±2G                                |       | 12000   |       | LSB/G        |
|                                   | Field Range = ±8G                                | Field Range = ±8G                                |       | 3000    |       | LSB/G        |
| Linearity (Best fit linear curve) | Field Range = ±2G                                | Field Range = ±2G                                |       | 0.1     |       | %FS          |
| Hysteresis                        | All Ranges                                       | All Ranges                                       |       | 0.3     |       | %FS          |
| Cross Axis Sensitivity            | Cross field = 1 Gauss, Happlied = ±2 Gauss       | Cross field = 1 Gauss, Happlied = ±2 Gauss       |       | 0.1     |       | %/G          |
| Offset                            |                                                  |                                                  |       | ±10     |       | mG           |
| Sensitivity Tempco                | Ta = -40℃~85℃                                    | Ta = -40℃~85℃                                    |       | ±0.05   |       | %/℃          |
| Temperature Sensor Sensitivity    | Ta = -40℃~85℃                                    | Ta = -40℃~85℃                                    |       | 100     |       | LSB/℃        |
| Digital Resolution                | Change with Gain                                 | Change with Gain                                 | 0.1   |         | 1.0   | mGauss       |
| Field Resolution                  | Standard deviation 100 Data, FS ±2G              | Standard deviation 100 Data, FS ±2G              |       | 5       |       | mGauss       |
| Output Data Rate                  | Programmable. 10Hz/50Hz/100Hz/200Hz              | Programmable. 10Hz/50Hz/100Hz/200Hz              | 10    |         | 200   | Samples /sec |
| X-Y-Z Orthogonality               | Sensitivity Directions                           | Sensitivity Directions                           |       | 90±1    |       | degree       |
| Operating Temperature             |                                                  |                                                  | -40   |         | 85    | ℃            |
| ESD                               | HB Model                                         | HB Model                                         | 2000  |         |       | V            |
|                                   | Machine Model                                    | Machine Model                                    | 200   |         |       |              |

Note [1]: Sensitivity is calibrated at zero field, it is slightly decreased at high fields.

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000008_23e5819e1e2996188e698a193da63182a4279d41e84d0cd8caed3835563d9b82.png)

## 5.2 Absolute Maximum Ratings

Table 3. Absolute Maximum Ratings (Tested at 25°C except stated otherwise.)

| Parameter                                  | MIN.                           | MAX.                           | Units                          |
|--------------------------------------------|--------------------------------|--------------------------------|--------------------------------|
| VDDIO                                      | -0.3                           | 5.4                            | V                              |
| VDD                                        | -0.3                           | 5.4                            | V                              |
| Storage Temperature                        | -40                            | 125                            | ℃                              |
| Exposed to Magnetic Field (all directions) |                                | 50000                          | Gauss                          |
| Reflow Classification                      | MSL 3, 260 °C Peak Temperature | MSL 3, 260 °C Peak Temperature | MSL 3, 260 °C Peak Temperature |

## 5.3 I/O Characteristics

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

Table 4. I/O Characteristics

| Parameter                  | Symbol   | Pin      | Condition                                            | Min.       | TYP.   | Max.       | Unit   |
|----------------------------|----------|----------|------------------------------------------------------|------------|--------|------------|--------|
| Voltage Input High Level 1 | VIH1     | SDA, SCL |                                                      | 0.7*VD DIO |        | VDDIO+ 0.3 | V      |
| Voltage Input Low Level 1  | VIL1     | SDA, SCL |                                                      | -0.3       |        | 0.3*VD DIO | V      |
| Voltage Output High Level  | VOH      | INT      | Output Current ≥-100uA                               | 0.8*VD DIO |        |            | V      |
| Voltage Output Low Level   | VOL      | INT, SDA | Output Current ≤100uA(INT) Output Current ≤1mA (SDA) |            |        | 0.2*VD DIO | V      |

![Image](GY-271-module-QMC5883L-de_artifacts/image_000009_c5ab4c702e5aa2f859dd15980846351477c1ba56b060a827f7f5df1b12dcb2e3.png)

## 6. Package Pin Configurations

## 6.1 Package 3-D View

Arrow indicates direction of magnetic field that generates a positive output reading in normal measurement configuration.

Figure 2. Package 3-D View

![Image](GY-271-module-QMC5883L-de_artifacts/image_000010_d2305afca1b086445669ec8915895eee5e3927100f7baca91e0632d9d144c7c3.png)

Table 5. Pin Configurations

|   PIN No. | PIN NAME   | Function                                                                             |
|-----------|------------|--------------------------------------------------------------------------------------|
|         1 | SCL        | Serial Clock - I2C Master/Slave Clock                                                |
|         2 | VDD        | Power Supply (2.16V to 3.6V)                                                         |
|         3 | NC         | Not to be Connected                                                                  |
|         4 | S1         | Tie to VDDIO                                                                         |
|         5 | NC         | Not to be Connected                                                                  |
|         6 | NC         | Not to be Connected                                                                  |
|         7 | NC         | Not to be Connected                                                                  |
|         8 | SETP       | Set/Reset Strap Positive - S/R Capacitor (C2) Connection                             |
|         9 | GND        | Supply Ground                                                                        |
|        10 | C1         | Reservoir Capacitor (C1) Connection                                                  |
|        11 | GND        | Supply Ground                                                                        |
|        12 | SETC       | S/R Capacitor (C2) Connection - Driver Side                                          |
|        13 | VDDIO      | IO Power Supply (1.71V to VDD)                                                       |
|        14 | NC         | Not to be Connected                                                                  |
|        15 | DRDY       | Data Ready, Interrupt Pin. Default low. Data ready high until data register is read. |
|        16 | SDA        | Serial Data - I2C Master/Slave Data                                                  |

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000011_cf577cd56ef40c4b08c22d8e7bdc507b2070e6f111765e1b9b86af3b1b1781f1.png)

Top View ( looking through )

![Image](GY-271-module-QMC5883L-de_artifacts/image_000012_650a9107eec15a47994e98206dc7ccd9484961a0e1f4073c1e32afc15e1f28bd.png)

## 6.2 Package Outlines

6.2.1 Package Type

LGA (Land Grid Array)

## 6.2.2 Package Size:

3mm (Length)* 3mm (Width)* 0.9mm (Height)

Figure 3. Package Size

![Image](GY-271-module-QMC5883L-de_artifacts/image_000013_c09b5d26cd7146ebf5f34f6f5accbfe791c85e1e6fa0f6f32df7fcb1dd2dec7e.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000014_61f492bcc8d6aad76212a80df3f3a2574df4d8baf0be06fb36a0dbda1b4c0c45.png)

## 6.2.3 Marking

## Tracking code:

Text1: D Fixed code, X System generated for Customer type 9th bit Text2: System generated for front 2 of Customer Batch number

Figure 4. Chip Marking

![Image](GY-271-module-QMC5883L-de_artifacts/image_000015_820cb07651882193b0a24135da79b7d6c14a689d96aadbde2c63f5b9de0d5704.png)

## 7. External Connection

## 7.1 Dual Supply Connection

Figure 5. Dual Supply Connection

![Image](GY-271-module-QMC5883L-de_artifacts/image_000016_78cf09cfb1a23ee7ac21590a08a5522490e889e992e174b1e10d98434879c217.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000017_f3418feef7a7eeed24426398ec53193ba4f2d5330b300ab1ec7d2dc766de45a1.png)

## 7.2 Single Supply connection

Figure 6. Single Supply Connection

![Image](GY-271-module-QMC5883L-de_artifacts/image_000018_e048af36a4bb24554cc3978ff51ff5520e0c0e3fcbc5336ce55572191524fba8.png)

## 7.3 Mounting Considerations

The following is the recommend printed circuit board (PCB) footprint for the QMC5883L. Due to the fine pitch of the pads, the footprint should be properly centered in the PCB.

Figure 7. QMC5883L PCB footprint

![Image](GY-271-module-QMC5883L-de_artifacts/image_000019_e6aeda0b9d25f5c002eab87b885ee81f1f9c852fb6f3f13d20691db4d08a2e7c.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000020_3bb10d4a03eb8ccabe056dd9ab461e1e0165f49d54b76f49f87dd323df3cd010.png)

## 7.4 Layout Considerations

Besides keeping all components that may contain ferrous materials (nickel, etc.) away from the sensor on both sides of the PCB, it is also recommended that there is no conducting copper line under/near the sensor in any of the PCB layers.

## 7.4.1 Solder Paste

A 4 mil stencil and 100% paste coverage is recommended for the electrical contact pads.

## 7.4.2 Refl ow Assembly

This device is classified as MSL 3 with 2600C peak reflow temperature. As specified by JEDEC, parts with an MSL 3 rating require baking prior to soldering, if the part is not kept in a continuously dry (&lt; 10% RH) environment before assembly. Reference IPC/JEDEC standard J-STD-033 for additional information.

No special reflow profile is required for QMC5883L, which is compatible with lead eutectic and lead-free solder paste reflow profiles. QST recommends adopting solder paste manufacturer's guidelines. Hand soldering is not recommended.

## 7.4.3 External Capacitors

The external capacitors C1 should be ceramic type with low ESR characteristics. The exact ESR value is not critical, but values less than 200 milli-ohms are recommended. Reservoir capacitor C1 is nominally 4.7 µF in capacitance. Low ESR characteristics may not be in many small SMT ceramic capacitors (0402), so be prepared to up-size the capacitors to gain low ESR characteristics.

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000021_b7c2cd1f9c43325f12ed3e3821a0600eafdc1f4bbe4399c698f94b1e1640b347.png)

## 8. Basic Device Operation

## 8.1 Anisotropic Magneto-Resistive Sensors

The QMC5883L magneto-resistive sensor circuit consists of tri-axial sensors and application specific support circuits to measure magnetic fields. With a DC power supply is applied to the sensor two terminals, the sensor converts any incident magnetic field in the sensitive axis directions to a differential voltage output. The ASIC then amplifies and processes the signal to have a digital output.

The device has an offset cancellation function to eliminate sensor and ASIC offsets. It also applies a self-aligned magnetic field to restore magnetic state before each measurement to ensure high accuracy. Because of these features, the QMC5883L doesn't need to calibrate every time in most of application situations. It may need to be calibrated once in a new system or a system changes a new battery.

## 8.2 Power Management

There are two power supply pins to the device. VDD provides power for all the internal analog and digital functional blocks. VDDIO provides power for digital I/O and logic. It is possible to work with VDDIO equal to VDD, the single supply mode, or with VDDIO lower than VDD, the dual supply mode.

The device should turn-on both power pins in order to operate properly. When the device is powered on, all registers are reset by POR, then the device transits to the standby mode and waits for further commends.

Table 6 provides references for four power states. Transitions between power state 2 and power state 3 are prohibited, due to leakage current concerns.

Table 6: Power States

|   Power State | VDD        | VDDIO      | Power State description                                                |
|---------------|------------|------------|------------------------------------------------------------------------|
|             1 | 0V         | 0V         | Device Off, No Power Consumption                                       |
|             2 | 0V         | 1.65v~3.6v | Device Off, Unpredictable Leakage Current on VDD due to Floating Node. |
|             3 | 2.16v~3.6v | 0          | Device Off, Same Current as Standby Mode                               |
|             4 | 2.16v~3.6v | 1.65v~3.6v | Device On, Normal Operation Mode, Enters Standby Mode after POR        |

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000022_7a400046cb0cf08862aa3dbba497952b9bb627b48a261824a8572132452b5d65.png)

## 8. Basic Device Operation

## 8.3 Power On/Off Time

After the device is powered on, some time periods are required for the device fully functional. The external power supply requires a time period for voltage to ramp up (PSUP), it is typically 50 milli-second. However it isn't controlled by the device.

The Power -On -Reset time period (PORT) includes time to reset all the logics, load values in NVM to proper registers, enter the standby mode and get ready for analogy measurements.

The p ower on/off time related to the device is in Table 7.

Table 7. Time Required for Power On/Off

| Parameter           | Symbol   | Condition                                                                                                |   Min. | Typ.   |   Max. | Unit   |
|---------------------|----------|----------------------------------------------------------------------------------------------------------|--------|--------|--------|--------|
| POR Completion Time | PORT     | Time Period After VDD and VDDIO at Operating Voltage to Ready for I 2 C Commend and Analogy Measurement. |        |        |    350 | uS     |
| Power off Voltage   | SDV      | Voltage that Device Considers to be Power Down.                                                          |        |        |    0.2 | V      |
| Power on Interval   | PINT     | Time Period Required for Voltage Lower Than SDV to Enable Next POR                                       |    100 |        |        | uS     |

Figure 8. Power On/Off Timing

![Image](GY-271-module-QMC5883L-de_artifacts/image_000023_38f0b3a8835ae565bc8bd3b035bab8d73d4fce97f08b3423caedbc7551a2026c.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000024_16f0c545ebaa5e7b720c346d1cf5aa8a7b99363cf0e6a02a07c3bb40448ceea6.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

## 8.4 Communication Bus Interface I²C and Its Addresses

This device will be connected to a serial interface bus as a slave device under the control of a master device, such as the processor. Control of this device is carried out via I²C. This device is compliant with I²C -Bus Specification, document number: 9398 393 40011. As an I²C compatible device, this device has a 7-bit serial address and supports I²C protocols. This device supports standard and fast speed modes, 100kHz and 400kHz, respectively. External pull-up resistors are required to support all these modes. The default I²C address is 0D: 0001101

If other I²C address options are required, please contact factory.

## 8.5 Internal Clock

The device has an internal clock for internal digital logic functions and timing management. This clock is not available to external usage.

## 8.6 Temperature Compensation

Temperature compensation of the measured magnetic data is enabled by default at the factory. Temperature measured by the built-in temperature sensor will be used to compensate the magnetic sensor's sensitivity changes due to temperatures. The compensated magnetic sensor data is placed in the Output Data Registers automatically.

## 8.7 Temperature Output

QMC5883L has a built-in temperature sensor, it can provide temperature reading for other applications. The output is placed in Temperature Output Registers (07H and 08H). The t emperature is calibrated for its sensitivity.

![Image](GY-271-module-QMC5883L-de_artifacts/image_000025_02b906b4eba763313715e6ee74318288d353d117c15a43e0d0b15a25cd4932ef.png)

## 9. Modes Of Operation

## 9.1 Modes Transition

The device has two different operational modes, controlled by register (09H), mode bits. The main purpose of these modes is for power management. The modes can be transited from one to the other, as shown below, through I2C commends of changing mode bits. The default mode is Standby.

Figure 9. Modes Transition

![Image](GY-271-module-QMC5883L-de_artifacts/image_000026_e7befd927f1a86733c1a990f69a059c761752c56080cfaec6cdad0081abed787.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000027_731292dc53073477228dedc954939a50119d480645caf1147a5cd7a364f6996b.png)

## 9.2 Description of Modes

## 9.2.1 Continuous-Measurement Mode

During the continuous-measurement mode (mode bits= 01), the magnetic sensor continuously makes measurements and places measured data in data output registers.

The field range (or sensitivity) and data output rate registers are also located in the control register (09H), they should be set up properly for your applications in the continuous-measurement mode.

For example, if the application requires output date rate 50Hz, the ODR bit in control register (09H) should be 01. If the field range is +/-8 Gauss, the RNG =01.

The over sample rate is optional for you to use. The default is OSR=00, if your application has enough resolution and need low power consumption, you may reduce OSR to a lower number, such as OSR=10 (128) or OSR =11 (64).

In the continuous-measurement mode, the magnetic sensor data are automatically compensated for offset and temperature effects. The gains are calibrated in the factory.

## 9.2.1.1 Normal Read Sequence

Complete magnetometer data read-out can be done as follow steps.

- Check DRDY pin or by polling DRDY bit in Register 06H
- Read DRDY bit in Register 06H (if polling, it's unnecessary) DRDY: Data ready ("1") or Not ("0").

DOR: Any data has been missed ("1") or not ("0")

- Read measured data, if any of the six data register is accessed, DRDY and DOR turn to "0".
- Data protection, if any of the six data register is accessed, data protection starts. During Data protection period, data register cannot be updated until the last bits 05H (ZOUT [15:8]) have been read.

Figure 10. Normal Read Sequence

![Image](GY-271-module-QMC5883L-de_artifacts/image_000028_8ba6a8cf28079922ade45c0ff461b1d487d0101a210e169c3eec3ba6c2ef7ceb.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000029_573b47330d515ae72ee8a2f4010c83e0ad2d9353c600a9b14f4a5e247cc80dc4.png)

## 9.2.1.2 Data Read Sequence Occurs at Measurement

During measurement, it's possible to read data register which keep the previous measured data. Therefore, no interrupt (DRDY bit) will be set if data reading occurs at the middle of measurement.

Figure 11 Data Read Sequence at Measurement

![Image](GY-271-module-QMC5883L-de_artifacts/image_000030_e389b7767162821a08f026ccedc497c55d3b08b184e25997bc50ef9b125826ba.png)

## 9.2.1.3 Data Not Read

If Nth data is skipped, the current data will be flushed by next coming data. In this case, interrupt (DRDY bit) keeps high until data is read. DOR bit is set to "1" which indicates a set of measurement data has been lost. DOR bit turns to "0" once 06H is accessed in next data read operation

Figure 12. Sequence When Data Not Read

![Image](GY-271-module-QMC5883L-de_artifacts/image_000031_a1c3c82be1a76e1c50374e87d35136fcf482b6f79f06b2450442b7f9edb8ba4b.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000032_85c874d6ac00ac123b826f200801ea9925d3fcdaa2e90390dd2c552bcf4b861b.png)

## 9.2.1.4 Data Locks Until Next Measurement Ends

Data lock is activated once any of the data register is accessed. If 05H (data unlock) is not accessed until next measurements ends, current data blocks next data to update data register. In this case, DOR bit is also set to "1" until 06H is accessed in next data read.

Figure 13. Sequence When Data Locks

![Image](GY-271-module-QMC5883L-de_artifacts/image_000033_69ebd50c2cf4fc53d357afeb433720afbfb16ac16e9727adeda124293c4ff036.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

## 9.2.1.5 Interrupt

An interrupt is generated on DRDY pin each time that magnetic field is measured. The interrupt can be disabled by set 0AH[0] = 1.

## 9.2.2 Standby Mode

Standby mode is the default state of QMC5883L upon POR and soft reset, only few function blocks are activated in this mode, which keeps power consumption as low as possible. In this state, register values are hold on by an ultra-low power LDO, I²C interface can be woken up by reading or writing any registers. There is no magnetometer measurement in the Standby mode. Internal clocking is also halted.

![Image](GY-271-module-QMC5883L-de_artifacts/image_000034_67b61e543303c525ae8e963c3e4267d99b71bc97505758975aa24e05c13bb9f3.png)

## 10. Application Examples

## 10.1 Continuous Mode Setup Example

- Write Register 0BH by 0x01 (Define Set/Reset period)
- Write Register 09H by 0x1D (Define OSR = 512, Full Scale Range = 8 Gauss, ODR = 200Hz, set continuous measurement mode)

## 10.2 Measurement Example

- Check status register 06H[0] ,"1" means ready.
- Read data register 00H ~ 05H.

10.3 Standby Example

- Write Register 09H by 0x00

10.4 Soft Reset Example

- Write Register 0AH by 0x80

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000035_069cc810195d19308884ed97f204cdcf6785fa267618812d7bfecf65f01fc611.png)

## 11. I²C Communicatin Protocol

## 11.1 I²C Timings

Below table and graph describe the I²C communication protocol times

Table 9. I2C Timings

| Parameter             | Symbol   | Condition   |   Min. | Typ.   |   Max. | Unit   |
|-----------------------|----------|-------------|--------|--------|--------|--------|
| SCL Clock             |          |             |      0 |        |    400 | kHz    |
| SCL Low Period        |          |             |      1 |        |        | μS     |
| SCL High Period       |          |             |      1 |        |        | μS     |
| SDA Setup Time        |          |             |    0.1 |        |        | μS     |
| SDA Hold Time         |          |             |      0 |        |    0.9 | μS     |
| Start Hold Time       |          |             |    0.6 |        |        | μS     |
| Start Setup Time      |          |             |    0.6 |        |        | μS     |
| Stop Setup Time       |          |             |    0.6 |        |        | μS     |
| New Transmission Time |          |             |    1.3 |        |        | μS     |
| Rise Time             |          |             |        |        |        | μS     |
| Fall Time             |          |             |        |        |        | μS     |

Figure 14. I2C Timing Diagram

![Image](GY-271-module-QMC5883L-de_artifacts/image_000036_02098ad80a11468ac309deb6a99337da02759a0ce60804733ce78d8a5b41a2a5.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

## 11.2 I²C R/W Operation

## 11.2.1 Abbreviation

Table 10. Abbreviation

| SACK   | Acknowledged by slave      |
|--------|----------------------------|
| MACK   | Acknowledged by master     |
| NACK   | Not acknowledged by master |
| RW     | Read/Write                 |

![Image](GY-271-module-QMC5883L-de_artifacts/image_000037_4f13f8e40164a9c5df92f44837c795cfc95fdb52001073c3d6397dd3ecfab990.png)

## 11.2.2 Start/Stop/Ack

START: Data transmission begins with a high to transition on SDA while SCL is held high.

Once I²C transmission starts, the bus is considered busy.

STOP: STOP condition is a low to high transition on SDA line while SCL is held high.

ACK: Each byte of data transferred must be acknowledged. The transmitter must release the SDA line during the acknowledge pulse while the receiver mush then pull the SDA line low so that it remains stable low during the high period of the acknowledge clock cycle.

NACK: If the receiver doesn't pull down the SDA line during the high period of the acknowledge clock cycle, it's recognized as NACK by the transmitter.

## 11.2.3 I²C Write

I2C write se quence begins with start condition generated by master followed by 7 bits slave address and a write bit (R/W=0). The slave sends an acknowledge bit (ACK=0) and releases the bus. The master sends the one byte register address. The slave again acknowledges the transmission and waits for 8 bits data which shall be written to the specified register address. After the slave acknowledges the data byte, the master generates a stop signal and terminates the writing protocol.

## Table 11. I²C Write

| START   | Slave Address - 0   | Slave Address - 0   | Slave Address - 0   | Slave Address - 1   | Slave Address - 1 0   | Slave Address - 1   | R W   | 0   | Register Address (0x09) - SACK   | Register Address (0x09) - 0 0   | Register Address (0x09) - 0   | Register Address (0x09) - 0 1   | Register Address (0x09) - 0 0   | Register Address (0x09) - 1   | SACK   | Data (0x01) - 0 0   | Data (0x01) - 0   | Data (0x01) - 0   | Data (0x01) - 0   | Data (0x01) - 0   | Data (0x01) - STOP 0 1   | SACK   |
|---------|---------------------|---------------------|---------------------|---------------------|-----------------------|---------------------|-------|-----|----------------------------------|---------------------------------|-------------------------------|---------------------------------|---------------------------------|-------------------------------|--------|---------------------|-------------------|-------------------|-------------------|-------------------|--------------------------|--------|

## 11.2.4 I²C Read

I2C write se quence consists of a one-byte I²C write phase followed by the I²C read phase. A start

condition must be generated between two phase. The I²C write phase addresses the slave and sends the register address to be read. After slave acknowledges the transmission, the master generates again a start condition and sends the slave address together with a read bit (R/W=1). Then master releases the bus and waits for the data bytes to be read out from slave. After each data byte the master has to generate an acknowledge bit (ACK = 0) to enable further data transfer. A NACK from the master stops the data being transferred from the slave. The slave releases the bus so th at the master can generate a STOP condition and terminate the transmis-

sion.

The register address is automatically incremented and more than one byte can be sequentially read out. Once a new data read transmission starts, the start address will be set to the register address specified in the current I²C write command.

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000038_d122ee1b1228506745a1e3e6ddcf021eecaaf5cd1778ae971e08e136dcd6ea85.png)

## Table 12. I²C Read

![Image](GY-271-module-QMC5883L-de_artifacts/image_000039_700181d8505741527d6c1b5fa336f0f1565109df38fd7c05f3e4a3fdcb2f8850.png)

## 11.2.5 I²C Pointer Roll-over

QMC5883L has an embedded I²C pointer roll-over function which can improve the data transmission efficiency. The I²C data pointer will automatically roll between 00H ~ 06H if I²C read begins at any position among 00H~06H. This function is enabled by set 0AH[6] = 01H.

## 12. Registers

## 12.1 Register Map

The table below provides a list of the 8-bit registers embedded in the device and their respective function and addresses

## Table 13. Register Map

| Addr.   | 7                                     | 6                                     | 5                                     | 4                                     | 3                                     | 2                                     | 1                                     | 0                                     | Access                   |
|---------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|--------------------------|
| 00H     | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Read only                |
| 01H     | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Read only                |
| 02H     | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Read only                |
| 03H     | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Read only                |
| 04H     | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Read only                |
| 05H     | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Read only                |
| 06H     |                                       |                                       |                                       |                                       |                                       | DOR                                   | OVL                                   | DRDY                                  | Read only                |
| 07H     | TOUT[7:0]                             | TOUT[7:0]                             | TOUT[7:0]                             | TOUT[7:0]                             | TOUT[7:0]                             | TOUT[7:0]                             | TOUT[7:0]                             | TOUT[7:0]                             | Read only                |
| 08H     | TOUT[15:8]                            | TOUT[15:8]                            | TOUT[15:8]                            | TOUT[15:8]                            | TOUT[15:8]                            | TOUT[15:8]                            | TOUT[15:8]                            | TOUT[15:8]                            | Read only                |
| 09H     | OSR[1:0]                              | OSR[1:0]                              | RNG[1:0]                              |                                       | ODR[1:0]                              |                                       | MODE[1:0]                             | MODE[1:0]                             | Read/Write               |
| 0AH     | SOFT_ RST                             | ROL_P NT                              |                                       |                                       |                                       |                                       |                                       | INT_E NB                              | R/W, Read only on blanks |
| 0BH     | SET/RESET Period FBR [7:0]            | SET/RESET Period FBR [7:0]            | SET/RESET Period FBR [7:0]            | SET/RESET Period FBR [7:0]            | SET/RESET Period FBR [7:0]            | SET/RESET Period FBR [7:0]            | SET/RESET Period FBR [7:0]            | SET/RESET Period FBR [7:0]            | Read/Write               |
| 0CH     | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Read only                |
| 0DH     | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Reserved                              | Read only                |

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000040_0dc60c14ab04f73c585ae6e9b019644e0b7d23e37781c09f38f88fd9ae5b6a91.png)

## 12.2 Register Definition

## 12.2.1 Output Data Register

Registers 00H ~ 05H store the measurement data from each axis magnetic sensor in continuous-measurement. In the continuous measurement mode, the output data is refreshed periodically based on the data update rate ODR setup in control registers 1. The data stays the same, regardless of reading status through I²C, until new data replaces them. Each axis has 16 bit data width in 2's complement, i.e., MSB of 01H/03H/05H indicates the sign of each axis. The output data of each channel saturates at -32768 and 32767.

Table 14. Output Data Register

| Addr.   | 7                          | 6                          | 5                          | 4          | 3          | 2          | 1 0        |
|---------|----------------------------|----------------------------|----------------------------|------------|------------|------------|------------|
| 00H     | Data Output X LSB Register | Data Output X LSB Register | Data Output X LSB Register | XOUT[7:0]  | XOUT[7:0]  | XOUT[7:0]  | XOUT[7:0]  |
| 01H     | Data Output X MSB Register | Data Output X MSB Register | Data Output X MSB Register | XOUT[15:8] | XOUT[15:8] | XOUT[15:8] | XOUT[15:8] |
| 02H     | Data Output Y LSB Register | Data Output Y LSB Register | Data Output Y LSB Register | YOUT[7:0]  | YOUT[7:0]  | YOUT[7:0]  | YOUT[7:0]  |
| 03H     | Data Output Y MSB Register | Data Output Y MSB Register | Data Output Y MSB Register | YOUT[15:8] | YOUT[15:8] | YOUT[15:8] | YOUT[15:8] |
| 04H     | Data Output Z LSB Register | Data Output Z LSB Register | Data Output Z LSB Register | ZOUT[7:0]  | ZOUT[7:0]  | ZOUT[7:0]  | ZOUT[7:0]  |
| 05H     | Data Output Z MSB Register | Data Output Z MSB Register | Data Output Z MSB Register | ZOUT[15:8] | ZOUT[15:8] | ZOUT[15:8] | ZOUT[15:8] |

## 12.2.2 Status Register

There are two status registers located in address 06H and 0CH. Register 06H has three bits indicating for status flags, the rest are reserved for factory use. The status registers are read only bits.

## Table 15. Status Register 1

| Addr.   | 7   | 6   | 5   | 4   | 3   | 2   | 1   | 0    |
|---------|-----|-----|-----|-----|-----|-----|-----|------|
| 06H     |     |     |     |     |     | DOR | OVL | DRDY |

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000041_c1a1e6566264c1f9aa8e0b6ac2bf550cf4c58f909950c074c0b57f52eb771ef8.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

Data Ready Register (DRDY), it is set when all three axis data is ready, and loaded to the output data registers in the continuous measurement mode. It is reset to "0" by reading any data register (00H~05H) through I²C commends

DRDY: "0": no new data, "1": new data is ready

Overflow flag (OVL) is set to "1" if any data of three axis magnetic sensor channels is out of range. The output data of each axis saturates at -32768 and 32767, if any of the axis exceeds this range, OVL flag is set to "1". This flag is reset to "0" if next measurement goes back to the range of (-32768, 32767), otherwise, it keeps as "1".

OVL: "0": normal, "1": data overflow

Data Skip (DOR) bit is set to "1" if all the channels of output data registers are skipped in reading in the continuous-measurement mode. It is reset to "0" by reading any data register (00H~05H) through I²C.

DOR: "0": normal, "1": data skipped for reading

## 12.2.3 Temperature Data Registers

Registers 07H-08H store temperature sensor output data. 16 bits temperature sensor output is in 2's complement. Temperature sensor gain is factory-calibrated, but its offset has not been compensated, only relative temperature value is accurate. The temperature coefficient is about 100 LSB/°C

Table 17. Temperature Sensor Output

| Addr.   | 7          | 6          | 5   | 4   | 3   | 2   | 1   | 0   |
|---------|------------|------------|-----|-----|-----|-----|-----|-----|
| 07H     | TOUT[7:0]  | TOUT[7:0]  |     |     |     |     |     |     |
| 08H     | TOUT[15:8] | TOUT[15:8] |     |     |     |     |     |     |

## 12.2.4 Control Registers

Two 8-bits registers are used to control the device configurations.

Control register 1 is located in address 09H, it sets the operational modes (MODE). output data update rate (ODR), magnetic field measurement range or sensitivity of the sensors (RNG) and over sampling rate (OSR). Control register 2 is located in address 0AH. It controls Interrupt Pin enabling (INT\_ENB), Point roll over function enabling (POL\_PNT) and soft reset (SOFT\_RST).

![Image](GY-271-module-QMC5883L-de_artifacts/image_000042_5a56458de68864772a0aff895e6d96d592be46c4659f5f9938351d2fdd735020.png)

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

Two bits of MODE registers can transfer mode of operations in the device, the two modes are Standby, and

Continuous measurements. The default mode after Power-on-Reset (POR) is standby. There is no any restriction in the transferring between the modes.

Output data rate is controlled by ODR registers. Four data update frequencies can be selected: 10Hz, 50Hz, 100Hz and 200Hz. For most of compassing applications, we recommend 10 Hz for low power consumption. For gaming, the high update rate such as 100Hz or 200Hz can be used. Field ranges of the magn etic sensor can be selected through the register RNG. The full scale field range is determined by the application environments. For magnetic clear environment, low field range such as +/- 2 gauss can be used. The field range goes hand in hand with the sensitivity of the magnetic sensor. The lowest field range has the highest sensitivity, therefore, higher resolution. Over sample Rate (OSR) registers are used to control bandwidth of an internal digital filter. Larger OSR value leads to smaller filter bandwidth, less in-band noise and higher power consumption. It could be used to reach a good balance between noise and power. Four over sample ratio can be

selected, 64, 128, 256 or 512.

Table 18. Control Register 1

| Addr   | 7 6               | 5 4      | 3 2        | 1         | 0         |
|--------|-------------------|----------|------------|-----------|-----------|
| 09H    | OSR[1:0]          | RNG[1:0] | ODR[1:0]   | MODE[1:0] | MODE[1:0] |
| Reg.   | Definition        | 00       | 01         | 10        | 11        |
| Mode   | Mode Control      | Standby  | Continuous | Reserve   | Reserve   |
| ODR    | Output Data Rate  | 10Hz     | 50Hz       | 100Hz     | 200Hz     |
| RNG    | Full Scale        | 2G       | 8G         | Reserve   | Reserve   |
| OSR    | Over Sample Ratio | 512      | 256        | 128       | 64        |

Interrupt enabling is controlled by register INT\_ENB in control register 2. Once the interrupt is enabled, it will flag when new data is in Data Output Registers.

INT\_ENB: "0": enable interrupt PIN, "1": disable interrupt PIN

Pointer roll-over function is controlled by ROL\_PNT register. When the point roll-over function is enabled, the I2C data pointer automatically rolls between 00H ~ 06H, if I²C read begins at any address among 00H~06H.

ROL\_PNT: "0": Normal, "1": En able pointer roll-over function

Soft Reset can be done by changing the register SOFT\_RST to set. Soft reset can be invoked at any time of any mode. For example, if soft reset occurs at the middle of continuous mode reading, QMC5883L immediately switches to standby mode due to mode register is reset to "00" in default. SOFT\_RST: "0": Normal "1": Soft reset, restore default value of all registers.

![Image](GY-271-module-QMC5883L-de_artifacts/image_000043_ccb2f329637c302d0abdface9ccbc9ae9a7f43958d638fcd537357d9ff0ee841.png)

## Table 19. Control Register 2

| Addr.   | 7         | 6        | 5   | 4   | 3   | 2   | 1   | 0       |
|---------|-----------|----------|-----|-----|-----|-----|-----|---------|
| 0AH     | SOFT_R ST | ROL_PN T |     |     |     |     |     | INT_ENB |

12.2.5 SET/RESET Period Register

SET/RESET Period is controlled by FBR [7:0], it is recommended that the register 0BH is written by 0x01.

## Table 20. SET/RESET Period Register

| Addr.   | 7                          | 6                          | 5                          | 4                          | 3                          | 2                          | 1                          | 0                          |
|---------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|
| 0BH     | SET/RESET Period FBR [7:0] | SET/RESET Period FBR [7:0] | SET/RESET Period FBR [7:0] | SET/RESET Period FBR [7:0] | SET/RESET Period FBR [7:0] | SET/RESET Period FBR [7:0] | SET/RESET Period FBR [7:0] | SET/RESET Period FBR [7:0] |

## 13. Caution

## GY-271 Kompassmodul Kompass Magnet Sensor Datenblatt

![Image](GY-271-module-QMC5883L-de_artifacts/image_000044_8045bd901d4bd592be8adc5a83253f2d5cfd7a3e3923853c25e5d7e8758757d8.png)
---

## Source notes
- Source: `QST/GY-271-module-QMC5883L-de.pdf`
- Main text: Docling standard pipeline (layout, tables); figures in `GY-271-module-QMC5883L-de_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### OCR page 1

~~~~text
Az-Delivery
Ihr Experte für Mikroelektronik!
GY-271 Kompassmodul Kompass
Magnet Sensor
Datenblatt
~~~~

### Supplement page 2

~~~~text
 Page 2.
 Page 3.
~~~~

### Supplement page 3

~~~~text
 Page 3.
~~~~

### Supplement page 4

~~~~text
 Page 4.
~~~~

### Supplement page 5

~~~~text
 Page 5.
~~~~

### Supplement page 6

~~~~text
 Page 6.
~~~~

### Supplement page 7

~~~~text
 Page 7.
~~~~

### Supplement page 8

~~~~text
 Page 8.
~~~~

### Supplement page 9

~~~~text
Page 9.
~~~~

### Supplement page 10

~~~~text
Page 10.
Page 11.
~~~~

### Supplement page 11

~~~~text
Page 11.
0.325
0.25
0.5
0.625
0.075
~~~~

### Supplement page 12

~~~~text
Page 12.
~~~~

### Supplement page 13

~~~~text
Page 13.
~~~~

### Supplement page 14

~~~~text
Page 14.
Page 15.
~~~~

### Supplement page 15

~~~~text
Page 15.
~~~~

### Supplement page 16

~~~~text
Page 16.
YES
YES
~~~~

### Supplement page 17

~~~~text
Page 16.
Page 17.
~~~~

### Supplement page 18

~~~~text
Page 18.
~~~~

### Supplement page 19

~~~~text
Page 19.
~~~~

### Supplement page 20

~~~~text
Page 20.
~~~~

### Supplement page 21

~~~~text
Page 21.
~~~~

### Supplement page 22

~~~~text
Page 22.
Page 23.
~~~~

### Supplement page 23

~~~~text
Page 23.
(0x02)
(0x07)
~~~~

### Supplement page 24

~~~~text
Page 24.
~~~~

### Supplement page 25

~~~~text
Page 25.
~~~~

### Supplement page 26

~~~~text
Page 26.
~~~~

### Supplement page 27

~~~~text
Page 27.
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 2

~~~~text
 1. Overview
2. Features
3. Benefit
4. Internal Schematic Diagram
5. Specifications and I/O Characteristics
6. Package Pin Configurations
7. External Connection
8. Basic Device Operation
9. Modes Of Operation
11. I²C Communication Protocol
12. Registers
 1. Overview
The QMC5883L is a multi-chip three-axis magnetic sensor. This surface -mount, small sized chip
has integrated magnetic sensors with signal condition ASIC, targeted for high precision applications
such as compassing, navigation and gaming in drone, robot, mobile and personal hand-held devices.
The QMC5883L is based on high resolution, magneto-resistive technology licensed from
Honeywell AMR technology. Along with custom-designed 16-bit ADC ASIC, it offers the advantages
of low noise, high accuracy, low power consumption, offset cancellation and temperature
compensation. QMC5883L enables 1° to 2° compass heading accuracy. The I²C serial bus allows for
easy interface.
The QMC5883L is in a 3 mm x 3 mm x 0.9 mm surface mount 16-pin land grid array (LGA) package.
• 3-Axis Magneto-Resistive Sensors in a 3 mm x 3 mm x0.9 mm Land Grid Array Package (LGA),
guaranteed to operate over an extended temperature range of -40 °C to +85 °C
• 16 Bit ADC With Low Noise AMR Sensors Achieves 5 Milli-Gauss Field Resolution
• Wide Magnetic Field Range (±8 Gauss)
• Temperature Compensated Data Output and Temperature Output
• I²C Interface with Standard and Fast Modes
• Wide Range Operation Voltage (2.16V To 3.6V) and Low Power Consumption (75µA)
• Lead Free Package Construction
• Software And Algorithm Support Available
~~~~

### Count supplement page 3

~~~~text
 1. Overview
The QMC5883L is a multi-chip three-axis magnetic sensor. This surface -mount, small sized chip
has integrated magnetic sensors with signal condition ASIC, targeted for high precision applications
such as compassing, navigation and gaming in drone, robot, mobile and personal hand-held devices.
The QMC5883L is based on high resolution, magneto-resistive technology licensed from
Honeywell AMR technology. Along with custom-designed 16-bit ADC ASIC, it offers the advantages
of low noise, high accuracy, low power consumption, offset cancellation and temperature
compensation. QMC5883L enables 1° to 2° compass heading accuracy. The I²C serial bus allows for
easy interface.
The QMC5883L is in a 3 mm x 3 mm x 0.9 mm surface mount 16-pin land grid array (LGA) package.
• 3-Axis Magneto-Resistive Sensors in a 3 mm x 3 mm x0.9 mm Land Grid Array Package (LGA),
guaranteed to operate over an extended temperature range of -40 °C to +85 °C
• 16 Bit ADC With Low Noise AMR Sensors Achieves 5 Milli-Gauss Field Resolution
• Wide Magnetic Field Range (±8 Gauss)
• Temperature Compensated Data Output and Temperature Output
• I²C Interface with Standard and Fast Modes
• Wide Range Operation Voltage (2.16V To 3.6V) and Low Power Consumption (75µA)
• Software And Algorithm Support Available
~~~~

### Count supplement page 4

~~~~text
• Small Size for Highly Integrated Products. Signals Have Been Digitized And Calibrated
• Enables 1° To 2° Degree Compass Heading Accuracy , Allows for Navigation and LBS Applications
• Maximizes Sensor’s Full Dynamic Range and Resolution
• Automatically Maintains Sensor’s Sensitivity Under Wide Operating Temperature Range
• High-Speed Interfaces for Fast Data Communications. Maximum 200Hz Data Output Rate
• Compatible with Battery Powered Applications
• RoHS
• Compassing Heading, Hard Iron, Soft Iron, and Auto Calibration Libraries Available
4. Internal Schematic Diagram
4.1 Internal Schematic Diagram
Figure 1.   Block Diagram
~~~~

### Count supplement page 5

~~~~text
Table 1. Block Function
Block Function
AMR Bridge 3 axis magnetic sensor
ADC 16 bit Analog-to-Digital converter
Signal Conditioning Digital blocks for magnetic signal calibration and compensation
I2C Interface logic data I/O
SET/RST Driver Internal driver to initialize magnetic sensor
Clock Gen. Internal oscillator for internal operation
POR Power on reset
Temperature Sensor Temperature sensor for internal sensitivity /offset compensation, and
temperature output
~~~~

### Count supplement page 6

~~~~text
5.1 Product Specifications
                                                                                                                                                                                                                 Table 2. Specifications (* Tested and specified at 25°C except stated otherwise.)
Note [1]: Sensitivity is calibrated at zero field, it is slightly decreased at high fields.
Supply Voltage VDD 2.16 3.6 V
I/O Voltage VDDIO 1.65 3.6 V
Standby Current Total Current on VDD and VDDIO 3 μA
Continuous Mode
Mode
4 or 512)
ODR = 10Hz 75/100 μA
ODR = 50Hz 150/250 μA
Peak Current in
Sensitivity [1] Field Range = ±2G 12000 LSB/G Field Range = ±8G 3000 LSB/G
Field Range = ±2G 0.1 %FS
Digital Resolution Change with Gain 0.1 1.0 mGauss
~~~~

### Count supplement page 7

~~~~text
Table 3. Absolute Maximum Ratings (Tested at 25°C except stated otherwise.)
Exposed to Magnetic Field (all directions) 50000 Gauss
Reflow Classification MSL 3, 260 C Peak Temperature
~~~~

### Count supplement page 8

~~~~text
6.1 Package 3-D View
Arrow indicates direction of magnetic field that generates a positive output reading in normal
Figure 2. Package 3-D View
No.
Function
1 SCL Serial Clock – I2C Master/Slave Clock
2 VDD Power Supply (2.16V to 3.6V)
3 NC Not to be Connected
4 S1 Tie to VDDIO
5 NC Not to be Connected
6 NC Not to be Connected
7 NC Not to be Connected
8 SETP Set/Reset Strap Positive – S/R Capacitor (C2) Connection
14 NC Not to be Connected
15 DRDY Data Ready, Interrupt Pin. Default low. Data ready high until data register  is read.
16 SDA Serial Data – I2C Master/Slave Data
~~~~

### Count supplement page 9

~~~~text
Figure 3. Package Size
Top View ( looking through )
~~~~

### Count supplement page 10

~~~~text
Text1: D Fixed code, X System generated for Customer type 9th bit
Text2: System generated for front 2 of Customer Batch number
7. External Connection
7.2 Single Supply connection
Figure 6. Single Supply Connection
7.3 Mounting Considerations
The following is the recommend printed circuit board (PCB) footprint for the QMC5883L.
Due to the fine pitch of the pads, the footprint should be properly centered in the PCB.
Figure 7. QMC5883L PCB footprint
~~~~

### Count supplement page 11

~~~~text
The following is the recommend printed circuit board (PCB) footprint for the QMC5883L.
Due to the fine pitch of the pads, the footprint should be properly centered in the PCB.
~~~~

### Count supplement page 12

~~~~text
Besides keeping all components that may contain ferrous materials (nickel, etc.) away from the
sensor on both sides of the PCB, it is also recommended that there is no conducting copper line
under/near the sensor in any of the PCB layers.
A 4 mil stencil and 100% paste coverage is recommended for the electrical contact pads.
This device is classified as MSL 3 with 2600C peak reflow temperature. As specified by
JEDEC, parts with an MSL 3 rating require baking prior to soldering, if the part is not kept in a
No special reflow profile is required for QMC5883L, which is compatible with lead eutectic and
gui
The external capacitors C1 should be ceramic type with low ESR characteristics.
The exact ESR value is not critical, but values less than 200 milli-ohms are recommended.
in many small SMT ceramic capacitors (0402), so be prepared to up-size the capacitors to gain
~~~~

### Count supplement page 13

~~~~text
8. Basic Device Operation
The QMC5883L magneto-resistive sensor circuit consists of tri-axial sensors and application
specific support circuits to measure magnetic fields. With a DC power supply is applied to the
sensor two terminals, the sensor converts any incident magnetic field in the sensitive axis
directions to a differential voltage output. The ASIC then amplifies and processes the signal to
The
The device has an offset cancellation function to eliminate sensor and ASIC offsets.
to ensure high accuracy. Because of these features, the QMC5883L doesn’t need to calibrate
every time in most of application situations. It may need to be calibrated once in a new system
or a system changes a new battery.
8.2 Power Management
There are two power supply pins to the device. VDD provides power for all the internal analog
with VDDIO equal to VDD, the single supply mode, or with VDDIO lower than VDD, the dual supply
mode.
The device should turn-on both power pins in order to operate properly. When the device is
powered on, all registers are reset by POR, then the device transits to the standby mode and
waits for further commends.
Table 6 provides references for four power states. Transitions between power state 2 and power
st
1 0V 0V Device Off, No Power Consumption
2 0V 1.65v~3.6v Device Off, Unpredictable Leakage Current on VDD
3 2.16v~3.6v 0 Device Off, Same Current as Standby Mode
4 2.16v~3.6v 1.65v~3.6v Device On, Normal Operation Mode, Enters Standby
Mode after POR
~~~~

### Count supplement page 14

~~~~text
8.3 Power On/Off Time
After the device is powered on, some time periods are required for the device fully functional.
50 milli-second. However it isn’t controlled by the device.
The Power –On –Reset time period (PORT) includes time to reset all the logics, load values in NVM
to proper registers, enter the standby mode and get ready for analogy measurements.
Figure 8. Power On/Off Timing
8.4 Communication Bus Interface I²C and Its Addresses
This device will be connected to a serial interface bus as a slave device under the control of a
master device, such as the processor. Control of this device is carried out via I²C.
This device is compliant with I²C -Bus Specification, document number: 9398 393 40011.
As an I²C compatible device, this device has a 7-bit serial address and supports I²C protocols.
This device supports standard and fast speed modes, 100kHz and 400kHz, respectively.
E
External pull-up resistors are required to support all these modes.
The default I²C address is 0D: 0001101
If other I²C address options are required, please contact factory.
The device has an internal clock for internal digital logic functions and timing management.
This clock is not available to external usage.
T
Temperature compensation of the measured magnetic data is enabled by default at the factory.
Temperature measured by the built-in temperature sensor will be used to compensate the
magnetic sensor’s sensitivity changes due to temperatures. The compensated magnetic sensor
data is placed in the Output Data Registers automatically.
QMC5883L has a built-in temperature sensor, it can provide temperature reading for other
applications. The output is placed in Temperature Output Registers (07H and 08H).
The temperature is calibrated for its sensitivity.
to Ready for  I2C Commend
Enable Next POR
~~~~

### Count supplement page 15

~~~~text
8.4 Communication Bus Interface I²C and Its Addresses
This device will be connected to a serial interface bus as a slave device under the control of a
master device, such as the processor. Control of this device is carried out via I²C.
This device is compliant with I²C -Bus Specification, document number: 9398 393 40011.
This device supports standard and fast speed modes, 100kHz and 400kHz, respectively.
E
External pull-up resistors are required to support all these modes.
If other I²C address options are required, please contact factory.
Temperature compensation of the measured magnetic data is enabled by default at the factory.
data is placed in the Output Data Registers automatically.
QMC5883L has a built-in temperature sensor, it can provide temperature reading for other
~~~~

### Count supplement page 16

~~~~text
9. Modes Of Operation
9.1 Modes Transition
The device has two different operational modes, controlled by register (09H), mode bits. The main
purpose of these modes is for power management. The modes can be transited from one to the
other, as shown below, through I2C commends of changing mode bits.
The default mode is Standby.
Soft Reset could be set at any
automatically transits to
OTP Load
Soft Reset
The system automatically
transits to standby mode after
power on reset or soft reset.
Figure 9. Modes Transition
~~~~

### Count supplement page 17

~~~~text
Soft Reset could be set at any
automatically transits to
The over sample rate is optional for you to use. The default is OSR=00, if your application has enough
9.2.1.1 Normal Read
9.2.1.1 Normal Read Sequence
• Check DRDY pin or by polling DRDY bit in Register 06H
• Read DRDY bit in Register 06H (if polling, it’s unnecessary)
Figure 10. Normal Read Sequence
~~~~

### Count supplement page 19

~~~~text
The interrupt can be disabled by set 0AH[0] = 1.
~~~~

### Count supplement page 20

~~~~text
• Write Register 0BH by 0x01 (Define Set/Reset period)
• Write Register 09H by 0x1D (Define OSR = 512, Full Scale Range = 8 Gauss, ODR = 200Hz, set
• Read data register 00H ~ 05H.
• Write Register 09H by 0x00
~~~~

### Count supplement page 21

~~~~text
Start Hold Time
Start Setup Time
Stop Setup Time
11.2 I²C R/W Operation
SACK Acknowledged by slave
MACK Acknowledged by master
NACK Not acknowledged by master
~~~~

### Count supplement page 22

~~~~text
START: Data transmission begins with a high to transition on SDA while SCL is held high.
address and a write bit (R/W=0). The slave sends an acknowledge bit (ACK=0) and releases the
bus. The master sends the one byte register address. The slave again acknowledges the transmis-
sion and waits for 8 bits data which shall be written to the specified register address. After the
11.2.5 I²C Pointer Roll-over
QMC5883L has an embedded I²C pointer roll-over function which can improve the data
transmission efficiency. The I²C data pointer will automatically roll between 00H ~ 06H if I²C
read begins at any position among 00H~06H. This function is enabled by set 0AH[6] = 01H.
12.1 Register Map
The table below provides a list of the 8-bit registers embedded in the device and their respective
Table 13. Register Map
SACK Register Address
SACK Data
~~~~

### Count supplement page 23

~~~~text
(0x00)
MACK Data
MACK Data
MACK …………………………
ROL_P
~~~~

### Count supplement page 24

~~~~text
Registers 00H ~ 05H store the measurement data from each axis magnetic sensor in continu-
ous-measurement. In the continuous measurement mode, the output data is refreshed periodi-
cally based on the data update rate ODR setup in control registers 1. The data stays the same,
~~~~

### Count supplement page 25

~~~~text
Overfl
2’s complement. Temperature sensor gain is factory-calibrated, but its offset has not been com-
pensated, only relative temperature value is accurate. The temperature coefficient is about 100
(INT_ENB), Point roll over function enabling (POL_PNT) and soft reset (SOFT_RST).
~~~~
