![figure](TOFSense_Datasheet_V3.0_en_artifacts/p1_pic1.png)

Logo

## TOFSense Datasheet V3.0

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p1_pic2.png)

Other

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p1_pic3.png)

Other

Language:

English

Firmware:

V3.0.4

Product Series:

TOFSense, TOFSense-UART, TOFSense S

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p2_pic1.png)

Logo

## Catalogue

| Catalogue                   |   2 |
|-----------------------------|-----|
| Disclaimer                  |   3 |
| 1 Introduction              |   5 |
| 1.1 Product Overview        |   5 |
| 1.2 Product Interface       |   6 |
| 1.3 Technology Overview     |   7 |
| 1.4 Functional Overview     |   7 |
| 2 Typical Specifications    |   8 |
| 3 Functional Description    |   9 |
| 3.1 ID                      |   9 |
| 3.2 Interface               |   9 |
| 3.2.1 UART                  |   9 |
| 3.2.2 CAN                   |   9 |
| 3.3 I/O Output Mode         |   9 |
| 3.4 Signal Strength         |   9 |
| 3.5 FOV                     |   9 |
| 3.6 Function Key            |   9 |
| 3.7 Indicator Light         |  10 |
| 3.8 Distance Status         |  10 |
| 4 Typical Performance       |  11 |
| 4.1 Test Condition          |  11 |
| 4.2 Result                  |  11 |
| 5 Protocol                  |  13 |
| 5.1 Composition             |  13 |
| 5.2 Endian                  |  13 |
| 5.3 Type                    |  13 |
| 5.4 Description             |  13 |
| 6 Firmware                  |  13 |
| 7 Software                  |  13 |
| 8 Mechanical Specifications |  14 |
| 8.1 Size                    |  14 |
| 9 Abbreviation and Acronyms |  15 |
| 10 Update Log               |  15 |
| 11 Further Information      |  16 |

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p3_pic1.png)

Logo

## Disclaimer

## Document Information

Nooploop reserves the right to change product specifications without notice. As far as possible changes to functionality and specifications will be issued in product specific errata sheets or in new versions of this document. Customers are advised to check with Nooploop for the most recent updates on this product.

## Life Support Policy

Nooploop products are not authorized for use in safety-critical applications (such as life support) where a failure of the Nooploop product would cause severe personal injury or death. Nooploop customers using or selling Nooploop products in such a manner do so entirely at their own risk and agree to fully indemnify Nooploop and its representatives against any damages arising out of the use of Nooploop products in such safety-critical applications.

## Regulatory Approvals

The TOFSense series sensors, as supplied from Nooploop currently have the following laser product certifications. Users need to confirm whether these certifications are applicable according to the region where such products are used or sold. All products developed by the user incorporating the TOFSense series sensors must be approved by the relevant authority governing radio emissions in any given jurisdiction prior to the marketing or sale of such products in that jurisdiction and user bears all responsibility for obtaining such approval as needed from the appropriate authorities.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p4_pic1.png)

Logo

## Certification instructions

- TOFSense series products comply with the Class1 standard specified in IEC 60825-1:2014 3rd edition.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p4_pic2.png)

Other

1. Caution - Use of controls or adjustments or performance of procedures other than those specified herein may result in hazardous radiation exposure.
2. According to IEC 60825-1:2014 Safety of laser products - Part 1: Equipment classification and requirements. The maximum output laser power of the product is 50.5uW.
- TOFSense series products comply with the Class 1 laser product standard specified in GB 7247.1-2012.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p4_pic3.png)

Other

1. Attention: If control or adjustment devices are not used according to regulations, or if various steps of operation are not carried out according to regulations, it may cause harmful radiation exposure.
2. According to GB 7247.1-2012 Safety of Laser Products - Part 1: Equipment Classification and Requirements. The maximum output laser power of the product is 50.5uW.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p5_pic1.png)

Logo

## 1 Introduction

## 1.1 Product Overview

## TOFSense Datasheet

## Overview

TOFSense/TOFSense-UART/TOFSense S are laser ranging sensors based on the TOF (time-of-flight) technology. The ranging distance is 3cm~8m, with a distance resolution of 1mm. The data update frequency is 30Hz. The field of view (FOV) is adjustable with a maximum viewing angle of 27°. The sensors support UART, CAN communication, and can output data actively or upon request. They also support cascading multiple sensors for ranging. TOFSense/TOFSense-UART support I/O complementary level output.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p5_pic2.png)

Other

## Key Features

- Based on the TOF (time-of-flight) laser ranging technology

- Measurement range

| TOFSense/UART/S   | 3cm~8m   |
|-------------------|----------|

- Measurement resolution of 1mm

- Typical ranging accuracy

| TOFSense/UART/S   | TOFSense/UART/S   |
|-------------------|-------------------|
| 0.03~1.0m         | ± 1.5cm           |
| 1.0~8.0m          | ± 3.0cm           |

- Standard deviation

| TOFSense/UART/S   | 2.5cm@4.0m   |
|-------------------|--------------|

- Adjustable field of view (FOV), 15~27°
- Supports UART and CAN communication, and partially supports I/O communication

- UART, CAN and I/O share the same interface

- Supports cascading multiple modules

- Active and query output

- One-click firmware upgrade

- 3.7~5.2V@UART/(I/O), 4.2~5.2V@CAN Power supply

- Power consumption is approximately 290mW

- The 940nm laser complies with the Class1 standard specified in IEC 60825-1:2014 3rd edition and the Class 1 laser product standard specified in GB 7247.1-2012

## Applications

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p5_pic3.png)

Other

Robot Obstacle Avoidance

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p5_pic4.png)

Other

Personnel Detection

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p5_pic5.png)

Other

Detection and Measurement

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p5_pic6.png)

Other

Hydraulic Level Detection

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p5_pic7.png)

Other

UAV Altitude Hold

- Step detection

- 1D gesture recognition

- Other scenarios

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p6_pic1.png)

Logo

## 1.2 Product Interface

The wire sequence for the UART interface is abbreviated as "V G R T" corresponding to VCC, GND, RX, and TX in the diagram; (Note: in UART communication, the TX and RX of both sides should be cross-connected, that is, module 1's TX is connected to module 2's RX, and module 1's RX is connected to module 2's TX).

The wire sequence of the CAN interface, as shown in the diagram, is abbreviated as "V G H L" corresponding to VCC, GND, CAN\_H, CAN\_L.

The wire sequence of the I/O interface, as shown in the diagram, is abbreviated as "V G H L" corresponding to VCC, GND, I/O\_H, I/O\_L.

Among them, VCC refers to the power supply, and GND refers to the power ground.

Note: The diagram does not represent the actual size, please refer to Chapter 8 for the actual size.

Figure 1: TOFSense/TOFSense-UART Interface

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p6_pic2.png)

Cad drawing

Figure 2: TOFSense S Interface

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p6_pic3.png)

Cad drawing

The actual terminal wire sequence of TOFSense S product is shown in Figure 3.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p7_pic1.png)

Logo

Figure 3: TOFSense S Actual Interface Wire Sequence

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p7_pic2.png)

Natural image

## 1.3 Technology Overview

TOF is an absolute distance detection technology where the sensor emits modulated near-infrared light, which reflects off an object. The sensor calculates the distance to the object by measuring the time difference or phase difference between light emission and reflection, generating depth information. Compared to binocular and 3D structured light solutions, TOF offers longer working distances, wider application scenarios, and higher accuracy at longer ranges. Therefore, it is commonly used in applications such as personnel proximity detection, robot obstacle avoidance, and camera autofocus. In outdoor environments, near-infrared light from sunlight can affect the measurement effectiveness of the module.

Figure 4: TOF Ranging Principle Illustration

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p7_pic3.png)

Other

## 1.4 Functional Overview

TOFSense/TOFSense-UART/TOFSense S support multiple FOV angle settings, which can meet various scene requirements. It can output distance measurement values distance, distance status, signal strength and other information.

Output method: Supports active output and query output. Active output refers to the module independently and continuously sending measurement data frames at a frequency of 30Hz; The query output refers to the module receiving the query frame and then outputting the measurement data frame.

Connection method: Supports UART and CAN output methods, both of which share the same physical interfaces. Among them, UART output supports active output, query output of a single module, and query output under multiple cascaded connections; CAN output supports active output and query output of a single module, as well as active output and query output under cascading connections of multiple modules. TOFSense/TOFSense UART supports I/O output and can output complementary levels in I/O mode.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p8_pic1.png)

Logo

## 2 Typical Specifications

Table 1: Typical Specifications

| Parameters                   | Typical                                                                                                  | Typical                                                                                                  | Typical                                                                                                  | Note                                                                                                                                         |
|------------------------------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Product Model                | TOFSense                                                                                                 | TOFSense-UART                                                                                            | TOFSense S                                                                                               | *                                                                                                                                            |
| Product Weight: g            | 2.7                                                                                                      |                                                                                                          | 5.8                                                                                                      | *                                                                                                                                            |
| Size: mm                     | 35.8*13.0*8.3                                                                                            | 35.8*13.0*8.3                                                                                            | 35.6*13.0*7.0                                                                                            | Length * Width * Height. Refer to Chapter 8 for detailed dimensions.                                                                         |
| Communication Interface      | UART                                                                                                     | UART                                                                                                     | UART                                                                                                     | The interface can be used as a UART interface at the same time. TTL signal line level is 3.3V. The default baud rate is 921600bps.           |
| Communication Interface      | CAN                                                                                                      | *                                                                                                        | CAN                                                                                                      | The interface can also be used as a CAN interface, and the default baud rate is 1Mbps.                                                       |
| Communication Interface      | I/O                                                                                                      |                                                                                                          | *                                                                                                        | The interface can also be used as an I/O mode interface, and the signal line level is 3.3V.                                                  |
| Cascade Quantity             | UART: 8                                                                                                  | UART: 8                                                                                                  | UART: 8                                                                                                  | The maximum number of cascaded levels supported has been tested.                                                                             |
| Cascade Quantity             | CAN: 7                                                                                                   | CAN: 7                                                                                                   | CAN: 7                                                                                                   | The maximum number of cascaded levels supported has been tested.                                                                             |
| Typical Ranging Range: m     | 0.03~8.00                                                                                                | 0.03~8.00                                                                                                | 0.03~8.00                                                                                                | Data were obtained based on the experiment in Chapter 4.                                                                                     |
| Typical Ranging Accuracy     | Accuracy±1.5cm@[0.03,1.0]m, Standard deviation<0.3cm Accuracy±3.0cm@(1.0,8.0]m, Standard deviation<5.0cm | Accuracy±1.5cm@[0.03,1.0]m, Standard deviation<0.3cm Accuracy±3.0cm@(1.0,8.0]m, Standard deviation<5.0cm | Accuracy±1.5cm@[0.03,1.0]m, Standard deviation<0.3cm Accuracy±3.0cm@(1.0,8.0]m, Standard deviation<5.0cm | Data were obtained based on the experiment in Chapter 4.                                                                                     |
| Wavelength: nm               | 940                                                                                                      | 940                                                                                                      | 940                                                                                                      | Complies with Class 1 standards as defined by IEC 60825-1:2014 3rd edition and Class 1 laser product standards as defined by GB 7247.1-2012. |
| Field Of View (FOV): degrees | 15~27                                                                                                    | 15~27                                                                                                    | 15~27                                                                                                    | Resolution is 1 degree and supports setting X and Y direction offsets.                                                                       |
| Supply Voltage: V            | [3.7.5.2]@UART(I/O), [4.2.5.2]@CAN                                                                       | [3.7.5.2]@UART(I/O), [4.2.5.2]@CAN                                                                       | [3.7.5.2]@UART(I/O), [4.2.5.2]@CAN                                                                       | All communication interface power supplies have electrical connections, and the power supply interface can be any one of the interfaces.     |
| Power Consumption: mW        | 290                                                                                                      | 290                                                                                                      | 290                                                                                                      | In UART active output mode, under the long-range distance measurement mode, the power supply voltage is 5.0V, and the current is 58mA.       |
| Operating Temperature : °C   | [-20.65]                                                                                                 | [-20.65]                                                                                                 | [-20.65]                                                                                                 | The data is obtained from rough testing in actual environment, and actual usage should be based on the working environment.                  |
| Protection Level             | *                                                                                                        | IP66                                                                                                     | IP66                                                                                                     | Protection level                                                                                                                             |

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p9_pic1.png)

Logo

Functional Description

## 3 Functional Description

## 3.1 ID

ID is a variable set to distinguish between different sensors. Used to identify each sensor when cascading multiple sensors together.

## 3.2 Interface

TOFSense series supports configuration for UART, CAN, and I/O communication methods (some models may not support one or both communication methods, the actual supported communication method shall prevail).

## 3.2.1 UART

Under the serial communication, the range of baud rate settings is as shown in Table 2.

Table 2: UART Baudrate Parameter List, Unit:bps

| UART_Baudrate                                                         | Note                      |
|-----------------------------------------------------------------------|---------------------------|
| 115200,230400,460800,921600,1000000,1200000, 1500000,20000000,3000000 | Default baud rate: 921600 |

## 3.2.2 CAN

Under the CAN output mode, the range of baud rate settings is as shown in Table 3.

Table 3: CAN Baudrate Parameter List, Unit:bps

| CAN_Baudrate         | Note                  |
|----------------------|-----------------------|
| 100K, 250K, 500K, 1M | Default baud rate: 1M |

## 3.3 I/O Output Mode

In this mode, the module can output two complementary high and low levels based on the changes in the distance hysteresis interval.

## 3.4 Signal Strength

Indicates the strength of the current return signal, with larger values indicating a stronger return signal.

## 3.5 FOV

The size of the FOV field of view angle determines the field of view of the module. The module can change the X direction field of view angle fov.x, Y direction field of view angle fov.y, X direction offset fov.x\_offset, and Y direction offset fov.y\_offset. X. Y direction field of view angle setting range: 15 °~27 °, offset setting range: -6 °~6 °.

## 3.6 Function Key

It is used to switch back to UART mode when using CAN or other communication modes. First, hold down the button while the module is powered off, and then power on the module. Release the button when the indicator light changes from fast blinking to slow blinking. At this time, the module will enter temporary

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p10_pic1.png)

Logo

UART mode. You can use the NAssistant to identify and enter the setting page to change the module's communication mode to UART and then click "Write Parameters" to switch back to UART mode. TOFSense S does not have a button.

## 3.7 Indicator Light

There are two types of indicator light blinking states: fast blinking and slow blinking (1Hz). TOFSense S does not have an indicator light. The LED states and meanings are shown in Table 4.

Table 4: Meaning of Indicator Light

| Status                        | Note                    |
|-------------------------------|-------------------------|
| Fast blinking (0.1s interval) | Module startup phase    |
| Fast blinking (0.1s interval) | Module firmware update  |
| Slow blinking (1s interval)   | Module normal operation |

## 3.8 Distance Status

The module can output the current distance status, and users can use the distance status for data processing. The meaning of the distance status is shown in Table 5.

Table 5: Meaning of Distance Status

|   Value | TOFSense/TOFSense-UART/TOFSense S      |
|---------|----------------------------------------|
|       0 | Ranging measurement is valid           |
|       1 | Standard deviation greater than 15mm   |
|       2 | Signal strength lower than 1Mcps       |
|       3 | Distance measurement below threshold.  |
|       4 | Phase exceeding limit.                 |
|       7 | Phase mismatch.                        |
|       9 | Signal lower than crosstalk threshold. |
|      11 | Distances of multiple targets.         |
|      12 | Weak signal strength.                  |
|      14 | Invalid measurement distance.          |
|     255 | No target detected.                    |

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p11_pic1.png)

Logo

## 4 Typical Performance

## 4.1 Test Condition

Table 6: Test Parameter Configuration

| Name                    | Content                                 | Note   |
|-------------------------|-----------------------------------------|--------|
| Hardware                | TOFSense                                | *      |
| Temperature: °C         | [10,40]                                 | *      |
| Location                | Nooploop 2rd Experiment Base (Shenzhen) | *      |
| Time                    | 202107                                  | *      |
| Environment             | Indoor open space                       | *      |
| Working Mode            | UART active output                      | *      |
| FOV:°                   | 27                                      | *      |
| Power Supply Voltage: V | 5                                       | *      |
| Refresh Rate: Hz        | 30                                      | *      |

In this configuration, the node periodically outputs measurement data, samples measurement at a certain distance interval, and each measurement time is 1 minute. Data recording and export can be done through NAssistant. Definition error: error = measure\_value - real\_value

Among them: measure\_value --- Measuring distance

real\_value --- Actual distance

Defined standard deviation std:

$$\text{std}=\sqrt{\frac{1}{N-1}\sum_{i=1}^{N}|A_{i}-\mu|^{2}}$$

Among them: N ---Number of sampling points

A ---A random variable consisting of N sampled values

$$\mu=\frac{1}{N}\sum_{i=1}^{N}A_{i}$$

## 4.2 Result

The final result of the TOFSense data are shown in Figure 5, Figure 6 and Figure 7.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p11_pic2.png)

Line chart

a. Measurement Value and True Value Curve

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p11_pic3.png)

Line chart

b. Error and Standard Deviation Curve

Figure 5: Long Distance Mode Test Results

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p12_pic1.png)

Logo

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p12_pic2.png)

Line chart

a. Measurement Value and True Value Curve

b. Error and Standard Deviation Curve

Figure 6: Medium Distance Mode Test Results

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p12_pic3.png)

Line chart

a. Measurement Value and True Value Curve

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p12_pic4.png)

Line chart

b. Error and Standard Deviation Curve

Figure 7: Short Distance Mode Test Results

Calculated based on experimental results, as shown in Table 8.

Table 8: TOFSense Accuracy Parameters

| Mode   |   Blind Zone (cm) |   Maximum Distance (m) | Accuracy (cm)   | Standard Deviation (cm)   |
|--------|-------------------|------------------------|-----------------|---------------------------|
| Short  |               3.0 |                   1.00 | ± 1.5           | <0.3                      |
| Medium |               3.0 |                   6.50 | ± 3.0           | <3.0                      |
| Long   |               3.0 |                   8.00 | ± 3.0           | <5.0                      |

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p13_pic1.png)

Logo

## 5 Protocol

TOFSense/TOFSense-UART/TOFSense S data communication format follows the NLink protocol. For details, please refer to the user manual.

## 5.1 Composition

As shown in Table 9, the Protocol consists of Frame Header, Function Mark, Data, and Sum Check. The Frame Header and Function Mark are fixed values. Data is the transmitted data content, and Sum Check is the lowest byte obtained by adding Frame Header, Function Mark, and Data (i.e., adding all the previous bytes).

Table 9 : Composition Of Protocol

| Frame Header   | +   | Function Mark   | +   | Data   | +   | Sum Check   |
|----------------|-----|-----------------|-----|--------|-----|-------------|

## 5.2 Endian

NLink follows the Little-endian principle, meaning that the low byte comes first and the high byte comes later.

## 5.3 Type

Fixed Length Protocol: A protocol with fixed length.

Variable-Length Protocol: A protocol with varying length.

The NLink protocol consists of both fixed-length and variable-length protocols, meeting the needs of different scenarios.

## 5.4 Description

Table 10: NLink Protocol Content Overview

| Protocol                       | Type         | Description                                                                                            |
|--------------------------------|--------------|--------------------------------------------------------------------------------------------------------|
| NLINK_TOFSENSE_FRAME0          | Fixed-length | UART output protocol, content includes node timestamp, distance, distance status, and signal strength. |
| NLINK_TOFSENSE_READ_FRAME0     | Fixed-length | UART read protocol, content includes node ID.                                                          |
| NLINK_TOFSENSE_CAN_FRAME0      | Fixed-length | CAN output protocol, content includes distance, distance status, and signal strength.                  |
| NLINK_TOFSENSE_CAN_READ_FRAME0 | Fixed-length | CAN reading protocol, which includes node ID.                                                          |

## 6 Firmware

The format of the firmware version number for the official release is VA.B.C, and the format of the firmware version number for testing release is VA.B.C.BetaD. Both can be checked for the latest firmware and upgraded via NAssistant, and support wired firmware upgrade.

## 7 Software

NAssistant is a debugging software that is compatible with TOFSense/TOFSense-UART/TOFSense S. Its main functions include configuration and debugging, status display, function application, and firmware

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p14_pic1.png)

Logo

upgrade.

Configuration and debugging: Used to configure node-related parameters, such as ID, operating mode, baud rate, etc.

Function application: Used for application development, such as data import/export, distance waveform storage, historical data playback, etc.

Firmware upgrade: Used for wired firmware upgrade of the product.

## 8 Mechanical Specifications

## 8.1 Size

Figure 8: TOFSense/TOFSense-UART Dimensions, Unit: mm

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p14_pic2.png)

Cad drawing

Figure 9: TOFSense S Dimensions, Unit: mm

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p14_pic3.png)

Cad drawing

Note: The actual size may vary according to the manufacturing process and measurement method. Please refer to the actual product.

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p15_pic1.png)

Logo

## 9 Abbreviation and Acronyms

The meanings corresponding to the abbreviations and acronyms of some nouns.

Table 11: Abbreviation And Acronyms

| Abbreviation   | Full Title     |
|----------------|----------------|
| TOF            | Time of Flight |
| FOV            | Field of View  |

## 10 Update Log

Table 12: Update Log

|   Version | Firmware Version   |     Data | Description                                                                                                                               |
|-----------|--------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------|
|       1.0 | 1.0.0              | 20190817 | 1. Released initial version of the manual.                                                                                                |
|       1.1 | 1.0.4              | 20190923 | 1. Updated FOV parameter description. 2. Adapted to the latest firmware version.                                                          |
|       1.2 | 1.0.6              | 20191213 | 1. Corrected errors in the manual. 2. Adapted to the latest firmware version.                                                             |
|       2.0 | 2.0.0              | 20200730 | 1. Added description of I/O output mode. 2. Adapted to the latest firmware version.                                                       |
|       2.1 | 2.0.0              | 20210623 | 1. Added description of TOFSense P and TOFSense PS. 2. Corrected relevant descriptions.                                                   |
|       2.2 | 2.0.3              | 20220211 | 1. Added experimental data on accuracy and standard deviation for TOFSense P and TOFSense PS. 2. Optimized partial description            |
|       2.3 | 2.0.4              | 20220924 | 1. Added description of certifications. 2. Optimized partial description                                                                  |
|       2.4 | 2.0.4              | 20221205 | 1. Added description of power supply voltage for CAN mode. 2. Updated dimensional drawing, added more dimensions.                         |
|       2.5 | 2.0.4              | 20230404 | 1. Optimized partial description                                                                                                          |
|       2.6 | 2.0.4              | 20240110 | 1. Optimized partial description 2. Corrected the description of TOFSense P 3. Added actual terminal wire sequence diagram of TOFSense PS |
|       2.7 | 2.0.4              | 20240401 | 1. Removed P series 2. Optimized partial description                                                                                      |
|       2.8 | 3.0.4              | 20240703 | 1. Optimize distance status indication 2. Optimized partial description                                                                   |

![figure](TOFSense_Datasheet_V3.0_en_artifacts/p16_pic1.png)

Logo

Further Information

## 11 Further Information

Company:

SZ Noooploop Technology Co.,Ltd.

Address:

A2-218, Peihong building, No.1, Kehui Road, Science Park community, Yuehai street, Nanshan District, Shenzhen

Email:

sales@noooploop.com

Tel:

+86 0755-86680090

Website:

www.noooploop.com
---

## Source notes
- Source: `Nooploop/TOFSense_Datasheet_V3.0_en.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `TOFSense_Datasheet_V3.0_en_artifacts/`.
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
~~~~

### Supplement page 7

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 7
~~~~

### Supplement page 8

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 8
IEC60825-1:20143rdeditionandClass1laser
[-20,65]
~~~~

### Supplement page 9

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 9
1500000,2000000,3000000
~~~~

### Supplement page 10

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 10
~~~~

### Supplement page 11

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 11
~~~~

### Supplement page 12

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 12
~~~~

### Supplement page 13

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 13
~~~~

### Supplement page 14

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 14
~~~~

### Supplement page 15

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 15
~~~~

### Supplement page 16

~~~~text
Copyright©2024Nooploop.AllRightsReserved. 16
Company:SZNooploopTechnologyCo.,Ltd.
Tel:+860755-86680090
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
Product Series: TOFSense,TOFSense-UART,TOFSenseS
~~~~

### Count supplement page 2

~~~~text
Disclaimer..........................................................................................................................................3
1Introduction....................................................................................................................................5
1.1ProductOverview................................................................................................................5
1.2ProductInterface.................................................................................................................6
1.3TechnologyOverview.........................................................................................................7
1.4FunctionalOverview...........................................................................................................7
2TypicalSpecifications....................................................................................................................8
3FunctionalDescription...................................................................................................................9
3.1ID.........................................................................................................................................9
3.2Interface...............................................................................................................................9
3.2.1UART.......................................................................................................................9
3.2.2CAN..........................................................................................................................9
3.3I/OOutputMode.................................................................................................................9
3.4SignalStrength....................................................................................................................9
3.5FOV.....................................................................................................................................9
3.6FunctionKey.......................................................................................................................9
3.7IndicatorLight...................................................................................................................10
3.8DistanceStatus..................................................................................................................10
4TypicalPerformance....................................................................................................................11
4.1TestCondition...................................................................................................................11
4.2Result.................................................................................................................................11
5Protocol.........................................................................................................................................13
5.1Composition......................................................................................................................13
5.2Endian................................................................................................................................13
5.3Type...................................................................................................................................13
5.4Description........................................................................................................................13
6Firmware.......................................................................................................................................13
7Software........................................................................................................................................13
8MechanicalSpecifications............................................................................................................14
8.1Size....................................................................................................................................14
9AbbreviationandAcronyms.........................................................................................................15
10UpdateLog.................................................................................................................................15
11FurtherInformation....................................................................................................................16
~~~~

### Count supplement page 3

~~~~text
Disclaimer
Nooploopreserves the right to change product specifications withoutnotice. As far aspossible changes
Nooploopproducts arenotauthorized for usein safety-critical applications(such aslife support) where
productsinsuchsafety-criticalapplications.
responsibilityforobtainingsuchapprovalasneededfromtheappropriateauthorities.
~~~~

### Count supplement page 4

~~~~text
hereinmayresultinhazardousradiationexposure.
requirements.Themaximum outputlaserpowerofthe productis50.5uW.
Requirements.The maximumoutputlaserpower ofthe productis50.5uW.
~~~~

### Count supplement page 5

~~~~text
Introduction
1 Introduction
TOFSense/TOFSense-UARTsupportI/Ocomplementaryleveloutput.
 Measurementrange
 Measurementresolutionof1mm
 Typicalrangingaccuracy
 Standarddeviation
 Adjustablefieldofview(FOV),15~27°
partiallysupportsI/Ocommunication
 UART,CANandI/Osharethesame interface
 Supportscascadingmultiple modules
 Activeandqueryoutput
 One-clickfirmwareupgrade
 Powerconsumptionisapproximately290mW
specifiedinGB7247.1-2012
RobotObstacleAvoidance PersonnelDetection
DetectionandMeasurement HydraulicLevel Detection
UAVAltitudeHold
 Stepdetection
 1Dgesturerecognition
 Otherscenarios
~~~~

### Count supplement page 6

~~~~text
module2'sTX).
The wire sequence ofthe CAN interface, asshown inthe diagram, isabbreviatedas "VGHL" corresponding
toVCC,GND, CAN_H,CAN_L.
toVCC,GND,I/O_H,I/O_L.
Amongthem, VCCreferstothe powersupply,andGNDreferstothepowerground.
Note:Thediagramdoesnotrepresenttheactualsize, pleaserefertoChapter8fortheactualsize.
Figure1:TOFSense/TOFSense-UARTInterface
Figure2:TOFSenseSInterface
Theactualterminalwiresequence ofTOFSense Sproductisshown inFigure 3.
~~~~

### Count supplement page 7

~~~~text
Figure3:TOFSenseSActualInterfaceWireSequence
TOFis an absolute distance detection technology where the sensor emits modulated near-infrared light, which
sunlightcanaffectthe measurementeffectivenessofthemodule.
Figure4:TOFRangingPrincipleIllustration
TOFSense/TOFSense-UART/TOFSenseSsupportmultiple FOVanglesettings,which canmeetvariousscene
modulereceivingthe queryframe and thenoutputting themeasurementdataframe.
TOFSense/TOFSenseUART supportsI/Ooutputandcanoutputcomplementarylevels inI/Omode.
~~~~

### Count supplement page 8

~~~~text
TypicalSpecifications
Table1:TypicalSpecifications
ProductModel TOFSense TOFSense-UART TOFSenseS *
ProductWeight:g 2.7 5.8 *
detaileddimensions.
TheinterfacecanbeusedasaUARTinterfaceat
thesametime.TTLsignallinelevelis3.3V.The
defaultbaudrateis921600bps.
TheinterfacecanalsobeusedasaCAN
interface,andthedefaultbaudrateis1Mbps.
TheinterfacecanalsobeusedasanI/Omode
interface,andthesignallinelevelis3.3V.
CascadeQuantity
Themaximumnumberofcascadedlevels
supportedhasbeentested.
TypicalRanging
Datawereobtainedbasedontheexperimentin
Chapter4.
TypicalRanging
Accuracy±1.5cm@[0.03,1.0]m,Standarddeviation<0.3cm
Accuracy±3.0cm@(1.0,8.0]m,Standarddeviation<5.0cm
Datawereobtainedbasedontheexperimentin
Chapter4.
ComplieswithClass1standardsasdefinedby
productstandardsasdefinedbyGB
FieldOfView(FOV):
Resolutionis1degreeandsupportssettingX
andYdirectionoffsets.
SupplyVoltage:V
Allcommunicationinterfacepowersupplies
haveelectricalconnections,andthepower
supplyinterfacecanbeanyoneoftheinterfaces.
PowerConsumption:
InUARTactiveoutputmode,underthe
long-rangedistancemeasurementmode,the
powersupplyvoltageis5.0V,andthecurrentis
OperatingTemperature
Thedataisobtainedfromroughtestinginactual
environment,andactualusageshouldbebased
ontheworkingenvironment.
ProtectionLevel * IP66 Protectionlevel
~~~~

### Count supplement page 9

~~~~text
FunctionalDescription
multiplesensorstogether.
Underthe serialcommunication,therangeofbaudratesettingsisasshown inTable2.
Table2:UARTBaudrateParameterList,Unit:bps
Defaultbaudrate:921600
Underthe CANoutputmode,the rangeofbaudratesettingsisasshown inTable3.
Table3:CANBaudrateParameterList,Unit:bps
100K,250K,500K,1M Defaultbaudrate:1M
distance hysteresisinterval.
Indicatesthe strengthofthecurrentreturnsignal, withlargervaluesindicatingastrongerreturnsignal.
the Xdirectionfield ofview angle fov.x, Ydirectionfieldof viewangle fov.y, Xdirectionoffset fov.x_offset,
~~~~

### Count supplement page 10

~~~~text
FunctionalDescription
Sdoesnothaveabutton.
There aretwo typesof indicator light blinking states: fastblinking and slow blinking (1Hz). TOFSense Sdoes
nothaveanindicator light.The LEDstatesand meaningsareshown inTable4.
Table4:MeaningofIndicatorLight
Fastblinking(0.1sinterval)
Modulestartupphase
Modulefirmwareupdate
Slowblinking(1sinterval) Modulenormaloperation
Themeaningofthe distancestatusisshown inTable5.
Table5:MeaningofDistanceStatus
0 Rangingmeasurementisvalid
1 Standarddeviationgreaterthan15mm
2 Signalstrengthlowerthan1Mcps
3 Distancemeasurementbelowthreshold.
4 Phaseexceedinglimit.
7 Phasemismatch.
9 Signallowerthancrosstalkthreshold.
11 Distancesofmultipletargets.
12 Weaksignalstrength.
14 Invalidmeasurementdistance.
255 Notargetdetected.
~~~~

### Count supplement page 11

~~~~text
TypicalPerformance
Table6:TestParameterConfiguration
Location Nooploop2rdExperimentBase(Shenzhen) *
Environment Indooropenspace *
WorkingMode UARTactiveoutput *
PowerSupplyVoltage:V 5 *
RefreshRate:Hz 30 *
NAssistant.Definitionerror: error=measure_value–real_value
Amongthem: measure_value ---Measuringdistance
real_value ---Actualdistance
Definedstandarddeviationstd:
Amongthem: N ---Number ofsamplingpoints
A ---ArandomvariableconsistingofNsampledvalues
ThefinalresultoftheTOFSense dataareshown inFigure5,Figure 6andFigure 7.
a. MeasurementValueandTrueValueCurve b.ErrorandStandardDeviationCurve
Figure5:LongDistanceModeTestResults
~~~~

### Count supplement page 12

~~~~text
TypicalPerformance
a. MeasurementValueandTrueValueCurve b.ErrorandStandardDeviationCurve
Figure6:MediumDistanceModeTestResults
a. MeasurementValueandTrueValueCurve b.ErrorandStandardDeviationCurve
Figure7:ShortDistanceModeTestResults
Calculatedbasedonexperimentalresults, asshowninTable8.
Table8:TOFSenseAccuracyParameters
~~~~

### Count supplement page 13

~~~~text
TOFSense/TOFSense-UART/TOFSenseSdatacommunicationformatfollows the NLinkprotocol.Fordetails,
pleaserefertothe usermanual.
Frame Headerand Function Mark arefixed values. Data is the transmitted data content, and Sum Check is the
lowestbyteobtainedbyaddingFrame Header,FunctionMark,andData (i.e.,addingallthe previousbytes).
Table9:CompositionOfProtocol
FrameHeader + FunctionMark + Data + SumCheck
Fixed Length Protocol:Aprotocolwithfixedlength.
Variable-Length Protocol:Aprotocolwithvarying length.
The NLink protocolconsists ofboth fixed-length and variable-length protocols, meeting the needs ofdifferent
Table10:NLinkProtocolContentOverview
UARToutputprotocol,contentincludesnodetimestamp,
distance,distancestatus,andsignalstrength.
NLINK_TOFSENSE_READ_FRAME0 Fixed-length UARTreadprotocol,contentincludesnodeID.
CANoutputprotocol,contentincludesdistance,distance
status,andsignalstrength.
NLINK_TOFSENSE_CAN_READ_FRAME0 Fixed-length CANreadingprotocol,whichincludesnodeID.
upgradedviaNAssistant, andsupportwiredfirmwareupgrade.
~~~~

### Count supplement page 14

~~~~text
MechanicalSpecifications
Configuration and debugging: Used to configure node-related parameters, such asID, operating mode, baud
storage,historicaldataplayback, etc.
Firmware upgrade:Usedforwiredfirmware upgradeofthe product.
Figure8:TOFSense/TOFSense-UARTDimensions,Unit:mm
Figure9:TOFSenseSDimensions,Unit:mm
Note:Theactualsizemayvaryaccordingtothemanufacturingprocessandmeasurementmethod.Pleaserefertothe
actualproduct.
~~~~

### Count supplement page 15

~~~~text
AbbreviationandAcronyms
Themeaningscorrespondingtotheabbreviationsandacronyms ofsome nouns.
Table11:AbbreviationAndAcronyms
TOF TimeofFlight
FOV FieldofView
Table12:UpdateLog
1.0 1.0.0 20190817 1. Releasedinitialversionofthemanual.
1. UpdatedFOVparameterdescription.
2. Adaptedtothelatestfirmwareversion.
1. Correctederrorsinthemanual.
2. Adaptedtothelatestfirmwareversion.
1. AddeddescriptionofI/Ooutputmode.
2. Adaptedtothelatestfirmwareversion.
1. AddeddescriptionofTOFSensePandTOFSensePS.
2. Correctedrelevantdescriptions.
1. Addedexperimentaldataonaccuracyandstandarddeviationfor
TOFSensePandTOFSensePS.
2. Optimizedpartialdescription
1. Addeddescriptionofcertifications.
2. Optimizedpartialdescription
1. AddeddescriptionofpowersupplyvoltageforCANmode.
2. Updateddimensionaldrawing,addedmoredimensions.
2.5 2.0.4 20230404 1. Optimizedpartialdescription
1. Optimizedpartialdescription
2. CorrectedthedescriptionofTOFSenseP
3. AddedactualterminalwiresequencediagramofTOFSensePS
1. RemovedPseries
2. Optimizedpartialdescription
1. Optimizedistancestatusindication
2. Optimizedpartialdescription
~~~~

### Count supplement page 16

~~~~text
FurtherInformation
~~~~
