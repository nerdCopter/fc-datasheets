![figure](QMC5883P_Datasheet_RevE_artifacts/p1_pic1.png)

Logo

## 3-Axis Single Chip Magnetic Sensor

The QMC5883P is a three-axis magnetic sensor, which integrates magnetic sensors and signal condition ASIC into one silicon chip. This Land Grid Array package (LGA) is targeted for applications such as e-compass, map rotation, gaming and personal navigation in mobile and wearable devices, And pass AEC-Q100 grade 2 qualification, the QMC5883P is ideal for industrial and automotive applications.

The QMC5883P is based on state-of-the-art, high resolution, magneto-resistive technology. Along with the custom-designed 16-bit ADC ASIC, it offers the advantages of low noise, high accuracy, low power consumption, offset cancellation and temperature compensations. QMC5883P enables 1° to 2° compass heading accuracy. The I2C serial bus allows for easy interface.

The QMC5883P is in a 3.0x3.0x0.9mm3 surface mount 16-pin LGA package.

## FEATURES

- ▶ AEC-Q100 grade 2 qualified for automotive applications;
- ▶ 3-Axis Magneto-Resistive Sensors in a 3.0x3.0x0.9 mm3 LGA, Guaranteed to Operate Over an Extended Temperature Range of -40 °C to +105 °C.
- ▶ 16 Bit ADC With Low Noise AMR Sensors Achieves 2 milli-Gauss Field Resolution
- ▶ Wide Magnetic Field Range (±30 Gauss)
- ▶ Temperature Compensated Data Output
- ▶ I2C Interface with Standard and Fast Modes
- ▶ Built-In Self-Test
- ▶ Wide Range Operation Voltage (2.5V to 3.6V) and Low Power Consumption (35μA)
- ▶ Lead Free Package Construction
- ▶ Software and Algorithm Support Available

## BENEFIT

- ▶ Small Size for Highly Integrated Products. Signals Have Been Digitized and Calibrated.
- ▶ Enables 1° To 2° Degree Compass Heading Accuracy, Allows for Pedestrian Navigation and LBS Applications
- ▶ Maximizes Sensor's Full Dynamic Range and Resolution
- ▶ Automatically Maintains Sensor's Sensitivity Under Wide Operating Temperature Range
- ▶ High-Speed Interfaces for Fast Data Communications. Maximum 1.5KHz Data Output Rate
- ▶ Enables Low-Cost Functionality Test After Assembly in Production
- ▶ Compatible with Battery Powered Applications
- ▶ RoHS Compliance
- ▶ Compassing Heading, Hard Iron, Soft Iron, and Auto Calibration Libraries Available

![figure](QMC5883P_Datasheet_RevE_artifacts/p1_pic2.png)

Icon

![figure](QMC5883P_Datasheet_RevE_artifacts/p2_pic1.png)

Logo

## CONTENTS

| CONTENTS...2                                                |
|-------------------------------------------------------------|
| 1 INTERNAL SCHEMATIC DIAGRAM...3                            |
| 1.1 Internal Schematic Diagram ...3                         |
| 2 SPECIFICATIONS AND I/O CHARACTERISTICS ...4               |
| 2.1 Product Specifications ...4                             |
| 2.2 Absolute Maximum Ratings ...5                           |
| 2.3 I/O Characteristics ...5                                |
| 3 PACKAGE PIN CONFIGURATIONS...5                            |
| 3.1 Package 3-D View ...5                                   |
| 3.2 Package Outlines ...6                                   |
| 4 EXTERNAL CONNECTION ...8                                  |
| 4.1 Recommended External Connection ...8                    |
| 4.2 Mounting Considerations ...8                            |
| 4.3 Layout Considerations ...9                              |
| 5 BASIC DEVICE OPERATION ...9                               |
| 5.1 Anisotropic Magneto-Resistive Sensors ...9              |
| 5.2 Power Management ...9                                   |
| 5.3 Power On/Off Time ...9                                  |
| 5.4 Communication Bus Interface I2C and Its Addresses ...10 |
| 5.5 Internal Clock ...10                                    |
| 5.6 Temperature Compensation ...10                          |
| 6 MODES OF OPERATION ...11                                  |
| 6.1 Modes Transition ...11                                  |
| 6.2 Description of Modes ...11                              |
| 7 APPLICATION EXAMPLES ...12                                |
| 7.1 Normal Mode Setup Example ...12                         |
| 7.2 Continuous Mode Setup Example ...12                     |
| 7.3 Self-test Example ...12                                 |
| 7.4 Suspend Mode Example ...12                              |
| 7.5 Measurement Example ...12                               |
| 7.6 Soft Reset Example ...12                                |
| 8 I2C COMMUNICATION PROTOCOL ...13                          |
| 8.1 I2C Timings ...13                                       |
| 8.2 I2C R/W Operation ...14                                 |
| 9 REGISTERS ...15                                           |
| 9.1 Register Map ...15                                      |
| 9.2 Register Definition ...15                               |

![figure](QMC5883P_Datasheet_RevE_artifacts/p3_pic1.png)

Logo

## 1. INTERNAL SCHEMATIC DIAGRAM

## 1.1 Internal Schematic Diagram

Figure 1. Block Diagram

![figure](QMC5883P_Datasheet_RevE_artifacts/p3_pic2.png)

Electrical diagram

Table 1. Block Function

| Block               | Function                                                         |
|---------------------|------------------------------------------------------------------|
| AMR bridge          | 3-axis magnetic sensor                                           |
| MUX                 | Multiplexer for sensor channels                                  |
| PGA                 | Programmable gain amplifier for sensor signals                   |
| ADC                 | Analog-to-Digital converter                                      |
| Signal conditioning | Digital blocks for magnetic signal calibration and compensations |
| I2C                 | Interface logic data I/O                                         |
| NVM                 | Non-volatile memory                                              |
| Register            | Internal register                                                |
| Self test           | Internal driver to generate self-test stimulus                   |
| Set-reset Driver    | Internal driver to initialize magnetic sensor                    |
| Reference           | Voltage/current reference for internal biasing                   |
| CLKGEN.             | Internal oscillator for internal operation                       |
| POR                 | Power on reset                                                   |

![figure](QMC5883P_Datasheet_RevE_artifacts/p4_pic1.png)

Logo

## 2. SPECIFICATIONS AND I/O CHARACTERISTICS

## 2.1 Product Specifications

Table 2. Specifications (Tested and specified at 25°C except stated otherwise.)

| Parameter               | Conditions                        | Min       | Typ   | Max      | Unit   |        |
|-------------------------|-----------------------------------|-----------|-------|----------|--------|--------|
| Supply Voltage          | VDD                               | 2.5       |       | 3.6      | V      |        |
| Suspend Mode Current    | Total Current on VDD              |           | 22    |          | μA     |        |
| Normal Mode Current [1] | Low power and high power mode     | ODR=10Hz  |       | 35/78    |        |        |
| Normal Mode Current [1] | Low power and high power mode     | ODR=50Hz  |       | 85/310   |        |        |
| Normal Mode Current [1] | Low power and high power mode     | ODR=100Hz |       | 150/600  |        |        |
| Normal Mode Current [1] | Low power and high power mode     | ODR=200Hz |       | 280/1180 |        |        |
| Continuous Mode Current | Maximum ODR: 1500Hz               |           | 2200  |          | uA     |        |
| Sensor Field Range      | Full Scale                        | -30       |       | +30      | Gauss  |        |
| Sensitivity [2]         | Field Range = ±30G                |           | 1000  |          | LSB/G  |        |
| Sensitivity [2]         | Field Range = ±12G                |           | 2500  |          | LSB/G  |        |
| Sensitivity [2]         | Field Range = ±8G                 |           | 3750  |          | LSB/G  |        |
| Sensitivity [2]         | Field Range = ±2G                 |           | 15000 |          | LSB/G  |        |
| Linearity               | Field Range = ±30G Happlied= ±15G |           | 0.5   |          | %FS    |        |
| Hysteresis              | 3 sweeps across ±30G              |           | 0.03  |          | %FS    |        |
| Offset                  |                                   |           | ±10   |          | mG     |        |
| Sensitivity Tempco      | Ta = -40°C~105°C                  |           | ±0.05 |          | %/°C   |        |
| Digital Resolution      | Field Range = ±30G                |           | 1.0   |          | mGauss |        |
| Field Resolution        | Standard deviation                | X/Y axis  |       | 2        |        | mGauss |
| Field Resolution        | Standard deviation                | Z axis    |       | 3        |        | mGauss |
| X-Y-Z Orthogonality     | Sensitivity Directions            |           | 90±1  |          | Degree |        |
| Operating Temperature   |                                   |           | -40   |          | 105    | °C     |
| ESD                     | HBM                               | 4000      |       |          |        | V      |
| ESD                     | CDM                               | 1000      |       |          |        | V      |

Note [1]: The Normal Mode Current differs at different OSR1 setting. The value of low power mode is measured at OSR1=1 setting, and the value of high power mode is measured at OSR1=8.

Note [2]: Sensitivity is calibrated at zero field; it is slightly decreased at high fields.

![figure](QMC5883P_Datasheet_RevE_artifacts/p5_pic1.png)

Logo

## 2.2 Absolute Maximum Ratings

Table 3. Absolute Maximum Ratings (Tested at 25°C except stated otherwise.)

| Parameter                                  | MIN.                           | MAX.                           | Units                          |
|--------------------------------------------|--------------------------------|--------------------------------|--------------------------------|
| VDD                                        | -0.3                           | 5.4                            | V                              |
| Storage Temperature                        | -40                            | 125                            | °C                             |
| Exposed to Magnetic Field (all directions) |                                | 50000                          | Gauss                          |
| Reflow Classification                      | MSL 3, 260 °C Peak Temperature | MSL 3, 260 °C Peak Temperature | MSL 3, 260 °C Peak Temperature |

## 2.3 I/O Characteristics

Table 4. I/O Characteristics (VDDIO=3.3V)

| Symbol   | Parameter(Units)                       | Minimum   | Typical   | Maximum   |
|----------|----------------------------------------|-----------|-----------|-----------|
| VIH      | High Level Input Voltage(V)            | 0.7*VDDIO |           |           |
| VIL      | Low Level Input Voltage(V)             |           | 0.3*VDDIO |           |
| VHYS     | Hysteresis of Schmitt Trigger Input(V) | 0.1       |           |           |
| IIL      | Input Leakage, ALL Inputs(uA)          | -10       | 10        |           |
| VOH      | High Level output Voltage(V)           | 0.8*VDDIO |           |           |
| VOL      | Low Level output Voltage(V)            |           | 0.2*VDDIO |           |

## 3. PACKAGE PIN CONFIGURATIONS

## 3.1 Package 3-D View

Arrow indicates direction of magnetic field that generates a positive output reading in normal measurement configuration.

Figure 2. Package 3-D View

![figure](QMC5883P_Datasheet_RevE_artifacts/p5_pic2.png)

Electrical diagram

Figure 3. Package Top View

![figure](QMC5883P_Datasheet_RevE_artifacts/p5_pic3.png)

Other

![figure](QMC5883P_Datasheet_RevE_artifacts/p6_pic1.png)

Logo

Table 5. Pin Configurations

| PIN No.   | PIN NAME   | I/O   | TYPE   | Function                       |
|-----------|------------|-------|--------|--------------------------------|
| 1         | SCK        | I     | CMOS   | I 2 C clock                    |
| 2         | VDD        |       | Power  | Supply Power                   |
| 3~8       | NC         |       | NC     | Not connected                  |
| 9         | GND        |       | VSS    | Ground                         |
| 10        | C1         |       | CMOS   | Reservoir capacitor connection |
| 11        | GND        |       | VSS    | Ground                         |
| 12~15     | NC         |       | NC     | Not connected                  |
| 16        | SDA        | I/O   | CMOS   | I 2 C data                     |

## 3.2 Package Outlines

## 3.2.1 Package Type

LGA 16-pin

## 3.2.2 Marking

S: supplier code, P:Fixed code, to denote QMC5883P

The 3rd line text: mass production trace-code

● = Pin1 Identifier

3. 0mm Figure 4. Chip Marking

![figure](QMC5883P_Datasheet_RevE_artifacts/p6_pic2.png)

Cad drawing

![figure](QMC5883P_Datasheet_RevE_artifacts/p7_pic1.png)

Logo

## 3.2.3 Package Size

HP: 3.0mm (Length)*3.0mm (Width)*0.92mm (Height)

![figure](QMC5883P_Datasheet_RevE_artifacts/p7_pic2.png)

Cad drawing

| SYMBOL   | MILLIMETER - MIN   | MILLIMETER - NOM   | MILLIMETER - MAX   |
|----------|--------------------|--------------------|--------------------|
| A        | 0.84               | 0.92               | 1.00               |
| A1       | 0.7 BASIC          | 0.7 BASIC          | 0.7 BASIC          |
| C        | 0.19               | 0.22               | 0.25               |
| D        | 2.90               | 3.00               | 3.10               |
| E        | 2.90               | 3.00               | 3.10               |
| D1       | 1.50 BASIC         | 1.50 BASIC         | 1.50 BASIC         |
| E1       | 1.50 BASIC         | 1.50 BASIC         | 1.50 BASIC         |
| a        | 0.275              | 0.325              | 0.375              |
| L1       | 0.075 REF          | 0.075 REF          | 0.075 REF          |
| e        | 0.50 BASIC         | 0.50 BASIC         | 0.50 BASIC         |
| b        | 0.20               | 0.25               | 0.30               |
| aaa      | 0.10               | 0.10               | 0.10               |
| ccc      | 0.01               | 0.01               | 0.01               |

RP: 3.0mm (Length)*3.0mm (Width)*0.72mm (Height)

Figure 5. Package Size

![figure](QMC5883P_Datasheet_RevE_artifacts/p7_pic3.png)

Cad drawing

| SYMBOL   | MILLIMETER - MIN   | MILLIMETER - NOM   | MILLIMETER - MAX   |
|----------|--------------------|--------------------|--------------------|
| A        | 0.66               | 0.72               | 0.78               |
| A1       | 0.5 BASIC          | 0.5 BASIC          | 0.5 BASIC          |
| c        | 0.19               | 0.22               | 0.25               |
| D        | 2.925              | 3.000              | 3.075              |
| E        | 2.925              | 3.000              | 3.075              |
| D1       | 1.50 BASIC         | 1.50 BASIC         | 1.50 BASIC         |
| E1       | 1.50 BASIC         | 1.50 BASIC         | 1.50 BASIC         |
| a        | 0.275              | 0.325              | 0.375              |
| L1       | 0.000              | 0.075              | 0.150              |
| e        | 0.50 BASIC         | 0.50 BASIC         | 0.50 BASIC         |
| b        | 0.20               | 0.25               | 0.30               |
| aaa      | 0.10               | 0.10               | 0.10               |
| ccc      | 0.01               | 0.01               | 0.01               |

![figure](QMC5883P_Datasheet_RevE_artifacts/p8_pic1.png)

Logo

## 4. EXTERNAL CONNECTION

## 4.1 Recommended External Connection

Figure 6. External Connection

![figure](QMC5883P_Datasheet_RevE_artifacts/p8_pic2.png)

Electrical diagram

Note: R1/R2 selection guide: 2.7Kohm for a short $I^{2}$ C bus length (less than 10 cm), and 4.7Kohm for a bus length less than 5 cm.

## 4.2 Mounting Considerations

The following is the recommendation printed circuit board (PCB) footprint for the QMC5883P. Due to the fine pitch of the pads, the footprint should be properly centered in the PCB.

Figure 7. QMC5883P PCB footprint

![figure](QMC5883P_Datasheet_RevE_artifacts/p8_pic3.png)

Cad drawing

![figure](QMC5883P_Datasheet_RevE_artifacts/p9_pic1.png)

Logo

## 4.3 Layout Considerations

Besides keeping all components that may contain ferrous materials (nickel, etc.) away from the sensor on both sides of the PCB, it is also recommended that there is no conducting copper line under/near the sensor in any of the PCB layers.

## 4.3.1 Solder Paste

A 4-mil stencil and 100% paste coverage is recommended for the electrical contact pads.

## 4.3.2 Reflow Assembly

This device is classified as MSL 3 with 260°C peak reflow temperature. As specified by JEDEC, parts with an MSL 3 rating require baking prior to soldering, if the part is not kept in a continuously dry(&gt;10% RH) enviroment before assembly. Reference IPC/JEDEC standard J-STD-033 for additional information.

No special reflow profile is required for QMC5883P, which is compatible with lead eutectic and lead-free solder paste reflow profiles. QST recommends adopting solder paste manufacturer's guidelines. Hand soldering is not recommended.

## 4.3.3 External Capacitors

The external capacitors C1 should be ceramic type with low ESR characteristics. The exact ESR value is not critical, but values less than 200 milli-ohms are recommended. Reservoir capacitor C1 is nominally 4.7 μF in capacitance. Low ESR characteristics may not be in many small SMT ceramic capacitors (0402), so be prepared to up-size the capacitors to gain low ESR characteristics.

## 5. BASIC DEVICE OPERATION

## 5.1 Anisotropic Magneto-Resistive Sensors

The QMC5883P magneto-resistive sensor circuit consists of tri-axial sensors and application specific support circuits to measure magnetic fields. With a DC power supply is applied to the sensor two terminals, the sensor converts any incident magnetic field in the sensitive axis directions to a differential voltage output.

The device has an offset cancellation function to eliminate sensor and ASIC offsets. It also applies a self-aligned magnetic field to restore magnetic state before each measurement to ensure high accuracy. Because of these features, the QMC5883P doesn't need to calibrate every time in most of application situations. It may need to be calibrated once in a new system or a system changes a new battery.

## 5.2 Power Management

There are only one power supply pins to the device. VDD provides power for all the internal analog and digital functional blocks and I/O.

When the device is powered on, all registers are reset by POR (Power-On-Reset), then the device transits to the suspend mode and waits for further commands.

Table 6 provides references for two power states.

Table 6: Power States

|   Power State | VDD       | Power State description                                                |
|---------------|-----------|------------------------------------------------------------------------|
|             1 | 0V        | Device Off, No Power Consumption                                       |
|             2 | 2.5V~3.6V | Device On, Enters Suspend Mode after POR, waiting for further commands |

## 5.3 Power On/Off Time

After the device is powered on, some time periods are required for the device fully functional. The external power supply requires a time period for voltage to ramp up (PSUP), it is typically 50 milli-second. However, it isn't controlled by the device. The Power-On-Reset time period (PORT) includes time to reset all the logics, load values in NVM to proper registers, enter the standby mode and get ready for analogy measurements. The power on/off time related to the device is in Table 7.

![figure](QMC5883P_Datasheet_RevE_artifacts/p10_pic1.png)

Logo

Table 7. Time Required for Power On/Off

| Parameter           | Symbol   | Condition                                                           |   Min. | Typ.   |   Max. | Unit   |
|---------------------|----------|---------------------------------------------------------------------|--------|--------|--------|--------|
| POR Completion Time | PORT     | Time Period After VDD at Operating Voltage to Ready for I2C Command |        |        |    250 | uS     |
| Power off Voltage   | SDV      | Voltage that Device Considered to be Power Down.                    |        |        |    0.2 | V      |
| Power on Interval   | PINT     | Time Period Required for Voltage Lower Than SDV to Enable Next POR  |    100 |        |        | uS     |

Power On/Off Timing

![figure](QMC5883P_Datasheet_RevE_artifacts/p10_pic2.png)

Line chart

## Figure 8. Power On/Off Timing

## 5.4 Communication Bus Interface I2C and Its Addresses

This device will be connected to a serial interface bus as a slave device under the control of a master device, such as the processor. Control of this device is carried out via I2C.

This device is compliant with I2C Bus Specification. As an I2C compatible device, this device has a 7-bit serial address and supports I2C protocols. This device supports standard and fast speed modes, 100kHz and 400kHz, respectively. External pull-up resistors are required to support all these modes.

The default I2C address for QMC5883P is 2CH.

If more I2C address options are required, please contact factory.

## 5.5 Internal Clock

The device has an internal clock for internal digital logic functions and timing management. This clock is not available to external usage.

## 5.6 Temperature Compensation

The Device has built-in Temperature compensation function. The compensated magnetic sensor data is placed in the Output Data Registers automatically.

![figure](QMC5883P_Datasheet_RevE_artifacts/p11_pic1.png)

Logo

## 6. MODES OF OPERATION

## 6.1 Modes Transition

The device has three different modes, controlled by register (0x0A), mode bits Mode&lt;1:0&gt;. The main purpose of these modes is for power management. The modes can be transited from one to another, as shown below, through I 2 C commands of changing mode bits. The default mode is Suspend Mode.

Figure 9. Modes Transition

![figure](QMC5883P_Datasheet_RevE_artifacts/p11_pic2.png)

Flow chart

## 6.2 Description of Modes

## 6.2.1 Normal Mode

During the Normal mode (MODE bits= 2'b01), the magnetic sensor continuously makes measurements and places measured data in data output registers. The field range register is controlled by RNG&lt;1:0&gt; in register 0BH and data output rate is controlled by ODR&lt;1:0&gt; in register 0AH. They should be set up properly for your applications in the normal mode.

## 6.2.2 Single Mode

During the Single Mode (MODE bits=2'b10), the whole chip runs only once and enter in the suspend mode after 1 measurement is finished.

## 6.2.3 Continuous Mode

During the Continuous Mode (MODE bits=2'b11), the whole chip runs all the time without sleep time, so the maximum ODR can be got at this mode. The self-test function can only be enabled in Continuous Mode and

enters in Suspend Mode after the data is updated.

## 6.2.4 Suspend Mode

Suspend mode is the default magnetometer state upon POR and soft reset. Only few function blocks are activated in this mode which keeps power consumption as low as possible. In this state, register values are hold on by a lower power LDO, I 2 C interface is active and all register read and write are allowed. There is no magnetometer measurement in this Mode.

![figure](QMC5883P_Datasheet_RevE_artifacts/p12_pic1.png)

Logo

## 7. APPLICATION EXAMPLES

## 7.1 Normal Mode Setup Example

- ❖ Write Register 29H by 0x06 (Define the sign for X Y and Z axis)
- ❖ Write Register 0BH by 0x08 (Define Set/Reset mode, with Set/Reset On, Field Range 8Guass)
- ❖ Write Register 0AH by 0xCD (set normal mode, set ODR=200Hz)

## 7.2 Continuous Mode Setup Example

(1) Write Register 29H by 0x06 (Define the sign for X Y and Z axis)

(2) Write Register 0BH by 0x08 (Define Set/Reset mode, with Set/Reset On, Field Range 8Guass)

(3) Write Register 0AH by 0xC3 (set continuous mode)

## 7.3 Self-test Example

(1) Write Register 29H by 0x06 (Define the sign for X Y and Z axis)

(2) Write Register 0AH by 0x03 (set continuous mode)

(3) Check status register 09H[0], '1' means ready

(4) Read data Register 01H ~ 06H, recording as datasx1/datay1/dataz1

(5) Write Register 0BH by 0x40(enter self-test function)

(6) Waiting 5 millisecond until measurement ends

(7) Read data Register 01H ~ 06H, recording as datasx2/datay2/dataz2

(8) Calculate the delta (datax1-datax2), (datay2-datay1), (dataz2-dataz1)

## 7.4 Suspend Mode Example

(1) Write Register 0AH by 0x00

## 7.5 Measurement Example

(1) Check status register 09H[0], '1' means ready

(2) Read data register 01H ~ 06H

## 7.6 Soft Reset Example

(1) Write Register 0BH by 0x80

![figure](QMC5883P_Datasheet_RevE_artifacts/p13_pic1.png)

Logo

## 8. I 2 C COMMUNICATION PROTOCOL

## 8.1 I 2 C Timings

Below table and graph describe the I 2 C communication protocol times

Table 8. I 2 C Timings

| Symbol   | Parameter                                        | Conditions                                             |   Standard-mode - Min |   Standard-mode - Max |   Fast-mode - Min |   Fast-mode - Max | Unit   |
|----------|--------------------------------------------------|--------------------------------------------------------|-----------------------|-----------------------|-------------------|-------------------|--------|
| fSCL     | SCL clock frequency                              |                                                        |                     0 |                   100 |                 0 |               400 | kHz    |
| tHD;STA  | hold time (repeated) START condition             | After this period, the first clock pulse is generated. |                   4.0 |                       |               0.6 |                   | uS     |
| tLOW     | LOW period of the SCL clock                      |                                                        |                   4.7 |                       |               1.3 |                   | uS     |
| tHIGH    | HIGH period of the SCL clock                     |                                                        |                   4.0 |                       |               0.6 |                   | uS     |
| tsU;STA  | set-up time for a repeated START condition       |                                                        |                   4.7 |                       |               0.6 |                   | uS     |
| tHD;DAT  | data hold time                                   |                                                        |                     0 |                       |                 0 |                   | uS     |
| tsU;DAT  | data set-up time                                 |                                                        |                   250 |                       |               100 |                   | nS     |
| tr       | rise time of both SDA and SCL signals            |                                                        |                       |                   300 |                   |               300 | nS     |
| tr       | fall time of both SDA and SCL signals            |                                                        |                       |                   300 |                   |               300 | nS     |
| tsU;STO  | set-up time for STOP condition                   |                                                        |                   4.0 |                       |               0.6 |                   | uS     |
| tBUF     | bus free time between a STOP and START condition |                                                        |                   4.7 |                       |               1.3 |                   | uS     |
| Cb       | capacitive load for each bus line                |                                                        |                       |                   200 |                   |               200 | pF     |
| tVD;DAT  | data valid time                                  |                                                        |                       |                   0.8 |                   |               0.8 | uS     |
| tVD;ACK  | data valid acknowledge time                      |                                                        |                       |                   0.8 |                   |               0.8 | uS     |

Figure 10. I 2 C Timing Diagram

![figure](QMC5883P_Datasheet_RevE_artifacts/p13_pic2.png)

Electrical diagram

![figure](QMC5883P_Datasheet_RevE_artifacts/p14_pic1.png)

Logo

## 8.2 I 2 C R/W Operation

## 8.2.1 Abbreviation

| SACK   | Acknowledged by slave      |
|--------|----------------------------|
| MACK   | Acknowledged by master     |
| NACK   | Not acknowledged by master |
| RW     | Read/Write                 |

## 8.2.2 Start/Stop/Ack

START: Data transmission begins with a high to transition on SDA while SCL is held high. Once I 2 C transmission starts, the bus is considered busy.

STOP: STOP condition is a low to high transition on SDA line while SCL is held high.

ACK: Each byte of data transferred must be acknowledged. The transmitter must release the SDA line during the acknowledge pulse while the receiver must then pull the SDA line low so that it remains stable low during the high period of the acknowledge clock cycle.

NACK: If the receiver doesn't pull down the SDA line during the high period of the acknowledge clock cycle, it's recognized as NACK by the transmitter.

## 8.2.3 I 2 C Write

I 2 C write sequence begins with start condition generated by master followed by 7 bits slave address and a write bit (R/W=0). The slave sends an acknowledge bit (ACK=0) and releases the bus. The master sends the one-byte register address. The slave again acknowledges the transmission and waits for 8 bits data which shall be written to the specified register address. After the slave acknowledges the data byte, the master generates a stop signal and terminates the writing protocol.

Table 10. I 2 C Write for QMC5883P

| START   | Slave Address - 0   | Slave Address - 1   | Slave Address - 0   | Slave Address - 1   | Slave Address - 1   | R W - 0   | SACK - 0   | Register Address (0x0A) - 0   | Register Address (0x0A) - 0   | Register Address (0x0A) - 0   | Register Address (0x0A) - 0   | Register Address (0x0A) - 1   | Register Address (0x0A) - 0   | Data (0x03) - 1   | Data (0x03) - 0   | Data (0x03) - 0   | Data (0x03) - 0   | Data (0x03) - 0   | Data (0x03) - 0   | SACK - 1   | STOP   |
|---------|---------------------|---------------------|---------------------|---------------------|---------------------|-----------|------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|------------|--------|

## 8.2.4 I 2 C Read

I 2 C read sequence consists of a one-byte I 2 C write phase followed by the I 2 C read phase. A start condition must be generated between two phases. The I 2 C write phase addresses the slave and sends the register address to be read. After slave acknowledges the transmission, the master generates again a start condition and sends the slave address together with a read bit (R/W=1). Then master releases the bus and waits for the data bytes to be read out from slave. After each data byte, the master has to generate an acknowledge bit (ACK = 0) to enable further data transfer. A NACK from the master stops the data being transferred from the slave. The slave releases the bus so that the master can generate a STOP condition and terminate the transmission.

Table 12. I 2 C Read for QMC5883P

| START   | Slave Address - 0   | Slave Address - 1   | Slave Address - 0   | Slave Address - 1   | Slave Address - 1   | R W - 0   |   SACK - 0 | Register Address (0x00) - 0   | Register Address (0x00) - 0   | Register Address (0x00) - 0   | Register Address (0x00) - 0   | Register Address (0x00) - 0   | Register Address (0x00) - 0   |   SACK - 0 | STOP   |
|---------|---------------------|---------------------|---------------------|---------------------|---------------------|-----------|------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|------------|--------|
| START   | Slave Address       | Slave Address       | Slave Address       | Slave Address       | Slave Address       | R W       |            | SACK                          | Data (0x80)                   | Data (0x80)                   | Data (0x80)                   | Data (0x80)                   | Data (0x80)                   |            |        |
| START   | 0                   | 1                   | 0                   | 1                   | 1                   | 0         |          0 | 1                             | 0                             | 0                             | 0                             | 0                             | 0                             |          0 |        |
| START   | 0                   | 1                   | 0                   | 1                   | 1                   | 0         |          0 | 1                             | 1                             | 0                             | 0                             | 0                             | 0                             |          0 |        |

![figure](QMC5883P_Datasheet_RevE_artifacts/p15_pic1.png)

Logo

## 9. REGISTERS

## 9.1 Register Map

The table below provides a list of the 8-bit registers embedded in the device and their respective function and addresses

Table 14. Register Map

| Addr.   | 7                                     | 6                                     | 5                                     | 4                                     | 3                                     | 2                                     | 1                                     | 0                                     | Access     |
|---------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|------------|
| 00H     | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | Read only  |
| 01H     | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Read only  |
| 02H     | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Read only  |
| 03H     | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Read only  |
| 04H     | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Read only  |
| 05H     | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Read only  |
| 06H     | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Read only  |
| 09H     |                                       | RFU                                   | RFU                                   | RFU                                   | RFU                                   | OVFL                                  | DRDY                                  | DRDY                                  | Read only  |
| 0AH     | OSR2<1:0>                             | OSR1<1:0>                             | ODR<1:0>                              | ODR<1:0>                              | ODR<1:0>                              | MODE<1:0>                             | MODE<1:0>                             | MODE<1:0>                             | Read/Write |
| 0BH     | SOFT_ RST                             | SELF_ TEST                            | RFU                                   | RNG<1:0>                              | RNG<1:0>                              | SET/RESET MODE<1:0>                   | SET/RESET MODE<1:0>                   | SET/RESET MODE<1:0>                   | Read/Write |

## 9.2 Register Definition

## 9.2.1 Output Data Register

Register 00H stores the chip ID. The default value is 80H.

Registers 01H ~ 06H store the measurement data from each axis magnetic sensor in each working mode. In the

normal mode, the output data is refreshed periodically based on the data update rate ODR setup in control registers 0AH. The data stays the same, regardless of reading status through I 2 C, until new data replaces them. Each axis has 16-bit data width in 2's complement, i.e., MSB of 02H/04H/06H indicates the sign of each axis. The output data of each channel saturates at -32768 and 32767.

Table 15. Output Data Register

| Addr.   | 7                                     | 6                                     | 5                                     | 4                                     | 3                                     | 2                                     | 1                                     | 0                                     |
|---------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|
| 00H     | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           | CHIPID[7:0]                           |
| 01H     | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  | Data Output X LSB Register XOUT[7:0]  |
| 02H     | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] | Data Output X MSB Register XOUT[15:8] |
| 03H     | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  | Data Output Y LSB Register YOUT[7:0]  |
| 04H     | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] | Data Output Y MSB Register YOUT[15:8] |
| 05H     | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  | Data Output Z LSB Register ZOUT[7:0]  |
| 06H     | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] | Data Output Z MSB Register ZOUT[15:8] |

## 9.2.2 Status Register

There is one status register located in address 09H.

Register 09H has two bits indicating for status flags, the rest are reserved for factory use. The status registers are read only bits.

Table 16. Status Register 1

| Addr.   | 7   | 6   | 5   | 4   | 3   | 2   | 1    | 0    |
|---------|-----|-----|-----|-----|-----|-----|------|------|
| 09H     |     |     |     |     |     |     | OVFL | DRDY |

Data Ready Register (ORDY), it is set when all three-axis data is ready and loaded to the output data registers in each mode. It is reset to '0' by reading the status register through I 2 C commands

DRDY: '0': no new data, '1': new data is ready

![figure](QMC5883P_Datasheet_RevE_artifacts/p16_pic1.png)

Logo

OVFL bit set high when either axis code output exceeds the range of [-30000,30000] LSB and reset to '0' after this bit is read.

OVFL: '0': no data overflow occurs, '1': data overflow occurs.

## 9.2.3 Control Registers

Two 8-bits registers are used to control the device configurations.

Control register 1 is located in address 0AH, it sets the operational modes (MODE) and over sampling rate (OSR).

Control register 2 is located in address 0BH. It controls soft reset, self-test and set/reset mode.

Two bits of MODE registers can transfer mode of operations in the device, the four modes are Suspend Mode, Normal mode, Single Mode and Continuous Mode. The default mode after Power-On-Reset (POR) is Suspend Mode. Suspend Mode should be added in the middle of mode shifting between Continuous Mode, Single Mode and Normal Mode.

The Output data rate is controlled by ODR registers. Four data update frequencies can be selected: 10Hz, 50Hz, 100Hz or 200Hz.

Over sample Rate (OSR1) registers are used to control bandwidth of an internal digital filter. Larger OSR value leads to smaller filter bandwidth, less in-band noise and higher power consumption. It could be used to reach a good balance between noise and power. Four over sample ratios can be selected, 8,4,2 or 1.

Another filter is added for better noise performance; the depth can be adjusted through OSR2.

Table 17. Control Register 1

| Addr.   | 7                  | 6         | 5           | 4        | 3               | 2               | 1               | 0               |
|---------|--------------------|-----------|-------------|----------|-----------------|-----------------|-----------------|-----------------|
| 0AH     | OSR2<1:0>          | OSR1<1:0> | OSR1<1:0>   | ODR<1:0> | MODE<1:0>       | MODE<1:0>       | MODE<1:0>       | MODE<1:0>       |
| Reg.    | Definition         | 00        | 01          | 10       | 11              | 11              | 11              | 11              |
| Mode    | Mode Control       | Suspend   | Normal Mode | Single   | Continuous Mode | Continuous Mode | Continuous Mode | Continuous Mode |
| ODR     | Output Data Rate   | 10Hz      | 50Hz        | 100Hz    | 200Hz           | 200Hz           | 200Hz           | 200Hz           |
| OSR1    | Over sample Ratio1 | 8         | 4           | 2        | 1               | 1               | 1               | 1               |
| OSR2    | Down sampling rate | 1         | 2           | 4        | 8               | 8               | 8               | 8               |

Set/Reset Mode can be controlled by the register SET/RESET MODE. There are 3 modes for selection: SET AND RESET ON, SET ONLY ON and SET AND RESET OFF. In SET ONLY ON or SET AND RESET OFF mode, the offset is not renewed during measuring.

Field ranges of the magnetic sensor can be selected through the register RNG. The full-scale range is determined by the application environments. The lowest field range has the highest sensitivity, therefore, higher resolution.

Self-test function is added for verification of the signal-chain. When the function is enabled through the bit SELF\_TEST, an inner-built current is generated and an additional signal is added to the sensor, generating a difference in the 3 axis' value. User should record the value before and after the self-test and compare with threshold value.

Soft Reset can be done by changing the register SOFT\_RST. Soft reset can be invoked at any time of any mode.

![figure](QMC5883P_Datasheet_RevE_artifacts/p17_pic1.png)

Logo

## Table 18. Control Register 2

| Addr.          | 7                       | 6                                                                  | 5                                                                  | 4                                                                  | 3                                                                  | 2                                                                  | 1                                                                  | 0                                                                  |
|----------------|-------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|
| 0BH            | SOFT_RS T               | SELF_TEST                                                          | -                                                                  | -                                                                  | RNG<1:0>                                                           | SET/RESET MODE<1:0>                                                | SET/RESET MODE<1:0>                                                | SET/RESET MODE<1:0>                                                |
| Reg.           | Reg.                    | Definition                                                         | 00                                                                 | 01                                                                 | 10                                                                 | 11                                                                 | 11                                                                 | 11                                                                 |
| SET/RESET MODE | Set and reset mode ctrl | Set and reset on                                                   | Set and reset on                                                   | Set only on                                                        | Set and reset off                                                  | Set and reset off                                                  | Set and reset off                                                  | Set and reset off                                                  |
| RNG            | Full Range              | 30Guass                                                            | 12Guass                                                            | 8Guass                                                             | 2Guass                                                             | 2Guass                                                             | 2Guass                                                             | 2Guass                                                             |
| SELF_TEST      | Self test               | 1: self test enable, auto clear after the data is updated          | 1: self test enable, auto clear after the data is updated          | 1: self test enable, auto clear after the data is updated          | 1: self test enable, auto clear after the data is updated          | 1: self test enable, auto clear after the data is updated          | 1: self test enable, auto clear after the data is updated          | 1: self test enable, auto clear after the data is updated          |
| SOFT_RST       | Soft reset              | 1: Soft reset, restore default value of all registers, 0: no reset | 1: Soft reset, restore default value of all registers, 0: no reset | 1: Soft reset, restore default value of all registers, 0: no reset | 1: Soft reset, restore default value of all registers, 0: no reset | 1: Soft reset, restore default value of all registers, 0: no reset | 1: Soft reset, restore default value of all registers, 0: no reset | 1: Soft reset, restore default value of all registers, 0: no reset |

![figure](QMC5883P_Datasheet_RevE_artifacts/p18_pic1.png)

Logo

## ORDERING INFORMATION

| Ordering Number   | Operating Temperature   | Package   | Packaging                     |
|-------------------|-------------------------|-----------|-------------------------------|
| QMC5883P-TR       | -40°C ~ 105°C           | LGA-16    | Tape and Reel: 3k pieces/reel |

![figure](QMC5883P_Datasheet_RevE_artifacts/p18_pic2.png)

Icon

## Caution

This part is sensitive to damage by electrostatic discharge. Use ESD precautionary procedures when touching, removing or inserting.

## CAUTION: ESDS CAT. 1B

## FIND OUT MORE

For more information on QST's Magnetic Sensors contact us at 86-21-69517300.

The application circuits herein constitute typical usage and interface of QST product. QST does not provide warranty or assume liability of customer-designed circuits derived from this description or depiction.

QST reserves the right to make changes to improve reliability, function or design. QST does not assume any liability arising out of the application or use of any product or circuit described herein; neither does it convey any license under its patent rights nor the rights of others.

U.S. Patents 4,441,072, 4,533,872, 4,569,742, 4,681,812, 4,847,584 and 6,529,114 apply to the technology described.

China Patents 201210563667.3, 201210563956.3, 201210563952.5, 201210563687.0, 201310403912.9, 201410027189.3, 201410027240.0, 201410027085.2 and 201410085278.3 apply to the technology described.
---

## Source notes
- Source: `QST/QMC5883P_Datasheet_RevE.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `QMC5883P_Datasheet_RevE_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  1
~~~~

### Supplement page 2

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  2
~~~~

### Supplement page 3

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  3
~~~~

### Supplement page 4

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  4
~~~~

### Supplement page 5

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  5
~~~~

### Supplement page 6

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  6
~~~~

### Supplement page 7

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  7
~~~~

### Supplement page 8

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  8
~~~~

### Supplement page 9

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  9
~~~~

### Supplement page 10

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  10
~~~~

### Supplement page 11

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  11
~~~~

### Supplement page 12

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  12
~~~~

### Supplement page 13

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  13
~~~~

### Supplement page 14

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  14
~~~~

### Supplement page 15

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  15
~~~~

### Supplement page 16

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  16
~~~~

### Supplement page 17

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  17
~~~~

### Supplement page 18

~~~~text
   www.qstcorp.com   QST-PD-B002-22 Datasheet   Rev: E
The information contained herein is the exclusive property of QST, and shall not be distributed, reproduced, or disclosed in whole or in part without prior written permission of QST.  18
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
and signal condition ASIC into one silicon chip. This Land Grid Array package (LGA)
technology. Along with the custom-designed 16-bit ADC ASIC, it offers the
and temperature compensations. QMC5883P enables 1° to 2° compass heading accuracy.  The I²C serial bus allows for
 16 Bit ADC With Low Noise AMR Sensors Achieves
 I2C Interface with Standard and Fast Modes    Enables Low-Cost Functionality Test After Assembly in
~~~~

### Count supplement page 2

~~~~text
5.4  Communication Bus Interface I2C and Its Addresses ............................................................................................. 10
8  I2C COMMUNICATION PROTOCOL .................................................................................................................................. 13
8.1  I2C Timings ............................................................................................................................................................ 13
8.2  I2C R/W Operation ................................................................................................................................................. 14
~~~~

### Count supplement page 3

~~~~text
VDD GND SCK SDA
bridge
MUX
PGA
conditioning
Selftest Reference
Driver CLKGEN
POR
NVM I2C
C1
Table 1.  Block Function
I2C Interface logic data I/O
~~~~

### Count supplement page 4

~~~~text
uA ODR=50Hz  85/310  ODR=100Hz  150/600
~~~~

### Count supplement page 6

~~~~text
1 SCK I CMOS I2C clock
16 SDA I/O CMOS I2C data
~~~~

### Count supplement page 8

~~~~text
Note: R1/R2 selection guide: 2.7Kohm for a short I2C bus length (less than 10 cm), and 4.7Kohm for a bus length
The following is the recommend printed circuit board (PCB) footprint for the QMC5883P. Due to the fine pitch of
~~~~

### Count supplement page 10

~~~~text
I2C Command
5.4 Communication Bus Interface I2C and Its Addresses
such as the processor. Control of this device is carried out via I²C.
This device is compliant with I²C Bus Specification. As an I²C compatible device, this device has a 7-bit serial
address and supports I²C protocols.  This device supports standard and fast speed modes, 100kHz and 400kHz,
The default I2C address for QMC5883P is 2CH.
If more I2C address options are required, please contact factory.
~~~~

### Count supplement page 11

~~~~text
through I2C commands of changing mode bits. The default mode is Suspend Mode.
hold on by a lower power LDO, I2C interface is active and all register read and write are allowed. There is
~~~~

### Count supplement page 12

~~~~text
(4) Read data Register 01H ~ 06H, recording as datax1/datay1/dataz1
(7) Read data Register 01H ~ 06H, recording as datax2/datay2/dataz2
~~~~

### Count supplement page 13

~~~~text
8. I2C COMMUNICATION PROTOCOL
8.1 I2C Timings
Below table and graph describe the I2C communication protocol times
tf fall time of both SDA and SCL
~~~~

### Count supplement page 14

~~~~text
8.2.1 Abbreviation
SACK Acknowledged by slave
NACK Not acknowledged by master
~~~~
