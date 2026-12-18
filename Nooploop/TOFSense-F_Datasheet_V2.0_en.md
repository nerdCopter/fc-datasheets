![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p1_pic1.png)

Logo

## TOFSense-F Datasheet V2.0

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p1_pic2.png)

Other

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p1_pic3.png)

Other

Language:

English

Firmware:

V1.1.9

Product Series:

TOFSense-F, TOFSense-F P, TOFSense-F2 Mini, TOFSense-F2, TOFSense-F2 P,

TOFSense-F2 PH

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p2_pic1.png)

Logo

## Catalogue

| Catalogue                   |   2 |
|-----------------------------|-----|
| Disclaimer                  |   3 |
| 1 Introduction              |   4 |
| 1.1 Product Overview        |   4 |
| 1.2 Product Interface       |   5 |
| 1.3 Technology Overview     |   6 |
| 1.4 Functional Overview     |   6 |
| 2 Typical Specifications    |   7 |
| 3 Functional Description    |   8 |
| 3.1 ID                      |   8 |
| 3.2 Interface               |   8 |
| 3.2.1 UART                  |   8 |
| 3.2.2 IIC                   |   8 |
| 3.3 IIC Address             |   8 |
| 3.4 I/O Output Mode         |   8 |
| 3.5 Distance Status         |   8 |
| 3.6 Signal Strength         |   9 |
| 3.7 Range Precision         |   9 |
| 3.8 FOV                     |   9 |
| 3.9 Mode Switch             |   9 |
| 4 Typical Performance       |   9 |
| 4.1 Test Condition          |   9 |
| 4.2 Result                  |  10 |
| 5 Protocol                  |  11 |
| 5.1 Composition             |  11 |
| 5.2 Endian                  |  11 |
| 5.3 Type                    |  11 |
| 5.4 Description             |  12 |
| 6 Firmware                  |  12 |
| 7 Software                  |  12 |
| 8 Mechanical Specifications |  12 |
| 8.1 Size                    |  12 |
| 8.2 Figure                  |  14 |
| 9 Abbreviation and Acronyms |  15 |
| 10 Update Log               |  15 |
| 11 Further Information      |  16 |

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p3_pic1.png)

Logo

## Disclaimer

## Document Information

Nooploop reserves the right to change product specifications without notice. As far as possible changes to functionality and specifications will be issued in product specific errata sheets or in new versions of this document. Customers are advised to check with Nooploop for the most recent updates on this product.

## Life Support Policy

Nooploop products are not authorized for use in safety-critical applications (such as life support) where a failure of the Nooploop product would cause severe personal injury or death. Nooploop customers using or selling Nooploop products in such a manner do so entirely at their own risk and agree to fully indemnify Nooploop and its representatives against any damages arising out of the use of Nooploop products in such safety-critical applications.

## Regulatory Approvals

The TOFSense-F series sensors, as supplied from Nooploop, has not been certified for use in any particular geographic region by the appropriate regulatory body governing radio emissions in that region although it is capable of such certification depending on the region and the manner in which it is used. All products developed by the user incorporating the TOFSense-F series sensors must be approved by the relevant authority governing radio emissions in any given jurisdiction prior to the marketing or sale of such products in that jurisdiction and user bears all responsibility for obtaining such approval as needed from the appropriate authorities.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic1.png)

Logo

## 1 Introduction

## 1.1 Product Overview

## TOFSense-F Datasheet

## Overview

TOFSense-F/F2 series are single-point laser ranging sensors based on TOF (Time of Flight) technology. Ranging distance from 5cm to 50m, a distance resolution of 1mm, a maximum data update frequency of 350Hz, and a FOV (Field of View) of 1~3°. They support UART, IIC communication, and I/O complementary level output. In UART mode, they support both active output and query output.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic2.png)

Other

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic3.png)

Other

## Key Features

- Based on TOF (time-of-flight) laser ranging technology
- Ranging Range: 5cm~50m
- Measurement Resolution:1mm
- Typical Ranging Accuracy: ±3.0cm
- Standard Deviation: 1.7cm@1.0m
- Field of View(FOV)1~3°
- Supports UART, IIC, I/O communication
- UART, IIC, and I/O share the same interface
- Supports both active and query output in UART mode
- Power Supply: 4.3~5.2V
- 750~830nm laser meets the Class2 standard specified in IEC 60825-1:2014 Edition 3
- Ambient light immunity up to approximately 100K LUX illumination

## Applications

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic4.png)

Other

Robot Obstacle Avoidance

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic5.png)

Other

Personnel Detection

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic6.png)

Other

Detection and Measurement

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic7.png)

Other

Hydraulic Level Detection

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p4_pic8.png)

Other

UAV Altitude Hold

- High-speed measurement and safety monitoring in transportation and industrial automation fields
- Other scenarios

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p5_pic1.png)

Logo

## 1.2 Product Interface

The UART interface pinout is abbreviated as "V G R T" corresponding to VCC, GND, RX, TX (Note: In UART communication, the TX and RX of both sides should be cross-connected, i.e., module 1's TX is connected to module 2's RX, and module 1's RX is connected to module 2's TX).

The wire sequence of the IIC interface is abbreviated as "V G D C" corresponding to VCC, GND, IIC\_SDA, IIC\_SCL.

I/O interface shares the same interface, and the wire sequence is "V G H L" corresponding to VCC, GND, I/O\_H, and I/O\_L in the order indicated in the diagram.

Where VCC is the power supply and GND is the ground.

Note: The figures do not represent the actual size, please refer to Chapter 8 for the actual size.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p5_pic2.png)

Cad drawing

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p5_pic3.png)

Cad drawing

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p5_pic4.png)

Cad drawing

Figure 1: GH1.25 Female Connector Interface

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p6_pic1.png)

Logo

Figure 2: GH1.25 4P Actual Line Sequence of Female Connector Interface(Left), Terminal Interface(Right)

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p6_pic2.png)

Natural image

Figure 3: TOF Ranging Principle Illustration

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p6_pic3.png)

Natural image

## 1.3 Technology Overview

TOF is an absolute distance detection technology where the sensor emits modulated near-infrared light, which reflects off an object. The sensor calculates the distance to the object by measuring the time difference or phase difference between light emission and reflection, generating depth information. Compared to binocular and 3D structured light solutions, TOF offers longer working distances, wider application scenarios, and higher accuracy at longer ranges. Therefore, it is commonly used in applications such as personnel proximity detection, robot obstacle avoidance, and camera autofocus.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p6_pic4.png)

Other

## 1.4 Functional Overview

TOFSense-F/TOFSense-F2 series can meet the needs of various scenarios and can output information such as distance measurement value "dis", distance status "dis status", signal strength "signal strength", and ranging accuracy "range\_precision".

Output method: In UART mode, TOFSense-F/TOFSense-F2 supports both active out and query output. In IIC mode, the host sends a read parameter frame to read the slave data. Active output means the module continuously sends measurement data frames on its own, with a default frequency of 50Hz and a maximum of 350Hz. Query output means that each time the module receives a query frame, it will output a measurement data frame.

Connection method: TOFSense-F/TOFSense-F2 supports UART, IIC, and I/O output methods, all of which use the same physical interface. In UART output, it supports active and query output for a single module. In IIC mode, it supports reading and writing parameters for a single module. In I/O mode, it can output complementary levels.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p7_pic1.png)

Logo

## 2 Typical Specifications

Table 1:Typical Specifications

| Parameters - Product Model   | Typical - TOFSense-F                                              | Typical - TOFSense-F P                                                 | Typical - TOFSense-F2 Mini                          | Typical - TOFSense-F2                                | Typical - TOFSense -F2 P                             | Typical - TOFSense-F2 PH                             |
|------------------------------|-------------------------------------------------------------------|------------------------------------------------------------------------|-----------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|
| Product Weight: g            | 7.5                                                               |                                                                        | 1                                                   | 7.5                                                  |                                                      | *                                                    |
| Dimensions: mm1              | 22.7*28.0*13.6                                                    |                                                                        | 19.0*12.0*10.3                                      | 22.7*28.0*13.6                                       | 31.0*24.1*16.6                                       |                                                      |
| Communication Interface2     | UART                                                              | UART                                                                   | UART                                                | UART                                                 | UART                                                 | UART                                                 |
| Communication Interface2     | UART                                                              | IIC                                                                    | IIC                                                 | IIC                                                  | IIC                                                  | IIC                                                  |
| Communication Interface2     | UART                                                              | I/O                                                                    | I/O                                                 | I/O                                                  | I/O                                                  | I/O                                                  |
| IIC Default Slave Address    |                                                                   | 0x08                                                                   | 0x08                                                | 0x08                                                 | 0x08                                                 | 0x08                                                 |
| Refresh Rate: Hz             | 350                                                               | 50                                                                     | 100                                                 | 100                                                  | 100                                                  | 100                                                  |
| Typical Ranging Distance: m  | 0.05~15.0                                                         | 0.05~25.0                                                              | 0.02~7.8                                            | 0.05~25.0                                            | 0.05~50.0                                            | 0.05~50.0                                            |
| Typical Ranging Accuracy3    | Accuracy ±6cm[@0.05.3]m ±5%@[3.15]m                               | Accuracy 3%@[0.05.25]m                                                 | Accuracy ±4cm[@0.02.7]m                             | Accuracy ±3.0cm[@0.05.25]m                           | Accuracy ±3.0cm[@0.05.50]m                           | Accuracy ±3.0cm[@0.05.50]m                           |
| Typical Ranging Accuracy3    | Standard Deviation <2.0cm[@0.05.3]m <5.0cm[@3.7]m <15.0cm[@7.15]m | Standard Deviation <5.0cm[@0.05.10]m <10.0cm[@10.20]m <15.0cm[@20.25]m | Standard Deviation <2.0cm[@0.02.1]m <8.7cm[@1.7.8]m | Standard Deviation <1.0cm[@0.05.10]m <6.0cm[@10.25]m | Standard Deviation <1.0cm[@0.05.10]m <6.0cm[@10.50]m | Standard Deviation <1.0cm[@0.05.10]m <6.0cm[@10.50]m |
| Wavelength: mm4              | 750~830                                                           | 940                                                                    | 905                                                 | 905                                                  | 905                                                  | 905                                                  |
| Ambient Light Immunity       | About 100K LUX                                                    | About 100K LUX                                                         | About 100K LUX                                      | About 100K LUX                                       | About 100K LUX                                       | About 100K LUX                                       |
| Field of View (FOV): Degrees | 1~2°                                                              | 2~3°                                                                   | 1~2°                                                | 1~2°                                                 | 1~2°                                                 | 1~2°                                                 |
| Supply Voltage:V3            | [4.3.5.2]                                                         | [4.3.5.2]                                                              | [4.3.5.2]                                           | [4.3.5.2]                                            | [4.3.5.2]                                            | [4.3.5.2]                                            |
| Power Consumption: mW        | 610                                                               | 100                                                                    | 250                                                 | 250                                                  | 250                                                  | 250                                                  |
| Operating Temperature: °C6   | [-10.60]                                                          | [-10.60]                                                               | [-10.60]                                            | [-10.60]                                             | *                                                    | *                                                    |
| IP Rating                    | *                                                                 | *                                                                      | *                                                   | *                                                    | IP68                                                 | IP68                                                 |

1 Length * Width * Height, please refer to Chapter 8 for detailed dimensions.

2 The interface can serve as UART, IIC, and IO interfaces simultaneously, with a TTL signal line level of 3.3V. The default UART baud rate is 921600.

3 The data was obtained based on the experiment in Chapter 4.

4 750-830nm laser complies with the Class2 standard specified in IEC 60825-1:2014 3rd edition, and is currently under review for the 940 and 905 bands

3 UART active output, power supply voltage 5.0V.

6 The data was obtained through actual environmental testing, and actual use should be based on the working environment.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p8_pic1.png)

Logo

## 3 Functional Description

## 3.1 ID

ID is a variable set to distinguish between different sensors.

## 3.2 Interface

TOFSense-F/F2 series supports configuration for UART, IIC, and I/O communication modes.

## 3.2.1 UART

In serial communication, the baud rate setting range is as shown in Table 2.

Table 2: UART Baudrate Parameter List (Unit: bps)

| UART_Baudrate                                | Note                       |
|----------------------------------------------|----------------------------|
| 4800,9600,14400,19200,38400,43000,57600,7680 | Default baud rate: 921600. |
| 0,115200,230400,460800,921600,1000000,120000 | Default baud rate: 921600. |
| 0,1500000,20000000,3000000                   |                            |

## 3.2.2 IIC

In IIC output mode, the baud rate setting range is as shown in Table 3.

Table 3: IIC Baudrate Parameter List

| IIC_Baudrate         | Note                                                      |
|----------------------|-----------------------------------------------------------|
| The maximum is 400K. | The highest baud rate is 400Kbps, determined by the host. |

## 3.3 IIC Address

The IIC slave address of the current module. The setting range is as shown in Table 4.

Table 4: IIC Address Parameter List

| IIC_Address   | Note                                                                                                                                                                                                                                                                                                                             |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0x08-0x77     | The default address is 0x08 (7-bit address). The slave address is 0x08 + module ID, which can be changed by changing the module ID parameter. Pay attention to shift and add read-write bits when communicating, that is, when the address is 0x08, the byte with the read-write bit to be sent is 0x10 (write) and 0x11 (read). |

## 3.4 I/O Output Mode

In this mode, the module can output two complementary high and low levels that vary according to the distance hysteresis interval.

## 3.5 Distance Status

The module can output the current distance status, and the user can process the data based on the distance status. The meaning of the distance status is as shown in Table 5.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p9_pic1.png)

Logo

Table 5: Distance Status Meaning

|   Value | TOFSense-F/F2 Series             |
|---------|----------------------------------|
|       0 | Measurement distance is invalid. |
|       1 | Measurement distance is valid.   |

## 3.6 Signal Strength

Indicates the strength of the current return signal, with larger values indicating a stronger return signal. At the same distance from the object being measured, the different reflectivity of the surface of the object being measured can lead to changes in signal intensity. The higher the reflectivity, the greater the signal intensity, and vice versa.

## 3.7 Range Precision

At the same distance from the object being measured, the different reflectivity of the surface of the object being measured can lead to changes in signal intensity. The higher the reflectivity, the greater the signal intensity, and vice versa.

## 3.8 FOV

The size of the FOV field of view determines the field of view of the TOFSense-F/TOFSense-F P/TOFSense-F2 P/TOFSense-F2 PH, The module's field of view is 1~2°. The field of view of the TOFSense F2 Mini module is 2-3 °.

## 3.9 Mode Switch

If the module is in UART mode, you can connect to NAssistant to switch to IIC or I/O mode. If the module is in IIC mode, you need to send a command to the module through IIC communication to switch back to UART mode. In addition, if there is no IIC test environment or if it is switched to I/O mode, you can refer to the FAQ section in the user manual, switch back to UART mode by sending a serial command immediately after power-on of the module.

## 4 Typical Performance

## 4.1 Test Condition

Table 6: Test Parameter Configuration

| Name                    | Content                                 | Note   |
|-------------------------|-----------------------------------------|--------|
| Hardware                | TOFSense-F                              | *      |
| Temperature: °C         | [10,40]                                 | *      |
| Location                | Nooploop 3rd Experiment Base (Shenzhen) | *      |
| Time                    | 202208                                  | *      |
| Environment             | Indoor open space                       | *      |
| Working Mode            | UART active output                      | *      |
| FOV: °                  | 1~2                                     | *      |
| Power Supply Voltage: V | 5                                       | *      |
| Refresh Rate: Hz.       | 50                                      | *      |

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p10_pic1.png)

Logo

In this configuration, the node periodically outputs measurement data, samples measurement at a certain distance interval, and each measurement time is 1 minute. Data recording and export can be done through NAssistant.

Definition error:

Error = Measure\_Value - Real\_Value

Measure\_Value --- Measuring distance

Real\_Value

--- Actual distance

Defined standard deviation std:

$$\text{std}=\sqrt{\frac{1}{N-1}\sum_{l=1}^{N}|A_{i}-\mu|^{2}}$$

N --- Number of sampling points

A --- A random variable consisting of N sampled values

$$\mu=\frac{1}{N}\sum_{i=1}^{N}A_{i}$$

## 4.2 Result

The final result of the TOFSense-F data is shown in Figure 4, based on the above conditions for processing the measurement data.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p10_pic2.png)

Line chart

a. Measurement Value and True Value Curve

b. Error and Standard Deviation Curve

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p10_pic3.png)

Line chart

Figure 4: TOFSense-F Test Results

According to the experimental results, the calculation is shown in Table 7.

Table 7: TOFSense-F Accuracy Parameters

|   Blind Area(cm) |   Farthest Distance (m) | Accuracy       | Standard Deviation (cm)   |
|------------------|-------------------------|----------------|---------------------------|
|              5.0 |                    15.0 | ±6cm@[0.05,3]m | <2.0@[0.05,3]m            |
|              5.0 |                    15.0 | ±5%@[3,15]m    | <5.0@[3,7]m               |
|              5.0 |                    15.0 | ±5%@[3,15]m    | <15.0@[7,15]m             |

The final result of the TOFSense-F P data is shown in Figure 5.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p11_pic1.png)

Logo

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p11_pic2.png)

Line chart

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p11_pic3.png)

Line chart

Figure 5: TOFSense-F P Test Results

According to the experimental results, as shown in Table 8.

Table 8: TOFSense-F P Accuracy Parameters

|   Blind Area(cm) |   Farthest Distance (m) | Accuracy       | Standard Deviation (cm)   |
|------------------|-------------------------|----------------|---------------------------|
|              5.0 |                    25.0 | 3% @[0.05.25]m | <5.0@[0.05.10]m           |
|              5.0 |                    25.0 | *              | <10.0@(10.20]m            |
|              5.0 |                    25.0 | *              | <15.0@(20.25]m            |

## 5 Protocol

The data communication format of TOFSense F/F2 series modules follows the NLink protocol. Please refer to the user manual for details.

## 5.1 Composition

As shown in Table 9, the protocol consists of Frame Header, Function Mark, Data, and Sum Check. The Frame Header and Function Mark are fixed and unchanged values, Data is the data content being transmitted, and Sum Check is the lowest byte obtained by summing up the Frame Header, Function Mark, and Data (i.e., the sum of all the previous bytes).

Table 9 : Composition of Protocol

| Frame Header   | +   | Function Mark   | +   | Data   | +   | Sum Check   |
|----------------|-----|-----------------|-----|--------|-----|-------------|

## 5.2 Endian

NLink follows Little-endian principle, meaning that the low byte comes first and the high byte comes later.

## 5.3 Type

Fixed length protocol: A protocol with fixed length.

Variable-length protocol: A protocol with varying length.

The NLink protocol consists of both fixed-length and variable-length protocols, meeting the needs of different scenarios.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p12_pic1.png)

Logo

## 5.4 Description

Table 10: NLink Protocol Content Overview

| Protocol                   | Type            | Description                                                                                                   |
|----------------------------|-----------------|---------------------------------------------------------------------------------------------------------------|
| NLINK_TOFSENSE_FRAME0      | Fixed-length    | UART output protocol, which includes node timestamp, distance, distance status, and signal strength.          |
| NLINK_TOFSENSE_READ_FRAME0 | Fixed-length    | UART read protocol, content includes node ID.                                                                 |
| NLINK_TOFSENSE_IIC_FRAME0  | Variable length | IIC communication protocol, which includes distance, distance status, signal strength, and other information. |

## 6 Firmware

The format of the officially released firmware version number is VA.B.C, and the format of the test-released firmware version number is VA.B.C.BetaD. Currently, firmware online upgrades are not supported.

## 7 Software

NAssistant is the debugging software that comes with the TOFSense-F/F2. Its main functions are: configuration debugging, status display, and functional application.

Configuration debugging: used to configure node-related parameters, such as ID, working mode, baud rate, etc.

Functional application: used for application development, such as data import and export, distance waveform storage, historical data playback, etc.

## 8 Mechanical Specifications

## 8.1 Size

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p13_pic1.png)

Logo

Figure 6: TOFSense-F2 PH Dimensions, Unit: mm

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p13_pic2.png)

Cad drawing

Figure 7: TOFSense-F2 Mini Dimensions, Unit: mm

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p13_pic3.png)

Cad drawing

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic1.png)

Logo

Figure 8: TOFSense-F/TOFSense-F P/TOFSense-F2/TOFSense-F2 P Dimensions, Unit: mm

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic2.png)

Cad drawing

Note: The actual size may vary according to the manufacturing process and measurement method. Please refer to the actual product.

## 8.2 Figure

Note: The product images do not represent the actual size, the actual size can be found in section 8.1.

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic3.png)

Natural image

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic4.png)

Natural image

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic5.png)

Natural image

Figure 9: TOFSense-F(Silver Dot)/TOFSense-F P(Gold Dot)/TOFSense-F2(Silver Circle)/TOFSense-F2 P(Gold Circle)

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic6.png)

Natural image

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic7.png)

Natural image

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p14_pic8.png)

Natural image

Figure 10: TOFSense-F2 Mini

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p15_pic1.png)

Logo

## 9 Abbreviation and Acronyms

Table 11: Abbreviation and Acronyms

| Abbreviation   | Full Title                                  |
|----------------|---------------------------------------------|
| TOF            | Time of Flight                              |
| FOV            | Field of View                               |
| UART           | Universal Asynchronous Receiver/Transmitter |
| IIC            | Inter-Integrated Circuit                    |

## 10 Update Log

Table 12: Update Log

|   Version | Firmware Version   |     Data | Description                                                                                                           |
|-----------|--------------------|----------|-----------------------------------------------------------------------------------------------------------------------|
|       1.0 | 1.0.5              | 20210918 | 1. Released the initial version of the manual                                                                         |
|       1.1 | 1.1.7              | 20220926 | 1. Added accuracy and other test data 2. Optimized some description 3. Corrected dimensional drawing errors           |
|       1.2 | 1.1.8              | 20230404 | 1. Optimized some description                                                                                         |
|       1.3 | 1.1.9              | 20240224 | 1. Added TOFSense F Mini/TOFSense F Pro model and dimension diagram 2. Optimized layout 3. Optimized some description |
|       1.4 | 1.1.9              | 20240326 | 1. Revised some description 2. Modified some product names                                                            |
|       1.5 | 1.1.9              | 20240402 | 1. Added TOFSense F2 series 2. Added refresh rates for each model                                                     |
|       1.6 | 1.1.9              | 20240529 | 1. Optimized some description                                                                                         |
|       2.0 | 1.1.9              | 20240703 | 1. Added TOFSense F2 Mini physical image, updated TOFSense F2 Mini size diagram                                       |

![figure](TOFSense-F_Datasheet_V2.0_en_artifacts/p16_pic1.png)

Logo

## 11 Further Information

Company:

SZ Nooploop Technology Co.,Ltd.

Address:

District, Shenzhen

Email:

sales@nooploop.com

Tel:

+86 0755-86680090

Website:

www.nooploop.com
---

## Source notes
- Source: `Nooploop/TOFSense-F_Datasheet_V2.0_en.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `TOFSense-F_Datasheet_V2.0_en_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 2

~~~~text
Copyright©2024Nooploop.AllRightsReserved. Catalogue
~~~~

### Supplement page 3

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 3
~~~~

### Supplement page 4

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 4
~~~~

### Supplement page 5

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 5
~~~~

### Supplement page 6

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 6
Figure2:GH1.254PActualLineSequenceofFemaleConnectorInterface(Left),TerminalInterface(Right)
~~~~

### Supplement page 7

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 7
<10.0cm@(10,20]m
<15.0cm@(20,25]m
Wavelength:nm4 750~830 940 905
[-10,60] *
4 750-830nm lasercomplieswith theClass2 standardspecifiedin IEC 60825-1:20143rdedition,andiscurrentlyunderreview forthe940 and
~~~~

### Supplement page 8

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 8
0,1500000,2000000,3000000
~~~~

### Supplement page 9

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 9
~~~~

### Supplement page 10

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 10
~~~~

### Supplement page 11

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 11
* <10.0@(10,20]m
* <15.0@(20,25]m
~~~~

### Supplement page 12

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 12
~~~~

### Supplement page 14

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 14
Figure9:TOFSense-F(SilverDot)/TOFSense-FP(GoldDot)/TOFSense-F2(SliverCircle)/TOFSense-F2P(GoldCircle)
~~~~

### Supplement page 15

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 15
~~~~

### Supplement page 16

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 16
Address: A2-218, Peihong building, No.1, Kehui Road, Science Park community, Yuehai street, Nanshan
Tel:+860755-86680090
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
Product Series:TOFSense-F,TOFSense-FP,TOFSense-F2Mini,TOFSense-F2,TOFSense-F2P,
TOFSense-F2PH
~~~~

### Count supplement page 2

~~~~text
Disclaimer..........................................................................................................................................3
1Introduction....................................................................................................................................4
1.1ProductOverview................................................................................................................4
1.2ProductInterface.................................................................................................................5
1.3TechnologyOverview.........................................................................................................6
1.4FunctionalOverview...........................................................................................................6
2TypicalSpecifications....................................................................................................................7
3FunctionalDescription...................................................................................................................8
3.1ID.........................................................................................................................................8
3.2Interface...............................................................................................................................8
3.2.1UART.......................................................................................................................8
3.2.2IIC.............................................................................................................................8
3.3IICAddress..........................................................................................................................8
3.4I/OOutputMode.................................................................................................................8
3.5DistanceStatus....................................................................................................................8
3.6SignalStrength....................................................................................................................9
3.7Range Precision...................................................................................................................9
3.8FOV.....................................................................................................................................9
3.9ModeSwitch........................................................................................................................9
4TypicalPerformance......................................................................................................................9
4.1TestCondition.....................................................................................................................9
4.2Result.................................................................................................................................10
5Protocol.........................................................................................................................................11
5.1Composition......................................................................................................................11
5.2Endian................................................................................................................................11
5.3Type...................................................................................................................................11
5.4Description........................................................................................................................12
6Firmware.......................................................................................................................................12
7Software........................................................................................................................................12
8MechanicalSpecifications............................................................................................................12
8.1Size....................................................................................................................................12
8.2Figure.................................................................................................................................14
9AbbreviationandAcronyms.........................................................................................................15
10UpdateLog.................................................................................................................................15
11FurtherInformation....................................................................................................................16
~~~~

### Count supplement page 3

~~~~text
Nooploopreserves the right to change product specifications withoutnotice. As far aspossible changes
Nooploopproducts arenotauthorized for usein safety-critical applications(such aslife support) where
productsinsuchsafety-criticalapplications.
regionalthough itiscapableofsuch certification dependingonthe regionand the manner inwhich itis
suchapprovalasneededfromthe appropriateauthorities.
~~~~

### Count supplement page 4

~~~~text
Introduction
1 Introduction
basedonTOF(TimeofFlight)technology. Rangingdistance
bothactive outputandqueryoutput.
 BasedonTOF(time-of-flight) laserranging
 RangingRange:5cm~50m
 MeasurementResolution:1mm
 TypicalRangingAccuracy: ±3.0cm
 StandardDeviation:1.7cm@1.0m
 FieldofView(FOV)1~3°
 SupportsUART,IIC,I/Ocommunication
 UART,IIC,andI/Osharethesame interface
UARTmode
 PowerSupply:4.3~5.2V
specifiedinIEC60825-1:2014Edition3
100KLUXillumination
RobotObstacleAvoidance PersonnelDetection
DetectionandMeasurement HydraulicLevelDetection
UAVAltitudeHold
transportationandindustrialautomationfields
 Otherscenarios
~~~~

### Count supplement page 5

~~~~text
isconnectedtomodule 2'sRX, andmodule1'sRXisconnectedtomodule 2'sTX).
GND,I/O_H,andI/O_Lintheorderindicatedinthe diagram.
WhereVCC isthe powersupplyandGNDistheground.
Note:Thefiguresdonotrepresentthe actualsize, pleaserefertoChapter8forthe actualsize.
Figure1:GH1.25FemaleConnectorInterface
~~~~

### Count supplement page 6

~~~~text
TOFisan absolute distance detection technology where the sensor emits modulated near-infrared light,
applicationssuchaspersonnelproximitydetection,robotobstacleavoidance, andcameraautofocus.
Figure3:TOFRangingPrincipleIllustration
andrangingaccuracy"range_precision".
Outputmethod:InUART mode,TOFSense-F/TOFSense-F2supportsbothactive outand queryoutput.
outputameasurementdataframe.
which use the same physicalinterface. InUART output, itsupportsactive and queryoutput for a single
canoutputcomplementarylevels.
~~~~

### Count supplement page 7

~~~~text
TypicalSpecifications
Table1:TypicalSpecifications
Product Model TOFSense-F TOFSense-FP
ProductWeight:g 7.5 1 7.5 *
CommunicationInterface2
IIC Default SlaveAddress 0x08
RefreshRate:Hz 350 50 100
TypicalRanging
TypicalRanging
StandardDeviation
AmbientLightImmunity About100K LUX
FieldofView(FOV):
SupplyVoltage:V5 [4.3,5.2]
PowerConsumption:mW 610 100 250
OperatingTemperature:
IPRating * IP68
1 Length *Width *Height,pleaserefertoChapter8fordetailed dimensions.
2 TheinterfacecanserveasUART, IIC, andIO interfacessimultaneously, with aTTLsignalline level of3.3V.Thedefault UART baudrateis
3 Thedatawasobtained basedontheexperiment inChapter4.
905bands
5 UART active output,powersupply voltage5.0V.
6 Thedatawasobtained throughactualenvironmental testing,andactualuseshould bebasedontheworkingenvironment.
~~~~

### Count supplement page 8

~~~~text
FunctionalDescription
IDisavariable settodistinguishbetween differentsensors.
TOFSense-F/F2seriessupportsconfigurationforUART,IIC,andI/Ocommunicationmodes.
Inserialcommunication,the baudratesettingrangeisasshowninTable2.
Table2:UARTBaudrateParameterList(Unit:bps)
Defaultbaudrate:921600。
InIICoutputmode,the baudratesettingrangeisasshown inTable3.
Table3:IICBaudrateParameterList
Themaximumis400K. Thehighestbaudrateis400Kbps,determinedbythehost.
TheIICslaveaddressofthecurrentmodule.Thesettingrangeisasshownin Table4.
Table4:IICAddressParameterList
Thedefaultaddressis0x08(7-bitaddress).Theslaveaddressis0x08+moduleID,whichcan
bechangedbychangingthemoduleIDparameter.Payattentiontoshiftandaddread-writebits
whencommunicating,thatis,whentheaddressis0x08,thebytewiththeread-writebittobe
sentis0x10(write)and0x11(read).
Inthis mode, the module can outputtwo complementary high and lowlevels that vary accordingto the distance
hysteresisinterval.
Themodule canoutputthe currentdistancestatus, andtheusercanprocessthe databasedonthe distancestatus.
Themeaningofthedistancestatusisasshown inTable5.
~~~~

### Count supplement page 9

~~~~text
TypicalPerformance
Table5:DistanceStatusMeaning
0 Measurementdistanceisinvalid.
1 Measurementdistanceisvalid.
measuredcan leadto changes in signalintensity. The higher the reflectivity, the greater the signal intensity, and
viceversa.
At the same distance from the objectbeing measured, the different reflectivity of the surface of the objectbeing
measuredcan leadto changes in signalintensity. The higher the reflectivity, the greater the signal intensity, and
viceversa.
TOFSenseF2Minimoduleis2-3°.
power-onofthemodule.
Table6:TestParameterConfiguration
Hardware TOFSense-F TOFSense-FP *
Location Nooploop3rdExperimentBase(Shenzhen) *
Environment Indooropenspace *
WorkingMode UARTactiveoutput *
PowerSupplyVoltage:V 5 *
RefreshRate:Hz. 50 *
~~~~

### Count supplement page 10

~~~~text
TypicalPerformance
Definitionerror:
Measure_Value ---Measuringdistance
Real_Value ---Actualdistance
Definedstandarddeviationstd:
N ---Numberofsamplingpoints
A ---ArandomvariableconsistingofNsampledvalues
measurementdata.
a.MeasurementValueandTrueValueCurve b.ErrorandStandardDeviationCurve
Figure4:TOFSense-FTestResults
Accordingtothe experimentalresults,the calculationisshown inTable7.
Table7:TOFSense-FAccuracyParameters
ThefinalresultoftheTOFSense-FPdataisshowninFigure 5.
~~~~

### Count supplement page 11

~~~~text
a.MeasurementValueandTrueValueCurve b.ErrorandStandardDeviationCurve
Figure5:TOFSense-FPTestResults
Accordingtothe experimentalresults,asshown inTable8.
Table8:TOFSense-FPAccuracyParameters
theusermanualfordetails.
As shown in Table 9, the protocolconsists ofFrame Header, Function Mark, Data, and Sum Check. The Frame
Headerand Function Markare fixedand unchangedvalues, Data isthe datacontentbeing transmitted, andSum
allthe previousbytes).
Table9:CompositionofProtocol
FrameHeader + FunctionMark + Data + SumCheck
NLinkfollows Little-endianprinciple,meaningthatthe lowbytecomesfirstandthe highbyte comeslater.
Fixed length protocol:Aprotocolwithfixedlength.
Variable-length protocol:Aprotocolwithvaryinglength.
TheNLinkprotocolconsistsofbothfixed-lengthandvariable-lengthprotocols,meetingthe needsofdifferent
~~~~

### Count supplement page 12

~~~~text
Table10:NLinkProtocolContentOverview
UARToutputprotocol,whichincludesnodetimestamp,
distance,distancestatus,andsignalstrength.
NLINK_TOFSENSE_READ_FRAME0 Fixed-length UARTreadprotocol,contentincludesnodeID.
NLINK_TOFSENSE_IIC_FRAME0 Variablelength
IIC communicationprotocol,whichincludesdistance,
distancestatus,signalstrength,andotherinformation.
firmwareversion numberisVA.B.C.BetaD.Currently, firmware online upgrades are not supported.
NAssistantisthe debugging softwarethat comeswith the TOFSense-F/F2.Itsmain functions are:configuration
debugging,statusdisplay, andfunctionalapplication.
storage,historicaldataplayback, etc.
~~~~

### Count supplement page 13

~~~~text
MechanicalSpecifications
Figure6:TOFSense-F2PHDimensions,Unit:mm
Figure7:TOFSense-F2MiniDimensions,Unit:mm
~~~~

### Count supplement page 14

~~~~text
MechanicalSpecifications
Figure8:TOFSense-F/TOFSense-FP/TOFSense-F2/TOFSense-F2PDimensions,Unit:mm
Note:The actualsize mayvaryaccordingtothe manufacturingprocessandmeasurementmethod.
Pleaserefertothe actualproduct.
Note:The productimagesdonotrepresenttheactualsize,the actualsizecanbefoundinsection8.1.
Figure10:TOFSense-F2Mini
~~~~

### Count supplement page 15

~~~~text
AbbreviationandAcronyms
Table11:AbbreviationandAcronyms
TOF TimeofFlight
FOV FieldofView
UART UniversalAsynchronousReceiver/Transmitter
IIC Inter-IntegratedCircuit
Table12:UpdateLog
1.0 1.0.5 20210918 1. Releasedtheinitialversionofthemanual
1. Addedaccuracyandothertestdata
2. Optimizedsomedescription
3. Correcteddimensionaldrawingerrors
1.2 1.1.8 20230404 1. Optimizedsomedescription
1. AddedTOFSenseFMini/TOFSenseFPromodelanddimension
2. Optimizedlayout
3. Optimizedsomedescription
1. Revisedsomedescription
2. Modifiedsomeproductnames
1. AddedTOFSenseF2series
2. Addedrefreshratesforeachmodel
1.6 1.1.9 20240529 1. Optimizedsomedescription
1. AddedTOFSenseF2Miniphysicalimage,updatedTOFsenseF2
Minisizediagram
~~~~

### Count supplement page 16

~~~~text
FurtherInformation
Company:SZNooploopTechnologyCo.,Ltd.
~~~~
