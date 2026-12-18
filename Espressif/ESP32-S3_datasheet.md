## ESP32-S3 Series

## Datasheet Version 2.2

Xtensa ® 32-bit LX7 dual-core microprocessor

2.4 GHz Wi-Fi (IEEE 802.11b/g/n) and Bluetooth ® 5 (LE)

Optional 1.8 V or 3.3 V flash and PSRAM in the chip's package

45 GPIOs

QFN56 (7×7 mm) Package

## Including:

ESP32-S3

ESP32-S3FN8

ESP32-S3RH2

ESP32-S3R8

ESP32-S3R16V

ESP32-S3FH4R2

ESP32-S3R8V - End of life (EOL)

ESP32-S3R2 - End of life (EOL), upgraded to ESP32-S3RH2

![figure](ESP32-S3_datasheet_artifacts/p1_pic1.png)

Logo

## Product Overview

ESP32-S3 is a low-power MCU-based system on a chip (SoC) with integrated 2.4 GHz Wi-Fi and Bluetooth® Low Energy (Bluetooth LE). It consists of high-performance dual-core microprocessor (Xtensa® 32-bit LX7), a ULP coprocessor, a Wi-Fi baseband, a Bluetooth LE baseband, RF module, and numerous peripherals.

The functional block diagram of the SoC is shown below.

![figure](ESP32-S3_datasheet_artifacts/p2_pic1.png)

Flow chart

## Power consumption

![figure](ESP32-S3_datasheet_artifacts/p2_pic2.png)

Icon

Low power consumption components capable of working in Deep-sleep mode

## ESP32-S3 Functional Block Diagram

For more information on power consumption, see Section 4.1.3.5 Power Management Unit (PMU).

## Features

## Wi-Fi

- Complies with IEEE 802.11b/g/n
- Supports 20 MHz and 40 MHz bandwidth in 2.4 GHz band
- 1T1R mode with data rate up to 150 Mbps
- Wi-Fi Multimedia (WMM)
- TX/RX A-MPDU, TX/RX A-MSDU
- Immediate Block ACK
- Fragmentation and defragmentation
- Automatic Beacon monitoring (hardware TSF)
- Four virtual Wi-Fi interfaces
- Simultaneous support for Infrastructure BSS in Station, SoftAP, or Station + SoftAP modes Note that when ESP32-S3 scans in Station mode, the SoftAP channel will change along with the Station channel
- Antenna diversity
- 802.11mc FTM

## Bluetooth®

- Bluetooth LE: Bluetooth 5, Bluetooth Mesh
- High-power mode with up to 20 dBm transmission power
- Speed: 125 Kbps, 500 Kbps, 1 Mbps, 2 Mbps
- LE Advertising Extensions
- Multiple Advertising Sets
- LE Channel Selection Algorithm #2
- Internal co-existence mechanism between Wi-Fi and Bluetooth to share the same antenna

## CPU and Memory

- Xtensa® dual-core 32-bit LX7 microprocessor
- Clock speed: up to 240 MHz
- CoreMark® score:
- Two cores at 240 MHz: 1329.92 CoreMark; 5.54 CoreMark/MHz
- Five-stage pipeline
- 128-bit data bus and dedicated SIMD instructions
- Single precision floating point unit (FPU)

- Ultra-Low-Power (ULP) coprocessors:
- ULP-RISC-V coprocessor
- ULP-FSM coprocessor
- General DMA controller, with 5 transmit channels and 5 receive channels
- L1 cache
- ROM: 384 KB
- SRAM: 512 KB
- SRAM in RTC: 16 KB
- 4096-bit eFuse memory, up to 1792 bits for users
- Supported SPI protocols: SPI, Dual SPI, Quad SPI, Octal SPI, QPI and OPI interfaces that allow connection to flash, external RAM, and other SPI devices
- Flash controller with cache is supported
- Flash in-Circuit Programming (ICP) is supported

## Peripherals

- 45 programmable GPIOs
- 4 strapping GPIOs
- GPIOs allocated for in-package memory:
- 6 GPIOs for either in-package flash or PSRAM
- 7 GPIOs when both in-package flash and PSRAM are integrated

- Connectivity interfaces:
- Three UART interfaces
- Two I2C interfaces
- Two I2S interfaces
- LCD interface
- 8-bit ~ 16-bit DVP camera interface
- Two SPI ports for communication with flash and RAM
- Two general-purpose SPI ports
- TWAI® controller, compatible with ISO 11898-1 (CAN Specification 2.0)
- Full-speed USB OTG
- USB Serial/JTAG controller
- SD/MMC host controller with 2 slots
- LED PWM controller, up to 8 channels
- Two Motor Control PWM (MCPWM)

- RMT (TX/RX)
- Pulse count controller

● Analog signal processing:

- Two 12-bit SAR ADCs, up to 20 channels
- Temperature sensor
- 14 capacitive touch sensing IOs

● Timers:

- Four 54-bit general-purpose timers
- 52-bit system timer
- Three watchdog timers

## Power Management

- Fine-resolution power control, including clock frequency, duty cycle, Wi-Fi operating modes, and individual internal component control
- Four power modes designed for typical scenarios: Active, Modem-sleep, Light-sleep, Deep-sleep
- Power consumption in Deep-sleep mode is 7 μA
- RTC memory remains powered on in Deep-sleep mode

## Security

- Secure boot - permission control on accessing internal and external memory
- Flash encryption - memory encryption and decryption
- Cryptographic hardware acceleration:

- SHA Accelerator (FIPS PUB 180-4)
- AES Accelerator (FIPS PUB 197)
- RSA Accelerator
- HMAC Accelerator
- RSA Digital Signature Peripheral (RSA\_DS)
- Random Number Generator (RNG)

## RF Module

- Antenna switches, RF balun, power amplifier, low-noise receive amplifier
- Up to +21 dBm of power for an 802.11b transmission
- Up to +19.5 dBm of power for an 802.11n transmission
- Up to -104.5 dBm of sensitivity for Bluetooth LE receiver (125 Kbps)

## Applications

With low power consumption, ESP32-S3 is an ideal choice for IoT devices in the following areas:

- Smart Home
- Industrial Automation
- Health Care
- Consumer Electronics
- Smart Agriculture
- POS Machines
- Service Robot
- Audio Devices
- Generic Low-power IoT Sensor Hubs
- Generic Low-power IoT Data Loggers
- Cameras for Video Streaming
- USB Devices
- Speech Recognition
- Image Recognition
- Wi-Fi + Bluetooth Networking Card
- Touch and Proximity Sensing

Note:

Check the link or the QR code to make sure that you use the latest version of this document:

https://www.espressif.com/documentation/esp32-s3\_datasheet\_en.pdf

![figure](ESP32-S3_datasheet_artifacts/p7_pic1.png)

Qr code

## Contents

## Product Overview

Features

Applications

1 ESP32-S3 Series Comparison

1.1 Nomenclature

1.2 Comparison

1.3 Chip Revision

## 2 Pins

2.1 Pin Layout

2.2 Pin Overview

2.3 IO Pins

2.3.1 IO MUX Functions

2.3.2 RTC Functions

2.3.3 Analog Functions

2.3.4 Restrictions for GPIOs and RTC\_GPIOs

2.3.5 Peripheral Pin Assignment

2.4 Analog Pins

2.5 Power Supply

2.5.1 Power Pins

2.5.2 Power Scheme

2.5.3 Chip Power-up and Reset

2.6 Pin Mapping Between Chip and Flash/PSRAM

## 3 Boot Configurations

3.1 Chip Boot Mode Control

3.2 VDD\_SPI Voltage Control

3.3 ROM Messages Printing Control

3.4 JTAG Signal Source Control

## 4 Functional Description

4.1 System

4.1.1 Microprocessor and Master

4.1.1.1 CPU

4.1.1.2 Processor Instruction Extensions (PIE)

|       | 4.1.1.3                             | Ultra-Low-Power Coprocessor (ULP)         |   37 |
|-------|-------------------------------------|-------------------------------------------|------|
|       | 4.1.1.4                             | GDMA Controller (GDMA)                    |   37 |
| 4.1.2 | Memory Organization                 |                                           |   38 |
|       | 4.1.2.1                             | Internal Memory                           |   38 |
|       | 4.1.2.2                             | External Flash and RAM                    |   39 |
|       | 4.1.2.3                             | Cache                                     |   39 |
|       | 4.1.2.4                             | eFuse Controller                          |   40 |
| 4.1.3 | System Components                   |                                           |   40 |
|       | 4.1.3.1                             | IO MUX and GPIO Matrix                    |   40 |
|       | 4.1.3.2                             | Reset                                     |   41 |
|       | 4.1.3.3                             | Clock                                     |   41 |
|       | 4.1.3.4                             | Interrupt Matrix                          |   42 |
|       | 4.1.3.5                             | Power Management Unit (PMU)               |   42 |
|       | 4.1.3.6                             | System Timer                              |   44 |
|       | 4.1.3.7                             | General Purpose Timers                    |   44 |
|       | 4.1.3.8                             | Watchdog Timers                           |   45 |
|       | 4.1.3.9                             | XTAL32K Watchdog Timers                   |   45 |
|       | 4.1.3.10                            | Permission Control                        |   45 |
|       | 4.1.3.11                            | World Controller                          |   46 |
|       | 4.1.3.12                            | System Registers                          |   47 |
| 4.1.4 | Cryptography and Security Component |                                           |   47 |
|       | 4.1.4.1                             | SHA Accelerator                           |   47 |
|       | 4.1.4.2                             | AES Accelerator                           |   48 |
|       | 4.1.4.3                             | RSA Accelerator                           |   48 |
|       | 4.1.4.4                             | Secure Boot                               |   48 |
|       | 4.1.4.5                             | HMAC Accelerator                          |   49 |
|       | 4.1.4.6                             | RSA Digital Signature Peripheral (RSA_DS) |   49 |
|       | 4.1.4.7                             | External Memory Encryption and Decryption |   49 |
|       | 4.1.4.8                             | Clock Glitch Detection                    |   50 |
|       | 4.1.4.9                             | Random Number Generator                   |   50 |
| 4.2   | Peripherals                         |                                           |   51 |
| 4.2.1 | Connectivity Interface              |                                           |   51 |
|       | 4.2.1.1                             | UART Controller                           |   51 |
|       | 4.2.1.2                             | I2C Interface                             |   51 |
|       | 4.2.1.3                             | I2S Interface                             |   52 |
|       | 4.2.1.4                             | LCD and Camera Controller                 |   52 |
|       | 4.2.1.5                             | Serial Peripheral Interface (SPI)         |   53 |
|       | 4.2.1.6                             | Two-Wire Automotive Interface (TWAI®)     |   54 |
|       | 4.2.1.7                             | USB 2.0 OTG Full-Speed Interface          |   55 |
|       | 4.2.1.8                             | USB Serial/JTAG Controller                |   56 |
|       | 4.2.1.9                             | SD/MMC Host Controller                    |   56 |
|       | 4.2.1.10                            | Motor Control PWM (MCPWM)                 |   57 |
|       | 4.2.1.11                            | Remote Control Peripheral (RMT)           |   58 |
|       | 4.2.1.12                            | Pulse Count Controller (PCNT)             |   58 |
| 4.2.2 | Analog Signal Processing            |                                           |   59 |
|       | 4.2.2.1                             | SAR ADC                                   |   59 |

|                                     | 4.2.2.2                             | Temperature Sensor                               |   59 |
|-------------------------------------|-------------------------------------|--------------------------------------------------|------|
|                                     | 4.2.2.3                             | Touch Sensor                                     |   59 |
| 4.3                                 | Wireless Communication              | 61                                               |      |
|                                     | 4.3.1                               | Radio                                            |   61 |
|                                     | 4.3.1.1                             | 2.4 GHz Receiver                                 |   61 |
|                                     | 4.3.1.2                             | 2.4 GHz Transmitter                              |   61 |
|                                     | 4.3.1.3                             | Clock Generator                                  |   61 |
|                                     | 4.3.2                               | Wi-Fi                                            |   61 |
|                                     | 4.3.2.1                             | Wi-Fi Radio and Baseband                         |   62 |
|                                     | 4.3.2.2                             | Wi-Fi MAC                                        |   62 |
|                                     | 4.3.2.3                             | Networking Features                              |   62 |
|                                     | 4.3.3                               | Bluetooth LE                                     |   62 |
|                                     | 4.3.3.1                             | Bluetooth LE PHY                                 |   63 |
|                                     | 4.3.3.2                             | Bluetooth LE Link Controller                     |   63 |
| 5                                   | Electrical Characteristics          | Electrical Characteristics                       |   64 |
| 5.1                                 | Absolute Maximum Ratings            | Absolute Maximum Ratings                         |   64 |
| 5.2                                 | Recommended Operating Conditions    | Recommended Operating Conditions                 |   64 |
| 5.3                                 | VDD_SPI Output Characteristics      | VDD_SPI Output Characteristics                   |   65 |
| 5.4                                 | DC Characteristics (3.3 V, 25 °C)   | DC Characteristics (3.3 V, 25 °C)                |   65 |
| 5.6                                 | ADC Characteristics                 | ADC Characteristics                              |   66 |
| 5.6                                 | Current Consumption                 | Current Consumption                              |   66 |
|                                     | 5.6.1                               | Current Consumption in Active Mode               |   66 |
|                                     | 5.6.2                               | Current Consumption in Other Modes               |   67 |
| 5.7                                 | Memory Specifications               | Memory Specifications                            |   68 |
| 5.8                                 | Reliability                         | Reliability                                      |   69 |
| 6                                   | RF Characteristics                  | RF Characteristics                               |      |
| 6.1                                 | Wi-Fi Radio                         | Wi-Fi Radio                                      |   70 |
|                                     | 6.1.1                               | Wi-Fi RF Transmitter (TX) Characteristics        |   70 |
|                                     | 6.1.2                               | Wi-Fi RF Receiver (RX) Characteristics           |   71 |
| 6.2                                 | Bluetooth LE Radio                  | Bluetooth LE Radio                               |   72 |
|                                     | 6.2.1                               | Bluetooth LE RF Transmitter (TX) Characteristics |   73 |
|                                     | 6.2.2                               | Bluetooth LE RF Receiver (RX) Characteristics    |   74 |
| 7                                   | Packaging                           | Packaging                                        |   77 |
| ESP32-S3 Consolidated Pin Overview  | ESP32-S3 Consolidated Pin Overview  | ESP32-S3 Consolidated Pin Overview               |   79 |
| Datasheet Versioning                | Datasheet Versioning                | Datasheet Versioning                             |   80 |
| Glossary                            | Glossary                            | Glossary                                         |   81 |
| Related Documentation and Resources | Related Documentation and Resources | Related Documentation and Resources              |   82 |
| Revision History                    | Revision History                    | Revision History                                 |   83 |

## List of Tables

| 1-1   | ESP32-S3 Series Comparison                                   |   13 |
|-------|--------------------------------------------------------------|------|
| 2-1   | Pin Overview                                                 |   16 |
| 2-2   | Power-Up Glitches on Pins                                    |   18 |
| 2-3   | Peripheral Signals Routed via IO MUX                         |   20 |
| 2-4   | IO MUX Functions                                             |   21 |
| 2-5   | RTC Peripheral Signals Routed via RTC IO MUX                 |   23 |
| 2-6   | RTC Functions                                                |   23 |
| 2-7   | Analog Signals Routed to Analog Functions                    |   24 |
| 2-8   | Analog Functions                                             |   24 |
| 2-9   | Peripheral Pin Assignment                                    |   27 |
| 2-10  | Analog Pins                                                  |   28 |
| 2-11  | Power Pins                                                   |   29 |
| 2-12  | Voltage Regulators                                           |   29 |
| 2-13  | Description of Timing Parameters for Power-up and Reset      |   30 |
| 2-14  | Pin Mapping Between Chip and Flash or PSRAM                  |   31 |
| 3-1   | Default Configuration of Strapping Pins                      |   32 |
| 3-2   | Description of Timing Parameters for the Strapping Pins      |   33 |
| 3-3   | Chip Boot Mode Control                                       |   33 |
| 3-4   | VDD_SPI Voltage Control                                      |   34 |
| 3-5   | JTAG Signal Source Control                                   |   35 |
| 4-1   | Components and Power Domains                                 |   44 |
| 5-1   | Absolute Maximum Ratings                                     |   64 |
| 5-2   | Recommended Operating Conditions                             |   64 |
| 5-3   | VDD_SPI Internal and Output Characteristics                  |   65 |
| 5-4   | DC Characteristics (3.3 V, 25 °C)                            |   65 |
| 5-5   | ADC Characteristics                                          |   66 |
| 5-6   | ADC Calibration Results                                      |   66 |
| 5-7   | Current Consumption for Wi-Fi (2.4 GHz) in Active Mode       |   66 |
| 5-8   | Current Consumption for Bluetooth LE in Active Mode          |   67 |
| 5-9   | Current Consumption in Modern-sleep Mode                     |   67 |
| 5-10  | Current Consumption in Low-Power Modes                       |   68 |
| 5-11  | Flash Specifications                                         |   68 |
| 5-12  | PSRAM Specifications                                         |   69 |
| 5-13  | Reliability Qualifications                                   |   69 |
| 6-1   | Wi-Fi RF Characteristics                                     |   70 |
| 6-2   | TX Power with Spectral Mask and EVM Meeting 802.11 Standards |   70 |
| 6-3   | TX EVM Test 1                                                |   70 |
| 6-4   | RX Sensitivity                                               |   71 |
| 6-5   | Maximum RX Level                                             |   72 |
| 6-6   | RX Adjacent Channel Rejection                                |   72 |
| 6-7   | Bluetooth LE Frequency                                       |   72 |
| 6-8   | Transmitter Characteristics - Bluetooth LE 1 Mbps            |   73 |
| 6-9   | Transmitter Characteristics - Bluetooth LE 2 Mbps            |   73 |

| 6-10 Transmitter Characteristics - Bluetooth LE 125 Kbps   |   73 |
|------------------------------------------------------------|------|
| 6-11 Transmitter Characteristics - Bluetooth LE 500 Kbps   |   74 |
| 6-12 Receiver Characteristics - Bluetooth LE 1 Mbps        |   74 |
| 6-13 Receiver Characteristics - Bluetooth LE 2 Mbps        |   75 |
| 6-14 Receiver Characteristics - Bluetooth LE 125 Kbps      |   75 |
| 6-15 Receiver Characteristics - Bluetooth LE 500 Kbps      |   76 |
| 7-1 Consolidated Pin Overview                              |   79 |

## List of Figures

| 1-1   | ESP32-S3 Series Nomenclature                              |   13 |
|-------|-----------------------------------------------------------|------|
| 2-1   | ESP32-S3 Pin Layout (Top View)                            |   15 |
| 2-2   | ESP32-S3 Power Scheme                                     |   30 |
| 2-3   | Visualization of Timing Parameters for Power-up and Reset |   30 |
| 3-1   | Visualization of Timing Parameters for the Straping Pins  |   33 |
| 4-1   | Address Mapping Structure                                 |   38 |
| 4-2   | Components and Power Domains                              |   43 |
| 7-1   | QFN56 (7×7 mm) Package                                    |   77 |
| 7-2   | QFN56 (7×7 mm) Package (Only for ESP32-S3FH4R2)           |   78 |

## 1 ESP32-S3 Series Comparison

## 1.1 Nomenclature

Figure 1-1. ESP32-S3 Series Nomenclature

![figure](ESP32-S3_datasheet_artifacts/p13_pic1.png)

Flow chart

## 1.2 Comparison

Table 1-1. ESP32-S3 Series Comparison

| Part Number 1      | In-Package Flash 2   | In-Package PSRAM   | Ambient Temp. 3   | VDD_SPI Voltage 4   | Chip Revision   |
|--------------------|----------------------|--------------------|-------------------|---------------------|-----------------|
| ESP32-S3           | —                    | —                  | -40 ~ 105 °C      | 3.3 V/1.8 V         | v0.1/v0.2       |
| ESP32-S3FN8        | 8 MB (Quad SPI) 5    | —                  | -40 ~ 85 °C       | 3.3 V               | v0.1/v0.2       |
| ESP32-S3RH2        | —                    | 2 MB (Quad SPI)    | -40 ~ 105 °C      | 3.3 V               | v0.2            |
| ESP32-S3R8         | —                    | 8 MB (Octal SPI)   | -40 ~ 65 °C       | 3.3 V               | v0.1/v0.2       |
| ESP32-S3R16V       | —                    | 16 MB (Octal SPI)  | -40 ~ 65 °C       | 1.8 V               | v0.2            |
| ESP32-S3FH4R2      | 4 MB (Quad SPI)      | 2 MB (Quad SPI)    | -40 ~ 85 °C       | 3.3 V               | v0.1/v0.2       |
| ESP32-S3R8V (EOL)  | —                    | 8 MB (Octal SPI)   | -40 ~ 65 °C       | 1.8 V               | v0.1/v0.2       |
| ESP32-S3R2 (EOL) 6 | —                    | 2 MB (Quad SPI)    | -40 ~ 85 °C       | 3.3 V               | v0.1/v0.2       |

1 For details on chip marking and packing, see Section 7 Packaging.

2 For information about in-package flash, see also Section 4.1.2.1 Internal Memory. By default, the SPI flash on the chip operates at a maximum clock frequency of 80 MHz and does not support the auto suspend feature. If you have a requirement for a higher flash clock frequency of 120 MHz or if you need the flash auto suspend feature, please contact us.

3 Ambient temperature specifies the recommended temperature range of the environment immediately outside an Espressif chip. For chips with Octal SPI PSRAM (ESP32-S3R8, ESP32-S3R8V, and ESP32-S3R16V), if the PSRAM ECC function is enabled, the maximum ambient temperature can be improved to 85 °C, while the usable size of PSRAM will be reduced by 1/16.

4 For more information on VDD\_SPI, see Section 2.5 Power Supply.

5 For details about SPI modes, see Section 2.6 Pin Mapping Between Chip and Flash/PSRAM.

6 ESP32-S3R2 has been upgraded to ESP32-S3RH2. For more information, see PCN.

## 1.3 Chip Revision

As shown in Table 1-1 ESP32-S3 Series Comparison, ESP32-S3 now has multiple chip revisions available on the market using the same part number.

For chip revision identification, ESP-IDF release that supports a specific chip revision, and errors fixed in each chip revision, please refer to ESP32-S3 Series SoC Errata.

## 2 Pins

## 2.1 Pin Layout

Figure 2-1. ESP32-S3 Pin Layout (Top View)

![figure](ESP32-S3_datasheet_artifacts/p15_pic1.png)

Electrical diagram

## 2.2 Pin Overview

The ESP32-S3 chip integrates multiple peripherals that require communication with the outside world. To keep the chip package size reasonably small, the number of available pins has to be limited. So the only way to route all the incoming and outgoing signals is through pin multiplexing. Pin muxing is controlled via software programmable registers (see ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO Matrix).

All in all, the ESP32-S3 chip has the following types of pins:

- IO pins with the following predefined sets of functions to choose from:
- Each IO pins has predefined IO MUX functions - see Table 2-4 IO MUX Functions
- Some IO pins have predefined RTC functions - see Table 2-6 RTC Functions
- Some IO pins have predefined analog functions - see Table 2-8 Analog Functions

Predefined functions means that each IO pin has a set of direct connections to certain on-chip peripherals. During run-time, the user can configure which peripheral from a predefined set to connect to a certain pin at a certain time via memory mapped registers (see ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO pins).

- Analog pins that have exclusively-dedicated analog functions - see Table 2-10 Analog Pins
- Power pins that supply power to the chip components and non-power pins - see Table 2-11 Power Pins

Table 2-1 Pin Overview gives an overview of all the pins. For more information, see the respective sections for each pin type below, or ESP32-S3 Consolidated Pin Overview.

Table 2-1. Pin Overview

|   Pin No. | Pin Name   | Pin Type   | Pin Providing Power 2-5   | Pin Settings 6 - At Reset   | Pin Settings 6 - After Reset   | Pin Settings 6 - IO MUX   | Pin Function Sets 1 - RTC IO MUX   | Pin Function Sets 1 - Analog   | Pin Function Sets 1   |
|-----------|------------|------------|---------------------------|-----------------------------|--------------------------------|---------------------------|------------------------------------|--------------------------------|-----------------------|
|         1 | LNA_IN     | Analog     |                           |                             |                                |                           |                                    |                                |                       |
|         2 | VDD3P3     | Power      |                           |                             |                                |                           |                                    |                                |                       |
|         3 | VDD3P3     | Power      |                           |                             |                                |                           |                                    |                                |                       |
|         4 | CHIP_PU    | Analog     | VDD3P3_RTC                |                             |                                |                           |                                    |                                |                       |
|         5 | GPIO0      | IO         | VDD3P3_RTC                | WPU, IE                     | WPU, IE                        | IO MUX                    | RTC IO MUX                         |                                |                       |
|         6 | GPIO1      | IO         | VDD3P3_RTC                | IE                          | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|         7 | GPIO2      | IO         | VDD3P3_RTC                | IE                          | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|         8 | GPIO3      | IO         | VDD3P3_RTC                | IE                          | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|         9 | GPIO4      | IO         | VDD3P3_RTC                |                             |                                | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        10 | GPIO5      | IO         | VDD3P3_RTC                |                             |                                | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        11 | GPIO6      | IO         | VDD3P3_RTC                |                             |                                | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        12 | GPIO7      | IO         | VDD3P3_RTC                |                             |                                | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        13 | GPIO8      | IO         | VDD3P3_RTC                |                             |                                | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        14 | GPIO9      | IO         | VDD3P3_RTC                |                             | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        15 | GPIO10     | IO         | VDD3P3_RTC                |                             | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        16 | GPIO11     | IO         | VDD3P3_RTC                |                             | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        17 | GPIO12     | IO         | VDD3P3_RTC                |                             | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |
|        18 | GPIO13     | IO         | VDD3P3_RTC                |                             | IE                             | IO MUX                    | RTC IO MUX                         | Analog                         |                       |

Cont'd on next page

## Cont'd from previous page

|   Pin No. | Pin Name   | Pin Type   | Pin Providing Power 2-5   | Pin Settings 6 At Reset   | Pin Function Sets 1 - IO MUX   | Pin Function Sets 1 - RTC IO MUX   | Pin Function Sets 1 - Analog   | Pin Function Sets 1   |
|-----------|------------|------------|---------------------------|---------------------------|--------------------------------|------------------------------------|--------------------------------|-----------------------|
|        19 | GPIO14     | IO         | VDD3P3_RTC                |                           | IE                             | IO MUX                             | Analog                         |                       |
|        20 | VDD3P3_RTC | Power      |                           |                           |                                |                                    |                                |                       |
|        21 | XTAL_32K_P | IO         | VDD3P3_RTC                |                           | IO MUX                         | RTC IO MUX                         | Analog                         |                       |
|        22 | XTAL_32K_N | IO         | VDD3P3_RTC                |                           | IO MUX                         | RTC IO MUX                         | Analog                         |                       |
|        23 | GPIO17     | IO         | VDD3P3_RTC                |                           | IE                             | IO MUX                             | RTC IO MUX                     | Analog                |
|        24 | GPIO18     | IO         | VDD3P3_RTC                |                           | IE                             | IO MUX                             | RTC IO MUX                     | Analog                |
|        25 | GPIO19     | IO         | VDD3P3_RTC                |                           |                                | IO MUX                             | Analog                         |                       |
|        26 | GPIO20     | IO         | VDD3P3_RTC                | USB_PU                    | USB_PU                         | IO MUX                             | Analog                         |                       |
|        27 | GPIO21     | IO         | VDD3P3_RTC                |                           |                                | IO MUX                             | RTC IO MUX                     |                       |
|        28 | SPICS1     | IO         | VDD_SPI                   |                           | WPU, IE                        | IO MUX                             |                                |                       |
|        29 | VDD_SPI    | Power      |                           |                           |                                |                                    |                                |                       |
|        30 | SPIHD      | IO         | VDD_SPI                   |                           | WPU, IE                        | IO MUX                             |                                |                       |
|        31 | SPIWP      | IO         | VDD_SPI                   |                           | WPU, IE                        | WPU, IE                            | IO MUX                         |                       |
|        32 | SPICSO     | IO         | VDD_SPI                   |                           | WPU, IE                        | WPU, IE                            | IO MUX                         |                       |
|        33 | SPICLK     | IO         | VDD_SPI                   |                           | WPU, IE                        | WPU, IE                            | IO MUX                         |                       |
|        34 | SPIQ       | IO         | VDD_SPI                   |                           | WPU, IE                        | WPU, IE                            | IO MUX                         |                       |
|        35 | SPID       | IO         | VDD_SPI                   |                           | WPU, IE                        | WPU, IE                            | IO MUX                         |                       |
|        36 | SPICLK_N   | IO         | VDD_SPI/VDD3P3_CPU        | IE                        | IE                             | IO MUX                             |                                |                       |
|        37 | SPICLK_P   | IO         | VDD_SPI/VDD3P3_CPU        | IE                        | IE                             | IO MUX                             |                                |                       |
|        38 | GPIO33     | IO         | VDD_SPI/VDD3P3_CPU        |                           | IE                             | IO MUX                             |                                |                       |
|        39 | GPIO34     | IO         | VDD_SPI/VDD3P3_CPU        |                           | IE                             | IO MUX                             |                                |                       |
|        40 | GPIO35     | IO         | VDD_SPI/VDD3P3_CPU        |                           | IE                             | IO MUX                             |                                |                       |
|        41 | GPIO36     | IO         | VDD_SPI/VDD3P3_CPU        |                           | IE                             | IO MUX                             |                                |                       |
|        42 | GPIO37     | IO         | VDD_SPI/VDD3P3_CPU        |                           | IE                             | IO MUX                             |                                |                       |
|        43 | GPIO38     | IO         | VDD3P3_CPU                |                           | IE                             | IO MUX                             |                                |                       |
|        44 | MTCK       | IO         | VDD3P3_CPU                |                           | IE 7                           | IO MUX                             |                                |                       |
|        45 | MTDO       | IO         | VDD3P3_CPU                |                           | IE                             | IO MUX                             |                                |                       |
|        46 | VDD3P3_CPU | Power      |                           |                           |                                |                                    |                                |                       |
|        47 | MTDI       | IO         | VDD3P3_CPU                |                           | IE                             | IO MUX                             |                                |                       |
|        48 | MTMS       | IO         | VDD3P3_CPU                |                           | IE                             | IO MUX                             |                                |                       |
|        49 | UOTXD      | IO         | VDD3P3_CPU                |                           | WPU, IE                        | WPU, IE                            | IO MUX                         |                       |
|        50 | UORXD      | IO         | VDD3P3_CPU                |                           | WPU, IE                        | WPU, IE                            | IO MUX                         |                       |
|        51 | GPIO45     | IO         | VDD3P3_CPU                |                           | WPD, IE                        | WPD, IE                            | IO MUX                         |                       |
|        52 | GPIO46     | IO         | VDD3P3_CPU                |                           | WPD, IE                        | WPD, IE                            | IO MUX                         |                       |
|        53 | XTAL_N     | Analog     |                           |                           |                                |                                    |                                |                       |
|        54 | XTAL_P     | Analog     |                           |                           |                                |                                    |                                |                       |
|        55 | VDDA       | Power      |                           |                           |                                |                                    |                                |                       |
|        56 | VDDA       | Power      |                           |                           |                                |                                    |                                |                       |
|        57 | GND        | Power      |                           |                           |                                |                                    |                                |                       |

1. Bold marks the pin function set in which a pin has its default function in the default boot mode. For more information about the boot mode, see Section 3.1 Chip Boot Mode Control.
2. In column Pin Providing Power, regarding pins powered by VDD\_SPI:
- Power actually comes from the internal power rail supplying power to VDD\_SPI. For details, see Section 2.5.2 Power Scheme.
3. In column Pin Providing Power, regarding pins powered by VDD3P3\_CPU / VDD\_SPI:

- Pin Providing Power (either VDD3P3\_CPU or VDD\_SPI) is decided by eFuse bit EFUSE\_PIN\_POWER\_SELECTION (see ESP32-S3 Technical Reference Manual &gt; Chapter eFuse Controller) and can be configured via the IO\_MUX\_PAD\_POWER\_CTRL bit (see ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO pins).
4. For ESP32-S3R8V and ESP32-S3R16V chip, as the VDD\_SPI voltage has been set to 1.8 V, the working voltage for pins SPICLK\_N and SPICLK\_P (GPIO47 and GPIO48) would also be 1.8 V, which is different from other GPIOs.
5. The default drive strengths for each pin are as follows:
- GPIO17 and GPIO18: 10 mA
- GPIO19 and GPIO20: 40 mA
- All other pins: 20 mA

6. Column Pin Settings shows predefined settings at reset and after reset with the following abbreviations:

- IE - input enabled
- WPU - internal weak pull-up resistor enabled
- WPD - internal weak pull-down resistor enabled
- USB\_PU - USB pull-up resistor enabled
- By default, the USB function is enabled for USB pins (i.e., GPIO19 and GPIO20), and the pin pull-up is decided by the USB pull-up. The USB pull-up is controlled by USB\_SERIAL\_JTAG\_DP/DM\_PULLUP and the pull-up resistor value is controlled by USB\_SERIAL\_JTAG\_PULLUP\_VALUE. For details, see ESP32-S3 Technical Reference Manual &gt; Chapter USB Serial/JTAG Controller).
- When the USB function is disabled, USB pins are used as regular GPIOs and the pin's internal weak pull-up and pull-down resistors are disabled by default (configurable by IO\_MUX\_FUN\_WPU/WPD). For details, see ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO Matrix.

Some pins have glitches during power-up. See details in Table 2-2.

Table 2-2. Power-Up Glitches on Pins

| Pin        | Glitch 1         |   Typical Time Period (μs) |
|------------|------------------|----------------------------|
| GPIO1      | Low-level glitch |                         60 |
| GPIO2      | Low-level glitch |                         60 |
| GPIO3      | Low-level glitch |                         60 |
| GPIO4      | Low-level glitch |                         60 |
| GPIO5      | Low-level glitch |                         60 |
| GPIO6      | Low-level glitch |                         60 |
| GPIO7      | Low-level glitch |                         60 |
| GPIO8      | Low-level glitch |                         60 |
| GPIO9      | Low-level glitch |                         60 |
| GPIO10     | Low-level glitch |                         60 |
| GPIO11     | Low-level glitch |                         60 |
| GPIO12     | Low-level glitch |                         60 |
| GPIO13     | Low-level glitch |                         60 |
| GPIO14     | Low-level glitch |                         60 |
| XTAL_32K_P | Low-level glitch |                         60 |
| XTAL_32K_N | Low-level glitch |                         60 |
| GPIO17     | Low-level glitch |                         60 |

Cont'd on next page

Table 2-2 – cont'd from previous page

| Pin    | Glitch 1            |   Typical Time Period (μs) |
|--------|---------------------|----------------------------|
| GPIO18 | Low-level glitch    |                         60 |
| GPIO18 | High-level glitch   |                         60 |
| GPIO19 | Low-level glitch    |                         60 |
| GPIO19 | High-level glitch 2 |                         60 |
| GPIO20 | Pull-down glitch    |                         60 |
| GPIO20 | High-level glitch 2 |                         60 |

1 Low-level glitch: the pin is at a low level output status during the time period; High-level glitch: the pin is at a high level output status during the time period;

Pull-down glitch: the pin is at an internal weak pulled-down status during the time period; Pull-up glitch: the pin is at an internal weak pulled-up status during the time period.

Please refer to Table 5-4 DC Characteristics (3.3 V, 25 °C) for detailed parameters about low/high-level and pull-down/up.

2 GPIO19 and GPIO20 pins both have two high-level glitches during chip power-up, each lasting for about 60 μs. The total duration for the glitches and the delay are 3.2 ms and 2 ms respectively for GPIO19 and GPIO20.

## 2.3 IO Pins

## 2.3.1 IO MUX Functions

The IO MUX allows multiple input/output signals to be connected to a single input/output pin. Each IO pin of ESP32-S3 can be connected to one of the five signals (IO MUX functions, i.e., FO-F4), as listed in Table 2-4 IO MUX Functions.

Among the five sets of signals:

- Some are routed via the GPIO Matrix (GPIOO, GPIO1, etc.)., which incorporates internal signal routing circuitry for mapping signals programmatically. It gives the pin access to almost any peripheral signals. However, the flexibility of programmatic mapping comes at a cost as it might affect the latency of routed signals. For details about connecting to peripheral signals via GPIO Matrix, see ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO Matrix.
- Some are directly routed from certain peripherals (UOTXD, MTCK, etc.)., including UARTO/1, JTAG, SPIO/1, and SPI2 - see Table 2-3 Peripheral Signals Routed via IO MUX.

Table 2-3. Peripheral Signals Routed via IO MUX

| Pin Function     | Signal                | Description                                                             |
|------------------|-----------------------|-------------------------------------------------------------------------|
| U...TXD          | Transmit data         |                                                                         |
| U...RXD          | Receive data          | UARTO/1 interface                                                       |
| U...RTS          | Request to send       |                                                                         |
| U...CTS          | Clear to send         |                                                                         |
| MTCK             | Test clock            |                                                                         |
| MTDO             | Test Data Out         | JTAG interface for debugging                                            |
| MTDI             | Test Data In          |                                                                         |
| MTMS             | Test Mode Select      |                                                                         |
| SPIQ             | Master in, slave out  | SPIO/1 interface (powered by VDD_SPI) for connection to in-package or   |
| SPID             | Master out, slave in  | off-package flash/PSRAM via the SPI bus. It supports 1-, 2-, 4-line SPI |
| SPIHD            | Hold                  |                                                                         |
| SPIWP            | Write protect         | modes. See also Section 2.6 Pin Mapping Between Chip and                |
| SPICLK           | Clock                 | Flash/PSRAM                                                             |
| SPICS...         | Chip select           |                                                                         |
| SPIQ...          | Data                  | SPIO/1 interface (powered by VDD_SPI or VDD3P3_CPU) for the higher      |
| SPIDQS           | Data strobe/data mask | 4 bits data line interface and DQS interface in 8-line SPI mode         |
| SPICLK_N_DIFF    | Negative clock signal | Differential clock negative/positive for the SPI bus                    |
| SPICLK_P_DIFF    | Positive clock signal |                                                                         |
| SUBSPIQ          | Master in, slave out  | SPIO/1 interface (powered by VDD3P3_RTC or VDD3V3_CPU) for              |
| SUBSPID          | Master out, slave in  | connection to in-package or off-package flash/PSRAM via the SUBSPI      |
| SUBSPIHD         | Hold                  |                                                                         |
| SUBSPIWP         | Write protect         | bus. It supports 1-, 2-, 4-line SPI modes                               |
| SUBSPICLK        | Clock                 |                                                                         |
| SUBSPICLS...     | Chip select           |                                                                         |
| SUBSPICLK_N_DIFF | Negative clock signal | Differential clock negative/positive for the SUBSPI bus                 |
| SUBSPICLK_P_DIFF | Positive clock signal |                                                                         |

Cont'd on next page

Table 2-3 - cont'd from previous page

| Pin Function   | Signal               | Description                                                                                   |
|----------------|----------------------|-----------------------------------------------------------------------------------------------|
| FSPIQ          | Master in, slave out | SPI2 interface for fast SPI connection. It supports 1-, 2-, 4-line SPI                        |
| FSPID          | Master out, slave in | SPI2 interface for fast SPI connection. It supports 1-, 2-, 4-line SPI                        |
| FSPIHD         | Hold                 | SPI2 interface for fast SPI connection. It supports 1-, 2-, 4-line SPI                        |
| FSPIWP         | Write protect        | modes                                                                                         |
| FSPICKL        | Clock                | CHIP select                                                                                   |
| FSPICSO        | Data                 | The higher 4 bits data line interface and DQS interface for SPI2 interface in 8-line SPI mode |
| FSPIIO...      | Data                 | The higher 4 bits data line interface and DQS interface for SPI2 interface in 8-line SPI mode |
| FLK_OUT...     | Clock output         | Output clock signals generated by the chip's internal components                              |

Table 2-4 IO MUX Functions shows the IO MUX functions of IO pins.

Table 2-4. IO MUX Functions

|   Pin No. | GPIO 2   | FO     | Type 3   | F1     | Type   | IO MUX Function 1, 2, 3 - F2   | IO MUX Function 1, 2, 3 - Type   | IO MUX Function 1, 2, 3 - F3   | IO MUX Function 1, 2, 3 - Type   | IO MUX Function 1, 2, 3 - F4   | IO MUX Function 1, 2, 3 - Type   | IO MUX Function 1, 2, 3   |
|-----------|----------|--------|----------|--------|--------|--------------------------------|----------------------------------|--------------------------------|----------------------------------|--------------------------------|----------------------------------|---------------------------|
|         5 | GPIO0    | GPIO0  | I/O/T    | GPIO0  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|         6 | GPIO1    | GPIO1  | I/O/T    | GPIO1  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|         7 | GPIO2    | GPIO2  | I/O/T    | GPIO2  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|         8 | GPIO3    | GPIO3  | I/O/T    | GPIO3  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|         9 | GPIO4    | GPIO4  | I/O/T    | GPIO4  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        10 | GPIO5    | GPIO5  | I/O/T    | GPIO5  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        11 | GPIO6    | GPIO6  | I/O/T    | GPIO6  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        12 | GPIO7    | GPIO7  | I/O/T    | GPIO7  | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        13 | GPIO8    | GPIO8  | I/O/T    | GPIO8  | I/O/T  |                                |                                  | SUBSPICS1                      | O/T                              |                                |                                  |                           |
|        14 | GPIO9    | GPIO9  | I/O/T    | GPIO9  | I/O/T  |                                |                                  | SUBSPHID                       | I/O/T                            | FSPIHD                         | I/O/T                            |                           |
|        15 | GPIO10   | GPIO10 | I/O/T    | GPIO10 | I/O/T  | FSPIIO4                        | I/O/T                            | SUBSPICSO                      | O/T                              | FSPICSO                        | I/O/T                            |                           |
|        16 | GPIO11   | GPIO11 | I/O/T    | GPIO11 | I/O/T  | FSPIIO5                        | I/O/T                            | SUBSPID                        | I/O/T                            | FSPID                          | I/O/T                            |                           |
|        17 | GPIO12   | GPIO12 | I/O/T    | GPIO12 | I/O/T  | FSPIIO6                        | I/O/T                            | SUBSPICLK                      | O/T                              | FSPICLK                        | I/O/T                            |                           |
|        18 | GPIO13   | GPIO13 | I/O/T    | GPIO13 | I/O/T  | FSPIIO7                        | I/O/T                            | SUBSPIQ                        | I/O/T                            | FSPIQ                          | I/O/T                            |                           |
|        19 | GPIO14   | GPIO14 | I/O/T    | GPIO14 | I/O/T  | FSPIDQS                        | O/T                              | SUBSPIWP                       | I/O/T                            | FSPIWP                         | I/O/T                            |                           |
|        21 | GPIO15   | GPIO15 | I/O/T    | GPIO15 | I/O/T  | LUORTS                         | O                                |                                |                                  |                                |                                  |                           |
|        22 | GPIO16   | GPIO16 | I/O/T    | GPIO16 | I/O/T  | UOCTS                          | I1                               |                                |                                  |                                |                                  |                           |
|        23 | GPIO17   | GPIO17 | I/O/T    | GPIO17 | I/O/T  | UITXD                          | O                                |                                |                                  |                                |                                  |                           |
|        24 | GPIO18   | GPIO18 | I/O/T    | GPIO18 | I/O/T  | U1RXD                          | I1                               | CLK_OUT3                       | O                                |                                |                                  |                           |
|        25 | GPIO19   | GPIO19 | I/O/T    | GPIO19 | I/O/T  | U1RTS                          | O                                | CLK_OUT2                       | O                                |                                |                                  |                           |
|        26 | GPIO20   | GPIO20 | I/O/T    | GPIO20 | I/O/T  | UICTS                          | I1                               | CLK_OUT1                       | O                                |                                |                                  |                           |
|        27 | GPIO21   | GPIO21 | I/O/T    | GPIO21 | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        28 | GPIO26   | SPICS1 | O/T      | GPIO26 | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        30 | GPIO27   | SPIHD  | I/O/T    | GPIO27 | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        31 | GPIO28   | SPIWP  | I/O/T    | GPIO28 | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        32 | GPIO29   | SPICS0 | O/T      | GPIO29 | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        33 | GPIO30   | SPICK  | O/T      | GPIO30 | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |
|        34 | GPIO31   | SPIQ   | I/O/T    | GPIO31 | I/O/T  |                                |                                  |                                |                                  |                                |                                  |                           |

Cont'd on next page

## Cont'd from previous page

|   Pin No. | GPIO 2   | FO            | Type 3   | F1     | Type   | IO MUX Function 1.2, 3 - F2   | IO MUX Function 1.2, 3 - Type   | IO MUX Function 1.2, 3 - F3   | IO MUX Function 1.2, 3 - Type   | IO MUX Function 1.2, 3 - F4   | IO MUX Function 1.2, 3 - Type   | IO MUX Function 1.2, 3   |
|-----------|----------|---------------|----------|--------|--------|-------------------------------|---------------------------------|-------------------------------|---------------------------------|-------------------------------|---------------------------------|--------------------------|
|        35 | GPIO32   | SPID          | I/O/T    | GPIO32 | I/O/T  |                               |                                 |                               |                                 |                               |                                 |                          |
|        36 | GPIO48   | SPICLK_N_DIFF | O/T      | GPIO48 | I/O/T  | SUBSPICLK_N_DIFF              | O/T                             |                               |                                 |                               |                                 |                          |
|        37 | GPIO47   | SPICLK_P_DIFF | O/T      | GPIO47 | I/O/T  | SUBSPICLK_P_DIFF              | O/T                             |                               |                                 |                               |                                 |                          |
|        38 | GPIO33   | GPIO33        | I/O/T    | GPIO33 | I/O/T  | FSPIHD                        | I/O/T                           | SUBSPHIHD                     | I/O/T                           | SPIIO4                        | I/O/T                           |                          |
|        39 | GPIO34   | GPIO34        | I/O/T    | GPIO34 | I/O/T  | FSPICSO                       | I/O/T                           | SUBSPICSO                     | O/T                             | SPIIO5                        | I/O/T                           |                          |
|        40 | GPIO35   | GPIO35        | I/O/T    | GPIO35 | I/O/T  | FSPID                         | I/O/T                           | SUBSPID                       | I/O/T                           | SPIIO6                        | I/O/T                           |                          |
|        41 | GPIO36   | GPIO36        | I/O/T    | GPIO36 | I/O/T  | FSPILK                        | I/O/T                           | SUBSPICK                      | O/T                             | SPI07                         | I/O/T                           |                          |
|        42 | GPIO37   | GPIO37        | I/O/T    | GPIO37 | I/O/T  | FSPIQ                         | I/O/T                           | SUBSPIQ                       | I/O/T                           | SPIDQS                        | I/O/T                           |                          |
|        43 | GPIO38   | GPIO38        | I/O/T    | GPIO38 | I/O/T  | FSPIWP                        | I/O/T                           | SUBSPWIP                      | I/O/T                           |                               |                                 |                          |
|        44 | GPIO39   | MTCK          | I/O      | GPIO39 | I/O/T  | CLK_OUT3                      | O                               | SUBSPICS1                     | O/T                             |                               |                                 |                          |
|        45 | GPIO40   | MTDO          | O/T      | GPIO40 | I/O/T  | CLK_OUT2                      | O                               |                               |                                 |                               |                                 |                          |
|        47 | GPIO41   | MTDI          | I/O      | GPIO41 | I/O/T  | CLK_OUT1                      | O                               |                               |                                 |                               |                                 |                          |
|        48 | GPIO42   | MTMS          | I/O      | GPIO42 | I/O/T  |                               |                                 |                               |                                 |                               |                                 |                          |
|        49 | GPIO43   | UOTXD         | O        | GPIO43 | I/O/T  | CLK_OUT1                      | O                               |                               |                                 |                               |                                 |                          |
|        50 | GPIO44   | UORXD         | I/O/T    | GPIO44 | I/O/T  | CLK_OUT2                      | O                               |                               |                                 |                               |                                 |                          |
|        51 | GPIO45   | GPIO45        | I/O/T    | GPIO45 | I/O/T  |                               |                                 |                               |                                 |                               |                                 |                          |
|        52 | GPIO46   | GPIO46        | I/O/T    | GPIO46 | I/O/T  |                               |                                 |                               |                                 |                               |                                 |                          |

1 Bold marks the default pin functions in the default boot mode. For more information about the boot mode, see Section 3.1 Chip Boot Mode Control.

2 Regarding highlighted cells, see Section 2.3.4 Restrictions for GPIOs and RTC\_GPIOs.

3 Each IO MUX function (Fn, n = 0 ~ 4) is associated with a type. The description of type is as follows:

- l - input. O - output. T - high impedance.
- l1 - input; if the pin is assigned a function other than Fn, the input signal of Fn is always 1.
- l0 - input; if the pin is assigned a function other than Fn, the input signal of Fn is always Ø.

## 2.3.2 RTC Functions

When the chip is in Deep-sleep mode, the IO MUX described in Section 2.3.1 IO MUX Functions will not work. That is where the RTC IO MUX comes in. It allows multiple input/output signals to be a single input/output pin in Deep-sleep mode, as the pin is connected to the RTC system and powered by VDD3P3\_RTC.

RTC IO pins can be assigned to RTC functions. They can

- Either work as RTC GPIOs (RTC\_GPIOO, RTC\_GPIO1, etc.), connected to the ULP coprocessor
- Or connect to RTC peripheral signals (sar\_i2c\_scl\_0, sar\_i2c\_sda\_0, etc.) - see Table 2-5 RTC Peripheral Signals Routed via RTC IO MUX

Table 2-5. RTC Peripheral Signals Routed via RTC IO MUX

| Pin Function   | Signal       | Description         |
|----------------|--------------|---------------------|
| sar_i2c_scl... | Serial clock | RTC I2C/1 interface |
| sar_i2c_sda... | Serial data  | RTC I2C/1 interface |

Table 2-6 RTC Functions shows the RTC functions of RTC IO pins.

Table 2-6. RTC Functions

|   Pin No. | RTC IO Name 1   | RTC Function 2 - FO   | RTC Function 2 - F1   | RTC Function 2 - F2   | F3            |
|-----------|-----------------|-----------------------|-----------------------|-----------------------|---------------|
|         5 | RTC_GPIO0       | RTC_GPIO0             |                       |                       | sar_i2c_scl_0 |
|         6 | RTC_GPIO1       | RTC_GPIO1             |                       |                       | sar_i2c_sda_0 |
|         7 | RTC_GPIO2       | RTC_GPIO2             |                       |                       | sar_i2c_scl_1 |
|         8 | RTC_GPIO3       | RTC_GPIO3             |                       |                       | sar_i2c_sda_1 |
|         9 | RTC_GPIO4       | RTC_GPIO4             |                       |                       |               |
|        10 | RTC_GPIO5       | RTC_GPIO5             |                       |                       |               |
|        11 | RTC_GPIO6       | RTC_GPIO6             |                       |                       |               |
|        12 | RTC_GPIO7       | RTC_GPIO7             |                       |                       |               |
|        13 | RTC_GPIO8       | RTC_GPIO8             |                       |                       |               |
|        14 | RTC_GPIO9       | RTC_GPIO9             |                       |                       |               |
|        15 | RTC_GPIO10      | RTC_GPIO10            |                       |                       |               |
|        16 | RTC_GPIO11      | RTC_GPIO11            |                       |                       |               |
|        17 | RTC_GPIO12      | RTC_GPIO12            |                       |                       |               |
|        18 | RTC_GPIO13      | RTC_GPIO13            |                       |                       |               |
|        19 | RTC_GPIO14      | RTC_GPIO14            |                       |                       |               |
|        21 | RTC_GPIO15      | RTC_GPIO15            |                       |                       |               |
|        22 | RTC_GPIO16      | RTC_GPIO16            |                       |                       |               |
|        23 | RTC_GPIO17      | RTC_GPIO17            |                       |                       |               |
|        24 | RTC_GPIO18      | RTC_GPIO18            |                       |                       |               |
|        25 | RTC_GPIO19      | RTC_GPIO19            |                       |                       |               |
|        26 | RTC_GPIO20      | RTC_GPIO20            |                       |                       |               |
|        27 | RTC_GPIO21      | RTC_GPIO21            |                       |                       |               |

1 This column lists the RTC GPIO names, since RTC functions are con- figured with RTC GPIO registers that use RTC GPIO numbering.

2 Regarding highlighted cells, see Section 2.3.4 Restrictions for GPIOs and RTC\_GPIOs.

## 2.3.3 Analog Functions

Some IO pins also have analog functions, for analog peripherals (such as ADC) in any power mode. Internal analog signals are routed to these analog functions, see Table 2-7 Analog Signals Routed to Analog Functions.

Table 2-7. Analog Signals Routed to Analog Functions

| Pin Function   | Signal                          | Description                                                           |
|----------------|---------------------------------|-----------------------------------------------------------------------|
| TOUCH...       | Touch sensor channel ... signal | Touch sensor interface                                                |
| ADC..._CH...   | ADC1/2 channel ... signal       | ADC1/2 interface                                                      |
| XTAL_32K_N     | Negative clock signal           | 32 kHz external clock input/output connected to ESP32-S3's oscillator |
| XTAL_32K_P     | Positive clock signal           |                                                                       |
| USB_D-         | Data -                          | USB OTG and USB Serial/JTAG function                                  |
| USB_D+         | Data +                          |                                                                       |

Table 2-8 Analog Functions shows the analog functions of IO pins.

Table 2-8. Analog Functions

|   Pin No. | GPIO 3     | Analog Function 1, 2 - FO   | Analog Function 1, 2 - F1   |
|-----------|------------|-----------------------------|-----------------------------|
|         6 | RTC_GPIO1  | TOUCH1                      | ADC1_CHO                    |
|         7 | RTC_GPIO2  | TOUCH2                      | ADC1_CH1                    |
|         8 | RTC_GPIO3  | TOUCH3                      | ADC1_CH2                    |
|         9 | RTC_GPIO4  | TOUCH4                      | ADC1_CH3                    |
|        10 | RTC_GPIO5  | TOUCH5                      | ADC1_CH4                    |
|        11 | RTC_GPIO6  | TOUCH6                      | ADC1_CH5                    |
|        12 | RTC_GPIO7  | TOUCH7                      | ADC1_CH6                    |
|        13 | RTC_GPIO8  | TOUCH8                      | ADC1_CH7                    |
|        14 | RTC_GPIO9  | TOUCH9                      | ADC1_CH8                    |
|        15 | RTC_GPIO10 | TOUCH10                     | ADC1_CH9                    |
|        16 | RTC_GPIO11 | TOUCH11                     | ADC2_CHO                    |
|        17 | RTC_GPIO12 | TOUCH12                     | ADC2_CH1                    |
|        18 | RTC_GPIO13 | TOUCH13                     | ADC2_CH2                    |
|        19 | RTC_GPIO14 | TOUCH14                     | ADC2_CH3                    |
|        21 | RTC_GPIO15 | XTAL_32K_P                  | ADC2_CH4                    |
|        22 | RTC_GPIO16 | XTAL_32K_N                  | ADC2_CH5                    |
|        23 | RTC_GPIO17 |                             | ADC2_CH6                    |
|        24 | RTC_GPIO18 |                             | ADC2_CH7                    |
|        25 | RTC_GPIO19 | USB_D-                      | ADC2_CH8                    |
|        26 | RTC_GPIO20 | USB_D+                      | ADC2_CH9                    |

1 Bold marks the default pin functions in the default boot mode. For more information about the boot mode, see Section 3.1 Chip Boot Mode Control.

2 This column lists the RTC GPIO names, since analog functions are configured with RTC GPIO registers that use RTC GPIO numbering.

3 Regarding highlighted cells, see Section 2.3.4 Restrictions for GPIOs and RTC\_GPIOs.

## 2.3.4 Restrictions for GPIOs and RTC\_GPIOs

All IO pins of ESP32-S3 have GPIO and some have RTC\_GPIO pin functions. However, the IO pins are multiplexed and can be configured for different purposes based on the requirements. Some IOs have restrictions for usage. It is essential to consider the multiplexed nature and the limitations when using these IO pins.

In tables of this chapter, some pin functions are in red or yellow. These functions indicate pins that require extra caution when used as GPIO / GPIO :

- IO Pins - allocated for communication with in-package flash/PSRAM and NOT recommended for other uses. For details, see Section 2.6 Pin Mapping Between Chip and Flash/PSRAM.
- IO Pins - have one of the following important functions:

- Strapping pins - need to be at certain logic levels at startup. See Section 3 Boot Configurations.

Note:

Strapping pins are highlighted by Pin Name or configurations At Reset, instead of the pin functions.

- USB\_D+/- - by default, connected to the USB Serial/JTAG Controller. To function as GPIOs, these pins need to be reconfigured via the IO\_MUX\_MCU\_SEL bit (see ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO Matrix for details).
- JTAG interface - often used for debugging. See Table 2-4 IO MUX Functions. To free these pins up, the pin functions USB\_D+/- of the USB Serial/JTAG Controller can be used instead. See also Section 3.4 JTAG Signal Source Control.
- UARTO interface - often used for debugging. See Table 2-4 IO MUX Functions.
- 8-line SPI interface - no restrictions, unless the chip is connected to flash/PSRAM using 8-line SPI mode.

For more information about assigning pins, please see Section 2.3.5 Peripheral Pin Assignment and ESP32-S3 Consolidated Pin Overview.

## 2.3.5 Peripheral Pin Assignment

Table 2-9 Peripheral Pin Assignment highlights which pins can be assigned to each peripheral interface according to the following priorities:

- Priority 1 (P1) : Fixed pins connected directly to peripheral signals via IO MUX or RTC IO MUX. If a peripheral interface does not have priority 1 pins, such as UART2, it can be assigned to any GPIO pins from priority 2 to priority 4.
- Any GPIO pins mapping to peripheral signals via GPIO Matrix, can be priority 2, 3, or 4.
- - Priority 2 (P2) : GPIO pins can be freely used without restrictions.
- - Priority 3 (P3) : GPIO pins should be used with caution, as they may conflict with the following important functions described in Section 2.3.4 Restrictions for GPIOs and RTC\_GPIOs :
- * GPIO0, GPIO3, GPIO45, GPIO46 : Strapping pins.
- * GPIO19, GPIO20 : USB Serial/ITAC interface.
- * GPIO39, GPIO40, GPIO41, GPIO42 : JTAG interface.
- * GPIO43, GPIO44 : UARTO interface.
- * GPIO33, GPIO34, GPIO35, GPIO36, GPIO37 : The higher 4 bits data line interface and DQS interface for the SPI/1 interface in 8-line SPI mode, and can be GPIO pins if the chip is not connected to flash or PSRAM in 8-line SPI mode.
- - Priority 4 (P4) : GPIO pins already allocated or not recommended for use, as described in Section 2.3.4 Restrictions for GPIOs and RTC\_GPIOs :
- * GPIO26, GPIO27, GPIO28, GPIO29, GPIO30, GPIO31, GPIO32 : SPIO/1 interface connected to the in-package flash and PSRAM, or recommended for the off-package flash and PSRAM.

If a peripheral interface does not have priority 2 to 4 pins, such as USB Serial/JTAG, it means it can be assigned only to priority 1 pins.

## Note:

- For details about which peripheral signals are connected to IO MUX or RTC IO MUX pins, please refer to Section 2.3.1 IO MUX Functions or Section 2.3.2 RTC Functions.
- For details about which peripheral signals can be assigned to GPIO pins, please refer to ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO Matrix &gt; Section Peripheral Signal List.

## Table 2-9. Peripheral Pin Assignment

![figure](ESP32-S3_datasheet_artifacts/p27_pic1.png)

Screenshot

1 For USB Serial/JTAG and USB OTG, use USB\_D- and USB\_D+ when on internal PHY, and the USB\_D- and USB\_D+ can be swapped by configuring the USB\_SERIAL\_JTAG\_DEXCH\_PINS bit according to ESP32-S3 Technical Reference Manual use other fixed pins when on external PHY. For how to select PHY, see ESP32-S3 Technical Reference Manual &gt; USB Serial/TAG Controller &gt; Internal/External PHY Selection.

PHY Selection.

2 Signals of UARTO, UART1, SPI0/1, and SPI2 interfaces can be mapped to any GPIO pins through the GPIO Matrix, regardless of whether they are directly routed to fixed pins. via IO MUX.

## 2.4 Analog Pins

Table 2-10. Analog Pins

|   Pin No. | Pin Name   | Pin Type   | Pin Function                                                                                                                      |
|-----------|------------|------------|-----------------------------------------------------------------------------------------------------------------------------------|
|         1 | LNA_IN     | I/O        | Low Noise Amplifier (RF LNA) input/output signals                                                                                 |
|         4 | CHIP_PU    | I          | High: on, enables the chip (powered up). Low: off, disables the chip (powered down). Note: Do not leave the CHIP_PU pin floating. |
|        53 | XTAL_N     | —          | External clock input/output connected to chip's crystal or oscillator.                                                            |
|        54 | XTAL_P     | —          | P/N means differential clock positive/negative.                                                                                   |

## 2.5 Power Supply

## 2.5.1 Power Pins

The chip is powered via the power pins described in Table 2-11 Power Pins.

Table 2-11. Power Pins

|   Pin No. | Pin Name    | Direction   | Power Domain/Other                     | Power Supply 1, 2 - IO Pins 5   | Power Supply 1, 2 - IO Pins 5   |
|-----------|-------------|-------------|----------------------------------------|---------------------------------|---------------------------------|
|         2 | VDD3P3      | Input       | Analog power domain                    |                                 |                                 |
|         3 | VDD3P3      | Input       | Analog power domain                    |                                 |                                 |
|        20 | VDD3P3_RTC  | Input       | RTC and part of Digital power domains  | RTC IO                          |                                 |
|        29 | VDD_SPI 3,4 | Input       | In-package memory (backup power line)  |                                 |                                 |
|        29 | VDD_SPI 3,4 | Output      | In-package and off-package flash/PSRAM | SPI IO                          |                                 |
|        46 | VDD3P3_CPU  | Input       | Digital power domain                   | Digital IO                      |                                 |
|        55 | VDDA        | Input       | Analog power domain                    |                                 |                                 |
|        56 | VDDA        | Input       | Analog power domain                    |                                 |                                 |
|        57 | GND         | -           | External ground connection             |                                 |                                 |

1 See in conjunction with Section 2.5.2 Power Scheme.

2 For recommended and maximum voltage and current, see Section 5.1 Absolute Maximum Ratings and Section 5.2 Recommended Operating Conditions.

3 To configure VDD\_SPI as input or output, see ESP32-S3 Technical Reference Manual &gt; Chaper Low-power Management.

4 To configure output voltage, see Section 3.2 VDD\_SPI Voltage Control and Section 5.3 VDD\_SPI Output Characteristics.

5 RTC IO pins are those powered by VDD3P3\_RTC and so on, as shown in Figure 2-2 ESP32-S3 Power Scheme. See also Table 2-1 Pin Overview &gt; Column Pin Providing Power.

## 2.5.2 Power Scheme

The power scheme is shown in Figure 2-2 ESP32-S3 Power Scheme.

The components on the chip are powered via voltage regulators.

Table 2-12. Voltage Regulators

| Voltage Regulator   | Output   | Power Supply                                                            |
|---------------------|----------|-------------------------------------------------------------------------|
| Digital             | 1.1 V    | Digital power domain                                                    |
| Low-power           | 1.1 V    | RTC power domain                                                        |
| Flash               | 1.8 V    | Can be configured to power in-package flash/PSRAM or off-package memory |

Figure 2-2. ESP32-S3 Power Scheme

![figure](ESP32-S3_datasheet_artifacts/p30_pic1.png)

Electrical diagram

## 2.5.3 Chip Power-up and Reset

Once the power is supplied to the chip, its power rails need a short time to stabilize. After that, CHIP\_PU - the pin used for power-up and reset - is pulled high to activate the chip. For information on CHIP\_PU as well as power-up and reset timing, see Figure 2-3 and Table 2-13.

Figure 2-3. Visualization of Timing Parameters for Power-up and Reset

![figure](ESP32-S3_datasheet_artifacts/p30_pic2.png)

Line chart

Table 2-13. Description of Timing Parameters for Power-up and Reset

| Parameter   | Description                                                                                                                                           |   Min (μs) |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| t STBL      | Time reserved for the power rails of VDDA, VDD3P3, VDD3P3_RTC, and VDD3P3_CPU to stabilize before the CHIP_PU pin is pulled high to activate the chip |         50 |
| t RST       | Time reserved for CHIP_PU to stay below V IL_nRST to reset the chip (see Table 5-4)                                                                   |         50 |

## 2.6 Pin Mapping Between Chip and Flash/PSRAM

Table 2-14 lists the pin mapping between the chip and flash/PSRAM for all SPI modes.

For chip variants with in-package flash/PSRAM (see Table 1-1 ESP32-S3 Series Comparison), the pins allocated for communication with in-package flash/PSRAM can be identified depending on the SPI mode used.

For off-package flash/PSRAM, these are the recommended pin mappings.

For more information on SPI controllers, see also Section 4.2.1.5 Serial Peripheral Interface (SPI).

Notice: Do not use the pins connected to in-package flash/PSRAM for any other purposes.

Table 2-14. Pin Mapping Between Chip and Flash or PSRAM

|   Pin No. | Single SPI - Pin Name   | Single SPI - Flash   | Dual SPI - PSRAM   | Dual SPI - Flash   | Quad SPI/QPI - PSRAM   | Quad SPI/QPI - Flash   | Octal SPI/OPI - PSRAM   | Octal SPI/OPI - Flash   |
|-----------|-------------------------|----------------------|--------------------|--------------------|------------------------|------------------------|-------------------------|-------------------------|
|        28 | SPICS1 2                |                      | CE#                |                    | CE#                    |                        | CE#                     |                         |
|        30 | SPIHD                   | HOLD#                | SIO3               | HOLD#              | SIO3                   | HOLD#                  | SIO3                    | DQ3                     |
|        31 | SPIWP                   | WP#                  | SIO2               | WP#                | SIO2                   | WP#                    | SIO2                    | DQ2                     |
|        32 | SPICS0 1                | CS#                  |                    | CS#                |                        | CS#                    |                         | CS#                     |
|        33 | SPICLK                  | CLK                  | CLK                | CLK                | CLK                    | CLK                    | CLK                     | CLK                     |
|        34 | SPIQ                    | DO                   | SO/SIO1            | DO                 | SO/SIO1                | DO                     | SO/SIO1                 | DQ1                     |
|        35 | SPID                    | DI                   | SI/SIO0            | DI                 | SI/SIO0                | DI                     | SI/SIO0                 | DQ0                     |
|        38 | GPIO33                  |                      |                    |                    |                        |                        |                         | DQ4                     |
|        39 | GPIO34                  |                      |                    |                    |                        |                        |                         | DQ5                     |
|        40 | GPIO35                  |                      |                    |                    |                        |                        |                         | DQ6                     |
|        41 | GPIO36                  |                      |                    |                    |                        |                        |                         | DQ7                     |
|        42 | GPIO37                  |                      |                    |                    |                        |                        |                         | DQS/DM                  |

1 CSO is for in-package flash

2 CS1 is for in-package PSRAM

## 3 Boot Configurations

The chip allows for configuring the following boot parameters through strapping pins and eFuse parameters at power-up or a hardware reset, without microcontroller interaction.

## • Chip boot mode

- - Strapping pin: GPIO00 and GPIO46

## • VDD\_SPI voltage

- - Strapping pin: GPIO45
- - eFuse parameter: EFUSE\_VDD\_SPI\_FORCE and EFUSE\_VDD\_SPI\_TIEH

## • ROM message printing

- - Strapping pin: GPIO46
- - eFuse parameter: EFUSE\_UART\_PRINT\_CONTROL and EFUSE\_DIS\_USB\_SERIAL\_JTAG\_ROM\_PRINT

## • JTAG signal source

- - Strapping pin: GPIO3
- - eFuse parameter: EFUSE\_DIS\_PAD\_JTAG, EFUSE\_DIS\_USB\_JTAG, and EFUSE\_STRAP\_JTAG\_SEL

The default values of all the above eFuse parameters are 0, which means that they are not burnt. Given that eFuse is one-time programmable, once programmed to 1, it can never be reverted to 0. For how to program eFuse parameters, please refer to ESP32-S3 Technical Reference Manual &gt; Chapter eFuse Controller.

The default values of the strapping pins, namely the logic levels, are determined by pins' internal weak pull-up/pull-down resistors at reset if the pins are not connected to any circuit, or connected to an external high-impedance circuit.

Table 3-1. Default Configuration of Strapping Pins

| Strapping Pin   | Default Configuration   | Bit Value   |
|-----------------|-------------------------|-------------|
| GPIO0           | Weak pull-up            | 1           |
| GPIO3           | Floating                | -           |
| GPIO45          | Weak pull-down          | 0           |
| GPIO46          | Weak pull-down          | 0           |

To change the bit values, the strapping pins should be connected to external pull-down/pull-up resistances. If the ESP32-S3 is used as a device by a host MCU, the strapping pin voltage levels can also be controlled by the host MCU.

All strapping pins have latches. At Chip Reset, the latches sample the bit values of their respective strapping pins and store them until the chip is powered down or shut down. The states of latches cannot be changed in any other way. It makes the strapping pin values available during the entire chip operation, and the pins are freed up to be used as regular IO pins after reset. For details on Chip Reset, see ESP32-S3 Technical Reference Manual &gt; Chapter Reset and Clock.

The timing of signals connected to the strapping pins should adhere to the setup time and hold time specifications in Table 3-2 and Figure 3-1.

Table 3-2. Description of Timing Parameters for the Strapping Pins

| Parameter   | Description                                                                                                                                                          |   Min (ms) |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| t STU       | Setup time is the time reserved for the power rails to stabilize before the CHIP_PU pin is pulled high to activate the chip.                                         |          0 |
| t H         | Hold time is the time reserved for the chip to read the strapping pin values after CHIP_PU is already high and before these pins start operating as regular IO pins. |          3 |

Figure 3-1. Visualization of Timing Parameters for the Strapping Pins

![figure](ESP32-S3_datasheet_artifacts/p33_pic1.png)

Line chart

## 3.1 Chip Boot Mode Control

GPIO0 and GPIO46 control the boot mode after the reset is released. See Table 3-3 Chip Boot Mode Control.

Table 3-3. Chip Boot Mode Control

| Boot Mode                  |   GPIO 0 | GPIO46    |
|----------------------------|----------|-----------|
| SPI boot mode              |        1 | Any value |
| Joint download boot mode 2 |        0 | 0         |

1 Bold marks the default value and configuration.

2 Joint Download Boot mode supports the following download methods:

- USB Download Boot:
- USB-Serial-JTAG Download Boot
- USB-OTG Download Boot
- UART Download Boot

In addition to SPI Boot and Joint Download Boot modes, ESP32-S3 also supports SPI Download Boot mode.

For details, please see ESP32-S3 Technical Reference Manual &gt; Chapter Chip Boot Control.

## 3.2 VDD\_SPI Voltage Control

The required VDD\_SPI voltage for the chips of the ESP32-S3 Series can be found in Table 1-1 ESP32-S3 Series Comparison.

The VDD\_SPI voltage can be:

- (Default) 3.3 V supplied by VDD3P3\_RTC via RSPI
- 1.8V supplied by the Flash Voltage Regulator

The voltage is determined by EFUSE\_VDD\_SPI\_FORCE, GPIO45, and EFUSE\_VDD\_SPI\_TIEH.

Table 3-4. VDD\_SPI Voltage Control

| VDD_SPI power source 2   | Voltage   |   EFUSE_VDD_SPI_FORCE | GPIO45   | EFUSE_VDD_SPI_TIEH   |
|--------------------------|-----------|-----------------------|----------|----------------------|
| VDD3P3_RTC via RSPI      | 3.3 V     |                     0 | 0        | Ignored              |
| Flash Voltage Regulator  | 1.8 V     |                     1 | Ignored  | 1                    |
|                          |           |                     0 | 1        | Ignored              |
|                          |           |                     1 | Ignored  | 0                    |

1 Bold marks the default value and configuration.

2 See Section 2.5.2 Power Scheme.

## 3.3 ROM Messages Printing Control

During the boot process, the messages by the ROM code can be printed to:

- (Default) UARTO and USB Serial/JTAG controller
- USB Serial/JTAG controller
- UARTO

The ROM messages printing to UART or USB Serial/JTAG controller can be respectively disabled by configuring registers and eFuse. For detailed information, please refer to ESP32-S3 Technical Reference Manual &gt; Chapter Chip Boot Control.

## 3.4 JTAG Signal Source Control

The strapping pin GPIO3 can be used to control the source of JTAG signals during the early boot process. This pin does not have any internal pull resistors and the strapping value must be controlled by the external circuit that cannot be in a high impedance state.

As Table 3-5 JTAG Signal Source Control shows, GPIO3 is used in combination with EFUSE\_DIS\_PAD\_JTAG, EFUSE\_DIS\_USB\_JTAG, and EFUSE\_STRAP\_JTAG\_SEL.

Table 3-5. JTAG Signal Source Control

| JTAG Signal Source          |   EFUSE_DIS_PAD_JTAG - 0 |   EFUSE_DIS_USB_JTAG - 0 | EFUSE_STRAP_JTAG_SEL - 0   | GPIO3 - Ignored   |
|-----------------------------|--------------------------|--------------------------|----------------------------|-------------------|
| USB Serieal/JTAG Controller |                        0 |                        0 | 1                          | 1                 |
|                             |                        1 |                        0 | Ignored                    | Ignored           |
| JTAG pins 2                 |                        0 |                        0 | 1                          | 0                 |
|                             |                        0 |                        1 | Ignored                    | Ignored           |
| JTAG is disabled            |                        1 |                        1 | Ignored                    | Ignored           |

1 Bold marks the default value and configuration.

2 JTAG pins refer to MTDI, MTCK, MTMS, and MTDO.

## 4 Functional Description

## 4.1 System

This section describes the core of the chip's operation, covering its microprocessor, memory organization, system components, and security features.

## 4.1.1 Microprocessor and Master

This subsection describes the core processing units within the chip and their capabilities.

## 4.1.1.1 CPU

ESP32-S3 has a low-power Xtensa® dual-core 32-bit LX7 microprocessor.

## Feature List

- Five-stage pipeline that supports the clock frequency of up to 240 MHz
- 16-bit/24-bit instruction set providing high code density
- 32-bit customized instruction set and 128-bit data bus that provide high computing performance
- Support for single-precision floating-point unit (FFT)
- 32-bit multiplier and 32-bit divider
- Unbuffered GPIO instructions
- 32 interrupts at six levels
- Windowed ABI with 64 physical general registers
- Trace function with TRAX compressor, up to 16 KB trace memory
- JTAG for debugging

For information about the Xtensa® Instruction Set Architecture, please refer to Xtensa® Instruction Set Architecture (ISA) Summary.

## 4.1.1.2 Processor Instruction Extensions (PIE)

ESP32-S3 contains a series of new extended instruction set in order to improve the operation efficiency of specific AI and DSP (Digital Signal Processing) algorithms.

## Feature List

- 128-bit new general-purpose registers
- 128-bit vector operations, e.g., complex multiplication, addition, subtraction, multiplication, shifting, comparison, etc
- Data handling instructions and load/store operation instructions combined
- Non-aligned 128-bit vector data

- Saturation operation

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Processor Instruction Extensions.

## 4.1.1.3 Ultra-Low-Power Coprocessor (ULP)

The ULP coprocessor is designed as a simplified, low-power replacement of CPU in sleep modes. It can be also used to supplement the functions of the CPU in normal working mode. The ULP coprocessor and RTC memory remain powered up during the Deep-sleep mode. Hence, the developer can store a program for the ULP coprocessor in the RTC slow memory to access RTC GPIO, RTC peripheral devices, RTC timers and internal sensors in Deep-sleep mode.

ESP32-S3 has two ULP coprocessors, one based on RISC-V instruction set architecture (ULP-RISC-V) and the other on finite state machine (ULP-FSM). The clock of the coprocessors is the internal fast RC oscillator.

## Feature List

- ULP-RISC-V:
- Support for RV32IMC instruction set
- Thirty-two 32-bit general-purpose registers
- 32-bit multiplier and divider
- Support for interrupts
- Booted by the CPU, its dedicated timer, or RTC GPIO

- ULP-FSM:
- Support for common instructions including arithmetic, jump, and program control instructions
- Support for on-board sensor measurement instructions
- Booted by the CPU, its dedicated timer, or RTC GPIO

Note:

Note that these two coprocessors cannot work simultaneously.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter ULP Coprocessor.

## 4.1.1.4 GDMA Controller (GDMA)

ESP32-S3 has a general-purpose DMA controller (GDMA) with five independent channels for transmitting and another five independent channels for receiving. These ten channels are shared by peripherals that have DMA feature, and support dynamic priority.

The GDMA controller controls data transfer using linked lists. It allows peripheral-to-memory and memory-to-memory data transfer at a high speed. All channels can access internal and external RAM.

The ten peripherals on ESP32-S3 with DMA feature are SPI2, SPI3, UHCI0, I2S0, I2S1, LCD/CAM, AES, SHA, ADC, and RMT.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter GDMA Controller.

## 4.1.2 Memory Organization

This subsection describes the memory arrangement to explain how data is stored, accessed, and managed for efficient operation.

Figure 4-1 illustrates the address mapping structure of ESP32-S3.

Figure 4-1. Address Mapping Structure

![figure](ESP32-S3_datasheet_artifacts/p38_pic1.png)

Flow chart

## 4.1.2.1 Internal Memory

The internal memory of ESP32-S3 refers to the memory integrated on the chip die or in the chip package, including ROM, SRAM, eFuse, and flash.

## Feature List

- 384 KB ROM: for booting and core functions
- 512 KB on-chip SRAM: for data and instructions, running at a configurable frequency of up to 240 MHz
- RTC FAST memory: 8 KB SRAM that supports read/write/instruction fetch by the main CPU (LX7 dual-core processor). It can retain data in Deep-sleep mode

- RTC SLOW Memory : 8 KB SRAM that supports read/write/instruction fetch by the main CPU (LX7 dual-core processor) or coprocessors. It can retain data in Deep-sleep mode
- 4096-bit eFuse memory: 1792 bits are available for users, such as encryption key and device ID. See also Section 4.1.2.4 eFuse Controller
- In-package flash and PSRAM:
- -See flash and PSRAM size in Chapter 1 ESP32-S3 Series Comparison
- -For specifications, refer to Section 5.7 Memory Specifications.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter System and Memory.

## 4.1.2.2 External Flash and RAM

ESP32-S3 supports SPI, Dual SPI, Quad SPI, Octal SPI, QPI, and OPI interfaces that allow connection to multiple external flash and RAM.

The external flash and RAM can be mapped into the CPU instruction memory space and read-only data memory space. The external RAM can also be mapped into the CPU data memory space. ESP32-S3 supports up to 1 GB of external flash and RAM, and hardware encryption/decryption based on XTS-AES to protect users' programs and data in flash and external RAM.

Through high-speed caches, ESP32-S3 can support at a time up to:

- External flash or RAM mapped into 32 MB instruction space as individual blocks of 64 KB
- External RAM mapped into 32 MB data space as individual blocks of 64 KB. 8-bit, 16-bit, 32-bit, and 128-bit reads and writes are supported. External flash can also be mapped into 32 MB data space as individual blocks of 64 KB, but only supporting 8-bit, 16-bit, 32-bit and 128-bit reads.

Note:

After ESP32-S3 is initialized, firmware can customize the mapping of external RAM or flash into the CPU address space.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter System and Memory.

## 4.1.2.3 Cache

ESP32-S3 has an instruction cache and a data cache shared by the two CPU cores. Each cache can be partitioned into multiple banks.

## Feature List

- Instruction cache: 16 KB (one bank) or 32 KB (two banks)

Data cache: 32 KB (one bank) or 64 KB (two banks)

- Instruction cache: four-way or eight-way set associative

Data cache: four-way set associative

- Block size of 16 bytes or 32 bytes for both instruction cache and data cache
- Pre-load function
- Lock function

- Critical word first and early restart

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter System and Memory.

## 4.1.2.4 eFuse Controller

ESP32-S3 contains a 4-Kbit eFuse to store parameters, which are burned and read by an eFuse controller.

## Feature List

- 4 Kbits in total, with 1792 bits reserved for users, e.g., encryption key and device ID
- One-time programmable storage
- Configurable write protection
- Configurable read protection
- Various hardware encoding schemes to protect against data corruption

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter eFuse Controller.

## 4.1.3 System Components

This subsection describes the essential components that contribute to the overall functionality and control of the system.

## 4.1.3.1 IO MUX and GPIO Matrix

The IO MUX and GPIO Matrix in the ESP32-S3 chip provide flexible routing of peripheral input and output signals to the GPIO pins. These peripherals enhance the functionality and performance of the chip by allowing the configuration of I/O, support for multiplexing, and signal synchronization for peripheral inputs.

## Feature List

- GPIO Matrix:
- A full-switching matrix between the peripheral input/output signals and the GPIO pins
- 175 digital peripheral input signals can be sourced from the input of any GPIO pins
- The output of any GPIO pins can be from any of the 184 digital peripheral output signals
- Supports signal synchronization for peripheral inputs based on APB clock bus
- Provides input signal filter
- Supports sigma delta modulated output
- Supports GPIO simple input and output

## ● IO MUX:

- Provides one configuration register IO\_MUX\_GPIO\_REG for each GPIO pin. The pin can be configured to
* perform GPIO function routed by GPIO matrix

* or perform direct connection bypassing GPIO matrix
- Supports some high-speed digital signals (SPI, JTAG, UART) bypassing GPIO matrix for better high-frequency digital performance (IO MUX is used to connect these pins directly to peripherals)

## • RTC IO MUX:

- Controls low power feature of 22 RTC GPIO pins
- Controls analog functions of 22 RTC GPIO pins
- Redirects 22 RTC input/output signals to RTC system

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter IO MUX and GPIO Matrix.

## 4.1.3.2 Reset

ESP32-S3 provides four reset levels, namely CPU Reset, Core Reset, System Reset, and Chip Reset.

## Feature List

- Support four reset levels:
- CPU Reset: only resets CPUx core. CPUx can be CPU0 or CPU1 here. Once such reset is released, programs will be executed from CPUx reset vector. Each CPU core has its own reset logic. If CPU Reset is from CPU0, the sensitive registers will be reset, too.
- Core Reset: resets the whole digital system except RTC, including CPU0, CPU1, peripherals, Wi-Fi, Bluetooth® LE (BLE), and digital GPIOs.
- System Reset: resets the whole digital system, including RTC.
- Chip Reset: resets the whole chip.

## • Support software reset and hardware reset:

- Software reset is triggered by CPUx configuring its corresponding registers. Refer to ESP32-S3 Technical Reference Manual &gt; Chapter Low-power Management for more details.
- Hardware reset is directly triggered by the circuit.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Reset and Clock.

## 4.1.3.3 Clock

## CPU Clock

The CPU clock has three possible sources:

- External main crystal clock
- Internal fast RC oscillator (typically about 17.5 MHz, adjustable)
- PLL clock

The application can select the clock source from the three clocks above. The selected clock source drives the CPU clock directly, or after division, depending on the application. Once the CPU is reset, the default clock source would be the external main crystal clock divided by 2.

## Note:

ESP32-S3 is unable to operate without an external main crystal clock.

## RTC Clock

The RTC slow clock is used for RTC counter, RTC watchdog and low-power controller. It has three possible sources:

- External low-speed (32 kHz) crystal clock
- Internal slow RC oscillator (typically about 136 kHz, adjustable)
- Internal fast RC oscillator divided clock (derived from the internal fast RC oscillator divided by 256)

The RTC fast clock is used for RTC peripherals and sensor controllers. It has two possible sources:

- External main crystal clock divided by 2
- Internal fast RC oscillator (typically about 17.5 MHz, adjustable)

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Reset and Clock.

## 4.1.3.4 Interrupt Matrix

The interrupt matrix embedded in ESP32-S3 independently allocates peripheral interrupt sources to the two CPUs' peripheral interrupts, to timely inform CPU0 or CPU1 to process the interrupts once the interrupt signals are generated.

## Feature List

- 99 peripheral interrupt sources as input
- Generate 26 peripheral interrupts to CPU0 and 26 peripheral interrupts to CPU1 as output.

Note that the remaining six CPU0 interrupts and six CPU1 interrupts are internal interrupts.

- Disable CPU non-maskable interrupt (NMI) sources
- Query current interrupt status of peripheral interrupt sources

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Interrupt Matrix.

## 4.1.3.5 Power Management Unit (PMU)

ESP32-S3 has an advanced Power Management Unit (PMU). It can be flexibly configured to power up different power domains of the chip to achieve the best balance between chip performance, power consumption, and wakeup latency.

The integrated Ultra-Low-Power (ULP) coprocessors allow ESP32-S3 to operate in Deep-sleep mode with most of the power domains turned off, thus achieving extremely low-power consumption.

Configuring the PMU is a complex procedure. To simplify power management for typical scenarios, there are the following predefined power modes that power up different combinations of power domains:

- Active mode - The CPU, RF circuits, and all peripherals are on. The chip can process data, receive, transmit, and listen.

- Modem-sleep mode - The CPU is on, but the clock frequency can be reduced. The wireless connections can be configured to remain active as RF circuits are periodically switched on when required.
- Light-sleep mode - The CPU stops running, and can be optionally powered on. The RTC peripherals, as well as the ULP coprocessor can be woken up periodically by the timer. The chip can be woken up via all wake up mechanisms: MAC, RTC timer, or external interrupts. Wireless connections can remain active. Some groups of digital peripherals can be optionally powered off.
- Deep-sleep mode - Only RTC is powered on. Wireless connection data is stored in RTC memory.

For power consumption in different power modes, see Section 5.6 Current Consumption.

Figure 4-2 Components and Power Domains and the following Table 4-1 show the distribution of chip components between power domains and power subdomains.

![figure](ESP32-S3_datasheet_artifacts/p43_pic1.png)

Infographic

Power distribution

Power domain

Power subdomain

Figure 4-2. Components and Power Domains

Table 4-1. Components and Power Domains

| Power Domain   | RTC Optional RTC Periph   | Digital - CPU   | Digital - Optional Digital Periph   | Digital - Wireless Digital Circuits   | Analog - RC_ FAST_ CLK   | Analog - XTAL_ CLK   | Analog - PLL   | Analog - RF Circuits   | Analog   | Analog   |
|----------------|---------------------------|-----------------|-------------------------------------|---------------------------------------|--------------------------|----------------------|----------------|------------------------|----------|----------|
| Active         | ON                        | ON              | ON                                  | ON                                    | ON                       | ON                   | ON             | ON                     | ON       |          |
| Modem-sleep    | ON                        | ON              | ON                                  | ON                                    | ON                       | ON                   | ON             | OFF2                   |          |          |
| Light-sleep    | ON                        | ON              | OFF1                                | OFF1                                  | ON                       | OFF                  | OFF            | OFF2                   |          |          |
| Deep-sleep     | ON                        | ON              | OFF                                 | OFF                                   | ON                       | OFF                  | OFF            | OFF                    |          |          |

1 Configurable. See ESP32-S3 Technical Reference Manual &gt; Chapter Low-power Management for more details.

2 If Wireless Digital Circuits are on, RF circuits are periodically switched on when required by internal operation to keep active wireless connections running.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Low Power Management.

## 4.1.3.6 System Timer

ESP32-S3 integrates a 52-bit system timer, which has two 52-bit counters and three comparators.

## Feature List

- Counters with a clock frequency of 16 MHz
- Three types of independent interrupts generated according to alarm value
- Two alarm modes: target mode and period mode
- 52-bit target alarm value and 26-bit periodic alarm value
- Read sleep time from RTC timer when the chip is awaken from Deep-sleep or Light-sleep mode
- Counters can be stalled if the CPU is stalled or in OCD mode

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter System Timer.

## 4.1.3.7 General Purpose Timers

ESP32-S3 is embedded with four 54-bit general-purpose timers, which are based on 16-bit prescalers and 54-bit auto-reload-capable up/down-timers.

## Feature List

- 16-bit clock prescaler, from 2 to 65536
- 54-bit time-base counter programmable to be incrementing or decrementing
- Able to read real-time value of the time-base counter
- Halting and resuming the time-base counter
- Programmable alarm generation
- Timer value reload (Auto-reload at alarm or software-controlled instant reload)

- Level interrupt generation

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Timer Group.

## 4.1.3.8 Watchdog Timers

ESP32-S3 contains three watchdog timers: one in each of the two timer groups (called Main System Watchdog Timers, or MWDT) and one in the RTC Module (called the RTC Watchdog Timer, or RWDT).

During the flash boot process, RWDT and the first MWDT are enabled automatically in order to detect and recover from booting errors.

## Feature List

- Four stages:
- Each with a programmable timeout value
- Each stage can be configured, enabled and disabled separately
- Upon expiry of each stage:
- Interrupt, CPU reset, or core reset occurs for MWDT
- Interrupt, CPU reset, core reset, or system reset occurs for RWDT
- 32-bit expiry counter
- Write protection, to prevent RWDT and MWDT configuration from being altered inadvertently
- Flash boot protection: If the boot process from an SPI flash does not complete within a predetermined period of time, the watchdog will reboot the entire main system

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Watchdog Timers.

## 4.1.3.9 XTAL32K Watchdog Timers

## Interrupt and Wake-Up

When the XTAL32K watchdog timer detects the oscillation failure of XTAL32K\_CLK, an oscillation failure interrupt RTC\_XTAL32K\_DEAD\_INT (for interrupt description, please refer to ESP32-S3 Technical Reference Manual &gt; Chapter Low-power Management) is generated. At this point, the CPU will be woken up if in Light-sleep mode or Deep-sleep mode.

## BACKUP32K\_CLK

Once the XTAL32K watchdog timer detects the oscillation failure of XTAL32K\_CLK, it replaces XTAL32K\_CLK with BACKUP32K\_CLK (with a frequency of 32 kHz or so) derived from RTC\_CLK as RTC's SLOW\_CLK, so as to ensure proper functioning of the system.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter XTAL32K Watchdog Timers.

## 4.1.3.10 Permission Control

In ESP32-S3, the Permission Control module is used to control access to the slaves (including internal memory, peripherals, external flash, and RAM). The host can access its slave only if it has the right permission. In this way, data and instructions are protected from illegitimate read or write.

The ESP32-S3 CPU can run in both Secure World and Non-secure World where independent permission controls are adopted. The Permission Control module is able to identify which World the host is running and then proceed with its normal operations.

## Feature List

- Manage access to internal memory by:
- CPU
- CPU trace module
- GDMA

- Manage access to external flash and RAM by:
- MMU
- SPI1
- GDMA
- CPU through Cache

- Manage access to peripherals, supporting
- independent permission control for each peripheral
- monitoring non-aligned access
- access control for customized address range

- Integrate permission lock register
- All permission registers can be locked with the permission lock register. Once locked, the permission register and the lock register cannot be modified, unless the CPU is reset.

- Integrate permission monitor interrupt
- In case of illegitimate access, the permission monitor interrupt will be triggered and the CPU will be informed to handle the interrupt.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Permission Control.

## 4.1.3.11 World Controller

ESP32-S3 can divide the hardware and software resources into a Secure World and a Non-Secure World to prevent sabotage or access to device information. Switching between the two worlds is performed by the World Controller.

## Feature List

- Control of the CPU switching between secure and non-secure worlds
- Control of 15 DMA peripherals switching between secure and non-secure worlds
- Record of CPU's world switching logs
- Shielding of the CPU's NMI interrupt

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter World Controller.

## 4.1.3.12 System Registers

ESP32-S3 system registers can be used to control the following peripheral blocks and core modules:

- System and memory
- Clock
- Software Interrupt
- Low-power management
- Peripheral clock gating and reset
- CPU Control

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter System Registers.

## 4.1.4 Cryptography and Security Component

This subsection describes the security features incorporated into the chip, which safeguard data and operations.

## 4.1.4.1 SHA Accelerator

ESP32-S3 integrates an SHA accelerator, which is a hardware device that speeds up SHA algorithm significantly.

## Feature List

- All the hash algorithms introduced in FIPS PUB 180-4 Spec.
- SHA-1
- SHA-224
- SHA-256
- SHA-384
- SHA-512
- SHA-512/224
- SHA-512/256
- SHA-512/t
- Two working modes
- Typical SHA
- DMA-SHA
- interleaved function when working in Typical SHA working mode
- Interrupt function when working in DMA-SHA working mode

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter SHA Accelerator.

## 4.1.4.2 AES Accelerator

ESP32-S3 integrates an Advanced Encryption Standard (AES) Accelerator, which is a hardware device that speeds up AES algorithm significantly.

## Feature List

- Typical AES working mode
- AES-128/AES-256 encryption and decryption
- DMA-AES working mode
- AES-128/AES-256 encryption and decryption
- Block cipher mode
* EBC (Electronic Codebook)
* CBC (Cipher Block Chaining)
* OFB (Output Feedback)
* CTR (Counter)
* CFB8 (8-bit Cipher Feedback)
* CFB128 (128-bit Cipher Feedback)

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter AES Accelerator.

## 4.1.4.3 RSA Accelerator

The RSA Accelerator provides hardware support for high precision computation used in various RSA asymmetric cipher algorithms.

## Feature List

- Large-number modular exponentiation with two optional acceleration options
- Large-number modular multiplication, up to 4096 bits
- Large-number multiplication, with operands up to 2048 bits
- Operands of different lengths
- Interrupt on completion of computation

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter RSA Accelerator.

## 4.1.4.4 Secure Boot

Secure Boot feature uses a hardware root of trust to ensure only signed firmware (with RSA-PSS signature) can be booted.

## 4.1.4.5 HMAC Accelerator

The Hash-based Message Authentication Code (HMAC) module computes Message Authentication Codes (MACs) using Hash algorithm and keys as described in RFC 2104.

## Feature List

- Standard HMAC-SHA-256 algorithm
- Hash result only accessible by configurable hardware peripheral (in downstream mode)
- Compatible to challenge-response authentication algorithm
- Generates required keys for the RSA Digital Signature Peripheral (RSA\_DS) (in downstream mode)
- Re-enables soft-disabled JTAG (in downstream mode)

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter HMAC Accelerator.

## 4.1.4.6 RSA Digital Signature Peripheral (RSA\_DS)

An RSA Digital Signature Peripheral (RSA\_DS) is used to verify the authenticity and integrity of a message using a cryptographic algorithm.

## Feature List

- RSA\_DS with key length up to 4096 bits
- Encrypted private key data, only decryptable by RSA\_DS
- SHA-256 digest to protect private key data against tampering by an attacker

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter RSA Digital Signature Peripheral (RSA\_DS).

## 4.1.4.7 External Memory Encryption and Decryption

ESP32-S3 integrates an External Memory Encryption and Decryption module that complies with the XTS-AES standard.

## Feature List

- General XTS-AES algorithm, compliant with IEEE Std 1619-2007
- Software-based manual encryption
- High-speed auto encryption, without software's participation
- High-speed auto decryption, without software's participation
- Encryption and decryption functions jointly determined by registers configuration, eFuse parameters, and boot mode

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter External Memory Encryption and Decryption.

## 4.1.4.8 Clock Glitch Detection

The Clock Glitch Detection module on ESP32-S3 monitors input clock signals from XTAL\_CLK. If it detects a glitch with a width shorter than 3 ns, input clock signals from XTAL\_CLK are blocked.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Clock Glitch Detection.

## 4.1.4.9 Random Number Generator

The random number generator (RNG) in ESP32-S3 generates true random numbers, which means random number generated from a physical process, rather than by means of an algorithm. No number generated within the specified range is more or less likely to appear than any other number.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Random Number Generator.

## 4.2 Peripherals

This section describes the chip's peripheral capabilities, covering connectivity interfaces and on-chip sensors that extend its functionality.

## 4.2.1 Connectivity Interface

This subsection describes the connectivity interfaces on the chip that enable communication and interaction with external devices and networks.

## 4.2.1.1 UART Controller

ESP32-S3 has three UART (Universal Asynchronous Receiver Transmitter) controllers, i.e., UARTO, UART1, and UART2, which support IrDA and asynchronous communication (RS232 and RS485) at a speed of up to 5 Mbps.

## Feature List

- Three clock sources that can be divided
- Programmable baud rate
- 1024 x 8-bit RAM shared by TX FIOs and RX FIOs of the three UART controllers
- Full-duplex asynchronous communication
- Automatic baud rate detection of input signals
- Data bits ranging from 5 to 8
- Stop bits of 1, 1.5, 2, or 3 bits
- Parity bit
- Special character AT\_CMD detection
- RS485 protocol
- IrDA protocol
- High-speed data communication using GDMA
- UART as wake-up source
- Software and hardware flow control

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter UART Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.2 I2C Interface

ESP32-S3 has two I2C bus interfaces which are used for I2C master mode or slave mode, depending on the user's configuration.

## Feature List

- Standard mode (100 kbit/s)
- Fast mode (400 kbit/s)
- Up to 800 kbit/s (constrained by SCL and SDA pull-up strength)
- 7-bit and 10-bit addressing mode
- Double addressing mode (slave addressing and slave register addressing)

The hardware provides a command abstraction layer to simplify the usage of the I2C peripheral.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter I2C Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.3 I2S Interface

ESP32-S3 includes two standard I2S interfaces. They can operate in master mode or slave mode, in full-duplex mode or half-duplex communication mode, and can be configured to operate with an 8-bit, 16-bit, 24-bit, or 32-bit resolution as an input or output channel. BCK clock frequency, from 10 kHz up to 40 MHz, is supported.

The I2S interface has a dedicated DMA controller. It supports TDM PCM, TDM MSB alignment, TDM LSB alignment, TDM Phillips, and PDM interface.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter I2S Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.4 LCD and Camera Controller

The LCD and Camera controller of ESP32-S3 consists of a LCD module and a camera module.

The LCD module is designed to send parallel video data signals, and its bus supports 8-bit ~ 16-bit parallel RGB, I8080, and MOTO6800 interfaces. These interfaces operate at 40 MHz or lower, and support conversion among RGB565, YUV422, YUV420, and YUV411.

The camera module is designed to receive parallel video data signals, and its bus supports an 8-bit ~ 16-bit DVP image sensor, with clock frequency of up to 40 MHz. The camera interface supports conversion among RGB565, YUV422, YUV420, and YUV411.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter LCD and Camera Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.5 Serial Peripheral Interface (SPI)

ESP32-S3 has the following SPI interfaces:

- SPI0 used by ESP32-S3's GDMA controller and cache to access in-package or off-package flash/PSRAM
- SPI1 used by the CPU to access in-package or off-package flash/PSRAM
- SPI2 is a general purpose SPI controller with access to a DMA channel allocated by the GDMA controller
- SPI3 is a general purpose SPI controller with access to a DMA channel allocated by the GDMA controller

## Feature List

- SPI0 and SPI1:
- Supports Single SPI, Dual SPI, Quad SPI, Octal SPI, QPI, and OPI modes
- 8-line SPI mode supports single data rate (SDR) and double data rate (DDR)
- Configurable clock frequency with a maximum of 120 MHz for 8-line SPI SDR/DDR modes
- Data transmission is in bytes

## • SPI2:

- Supports operation as a master or slave
- Connects to a DMA channel allocated by the GDMA controller
- Supports Single SPI, Dual SPI, Quad SPI, Octal SPI, QPI, and OPI modes
- Configurable clock polarity (CPOL) and phase (CPHA)
- Configurable clock frequency
- Data transmission is in bytes
- Configurable read and write data bit order: most-significant bit (MSB) first, or least-significant bit (LSB) first

## As a master

* Supports 2-line full-duplex communication with clock frequency up to 80 MHz
* Full-duplex 8-line SPI mode supports single data rate (SDR) only
* Supports 1-, 2-, 4-, 8-line half-duplex communication with clock frequency up to 80 MHz
* Half-duplex 8-line SPI mode supports both single data rate (up to 80 MHz) and double data rate (up to 40 MHz)
* Provides six SPI\_CS pins for connection with six independent SPI slaves
* Configurable CS setup time and hold time

## As a slave

* Supports 2-line full-duplex communication with clock frequency up to 60 MHz
* Supports 1-, 2-, 4-line half-duplex communication with clock frequency up to 60 MHz
* Full-duplex and half-duplex 8-line SPI mode supports single data rate (SDR) only

- SPI3:
- - Supports operation as a master or slave
- - Connects to a DMA channel allocated by the GDMA controller
- - Supports Single SPI, Dual SPI, Quad SPI, and QPI modes
- - Configurable clock polarity (CPOL) and phase (CPHA)
- - Configurable clock frequency
- - Data transmission is in bytes
- - Configurable read and write data bit order: most-significant bit (MSB) first, or least-significant bit (LSB) first
- - As a master
- * Supports 2-line full-duplex communication with clock frequency up to 80 MHz
- * Supports 1-, 2-, 4-line half-duplex communication with clock frequency up to 80 MHz
- * Provides three SPI\_CS pins for connection with three independent SPI slaves
- * Configurable CS setup time and hold time
- - As a slave
- * Supports 2-line full-duplex communication with clock frequency up to 60 MHz
- * Supports 1-, 2-, 4-line half-duplex communication with clock frequency up to 60 MHz

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter SPI Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.6 Two-Wire Automotive Interface (TWAI®)

The Two-Wire Automotive Interface (TWAI®) is a multi-master, multi-cast communication protocol with error detection and signaling as well as inbuilt message priorities and arbitration.

## Feature List

- Compatible with ISO 11898-1 protocol (CAN Specification 2.0)
- Standard frame format (11-bit ID) and extended frame format (29-bit ID)
- Bit rates from 1 Kbit/s to 1 Mbit/s
- Multiple modes of operation:
- - Normal
- - Listen Only
- - Self-Test (no acknowledgment required)
- 64-byte receive FIFO

- Acceptance filter (single and dual filter modes)
- Error detection and handling:
- Error counters
- Configurable error interrupt threshold
- Error code capture
- Arbitration lost capture

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Two-wire Automotive Interface.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.17. USB 2.0 OTG Full-Speed Interface

ESP32-S3 features a full-speed USB OTG interface along with an integrated transceiver. The USB OTG interface complies with the USB 2.0 specification.

## General Features

- FS and LS data rates
- HNP and SRP as A-device or B-device
- Dynamic FIFO (DFIFO) sizing
- Multiple modes of memory access
- Scatter/Gather DMA mode
- Buffer DMA mode
- Slave mode
- Can choose integrated transceiver or external transceiver
- Utilizing integrated transceiver with USB Serial/JTAG by time-division multiplexing when only integrated transceiver is used
- Support USB OTG using one of the transceivers while USB Serial/JTAG using the other one when both integrated transceiver or external transceiver are used

## Device Mode Features

- Endpoint number 0 always present (bi-directional, consisting of EPO IN and EPO OUT)
- Six additional endpoints (endpoint numbers 1 to 6), configurable as IN or OUT
- Maximum of five IN endpoints concurrently active at any time (including EPO IN)
- All OUT endpoints share a single RX FIFO
- Each IN endpoint has a dedicated TX FIFO

## Host Mode Features

- Eight channels (pipes)
- A control pipe consists of two channels (IN and OUT), as IN and OUT transactions must be handled separately. Only Control transfer type is supported.
- Each of the other seven channels is dynamically configurable to be IN or OUT, and supports Bulk, Isochronous, and Interrupt transfer types.
- All channels share an RX FIFO, non-periodic TX FIFO, and periodic TX FIFO. The size of each FIFO is configurable.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter USB On-The-Go.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.8 USB Serial/JTAG Controller

ESP32-S3 integrates a USB Serial/JTAG controller.

## Feature List

- USB Full-speed device.
- Can be configured to either use internal USB PHY of ESP32-S3 or external PHY via GPIO matrix.
- Fixed function device, hardwired for CDC-ACM (Communication Device Class - Abstract Control Model) and JTAG adapter functionality.
- Two OUT Endpoints, three IN Endpoints in addition to Control Endpoint 0; Up to 64-byte data payload size.
- Internal PHY, so no or very few external components needed to connect to a host computer.
- CDC-ACM adherent serial port emulation is plug-and-play on most modern OSes.
- JTAG interface allows fast communication with CPU debug core using a compact representation of JTAG instructions.
- CDC-ACM supports host controllable chip reset and entry into download mode.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter USB Serial/JTAG Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.9 SD/MMC Host Controller

ESP32-S3 has an SD/MMC Host controller.

## Feature List

- Secure Digital (SD) memory version 3.0 and version 3.01
- Secure Digital I/O (SDIO) version 3.0
- Consumer Electronics Advanced Transport Architecture (CE-ATA) version 1.1
- Multimedia Cards (MMC version 4.41, eMMC version 4.5 and version 4.51)
- Up to 80 MHz clock output
- Three data bus modes:
- 1-bit
- 4-bit (supports two SD/SDIO/MMC 4.41 cards, and one SD card operating at 1.8 V in 4-bit mode)
- 8-bit

## Note:

When working at 80 MHz, the clock phase adjustment is limited and only phase 0° and 180° are supported. The PCB layout should be optimized accordingly to ensure timing closure.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter SD/MMC Host Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## Feature List

- Can generate a digital waveform with configurable periods and duty cycle. The duty cycle resolution can be up to 14 bits within a 1 ms period
- Multiple clock sources, including APB clock and external main crystal clock
- Can operate when the CPU is in Light-sleep mode
- Gradual increase or decrease of duty cycle, useful for the LED RGB color-fading generator

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter LED PWM Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.10 Motor Control PWM (MCPWM)

ESP32-S3 integrates two MCPWMs that can be used to drive digital motors and smart light. Each MCPWM peripheral has one clock divider (prescaler), three PWM timers, three PWM operators, and a capture module. PWM timers are used for generating timing references. The PWM operators generate desired waveform based on the timing references. Any PWM operator can be configured to use the timing references of any PWM timers. Different PWM operators can use the same PWM timer's timing references to produce related PWM

signals. PWM operators can also use different PWM timers' values to produce the PWM signals that work alone. Different PWM timers can also be synchronized together.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Motor Control PWM.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.11 Remote Control Peripheral (RMT)

The Remote Control Peripheral (RMT) is designed to send and receive infrared remote control signals.

## Feature List

- Four TX channels
- Four RX channels
- Support multiple channels (programmable) transmitting data simultaneously
- Eight channels share a 384 x 32-bit RAM
- Support modulation on TX pulses
- Support filtering and demodulation on RX pulses
- Wrap TX mode
- Wrap RX mode
- Continuous TX mode
- DMA access for TX mode on channel 3
- DMA access for RX mode on channel 7

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Remote Control Peripheral.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.1.12 Pulse Count Controller (PCNT)

The pulse count controller (PCNT) captures pulse and counts pulse edges through multiple modes.

## Feature List

- Four independent pulse counters (units) that count from 1 to 65535
- Each unit consists of two independent channels sharing one pulse counter
- All channels have input pulse signals (e.g. sig\_cho\_un) with their corresponding control signals (e.g. ctrl\_cho\_un)
- Independently filter glitches of input pulse signals (sig\_cho\_un and sig\_ch1\_un) and control signals (ctrl\_cho\_un and ctrl\_ch1\_un) on each unit

- Each channel has the following parameters:

1. Selection between counting on positive or negative edges of the input pulse signal

- 2. Configuration to Increment, Decrement, or Disable counter mode for control signal's high and low states

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter Pulse Count Controller.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.2 Analog Signal Processing

This subsection describes components on the chip that sense and process real-world data.

## 4.2.2.1 SAR ADC

ESP32-S3 integrates two 12-bit SAR ADCs and supports measurements on 20 channels (analog-enabled pins). For power-saving purpose, the ULP coprocessors in ESP32-S3 can also be used to measure voltage in sleep modes. By using threshold settings or other methods, we can awaken the CPU from sleep modes.

Note:

Please note that the ADC2\_CH... analog functions (see Table 2-8 Analog Functions) cannot be used with Wi-Fi simultaneously.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter On-Chip Sensors and Analog Signal Processing.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.2.2.2 Temperature Sensor

The temperature sensor generates a voltage that varies with temperature. The voltage is internally converted via an ADC into a digital value.

The temperature sensor has a range of -40 °C to 125 °C. It is designed primarily to sense the temperature changes inside the chip. The temperature value depends on factors such as microcontroller clock frequency or I/O load. Generally, the chip's internal temperature is higher than the ambient temperature.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter On-Chip Sensors and Analog Signal Processing.

## 4.2.2.3 Touch Sensor

ESP32-S3 has 14 capacitive-sensing GPIOs, which detect variations induced by touching or approaching the GPIOs with a finger or other objects. The low-noise nature of the design and the high sensitivity of the circuit allow relatively small pads to be used. Arrays of pads can also be used, so that a larger area or more points

can be detected. The touch sensing performance can be further enhanced by the waterproof design and digital filtering feature.

## Note:

ESP32-S3 touch sensor has not passed the Conducted Susceptibility (CS) test for now, and thus has limited application scenarios.

For details, see ESP32-S3 Technical Reference Manual &gt; Chapter On-Chip Sensors and Analog Signal Processing.

## Pin Assignment

For details, see Section 2.3.5 Peripheral Pin Assignment.

## 4.3 Wireless Communication

This section describes the chip's wireless communication capabilities, spanning radio technology, Wi-Fi, Bluetooth, and 802.15.4.

## 4.3.1 Radio

This subsection describes the fundamental radio technology embedded in the chip that facilitates wireless communication and data exchange.

## 4.3.1.1 2.4 GHz Receiver

The 2.4 GHz receiver demodulates the 2.4 GHz RF signal to quadrature baseband signals and converts them to the digital domain with two high-resolution, high-speed ADCs. To adapt to varying signal channel conditions, ESP32-S3 integrates RF filters, Automatic Gain Control (AGC), DC offset cancelation circuits, and baseband filters.

## 4.3.1.2 2.4 GHz Transmitter

The 2.4 GHz transmitter modulates the quadrature baseband signals to the 2.4 GHz RF signal, and drives the antenna with a high-powered CMOS power amplifier. The use of digital calibration further improves the linearity of the power amplifier.

To compensate for receiver imperfections, additional calibration methods are built into the chip, including:

- Carrier leakage compensation
- I/Q amplitude/phase matching
- Baseband nonlinearities suppression
- RF nonlinearities suppression
- Antenna matching

These built-in calibration routines reduce the cost and time to the market for your product, and eliminate the need for specialized testing equipment.

## 4.3.1.3 Clock Generator

The clock generator produces quadrature clock signals of 2.4 GHz for both the receiver and the transmitter. All components of the clock generator are integrated into the chip, including inductors, varactors, filters, regulators, and dividers.

The clock generator has built-in calibration and self-test circuits. Quadrature clock phases and phase noise are optimized on chip with patented calibration algorithms which ensure the best performance of the receiver and the transmitter.

## 4.3.2 Wi-Fi

This subsection describes the chip's Wi-Fi capabilities, which facilitate wireless communication at a high data rate.

## 4.3.2.1 Wi-Fi Radio and Baseband

The ESP32-S3 Wi-Fi radio and baseband support the following features:

- 802.11b/g/n
- 802.11n MCSO-7 that supports 20 MHz and 40 MHz bandwidth
- 802.11n MCS32
- 802.11n 0.4 μs guard-interval
- Data rate up to 150 Mbps
- RX STBC (single spatial stream)
- Adjustable transmitting power
- Antenna diversity:

ESP32-S3 supports antenna diversity with an external RF switch. This switch is controlled by one or more GPIOs, and used to select the best antenna to minimize the effects of channel imperfections.

## 4.3.2.2 Wi-Fi MAC

ESP32-S3 implements the full 802.11b/g/n Wi-Fi MAC protocol. It supports the Basic Service Set (BSS) STA and SoftAP operations under the Distributed Control Function (DCF). Power management is handled automatically with minimal host interaction to minimize the active duty period.

The ESP32-S3 Wi-Fi MAC applies the following low-level protocol functions automatically:

- Four virtual Wi-Fi interfaces
- Simultaneous Infrastructure BSS Station mode, SoftAP mode, and Station + SoftAP mode
- RTS protection, CTS protection, Immediate Block ACK
- Fragmentation and defragmentation
- TX/RX A-MPDU, TX/RX A-MSDU
- TXOP
- WMM
- GCMP, CCMP, TKIP, WAPI, WEP, BIP, WPA2-PSK/WPA2-Enterprise, and WPA3-PSK/WPA3-Enterprise
- Automatic beacon monitoring (hardware TSF)
- 802.11mc FTM

## 4.3.2.3 Networking Features

Users are provided with libraries for TCP/IP networking, ESP-WIFI-MESH networking, and other networking protocols over Wi-Fi. TLS 1.2 support is also provided.

## 4.3.3 Bluetooth LE

This subsection describes the chip's Bluetooth capabilities, which facilitate wireless communication for low-power, short-range applications. ESP32-S3 includes a Bluetooth Low Energy subsystem that integrates a

hardware link layer controller, an RF/modem block and a feature-rich software protocol stack. It supports the core features of Bluetooth 5 and Bluetooth Mesh.

## 4.3.3.1 Bluetooth LE PHY

Bluetooth Low Energy radio and PHY in ESP32-S3 support:

- 1 Mbps PHY
- 2 Mbps PHY for high transmission speed and high data throughput
- Coded PHY for high RX sensitivity and long range (125 Kbps and 500 Kbps)
- Class 1 transmit power without external PA
- HW Listen Before Talk (LBT)

## 4.3.3.2 Bluetooth LE Link Controller

Bluetooth Low Energy Link Layer Controller in ESP32-S3 supports:

- LE Advertising Extensions, to enhance broadcasting capacity and broadcast more intelligent data
- Multiple Advertising Sets
- Simultaneous Advertising and Scanning
- Multiple connections in simultaneous central and peripheral roles
- Adaptive Frequency Hopping (AFH) and Channel Assessment
- LE Channel Selection Algorithm #2
- Connection Parameter Update
- High Duty Cycle Non-Connectable Advertising
- LE Privacy v1.2
- LE Data Packet Length Extension
- Link Layer Extended Scanner Filter Policies
- Low Duty Cycle Directed Advertising
- Link Layer Encryption
- LE Ping

## 5 Electrical Characteristics

## 5.1 Absolute Maximum Ratings

Stresses above those listed in Table 5-1 Absolute Maximum Ratings may cause permanent damage to the device. These are stress ratings only and normal operation of the device at these or any other conditions beyond those indicated in Section 5.2 Recommended Operating Conditions is not implied. Exposure to absolute-maximum-rated conditions for extended periods may affect device reliability.

Table 5-1. Absolute Maximum Ratings

| Parameter          | Description                  | Min   |   Max | Unit   |
|--------------------|------------------------------|-------|-------|--------|
| Input power pins 1 | Allowed input voltage        | -0.3  |   3.6 | V      |
| I output 2         | Cumulative IO output current | —     |  1500 | mA     |
| T STORE            | Storage temperature          | -40   |   150 | °C     |

1 For more information on input power pins, see Section 2.5.1 Power Pins.

2 The product proved to be fully functional after all its IO pins were pulled high while being connected to ground for 24 consecutive hours at ambient temperature of 25 °C.

## 5.2 Recommended Operating Conditions

For recommended ambient temperature, see Section 1 ESP32-S3 Series Comparison.

Table 5-2. Recommended Operating Conditions

| Parameter 1        | Description               |   Min | Typ   | Max   | Unit   |
|--------------------|---------------------------|-------|-------|-------|--------|
| VDDA, VDD3P3       | Recommended input voltage |   3.0 | 3.3   | 3.6   | V      |
| VDD3P3_RTC 2       | Recommended input voltage |   3.0 | 3.3   | 3.6   | V      |
| VDD_SPI (as input) | —                         |   1.8 | 3.3   | 3.6   | V      |
| VDD3P3_CPU 3       | Recommended input voltage |   3.0 | 3.3   | 3.6   | V      |
| I VDD 4            | Cumulative input current  |   0.5 | —     | —     | A      |

1 See in conjunction with Section 2.5 Power Supply.

2 If VDD3P3\_RTC is used to power VDD\_SPI (see Section 2.5.2 Power Scheme), the voltage drop on R SPI should be accounted for. See also Section 5.3 VDD\_SPI Output Characteristics.

3 If writing to eFuses, the voltage on VDD3P3\_CPU should not exceed 3.3 V as the circuits responsible for burning eFuses are sensitive to higher voltages.

4 If you use a single power supply, the recommended output current is 500 mA or more.

## 5.3 VDD\_SPI Output Characteristics

Table 5-3. VDD\_SPI Internal and Output Characteristics

| Parameter   | Description 1                                                                           |   Typ | Unit   |
|-------------|-----------------------------------------------------------------------------------------|-------|--------|
| RSPI        | VDD_SPI powered by VDD3P3_RTC via RSPI for 3.3 V flash/PSRAM 2                          |    14 | Ω      |
| ISPI        | Output current when VDD_SPI is powered by Flash Voltage Regulator for 1.8 V flash/PSRAM |    40 | mA     |

1 See in conjunction with Section 2.5.2 Power Scheme.

2 VDD3P3\_RTC must be more than VDD\_flash\_min + l\_flash\_max * RSPI ; where

- VDD\_flash\_min - minimum operating voltage of flash/PSRAM
- l\_flash\_max - maximum operating current of flash/PSRAM

## 5.4 DC Characteristics (3.3 V, 25 °C)

Table 5-4. DC Characteristics (3.3 V, 25 °C)

| Parameter   | Description                                                                | Min          | Typ   | Max          | Unit   |
|-------------|----------------------------------------------------------------------------|--------------|-------|--------------|--------|
| CIN         | Pin capacitance                                                            | —            | 2     | —            | pF     |
| VIH         | High-level input voltage                                                   | 0.75 × VDD 1 | —     | VDD 1 + 0.3  | V      |
| VL          | Low-level input voltage                                                    | -0.3         | —     | 0.25 × VDD 1 | V      |
| lIH         | High-level input current                                                   | —            | —     | 50           | nA     |
| lIL         | Low-level input current                                                    | —            | —     | 50           | nA     |
| VOH 2       | High-level output voltage                                                  | 0.8 × VDD 1  | —     | —            | V      |
| VOL 2       | Low-level output voltage                                                   | —            | —     | 0.1 × VDD 1  | V      |
| lOH         | High-level source current (VDD 1 = 3.3 V, VOH >= 2.64 V, PAD_DRIVER = 3)   | —            | 40    | —            | mA     |
| lOL         | Low-level sink current (VDD 1 = 3.3 V, VOL = 0.495 V, PAD_DRIVER = 3)      | —            | 28    | —            | mA     |
| RPU         | Internal weak pull-up resistor                                             | —            | 45    | —            | KΩ     |
| RPD         | Internal weak pull-down resistor                                           | —            | 45    | —            | kΩ     |
| VIH_nRST    | Chip reset release voltage (CHIP_PU voltage is within the specified range) | 0.75 × VDD 1 | —     | VDD 1 + 0.3  | V      |
| VIL_nRST    | Chip reset voltage (CHIP_PU voltage is within the specified range)         | -0.3         | —     | 0.25 × VDD 1 | V      |

1 VDD - voltage from a power pin of a respective power domain.

2 VOH and VOL are measured using high-impedance load.

## 5.5 ADC Characteristics

The measurements in this section are taken with an external 100 nF capacitor connected to the ADC, using DC signals as input, and at an ambient temperature of 25 °C with disabled Wi-Fi.

Table 5-5. ADC Characteristics

| Symbol                           | Min   |   Max | Unit   |
|----------------------------------|-------|-------|--------|
| DNL (Differential nonlinearity)¹ | -4    |     4 | LSB    |
| INL (Integral nonlinearity)      | -8    |     8 | LSB    |
| Sampling rate                    | —     |   100 | kSPS 2 |

¹ To get better DNL results, you can sample multiple times and apply a filter, or calculate the average value.

² kSPS means kilo samples-per-second.

The calibrated ADC results after hardware calibration and software calibration are shown in Table 5-6. For higher accuracy, you may implement your own calibration methods.

Table 5-6. ADC Calibration Results

| Parameter   | Description                                     |   Min |   Max | Unit   |
|-------------|-------------------------------------------------|-------|-------|--------|
| Total error | ATTENO, effective measurement range of 0 ~ 850  |    -5 |     5 | mV     |
| Total error | ATTEN1, effective measurement range of 0 ~ 1100 |    -6 |     6 | mV     |
| Total error | ATTEN2, effective measurement range of 0 ~ 1600 |   -10 |    10 | mV     |
| Total error | ATTEN3, effective measurement range of 0 ~ 2900 |   -50 |    50 | mV     |

## 5.6 Current Consumption

## 5.6.1 Current Consumption in Active Mode

The current consumption measurements are taken with a 3.3 V supply at 25 °C ambient temperature.

TX current consumption is rated at a 100% duty cycle.

RX current consumption is rated when the perispheres are disabled and the CPU idle.

Table 5-7. Current Consumption for Wi-Fi (2.4 GHz) in Active Mode

| Work Mode           | RF Condition   | Description                    |   Peak (mA) |
|---------------------|----------------|--------------------------------|-------------|
| Active (RF working) | TX             | 802.11b, 1 Mbps, @21 dBm       |         340 |
| Active (RF working) | TX             | 802.11g, 54 Mbps, @19 dBm      |         291 |
| Active (RF working) | TX             | 802.11n, HT20, MCS7, @18.5 dBm |         283 |
| Active (RF working) | TX             | 802.11n, HT40, MCS7, @18 dBm   |         286 |
| Active (RF working) | RX             | 802.11b/g/n, HT20              |          88 |
| Active (RF working) | RX             | 802.11n, HT40                  |          91 |

Table 5-8. Current Consumption for Bluetooth LE in Active Mode

| Work Mode           | RF Condition   | Description              |   Peak (mA) |
|---------------------|----------------|--------------------------|-------------|
| Active (RF working) | TX             | Bluetooth LE @ 21.0 dBm  |         335 |
| Active (RF working) | TX             | Bluetooth LE @ 9.0 dBm   |         193 |
| Active (RF working) | TX             | Bluetooth LE @ 0 dBm     |         176 |
| Active (RF working) | TX             | Bluetooth LE @ -15.0 dBm |         116 |
| Active (RF working) | RX             | Bluetooth LE             |          93 |

## 5.6.2 Current Consumption in Other Modes

The measurements below are applicable to ESP32-S3 and ESP32-S3FH8. Since ESP32-S3R2, ESP32-S3RH2, ESP32-S3R8, ESP32-S3R8V, ESP32-S3R16V, and ESP32-S3FN4R2 are embedded with PSRAM, their current consumption might be higher.

Table 5-9. Current Consumption in Modem-sleep Mode

| Work mode    |   Frequency (MHz) | Description                                                                        |   Typ1 (mA) |   Typ2 (mA) |
|--------------|-------------------|------------------------------------------------------------------------------------|-------------|-------------|
| Modem-sleep3 |                40 | WAITI (Dual core in idle state)                                                    |        13.2 |        18.8 |
| Modem-sleep3 |                40 | Single core running 32-bit data access instructions, the other core in idle state  |        16.2 |        21.8 |
| Modem-sleep3 |                40 | Dual core running 32-bit data access instructions                                  |        18.7 |        24.4 |
| Modem-sleep3 |                40 | Single core running 128-bit data access instructions, the other core in idle state |        19.9 |        25.4 |
| Modem-sleep3 |                40 | Dual core running 128-bit data access instructions                                 |        23.0 |        28.8 |
| Modem-sleep3 |                40 | WAITI                                                                              |        22.0 |        36.1 |
| Modem-sleep3 |                80 | Single core running 32-bit data access instructions, the other core in idle state  |        28.4 |        42.6 |
| Modem-sleep3 |                80 | Dual core running 32-bit data access instructions                                  |        33.1 |        47.3 |
| Modem-sleep3 |                80 | Single core running 128-bit data access instructions, the other core in idle state |        35.1 |        49.6 |
| Modem-sleep3 |                80 | Dual core running 128-bit data access instructions                                 |        41.8 |        56.3 |
| Modem-sleep3 |                80 | WAITI                                                                              |        27.6 |        42.3 |
| Modem-sleep3 |               160 | Single core running 32-bit data access instructions, the other core in idle state  |        39.9 |        54.6 |
| Modem-sleep3 |               160 | Dual core running 32-bit data access instructions                                  |        49.6 |        64.1 |
| Modem-sleep3 |               160 | Single core running 128-bit data access instructions, the other core in idle state |        54.4 |        69.2 |
| Modem-sleep3 |               160 | Dual core running 128-bit data access instructions                                 |        66.7 |        81.1 |
| Modem-sleep3 |               240 | WAITI                                                                              |        32.9 |        47.6 |
| Modem-sleep3 |               240 | Single core running 32-bit data access instructions, the other core in idle state  |        51.2 |        65.9 |
| Modem-sleep3 |               240 | Dual core running 32-bit data access instructions                                  |        66.2 |        81.3 |
| Modem-sleep3 |               240 | Single core running 128-bit data access instructions, the other core in idle state |        72.4 |        87.9 |

Cont'd on next page

Table 5-9 - cont'd from previous page

| Work mode   | Frequency (MHz)   | Description                                        |   Typ1 (mA) |   Typ2 (mA) |
|-------------|-------------------|----------------------------------------------------|-------------|-------------|
|             |                   | Dual core running 128-bit data access instructions |        91.7 |       107.9 |

1 Current consumption when all peripheral clocks are disabled.

2 Current consumption when all peripheral clocks are enabled. In practice, the current consumption might be different depending on which peripherals are enabled.

3 In Modem-sleep mode, Wi-Fi is clock gated, and the current consumption might be higher when accessing flash. For a flash rated at 80 Mbit/s, in SPI 2-line mode the consumption is 10 mA.

Table 5-10. Current Consumption in Low-Power Modes

| Work mode                      | Description                                                           |   Typ (μA) |
|--------------------------------|-----------------------------------------------------------------------|------------|
| Light-sleep 1                  | VDD_SPI and Wi-Fi are powered down, and all GPIOs are high-impedance. |        240 |
| Deep-sleep                     | The ULP co-processor is powered on 2                                  |        170 |
| Deep-sleep                     | ULP-RISC-V                                                            |        190 |
| ULP sensor-monitored pattern 3 | ULP sensor-monitored pattern 3                                        |         18 |
| ULP sensor-monitored pattern 3 | RTC memory and RTC peripherals are powered up.                        |          8 |
| ULP sensor-monitored pattern 3 | RTC memory is powered up. RTC peripherals are powered down.           |          7 |
| Power off                      | CHIP_PU is set to low level. The chip is shut down.                   |          1 |

1 In Light-sleep mode, all related SPI pins are pulled up. For chips embedded with PSRAM, please add corresponding PSRAM consumption values, e.g., 140 μA for 8 MB 8-line PSRAM (3.3 V), 200 μA for 8 MB 8-line PSRAM (1.8 V) and 40 μA for 2 MB 4-line PSRAM (3.3 V).

2 During Deep-sleep, when the ULP co-processor is powered on, peripherals such as GPIO and I2C are able to operate.

3 The 'ULP sensor-monitored pattern' refers to the mode where the ULP coprocessor or the sensor works periodically. When touch sensors work with a duty cycle of 1%, the typical current consumption is 18 μA.

## 5.7 Memory Specifications

The data below is sourced from the memory vendor datasheet. These values are guaranteed through design and/or characterization but are not fully tested in production. Devices are shipped with the memory erased.

Table 5-11. Flash Specifications

| Parameter   | Description                  | Min     | Typ   | Max   | Unit   |
|-------------|------------------------------|---------|-------|-------|--------|
| VCC         | Power supply voltage (1.8 V) | 1.65    | 1.80  | 2.00  | V      |
| VCC         | Power supply voltage (3.3 V) | 2.7     | 3.3   | 3.6   | V      |
| F C         | Maximum clock frequency      | 80      | —     | —     | MHz    |
| —           | Program/erase cycles         | 100,000 | —     | —     | cycles |
| T RET       | Data retention time          | 20      | —     | —     | years  |
| T PP        | Page program time            | —       | 0.8   | 5     | ms     |
| T SE        | Sector erase time (4 KB)     | —       | 70    | 500   | ms     |

Cont'd on next page

Table 5-11 - cont'd from previous page

| Parameter   | Description              | Min   |   Typ |   Max | Unit   |
|-------------|--------------------------|-------|-------|-------|--------|
| T BE1       | Block erase time (32 KB) | —     |   0.2 |     2 | s      |
| T BE2       | Block erase time (64 KB) | —     |   0.3 |     3 | s      |
| T CE        | Chip erase time (16 Mb)  | —     |     7 |    20 | s      |
| T CE        | Chip erase time (32 Mb)  | —     |    20 |    60 | s      |
| T CE        | Chip erase time (64 Mb)  | —     |    25 |   100 | s      |
| T CE        | Chip erase time (128 Mb) | —     |    60 |   200 | s      |
| T CE        | Chip erase time (256 Mb) | —     |    70 |   300 | s      |

Table 5-12. PSRAM Specifications

| Parameter   | Description                  |   Min | Typ   | Max   | Unit   |
|-------------|------------------------------|-------|-------|-------|--------|
| VCC         | Power supply voltage (1.8 V) |  1.62 | 1.80  | 1.98  | V      |
| VCC         | Power supply voltage (3.3 V) |   2.7 | 3.3   | 3.6   | V      |
| F C         | Maximum clock frequency      |    80 | —     | —     | MHz    |

## 5.8 Reliability

Table 5-13. Reliability Qualifications

| Test Item                                        | Test Conditions                                   | Test Standard      |
|--------------------------------------------------|---------------------------------------------------|--------------------|
| HTOL (High Temperature Operating Life)           | 125 °C, 1000 hours                                | JESD22-A108        |
| ESD (Electro-Static Discharge Sensitivity)       | HBM (Human Body Mode) 1 ± 2000 V                  | JS-001             |
| ESD (Electro-Static Discharge Sensitivity)       | CDM (Charge Device Mode) 2 ± 1000 V               | JS-002             |
| Latch up                                         | Current trigger ± 200 mA                          | JESD78             |
| Latch up                                         | Voltage trigger 1.5 × VDDmax                      | JESD78             |
| Preconditioning                                  | Bake 24 hours @125 °C                             | J-STD-020, JESD47, |
| Preconditioning                                  | Moisture soak (level 3: 192 hours @30 °C, 60% RH) | JESD22-A113        |
| TCT (Temperature Cycling Test)                   | -65 °C / 150 °C, 500 cycles                       | JESD22-A104        |
| uHAST (Highly Accelerated Stress Test, unbiased) | 130 °C, 85% RH, 96 hours                          | JESD22-A118        |
| HTSL (High Temperature Storage Life)             | 150 °C, 1000 hours                                | JESD22-A103        |
| LTSL (Low Temperature Storage Life)              | -40 °C, 1000 hours                                | JESD22-A119        |

1 JEDEC document JEP155 states that 500 V HBM allows safe manufacturing with a standard ESD control process.

2 JEDEC document JEP157 states that 250 V CDM allows safe manufacturing with a standard ESD control process.

## 6 RF Characteristics

This section contains tables with RF characteristics of the Espressif product.

The RF data is measured at the antenna port, where RF cable is connected, including the front-end loss. The front-end circuit is a 0 Ω resistor.

Devices should operate in the center frequency range allocated by regional regulatory authorities. The target center frequency range and the target transmit power are configurable by software. See ESP RF Test Tool and Test Guide for instructions.

Unless otherwise stated, the RF tests are conducted with a 3.3 V (±5%) supply at 25 °C ambient temperature.

## 6.1 Wi-Fi Radio

Table 6-1. Wi-Fi RF Characteristics

| Name                                        | Description      |
|---------------------------------------------|------------------|
| Center frequency range of operating channel | 2412 ~ 2484 MHz  |
| Wi-Fi wireless standard                     | IEEE 802.11b/g/n |

## 6.1.1 Wi-Fi RF Transmitter (TX) Characteristics

Table 6-2. TX Power with Spectral Mask and EVM Meeting 802.11 Standards

| Rate                | Min (dBm)   |   Typ (dBm) | Max (dBm)   |
|---------------------|-------------|-------------|-------------|
| 802.11b, 1 Mbps     | —           |        21.0 | —           |
| 802.11b, 11 Mbps    | —           |        21.0 | —           |
| 802.11g, 6 Mbps     | —           |        20.5 | —           |
| 802.11g, 54 Mbps    | —           |        19.0 | —           |
| 802.11n, HT20, MCSO | —           |        19.5 | —           |
| 802.11n, HT20, MCS7 | —           |        18.5 | —           |
| 802.11n, HT40, MCSO | —           |        19.5 | —           |
| 802.11n, HT40, MCS7 | —           |        18.0 | —           |

Table 6-3. TX EVM Test 1

| Rate                       | Min (dB)   |   Typ (dB) |   Limit (dB) |
|----------------------------|------------|------------|--------------|
| 802.11b, 1 Mbps, @21 dBm   | —          |      -24.5 |          -10 |
| 802.11b, 11 Mbps, @21 dBm  | —          |      -24.5 |          -10 |
| 802.11g, 6 Mbps, @20.5 dBm | —          |      -21.5 |           -5 |
| 802.11g, 54 Mbps, @19 dBm  | —          |      -28.0 |          -25 |

Cont'd on next page

Table 6-3 - cont'd from previous page

| Rate                           | Min (dB)   |   Typ (dB) |   Limit (dB) |
|--------------------------------|------------|------------|--------------|
| 802.11n, HT20, MCSO, @19.5 dBm | —          |      -23.0 |           -5 |
| 802.11n, HT20, MCS7, @18.5 dBm | —          |      -29.5 |          -27 |
| 802.11n, HT40, MCSO, @19.5 dBm | —          |      -23.0 |           -5 |
| 802.11n, HT40, MCS7, @18 dBm   | —          |      -29.5 |          -27 |

1 EVM is measured at the corresponding typical TX power provided in Table 6-2 TX Power with Spectral Mask and EVM Meeting 802.11 Standards above.

## 6.1.2 Wi-Fi RF Receiver (RX) Characteristics

For RX tests, the PER (packet error rate) limit is 8% for 802.11b, and 10% for 802.11g/n.

Table 6-4. RX Sensitivity

| Rate                | Min (dBm)   |   Typ (dBm) | Max (dBm)   |
|---------------------|-------------|-------------|-------------|
| 802.11b, 1 Mbps     | —           |       -98.4 | —           |
| 802.11b, 2 Mbps     | —           |       -95.4 | —           |
| 802.11b, 5.5 Mbps   | —           |       -93.0 | —           |
| 802.11b, 11 Mbps    | —           |       -88.6 | —           |
| 802.11g, 6 Mbps     | —           |       -93.2 | —           |
| 802.11g, 9 Mbps     | —           |       -91.8 | —           |
| 802.11g, 12 Mbps    | —           |       -91.2 | —           |
| 802.11g, 18 Mbps    | —           |       -88.6 | —           |
| 802.11g, 24 Mbps    | —           |       -86.0 | —           |
| 802.11g, 36 Mbps    | —           |       -82.4 | —           |
| 802.11g, 48 Mbps    | —           |       -78.2 | —           |
| 802.11g, 54 Mbps    | —           |       -76.5 | —           |
| 802.11n, HT20, MCSO | —           |       -92.6 | —           |
| 802.11n, HT20, MCS1 | —           |       -91.0 | —           |
| 802.11n, HT20, MCS2 | —           |       -88.2 | —           |
| 802.11n, HT20, MCS3 | —           |       -85.0 | —           |
| 802.11n, HT20, MCS4 | —           |       -81.8 | —           |
| 802.11n, HT20, MCS5 | —           |       -77.4 | —           |
| 802.11n, HT20, MCS6 | —           |       -75.8 | —           |
| 802.11n, HT20, MCS7 | —           |       -74.2 | —           |
| 802.11n, HT40, MCSO | —           |       -90.0 | —           |
| 802.11n, HT40, MCS1 | —           |       -88.0 | —           |
| 802.11n, HT40, MCS2 | —           |       -85.2 | —           |
| 802.11n, HT40, MCS3 | —           |       -82.0 | —           |
| 802.11n, HT40, MCS4 | —           |       -79.0 | —           |
| 802.11n, HT40, MCS5 | —           |       -74.4 | —           |

Cont'd on next page

Table 6-4 - cont'd from previous page

| Rate                | Min (dBm)   |   Typ (dBm) | Max (dBm)   |
|---------------------|-------------|-------------|-------------|
| 802.11n, HT40, MCS6 | —           |       -72.8 | —           |
| 802.11n, HT40, MCS7 | —           |       -71.4 | —           |

Table 6-5. Maximum RX Level

| Rate                | Min (dBm)   |   Typ (dBm) | Max (dBm)   |
|---------------------|-------------|-------------|-------------|
| 802.11b, 1 Mbps     | —           |           5 | —           |
| 802.11b, 11 Mbps    | —           |           5 | —           |
| 802.11g, 6 Mbps     | —           |           5 | —           |
| 802.11g, 54 Mbps    | —           |           0 | —           |
| 802.11n, HT20, MCS0 | —           |           5 | —           |
| 802.11n, HT20, MCS7 | —           |           0 | —           |
| 802.11n, HT40, MCS0 | —           |           5 | —           |
| 802.11n, HT40, MCS7 | —           |           0 | —           |

Table 6-6. RX Adjacent Channel Rejection

| Rate                | Min (dB)   |   Typ (dB) | Max (dB)   |
|---------------------|------------|------------|------------|
| 802.11b, 1 Mbps     | —          |         35 | —          |
| 802.11b, 11 Mbps    | —          |         35 | —          |
| 802.11g, 6 Mbps     | —          |         31 | —          |
| 802.11g, 54 Mbps    | —          |         20 | —          |
| 802.11n, HT20, MCS0 | —          |         31 | —          |
| 802.11n, HT20, MCS7 | —          |         16 | —          |
| 802.11n, HT40, MCS0 | —          |         25 | —          |
| 802.11n, HT40, MCS7 | —          |         11 | —          |

## 6.2 Bluetooth LE Radio

Table 6-7. Bluetooth LE Frequency

| Parameter                             |   Min (MHz) | Typ (MHz)   |   Max (MHz) |
|---------------------------------------|-------------|-------------|-------------|
| Center frequency of operating channel |        2402 | —           |        2480 |

## 6.2.1 Bluetooth LE RF Transmitter (TX) Characteristics

Table 6-8. Transmitter Characteristics - Bluetooth LE 1 Mbps

| Parameter                          | Description                                       | Min    |    Typ | Max   | Unit   |
|------------------------------------|---------------------------------------------------|--------|--------|-------|--------|
| RF transmit power                  | RF power control range                            | -24.00 |      0 | 20.00 | dBm    |
| RF transmit power                  | Gain control step                                 | —      |   3.00 | —     | dB     |
| Carrier frequency offset and drift | Max &#124;f n &#124; n = 0, 1, 2, . . . k         | —      |   2.50 | —     | kHz    |
| Carrier frequency offset and drift | Max &#124;f 0 - f n &#124;                        | —      |   2.00 | —     | kHz    |
| Carrier frequency offset and drift | Max &#124;f n - f n - 5 &#124;                    | —      |   1.39 | —     | kHz    |
| Carrier frequency offset and drift | &#124; f 1 - f 0 &#124;                           | —      |   0.80 | —     | kHz    |
| Modulation characteristics         | ∆ f 1avg                                          | —      | 249.00 | —     | kHz    |
| Modulation characteristics         | Min ∆ f 2max (for at least 99.9% of all ∆ f 2max) | —      | 198.00 | —     | kHz    |
| Modulation characteristics         | ∆ f 2avg/ ∆ f 1avg                                | —      |   0.86 | —     | —      |
| In-band spurious emissions         | ±2 MHz offset                                     | —      | -37.00 | —     | dBm    |
| In-band spurious emissions         | ±3 MHz offset                                     | —      | -42.00 | —     | dBm    |
| In-band spurious emissions         | >±3 MHz offset                                    | —      | -44.00 | —     | dBm    |

Table 6-9. Transmitter Characteristics - Bluetooth LE 2 Mbps

| Parameter                          | Description                                       | Min    |    Typ | Max   | Unit   |
|------------------------------------|---------------------------------------------------|--------|--------|-------|--------|
| RF transmit power                  | RF power control range                            | -24.00 |      0 | 20.00 | dBm    |
| RF transmit power                  | Gain control step                                 | —      |   3.00 | —     | dB     |
| Carrier frequency offset and drift | Max &#124;f n &#124; n = 0, 1, 2, . . . k         | —      |   2.50 | —     | kHz    |
| Carrier frequency offset and drift | Max &#124;f 0 - f n &#124;                        | —      |   1.90 | —     | kHz    |
| Carrier frequency offset and drift | Max &#124;f n - f n - 5 &#124;                    | —      |   1.40 | —     | kHz    |
| Carrier frequency offset and drift | &#124; f 1 - f 0 &#124;                           | —      |   1.10 | —     | kHz    |
| Modulation characteristics         | ∆ f 1avg                                          | —      | 499.00 | —     | kHz    |
| Modulation characteristics         | Min ∆ f 2max (for at least 99.9% of all ∆ f 2max) | —      | 416.00 | —     | kHz    |
| Modulation characteristics         | ∆ f 2avg/ ∆ f 1avg                                | —      |   0.89 | —     | —      |
| In-band spurious emissions         | ±4 MHz offset                                     | —      | -43.80 | —     | dBm    |
| In-band spurious emissions         | ±5 MHz offset                                     | —      | -45.80 | —     | dBm    |
| In-band spurious emissions         | >±5 MHz offset                                    | —      | -47.00 | —     | dBm    |

Table 6-10. Transmitter Characteristics - Bluetooth LE 125 Kbps

| Parameter                          | Description                               | Min    |   Typ | Max   | Unit   |
|------------------------------------|-------------------------------------------|--------|-------|-------|--------|
| RF transmit power                  | RF power control range                    | -24.00 |     0 | 20.00 | dBm    |
| RF transmit power                  | Gain control step                         | —      |  3.00 | —     | dB     |
| Carrier frequency offset and drift | Max &#124;f n &#124; n = 0, 1, 2, . . . k | —      |  0.80 | —     | kHz    |
| Carrier frequency offset and drift | Max &#124;f 0 - f n &#124;                | —      |  0.98 | —     | kHz    |
| Carrier frequency offset and drift | &#124; f n - f n - 3 &#124;               | —      |  0.30 | —     | kHz    |
| Carrier frequency offset and drift | &#124; f 0 - f 3 &#124;                   | —      |  1.00 | —     | kHz    |

Cont'd on next page

Table 6-10 - cont'd from previous page

| Parameter                  | Description                                                                        | Min   |    Typ | Max   | Unit   |
|----------------------------|------------------------------------------------------------------------------------|-------|--------|-------|--------|
| Modulation characteristics | $$\Delta f_{1\text{avg}}$$                                                         | —     | 248.00 | —     | kHz    |
| Modulation characteristics | Min $\Delta f_{1\text{max}}$ (for at least 99.9% of all $\Delta f_{1\text{max}}$ ) | —     | 222.00 | —     | kHz    |
| In-band spurious emissions | ±2 MHz offset                                                                      | —     | -37.00 | —     | dBm    |
| In-band spurious emissions | ±3 MHz offset                                                                      | —     | -42.00 | —     | dBm    |
| In-band spurious emissions | >±3 MHz offset                                                                     | —     | -44.00 | —     | dBm    |

Table 6-11. Transmitter Characteristics - Bluetooth LE 500 Kbps

| Parameter                          | Description                                                                        | Min    |    Typ | Max   | Unit   |
|------------------------------------|------------------------------------------------------------------------------------|--------|--------|-------|--------|
| RF transmit power                  | RF power control range                                                             | -24.00 |      0 | 20.00 | dBm    |
| RF transmit power                  | Gain control step                                                                  | —      |   3.00 | —     | dB     |
| Carrier frequency offset and drift | Max $&#124;f_{n}&#124;=0,1,2,\ldots k$                                             | —      |   0.70 | —     | kHz    |
| Carrier frequency offset and drift | Max $&#124;f_{0}-f_{n}&#124;$                                                      | —      |   0.90 | —     | kHz    |
| Carrier frequency offset and drift | $$&#124;f_{n}-f_{n-3}&#124;$$                                                      | —      |   0.85 | —     | kHz    |
| Carrier frequency offset and drift | $$&#124;f_{0}-f_{3}&#124;$$                                                        | —      |   0.34 | —     | kHz    |
| Modulation characteristics         | $$\Delta f_{2\text{avg}}$$                                                         | —      | 213.00 | —     | kHz    |
| Modulation characteristics         | Min $\Delta f_{2\text{max}}$ (for at least 99.9% of all $\Delta f_{2\text{max}}$ ) | —      | 196.00 | —     | kHz    |
| In-band spurious emissions         | ±2 MHz offset                                                                      | —      | -37.00 | —     | dBm    |
| In-band spurious emissions         | ±3 MHz offset                                                                      | —      | -42.00 | —     | dBm    |
| In-band spurious emissions         | >±3 MHz offset                                                                     | —      | -44.00 | —     | dBm    |

## 6.2.2 Bluetooth LE RF Receiver (RX) Characteristics

Table 6-12. Receiver Characteristics - Bluetooth LE 1 Mbps

| Parameter                           | Description        | Min   |   Typ | Max   | Unit   |
|-------------------------------------|--------------------|-------|-------|-------|--------|
| Sensitivity @30.8% PER              | —                  | —     | -97.5 | —     | dBm    |
| Maximum received signal @30.8% PER  | —                  | —     |     8 | —     | dBm    |
| Co-channel C/I                      | F = FO MHz         | —     |     9 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 1 MHz     | —     |    -3 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 1 MHz     | —     |    -3 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 2 MHz     | —     |   -28 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 2 MHz     | —     |   -30 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 3 MHz     | —     |   -31 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 3 MHz     | —     |   -33 | —     | dB     |
| Adjacent channel selectivity C/I    | F > FO + 3 MHz     | —     |   -32 | —     | dB     |
| Adjacent channel selectivity C/I    | F > FO - 3 MHz     | —     |   -36 | —     | dB     |
| Image frequency                     | —                  | —     |   -32 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage + 1 MHz | —     |   -39 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage - 1 MHz | —     |   -31 | —     | dB     |

Cont'd on next page

Table 6-12 - cont'd from previous page

| Parameter                        | Description          | Min   |   Typ | Max   | Unit   |
|----------------------------------|----------------------|-------|-------|-------|--------|
| Out-of-band blocking performance | 30 MHz ~ 2000 MHz    | —     |    -9 | —     | dBm    |
| Out-of-band blocking performance | 2003 MHz ~ 2399 MHz  | —     |   -19 | —     | dBm    |
| Out-of-band blocking performance | 2484 MHz ~ 2997 MHz  | —     |   -16 | —     | dBm    |
| Out-of-band blocking performance | 3000 MHz ~ 12.75 GHz | —     |    -5 | —     | dBm    |
| Intermodulation                  | —                    | —     |   -31 | —     | dBm    |

Table 6-13. Receiver Characteristics - Bluetooth LE 2 Mbps

| Parameter                           | Description          | Min   |   Typ | Max   | Unit   |
|-------------------------------------|----------------------|-------|-------|-------|--------|
| Sensitivity @30.8% PER              | —                    | —     | -93.5 | —     | dBm    |
| Maximum received signal @30.8% PER  | —                    | —     |     3 | —     | dBm    |
| Co-channel C/I                      | F = FO MHz           | —     |    10 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 2 MHz       | —     |    -8 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 2 MHz       | —     |    -5 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 4 MHz       | —     |   -31 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 4 MHz       | —     |   -33 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 6 MHz       | —     |   -37 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 6 MHz       | —     |   -37 | —     | dB     |
| Adjacent channel selectivity C/I    | F > FO + 6 MHz       | —     |   -40 | —     | dB     |
| Adjacent channel selectivity C/I    | F > FO - 6 MHz       | —     |   -40 | —     | dB     |
| Image frequency                     | —                    | —     |   -31 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage + 2 MHz   | —     |   -37 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage - 2 MHz   | —     |    -8 | —     | dB     |
| Out-of-band blocking performance    | 30 MHz ~ 2000 MHz    | —     |   -16 | —     | dBm    |
| Out-of-band blocking performance    | 2003 MHz ~ 2399 MHz  | —     |   -20 | —     | dBm    |
| Out-of-band blocking performance    | 2484 MHz ~ 2997 MHz  | —     |   -16 | —     | dBm    |
| Out-of-band blocking performance    | 3000 MHz ~ 12.75 GHz | —     |   -16 | —     | dBm    |
| Intermodulation                     | —                    | —     |   -30 | —     | dBm    |

Table 6-14. Receiver Characteristics - Bluetooth LE 125 Kbps

| Parameter                          | Description    | Min   |    Typ | Max   | Unit   |
|------------------------------------|----------------|-------|--------|-------|--------|
| Sensitivity @30.8% PER             | —              | —     | -104.5 | —     | dBm    |
| Maximum received signal @30.8% PER | —              | —     |      8 | —     | dBm    |
| Co-channel C/I                     | F = FO MHz     | —     |      6 | —     | dB     |
| Adjacent channel selectivity C/I   | F = FO + 1 MHz | —     |     -6 | —     | dB     |
| Adjacent channel selectivity C/I   | F = FO - 1 MHz | —     |     -5 | —     | dB     |
| Adjacent channel selectivity C/I   | F = FO + 2 MHz | —     |    -32 | —     | dB     |
| Adjacent channel selectivity C/I   | F = FO - 2 MHz | —     |    -39 | —     | dB     |
| Adjacent channel selectivity C/I   | F = FO + 3 MHz | —     |    -35 | —     | dB     |
| Adjacent channel selectivity C/I   | F = FO - 3 MHz | —     |    -45 | —     | dB     |
| Adjacent channel selectivity C/I   | F > FO + 3 MHz | —     |    -35 | —     | dB     |

Cont'd on next page

Table 6-14 - cont'd from previous page

| Parameter                           | Description        | Min   |   Typ | Max   | Unit   |
|-------------------------------------|--------------------|-------|-------|-------|--------|
|                                     | F > FO - 3 MHz     | —     |   -48 | —     | dB     |
| Image frequency                     | —                  | —     |   -35 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage + 1 MHz | —     |   -49 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage - 1 MHz | —     |   -32 | —     | dB     |

Table 6-15. Receiver Characteristics - Bluetooth LE 500 Kbps

| Parameter                           | Description        | Min   |   Typ | Max   | Unit   |
|-------------------------------------|--------------------|-------|-------|-------|--------|
| Sensitivity @30.8% PER              | —                  | —     |  -101 | —     | dBm    |
| Maximum received signal @30.8% PER  | —                  | —     |     8 | —     | dBm    |
| Co-channel C/I                      | F = FO MHz         | —     |     4 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 1 MHz     | —     |    -5 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 1 MHz     | —     |    -5 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 2 MHz     | —     |   -28 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 2 MHz     | —     |   -36 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO + 3 MHz     | —     |   -36 | —     | dB     |
| Adjacent channel selectivity C/I    | F = FO - 3 MHz     | —     |   -38 | —     | dB     |
| Adjacent channel selectivity C/I    | F > FO + 3 MHz     | —     |   -37 | —     | dB     |
| Adjacent channel selectivity C/I    | F > FO - 3 MHz     | —     |   -41 | —     | dB     |
| Image frequency                     | —                  | —     |   -37 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage + 1 MHz | —     |   -44 | —     | dB     |
| Adjacent channel to image frequency | F = Fimage - 1 MHz | —     |   -28 | —     | dB     |

## 7 Packaging

- For information about tape, reel, and product marking, please refer to ESP32-S3 Chip Packaging Information.
- The pins of the chip are numbered in anti-clockwise order starting from Pin 1 in the top view. For pin numbers and pin names, see also Figure 2-1 ESP32-S3 Pin Layout (Top View).
- The recommended land pattern source file (asc) is available for download. You can import the file with software such as PADS and Altium Designer.
- All ESP32-S3 chip variants have identical land pattern (see Figure 7-1) except ESP32-S3FH4R2 has a bigger EPAD (see Figure 7-2). The source file (asc) may be adopted for ESP32-S3FH4R2 by altering the size of the EPAD (see dimensions D2 and E2 in Figure 7-2).

Figure 7-1. QFN56 (7×7 mm) Package

![figure](ESP32-S3_datasheet_artifacts/p77_pic1.png)

Engineering drawing

Figure 7-2. QFN56 (7×7 mm) Package (Only for ESP32-S3FH4R2)

![figure](ESP32-S3_datasheet_artifacts/p78_pic1.png)

Cad drawing

|                              | SYNOM   | MIN   | NOM   | MAX   |      |
|------------------------------|---------|-------|-------|-------|------|
| TOTAL THONNESS               | A       | 0.8   | 0.85  | 0.9   |      |
| STAND OFF                    | A1      | 0     | 0.02  | 0.05  |      |
| MOLD THONNESS                | A2      | -     | -     | 0.05  |      |
| L/T THONNESS                 | A3      | -     | 0.203 | REF   |      |
| LEAD WIDTH                   | a       | b     | 0.15  | 0.2   | 0.25 |
| BODY SIZE                    | X       | 0     | 7     | 8SEC  |      |
| LEAD PITCH                   | Y       | e     | 0.4   | 8SEC  |      |
| EP SZE                       | X       | 2     | 5.6   | 5.7   |  5.8 |
| LEAD LENGTH                  | Y       | 5     | 6.5   | 5.7   |  5.8 |
| LEAD TIP TO EXPOSED PAD EDGE | K       | 0     | 3.4   | 0.5   |  0.4 |
| PACKAGE EDGE TOURNANCE       | a0      | 0     | 1.1   |       |      |
| MOLD FLATNESS                | c0      | 0     | 1.1   |       |      |
| COPLANITY                    | see     | 0.08  |       |       |      |
| LEAD OFFSET                  | bbb     | 0.07  |       |       |      |
| EXPOSED PAD OFFSET           | fff     | 0.1   |       |       |      |

| NOTES   | 1 REFER TO JDEC M0-220c   | 2 CORNERITY APPLES TO LEAIS. CORNER LEADS AND DE ATTACH PAI; 3 BAN TO USE THE LEAIS. 1 ENVIRONMENT-RELATED SUBSTANCES; 4 FINST: Cu/EP - S8-6-20d   |
|---------|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|

## ESP32-S3 Consolidated Pin Overview

Table 7-1. Consolidated Pin Overview

|   Pin No. | Pin Name   | Pin Type   | Pin Providing Power   | Pin Settings - At Reset   | Pin Settings - After Reset   | RTC IO MUX Function - F0   | RTC IO MUX Function - F3   | Analog Function - F0   | Analog Function - F1   | Analog Function - F0   | Analog Function - Type   | Analog Function - F1   | Analog Function - Type   | IO MUX Function - F2   | IO MUX Function - Type   | IO MUX Function - F3   | IO MUX Function - Type   | IO MUX Function - F4   | IO MUX Function - Type   |       |
|-----------|------------|------------|-----------------------|---------------------------|------------------------------|----------------------------|----------------------------|------------------------|------------------------|------------------------|--------------------------|------------------------|--------------------------|------------------------|--------------------------|------------------------|--------------------------|------------------------|--------------------------|-------|
|         1 | LNA_IN     | Analog     |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|         2 | VDD3P3     | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|         3 | VDD3P3     | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|         4 | CHIP_PU    | Analog     | VDD3P3_RTC            |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|         5 | GPIO0      | IO         | VDD3P3_RTC            | WPU, IE                   | WPU, IE                      | RTC_GPIO0                  | sar_i2c_scla_0             |                        |                        |                        | GPIO0                    | I/O/T                  | GPIO0                    | I/O/T                  |                          |                        |                          |                        |                          |       |
|         6 | GPIO1      | IO         | VDD3P3_RTC            | IE                        | IE                           | RTC_GPIO1                  | sar_i2c_scla_0             | TOUCH1                 | ADC1_CHO               | GPIO1                  | I/O/T                    | GPIO1                  | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|         7 | GPIO2      | IO         | VDD3P3_RTC            | IE                        | IE                           | RTC_GPIO2                  | sar_i2c_scla_1             | TOUCH2                 | ADC1_CH1               | GPIO2                  | I/O/T                    | GPIO2                  | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|         8 | GPIO3      | IO         | VDD3P3_RTC            | IE                        | IE                           | RTC_GPIO3                  | sar_i2c_scla_1             | TOUCH3                 | ADC1_CH2               | GPIO3                  | I/O/T                    | GPIO3                  | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|         9 | GPIO4      | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO4                  |                            | TOUCH4                 | ADC1_CH3               | GPIO4                  | I/O/T                    | GPIO4                  | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        10 | GPIO5      | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO5                  |                            | TOUCH5                 | ADC1_CH4               | GPIO5                  | I/O/T                    | GPIO5                  | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        11 | GPIO6      | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO6                  |                            | TOUCH6                 | ADC1_CH5               | GPIO6                  | I/O/T                    | GPIO6                  | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        12 | GPIO7      | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO7                  |                            | TOUCH7                 | ADC1_CH6               | GPIO7                  | I/O/T                    | GPIO7                  | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        13 | GPIO8      | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO8                  |                            | TOUCH8                 | ADC1_CH7               | GPIO8                  | I/O/T                    | GPIO8                  | I/O/T                    |                        |                          | SUBSPICS1              | O/T                      |                        |                          |       |
|        14 | GPIO9      | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO9                  |                            | TOUCH9                 | ADC1_CH8               | GPIO9                  | I/O/T                    | GPIO9                  | I/O/T                    |                        |                          | SUBSPHD                | I/O/T                    | FSPIHD                 | I/O/T                    |       |
|        15 | GPIO10     | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO10                 |                            | TOUCH10                | ADC1_CH9               | GPIO10                 | I/O/T                    | GPIO10                 | I/O/T                    | FSPI04                 |                          | I/O/T                  | SUBSPICSO                | O/T                    | FSPISO                   | I/O/T |
|        16 | GPIO11     | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO11                 |                            | TOUCH11                | ADC2_CHO               | GPIO11                 | I/O/T                    | GPIO11                 | I/O/T                    | FSPI05                 |                          | I/O/T                  | SUBSPID                  | I/O/T                  | FSPID                    |       |
|        17 | GPIO12     | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO12                 |                            | TOUCH12                | ADC2_CH1               | GPIO12                 | I/O/T                    | GPIO12                 | I/O/T                    | FSPI06                 |                          | I/O/T                  | SUBSPICLK                | O/T                    | FSPICLK                  | I/O/T |
|        18 | GPIO13     | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO13                 |                            | TOUCH13                | ADC2_CH2               | GPIO13                 | I/O/T                    | GPIO13                 | I/O/T                    | FSPI07                 |                          | I/O/T                  | SUBSPIQ                  | I/O/T                  | FSPIO                    | I/O/T |
|        19 | GPIO14     | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO14                 |                            | TOUCH14                | ADC2_CH3               | GPIO14                 | I/O/T                    | GPIO14                 | I/O/T                    | FSPIDQS                |                          | O/T                    | SUBSPWP                  | I/O/T                  | FSPIWP                   | I/O/T |
|        20 | VDD3P3_RTC | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|        21 | XTAL_32K_P | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO15                 |                            | XTAL_32K_P             | ADC2_CH4               | GPIO15                 | I/O/T                    | GPIO15                 | I/O/T                    | UORTS                  |                          | O                      |                          |                        |                          |       |
|        22 | XTAL_32K_N | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO16                 |                            | XTAL_32K_N             | ADC2_CH5               | GPIO16                 | I/O/T                    | GPIO16                 | I/O/T                    | UOCTS                  |                          | I                      |                          |                        |                          |       |
|        23 | GPIO17     | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO17                 |                            |                        |                        | ADC2_CH6               | GPIO17                   | I/O/T                  | GPIO17                   | I/O TXID               |                          | O                      |                          |                        |                          |       |
|        24 | GPIO18     | IO         | VDD3P3_RTC            |                           | IE                           | RTC_GPIO18                 |                            |                        | ADC2_CH7               | GPIO18                 | I/O/T                    | GPIO18                 | I/O/T                    | URRK                   |                          | II                     | CLK_OUT3                 | O                      |                          |       |
|        25 | GPIO19     | IO         | VDD3P3_RTC            |                           |                              | RTC_GPIO19                 |                            | USB_D-                 | ADC2_CH8               | GPIO19                 | I/O/T                    | GPIO19                 | I/O/T                    | URTS                   |                          | O                      | CLK_OUT2                 | O                      |                          |       |
|        26 | GPIO20     | IO         | VDD3P3_RTC            |                           | USB_PU                       | USB_PU                     | RTC_GPIO20                 |                        | USB_D+                 | ADC2_CH9               | GPIO20                   | I/O/T                  | GPIO20                   | I/O UTICS              |                          | II                     | CLK_OUT1                 | O                      |                          |       |
|        27 | GPIO21     | IO         | VDD3P3_RTC            |                           |                              |                            | RTC_GPIO21                 |                        |                        |                        | GPIO21                   | I/O/T                  | GPIO21                   | I/O/T                  |                          |                        |                          |                        |                          |       |
|        28 | SPICS1     | IO         | VDD_SPI               | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | SPICS1                 | O/T                      | GPIO26                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        29 | VDD_SPI    | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|        30 | SPIHD      | IO         | VDD_SPI               | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | SPIHD                  | I/O/T                    | GPIO27                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        31 | SPIWP      | IO         | VDD_SPI               | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | SPIWP                  | I/O/T                    | GPIO28                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        32 | SPICS0     | IO         | VDD_SPI               | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | SPICS0                 | O/T                      | GPIO29                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        33 | SPICLK     | IO         | VDD_SPI               | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | SPICLK                 | O/T                      | GPIO30                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        34 | SPIQ       | IO         | VDD_SPI               | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | SPIQ                   | I/O/T                    | GPIO31                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        35 | SPID       | IO         | VDD_SPI               | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | SPID                   | I/O/T                    | GPIO32                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        36 | SPICLK_N   | IO         | VDD_SPI/VDD3P3_CPU    | IE                        | IE                           |                            |                            |                        |                        | SPICLK_P_DIFF          | O/T                      | GPIO48                 | I/O/T                    | SUBSPICLK_P_DIFF       | O/T                      |                        |                          |                        |                          |       |
|        37 | SPICLK_P   | IO         | VDD_SPI/VDD3P3_CPU    | IE                        | IE                           |                            |                            |                        |                        | SPICLK_N_DIFF          | O/T                      | GPIO47                 | I/O/T                    | SUBSPICLK_N_DIFF       | O/T                      |                        |                          |                        |                          |       |
|        38 | GPIO33     | IO         | VDD_SPI/VDD3P3_CPU    | IE                        |                              | IE                         |                            |                        |                        | GPIO33                 | I/O/T                    | GPIO33                 | I/O/T                    | FSPIHD                 | I/O/T                    | SUBSPHIHD              | I/O/T                    | SPIQ4                  | I/O/T                    |       |
|        39 | GPIO34     | IO         | VDD_SPI/VDD3P3_CPU    | IE                        |                              | IE                         |                            |                        |                        | GPIO34                 | I/O/T                    | GPIO34                 | I/O/T                    | FSPECOS                | I/O/T                    | SUBSPCSO               | O/T                      | SPIQ5                  | I/O/T                    |       |
|        40 | GPIO35     | IO         | VDD_SPI/VDD3P3_CPU    | IE                        |                              | IE                         |                            |                        |                        | GPIO35                 | I/O/T                    | GPIO35                 | I/O/T                    | FSPID                  | I/O/T                    | SUBSPID                | I/O/T                    | SPIQ6                  | I/O/T                    |       |
|        41 | GPIO36     | IO         | VDD_SPI/VDD3P3_CPU    | IE                        |                              |                            |                            |                        |                        | GPIO36                 | I/O/T                    | GPIO36                 | I/O/T                    | FSPICLK                | I/O/T                    | SUBSPICLK              | O/T                      | SPIQ7                  | I/O/T                    |       |
|        42 | GPIO37     | IO         | VDD_SPI/VDD3P3_CPU    | IE                        |                              |                            |                            |                        |                        | GPIO37                 | I/O/T                    | GPIO37                 | I/O/T                    | FSPIQ                  | I/O/T                    | SUBSPIQ                | I/O/T                    | SPIDQS                 | I/O/T                    |       |
|        43 | GPIO38     | IO         | VDD3P3_CPU            | IE                        |                              |                            |                            |                        |                        | GPIO38                 | I/O/T                    | GPIO38                 | I/O/T                    | FSPIWP                 | I/O/T                    | SUBSPPIWP              | I/O/T                    |                        |                          |       |
|        44 | MTCK       | IO         | VDD3P3_CPU            | IE                        |                              |                            |                            |                        |                        | MTCK                   | II                       | GPIO39                 | I/O/T                    | CLK_OUT3               | O                        | SUBSPICST              | O/T                      |                        |                          |       |
|        45 | MTDO       | IO         | VDD3P3_CPU            | IE                        |                              |                            |                            |                        |                        | MTDO                   | O/T                      | GPIO40                 | I/O/T                    | CLK_OUT2               | O                        |                        |                          |                        |                          |       |
|        46 | VDD3P3_CPU | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|        47 | MTDI       | IO         | VDD3P3_CPU            | IE                        |                              |                            |                            |                        |                        | MTDI                   | II                       | GPIO41                 | I/O/T                    | CLK_OUT1               | O                        |                        |                          |                        |                          |       |
|        48 | MTMS       | IO         | VDD3P3_CPU            | IE                        |                              |                            |                            |                        |                        | MTMS                   | II                       | GPIO42                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        49 | UOTXD      | IO         | VDD3P3_CPU            | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | UOTXD                  | O                        | GPIO43                 | I/O/T                    | CLK_OUT1               | O                        |                        |                          |                        |                          |       |
|        50 | UORXD      | IO         | VDD3P3_CPU            | WPU, IE                   | WPU, IE                      |                            |                            |                        |                        | UORXD                  | II                       | GPIO44                 | I/O/T                    | CLK_OUT2               | O                        |                        |                          |                        |                          |       |
|        51 | GPIO45     | IO         | VDD3P3_CPU            | WPD, IE                   | WPD, IE                      |                            |                            |                        |                        | GPIO45                 | I/O/T                    | GPIO45                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        52 | GPIO46     | IO         | VDD3P3_CPU            | WPD, IE                   | WPD, IE                      |                            |                            |                        |                        | GPIO46                 | I/O/T                    | GPIO46                 | I/O/T                    |                        |                          |                        |                          |                        |                          |       |
|        53 | XTAL_N     | Analog     |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|        54 | XTAL_P     | Analog     |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|        55 | VDDA       | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|        56 | VDDA       | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |
|        57 | GND        | Power      |                       |                           |                              |                            |                            |                        |                        |                        |                          |                        |                          |                        |                          |                        |                          |                        |                          |       |

* For details, see Section 2 Pins. Regarding

highlighted cells, see Section 2.3.4 Restrictions for GPIOs and RTC\_GPIOs.

## Datasheet Versioning

| Datasheet Version            | Status              | Watermark                              | Definition                                                                                                                                                                                              |
|------------------------------|---------------------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| v0.1 ~ v0.5 (excluding v0.5) | Draft               | Confidential                           | This datasheet is under development for products in the design stage. Specifications may change without prior notice.                                                                                   |
| v0.5 ~ v1.0 (excluding v1.0) | Preliminary release | Preliminary                            | This datasheet is actively updated for products in the verification stage. Specifications may change before mass production, and the changes will be documentation in the datasheet's Revision History. |
| v1.0 and higher              | Official release    | —                                      | This datasheet is publicly released for products in mass production. Specifications are finalized, and major changes will be communicated via Product Change Notifications (PCN).                       |
| Any version                  | —                   | Not Recommended for New Design (NRND)1 | This datasheet is updated less frequently for products not recommended for new designs.                                                                                                                 |
| Any version                  | —                   | End of Life (EOL)2                     | This datasheet is no longer mtained for products that have reached end of life.                                                                                                                         |

1 Watermark will be added to the datasheet title page only when all the product variants covered by this datasheet are not recommended for new designs.

2 Watermark will be added to the datasheet title page only when all the product variants covered by this datasheet have reached end of life.

## Glossary

## module

A self-contained unit integrated within the chip to extend its capabilities, such as cryptographic modules, RF modules 2

## peripheral

A hardware component or subsystem within the chip to interface with the outside world 2

## in-package flash

Flash integrated directly into the chip's package, and external to the chip die 4, 13

## off-package flash

Flash external to the chip's package 20

## strapping pin

A type of GPIO pin used to configure certain operational settings during the chip's power-up, and can be reconfigured as normal GPIO after the chip's reset 32

## eFuse parameter

A parameter stored in an electrically programmable fuse (eFuse) memory within a chip. The parameter can be set by programming EFUSE\_PGM\_DATAn\_REG registers, and read by reading a register field named after the parameter 32

## SPI boot mode

A boot mode in which users load and execute the existing code from SPI flash 33

## joint download boot mode

A boot mode in which users can download code into flash via the UART or other interfaces (see Table 3-3 Chip Boot Mode Control &gt; Note), and load and execute the downloaded code from the flash or SRAM 33

## eFuse

A one-time programmable (OTP) memory which stores system and user parameters, such as MAC address, chip revision number, flash encryption key, etc. Value 0 indicates the default state, and value 1 indicates the eFuse has been programmed 39

## Related Documentation and Resources

## Related Documentation

- ESP32-S3 Technical Reference Manual – Detailed information on how to use the ESP32-S3 memory and peripherals.
- ESP32-S3 Hardware Design Guidelines – Guidelines on how to integrate the ESP32-S3 into your hardware product.
- ESP32-S3 Series SoC Errata – Descriptions of known errors in ESP32-S3 series of SoCs.
- Certificates

https://espressif.com/en/support/documents/certificates

- ESP32-S3 Product/Process Change Notifications (PCN) https://espressif.com/en/support/documents/pcs?keys=ESP32-S3
- ESP32-S3 Advisories – Information on security, bugs, compatibility, component reliability. https://espressif.com/en/support/documents/advisories?keys=ESP32-S3
- Documentation Updates and Update Notification Subscription https://espressif.com/en/support/download/documents

## Developer Zone

- ESP-IDF Programming Guide for ESP32-S3 – Extensive documentation for the ESP-IDF development framework.
- ESP-IDF and other development frameworks on GitHub. https://github.com/espressif
- ESP32 BBS Forum – Engineer-to-Engineer (E2E) Community for Espressif products where you can post questions, share knowledge, explore ideas, and help solve problems with fellow engineers. https://esp32.com/
- ESP-FAQ – A summary document of frequently asked questions released by Espressif. https://espressif.com/projects/esp-faq/en/latest/index.html
- The ESP Journal – Best Practices, Articles, and Notes from Espressif folks. https://blog.espressif.com/
- See the tabs SDKs and Demos, Apps, Tools, AT Firmware. https://espressif.com/en/support/download/sdks-demos

## Products

- ESP32-S3 Series SoCs – Browse through all ESP32-S3 SoCs. https://espressif.com/en/products/socs?id=ESP32-S3
- ESP32-S3 Series Modules – Browse through all ESP32-S3-based modules. https://espressif.com/en/products/modules?id=ESP32-S3
- ESP32-S3 Series DevKits – Browse through all ESP32-S3-based devkits. https://espressif.com/en/products/devkits?id=ESP32-S3
- ESP Product Selector – Find an Espressif hardware product suitable for your needs by comparing or applying filters. https://products.espressif.com/#/product-selector?language=en

## Contact Us

- See the tabs Sales Questions, Technical Enquiries, Circuit Schematic &amp; PCB Design Review, Get Samples (Online stores), Become Our Supplier, Comments &amp; Suggestions. https://espressif.com/en/contact-us/sales-questions

## Revision History

| Date       | Version   | Release notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|------------|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2026-03-05 | v2.2      | • Renamed the Digital Signature module to "RSA Digital Signature Peripheral (RSA_DS)" • Updated Figure 4-1. Address Mapping Structure • Added a note in Section 4.2.1.9 SD/MMC Host Controller • Updated table 5-10 Current Consumption in Low-Power Modes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 2025-11-28 | v2.1      | • Updated the status of ESP32-S3R2 to End of Life and added chip variant ESP32-S3RH2 • Updated "Ordering Code" to "Part Number" in Table 1-1 ESP32-S3 Series Comparison • Added Section 1.3 Chip Revision and chip version information in Table 1-1 ESP32-S3 Series Comparison • Added Section 2.3.5 Peripheral Pin Assignment and updated the Pin Assignment part for each subsection in Section 4.2 Peripherals • Updated Figure 3-1 Visualization of Timing Parameters for the Strapping Pins • Added Section 5.7 Memory Specifications • Added Table 5-8 Current Consumption for Bluetooth LE in Active Mode in Section 5.6 Current Consumption • Added Appendix Datasheet Status Definitions and Glossary • Other structural, formatting, and content improvements |
| 2025-04-24 | v2.0      | • Updated the status of ESP32-S3R8V to End of Life • Updated the CoreMark® score in Section CPU and Memory • Updated Figure 4.1.2 Memory Organization in Section 4-1 Address Mapping Structure • Updated the temperature sensor's measurement range in Section 4.2.2.2 Temperature Sensor • Added some notes in Chapter 6 RF Characteristics • Updated the source file link for the recommended land pattern in Chapter 7 Packaging                                                                                                                                                                                                                                                                                                                                     |

Cont'd on next page

## Cont'd from previous page

| Date       | Version   | Release notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|------------|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2024-09-11 | v1.9      | • Updated descriptions on the title page • Updated feature descriptions in Section Features and adjusted the format • Updated the pin introduction in Section 2.2 Pin Overview and adjusted the format • Updated descriptions in Section 2.3 IO Pins, and divided Section RTC and Analog Pin Functions into Section 2.3.3 Analog Functions and Section 2.3.2 RTC Functions • Updated Section Strapping Pins to Section 3 Boot Configurations • Adjusted the structure and section order in Section 4 Functional Description, deleted Section Peripheral Pin Configurations, and added the Pin Assignment part in each subsection in Section 4.2 Peripherals |
| 2023-11-24 | v1.8      | • Added chip variant ESP32-S3R16V and updated related information • Added the second and third table notes in Table 1-1 ESP32-S3 Series Comparison • Updated Section 3.1 Chip Boot Mode Control • Updated Section 5.5 ADC Characteristics • Other minor updates                                                                                                                                                                                                                                                                                                                                                                                             |
| 2023-06    | v1.7      | • Removed the sample status for ESP32-S3FH4R2 • Updated Figure ESP32-S3 Functional Block Diagram and Figure 4-2 Components and Power Domains • Added the predefined settings at reset and after reset for GPIO20 in Table 2-1 Pin Overview • Updated notes for Table 2-4 IO MUX Functions • Updated the clock name "FOSC_CLK" to "RC_FAST_CLK" in Section 4.1.3.5 Power Management Unit (PMU) • Updated descriptions in Section 4.2.1.5 Serial Peripheral Interface (SPI) and Section 4.1.4.3 RSA Accelerator • Other minor updates                                                                                                                         |

Cont'd on next page

## Cont'd from previous page

| Date    | Version   | Release notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|---------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2023-02 | v1.6      | • Improved the content in the following sections: – Section Product Overview – Section 2 Pins – Section 4.1.3.5 Power Management Unit (PMU) – Section 4.2.1.5 Serial Peripheral Interface (SPI) – Section 5.1 Absolute Maximum Ratings – Section 5.2 Recommended Operating Conditions – Section 5.3 VDD_SPI Output Characteristics – Section 5.5 ADC Characteristics • Added ESP32-S3 Consolidated Pin Overview • Updated the notes in Section 1 ESP32-S3 Series Comparison and Section 7 Packaging • Updated the effective measurement range in Table 5-5 ADC Characteristics • Updated the Bluetooth maximum transmit power • Other minor updates |
| 2022-12 | v1.5      | • Removed the "External PA is supported" feature from Section Features • Updated the ambient temperature for ESP32-S3FH4R2 from -40 ~ 105 °C to -40 ~ 85 °C • Added two notes in Section 7                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 2022-11 | v1.4      | • Added the package information for ESP32-S3FH4R2 in Section 7 • Added ESP32-S3 Series SoC Errata in Section • Other minor updates                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 2022-09 | v1.3      | • Added a note about the maximum ambient temperature of R8 series chips to Table 1-1 and Table 5-2 • Added information about power-up glitches for some pins in Section 2.2 • Added the information about VDD3P3 power pins to Table 2.2 and Section 2.5.2 • Updated section 4.3.3.1 • Added the fourth note in Table 2-1 • Updated the minimum and maximum values of Bluetooth LE RF transmit power in Section 6.2.1 • Other minor updates                                                                                                                                                                                                         |
| 2022-07 | v1.2      | • Updated description of ROM code printing in Section 3 • Updated Figure ESP32-S3 Functional Block Diagram • Update Section 5.6 • Deleted the hyperlinks in Application                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

Cont'd on next page

## Cont'd from previous page

| Date       | Version   | Release notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|------------|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2022-04    | v1.1      | • Synchronized eFuse size throughout • Updated pin description in Table 2-1 • Updated SPI resistance in Table 5-3 • Added information about chip ESP32-S3FH4R2                                                                                                                                                                                                                                                                                                                                                                                                             |
| 2022-01    | v1.0      | • Added wake-up sources for Deep-sleep mode • Added Table 3-4 for default configurations of VDD_SPI • Added ADC calibration results in Table 5-5 • Added typical values when all peripherals and peripheral clocks are enabled to Table 5-9 • Added more descriptions of modules/peripherals in Section 4 • Updated Figure ESP32-S3 Functional Block Diagram • Updated JEDEC specification • Updated Wi-Fi RF data in Section 5.6 • Updated temperature for ESP32-S3R8 and ESP32-S3R8V • Updated description of Deep-sleep mode in Table 5-10 • Updated wording throughout |
| 2021-10-12 | v0.6.1    | Updated text description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 2021-09-30 | v0.6      | • Updated to chip revision 1 by swapping pin 53 and pin 54 (XTAL_P and XTAL_N) • Updated Figure ESP32-S3 Functional Block Diagram • Added CoreMark score in section Features • Updated Section 3 • Added data for cumulative IO output current in Table 5-1 • Added data for Mode-sleep current consumption in Table 5-9 • Updated data in section 5.6, 6.1, and 6.2 • Updated wording throughout                                                                                                                                                                          |
| 2021-07-19 | v0.5.1    | • Added "for chip revision 0" on cover, in footer and watermark to indicate that the current and previous versions of this datasheet are for chip version 0 • Corrected a few types                                                                                                                                                                                                                                                                                                                                                                                        |
| 2021-07-09 | v0.5      | Preliminary version                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

![figure](ESP32-S3_datasheet_artifacts/p87_pic1.png)

Logo

## Disclaimer and Copyright Notice

Information in this document, including URL references, is subject to change without notice.

ALL THIRD PARTY'S INFORMATION IN THIS DOCUMENT IS PROVIDED AS IS WITH NO WARRANTIES TO ITS AUTHENTICITY AND ACCURACY.

NO WARRANTY IS PROVIDED TO THIS DOCUMENT FOR ITS MERCHANTABILITY, NON-INFRINGEMENT, FITNESS FOR ANY PARTICULAR PURPOSE, NOR DOES ANY WARRANTY OTHERWISE ARISING OUT OF ANY PROPOSAL, SPECIFICATION OR SAMPLE.

All liability, including liability for infringement of any proprietary rights, relating to use of information in this document is disclaimed. No licenses express or implied, by estoppel or otherwise, to any intellectual property rights are granted herein.

The Wi-Fi Alliance Member logo is a trademark of the Wi-Fi Alliances. The Bluetooth logo is a registered trademark of Bluetooth SIG.

All trade names, trademarks and registered trademarks mentioned in this document are property of their respective owners, and are hereby acknowledged.

Copyright © 2026 Espressif Systems (Shanghai) Co., Ltd. All rights reserved.

www.espressif.com
---

## Source notes
- Source: `Espressif/ESP32-S3_datasheet.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `ESP32-S3_datasheet_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 2

~~~~text
Synthesizer
Loop
Super
Submit Documentation Feedback
~~~~

### Supplement page 3

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 4

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 5

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 6

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 7

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 8

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 9

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 10

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 11

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 12

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 13

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 14

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 15

~~~~text
U0RXD
U0TXD
Submit Documentation Feedback
~~~~

### Supplement page 16

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 17

~~~~text
49 U0TXD IO VDD3P3_CPU WPU, IE WPU, IE IO MUX
50 U0RXD IO VDD3P3_CPU WPU, IE WPU, IE IO MUX
Submit Documentation Feedback
~~~~

### Supplement page 18

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 19

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 20

~~~~text
• Some are directly routed from certain peripherals (U0TXD, MTCK, etc.), including UART0/1, JTAG,
UART0/1 interfaceU…RXD Receive data U…RTS Request to send
JTAG interface for debuggingMTDO Test Data Out MTDI Test Data In
4 bits data line interface and DQS interface in 8-line SPI modeSPIDQS Data strobe/data mask
Submit Documentation Feedback
~~~~

### Supplement page 21

~~~~text
FSPICS0 Chip select
in 8-line SPI modeFSPIDQS Data strobe/data mask
15 GPIO10 GPIO10 I/O/T GPIO10 I/O/T FSPIIO4 I1/O/T SUBSPICS0 O/T FSPICS0 I1/O/T
21 GPIO15 GPIO15 I/O/T GPIO15 I/O/T U0RTS O
22 GPIO16 GPIO16 I/O/T GPIO16 I/O/T U0CTS I1
23 GPIO17 GPIO17 I/O/T GPIO17 I/O/T U1TXD O
26 GPIO20 GPIO20 I/O/T GPIO20 I/O/T U1CTS I1 CLK_OUT1 O
Submit Documentation Feedback
~~~~

### Supplement page 22

~~~~text
39 GPIO34 GPIO34 I/O/T GPIO34 I/O/T FSPICS0 I1/O/T SUBSPICS0 O/T SPIIO5 I1/O/T
49 GPIO43 U0TXD O GPIO43 I/O/T CLK_OUT1 O
50 GPIO44 U0RXD I1 GPIO44 I/O/T CLK_OUT2 O
Submit Documentation Feedback
~~~~

### Supplement page 23

~~~~text
sar_i2c_scl… Serial clock RTC I2C0/1 interfacesar_i2c_sda… Serial data
Submit Documentation Feedback
~~~~

### Supplement page 24

~~~~text
6 RTC_GPIO1 TOUCH1 ADC1_CH0
16 RTC_GPIO11 TOUCH11 ADC2_CH0
Submit Documentation Feedback
~~~~

### Supplement page 25

~~~~text
– UART0 interface – often used for debugging. See Table 2-4 IO MUX Functions.
Submit Documentation Feedback
~~~~

### Supplement page 26

~~~~text
* GPIO43, GPIO44 : UART0 interface.
Submit Documentation Feedback
~~~~

### Supplement page 27

~~~~text
Pin No. Pin Name USB Serial/JTAG Full-speed USB OTG JTAG ADC1 ADC2 Touch Sensor UART0 UART1 SPI0/1 (recommended) SPI0/1 (alternative) SPI2 (recommended) SPI2 (alternative) UART2 I2C TWAI LED PWM I2S LCD and Camera SPI3 SD/MMC MCPWM RMT PCNT
6 GPIO1 ADC1_CH0 (P1) TOUCH1 (P1) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2)
15 GPIO10 ADC1_CH9 (P1) TOUCH10 (P1) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) SUBSPICS0 (P1) FSPICS0 (P1) FSPIIO4 (P1) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2)
16 GPIO11 ADC2_CH0 (P1) TOUCH11 (P1) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) SUBSPID (P1) FSPID (P1) FSPIIO5 (P1) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2)
21 XTAL_32K_P ADC2_CH4 (P1) U0RTS (P1) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2)
22 XTAL_32K_N ADC2_CH5 (P1) U0CTS (P1) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2)
23 GPIO17 ADC2_CH6 (P1) GPIO17 (P2) U1TXD (P1) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2)
26 GPIO20 USB_D+ (P1) USB_D+ (P1) ADC2_CH9 (P1) GPIO20 (P3) U1CTS (P1) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3)
39 GPIO34 GPIO34 (P3) GPIO34 (P3) SPIIO5 (P1) SUBSPICS0 (P1) GPIO34 (P3) FSPICS0 (P1) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3)
49 U0TXD U0TXD (P1) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3)
50 U0RXD U0RXD (P1) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3) GPIO44 (P3)
1 ForUSBSerial/JTAGandUSBOTG,useUSB_D-andUSB_D+whenoninternalPHY,andtheUSB_D-andUSB_D+canbeswappedbyconfiguringtheUSB_SERIAL_JTAG_EXCHG_PINSbitaccordingto ESP32-S3 Technical Reference Manual;use other fixed pins whenonexternalPHY.ForhowtoselectPHY,see ESP32-S3 Technical Reference Manual>USBSerial/JTAGController>Internal/External
2 Signals of UART0, UART1, SPI0/1, and SPI2 interfaces can be mapped to any GPIO pins through the GPIO Matrix, regardless of whether they are directly routed to fixed pins via IO MUX.
Submit Documentation Feedback
~~~~

### Supplement page 28

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 29

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 30

~~~~text
2.8 V
Submit Documentation Feedback
~~~~

### Supplement page 31

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 32

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 33

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 34

~~~~text
• (Default) UART0 and USB Serial/JTAG controller
• UART0
Submit Documentation Feedback
~~~~

### Supplement page 35

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 36

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 37

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 38

~~~~text
0x0000_0000
0x3BFF_FFFF
0x3C00_0000
0x3DFF_FFFF
0x3E00_0000
0x3FC8_7FFF
0x3FC8_8000
0x3FCF_FFFF
0x3FD0_0000
0x3FEF_FFFF
0x3FF0_0000
0x3FF1_FFFF
0x3FF2_0000
0x3FFF_FFFF
0x4000_0000
0x4005_FFFF
0x4006_0000
0x4036_FFFF
0x4037_0000
0x403D_FFFF
0x403E_0000
0x41FF_FFFF
0x4200_0000
0x43FF_FFFF
0x4400_0000
0x4FFF_FFFF
0x5000_0000
0x5000_1FFF
0x5000_2000
0x5FFF_FFFF
0x6000_0000
0x600D_0FFF
0x600F_E000
0x600F_FFFF
0x600D_1000
0x600F_DFFF
MMUExternal Memory
SRAMROM
0x6010_0000
0xFFFF_FFFF
480 KB
448 KB
836 KB
Submit Documentation Feedback
~~~~

### Supplement page 39

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 40

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 41

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 42

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 43

~~~~text
Synthesizer
Loop
TimersMCPWM
Super
Secure BootSPI2/3 GDMA
Submit Documentation Feedback
~~~~

### Supplement page 44

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 45

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 46

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 47

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 48

~~~~text
* ECB (Electronic Codebook)
Submit Documentation Feedback
~~~~

### Supplement page 49

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 50

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 51

~~~~text
ESP32-S3 has three UART (Universal Asynchronous Receiver Transmitter) controllers, i.e., UART0, UART1, and
Submit Documentation Feedback
~~~~

### Supplement page 52

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 53

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 54

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 55

~~~~text
• Endpoint number 0 always present (bi-directional, consisting of EP0 IN and EP0 OUT)
• Maximum of five IN endpoints concurrently active at any time (including EP0 IN)
Submit Documentation Feedback
~~~~

### Supplement page 56

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 57

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 58

~~~~text
• All channels have input pulse signals (e.g. sig_ch0_un) with their corresponding control signals (e.g.
ctrl_ch0_un)
• Independently filter glitches of input pulse signals (sig_ch0_un and sig_ch1_un) and control signals
(ctrl_ch0_un and ctrl_ch1_un) on each unit
Submit Documentation Feedback
~~~~

### Supplement page 59

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 60

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 61

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 62

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 63

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 64

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 65

~~~~text
IIH High-level input current — — 50 nA
IIL Low-level input current — — 50 nA
IOH
Submit Documentation Feedback
~~~~

### Supplement page 66

~~~~text
ATTEN0, effective measurement range of 0 ~ 850 ⚶5 5 mV
Submit Documentation Feedback
~~~~

### Supplement page 67

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 68

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 69

~~~~text
Latch up Current trigger ± 200 mA JESD78Voltage trigger 1.5 × VDDmax
IR reflow solder: 260 + 0 °C, 20 seconds, three times
Submit Documentation Feedback
~~~~

### Supplement page 70

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 71

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 72

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 73

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 74

~~~~text
Min ∆ f1max (for at least
99.9% of all∆ f1max) — 222.00 — kHz
Submit Documentation Feedback
~~~~

### Supplement page 75

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 76

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 77

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 78

~~~~text
6,*1$785($5($
᳼჋ދᏳ  FOREHOPE ELECTRONIC
)25(+23(&21),'(17,$/%7KLVGRFXPHQWDQGLWVLQIRUPDWLRQKHUHLQDUHWKHSURSHUW\RI)RUHKRSHDQGDOOXQDXWKRUL]HGXVHDQGUHSURGXFWLRQDUHSURKLELWHG
6KDZQ
3DGUDLF
Submit Documentation Feedback
~~~~

### Supplement page 79

~~~~text
6 GPIO1 IO VDD3P3_RTC IE IE RTC_GPIO1 sar_i2c_sda_0 TOUCH1 ADC1_CH0 GPIO1 I/O/T GPIO1 I/O/T
15 GPIO10 IO VDD3P3_RTC IE RTC_GPIO10 TOUCH10 ADC1_CH9 GPIO10 I/O/T GPIO10 I/O/T FSPIIO4 I1/O/T SUBSPICS0 O/T FSPICS0 I1/O/T
16 GPIO11 IO VDD3P3_RTC IE RTC_GPIO11 TOUCH11 ADC2_CH0 GPIO11 I/O/T GPIO11 I/O/T FSPIIO5 I1/O/T SUBSPID I1/O/T FSPID I1/O/T
21 XTAL_32K_P IO VDD3P3_RTC RTC_GPIO15 XTAL_32K_P ADC2_CH4 GPIO15 I/O/T GPIO15 I/O/T U0RTS O
22 XTAL_32K_N IO VDD3P3_RTC RTC_GPIO16 XTAL_32K_N ADC2_CH5 GPIO16 I/O/T GPIO16 I/O/T U0CTS I1
23 GPIO17 IO VDD3P3_RTC IE RTC_GPIO17 ADC2_CH6 GPIO17 I/O/T GPIO17 I/O/T U1TXD O
26 GPIO20 IO VDD3P3_RTC USB_PU USB_PU RTC_GPIO20 USB_D+ ADC2_CH9 GPIO20 I/O/T GPIO20 I/O/T U1CTS I1 CLK_OUT1 O
39 GPIO34 IO VDD_SPI/VDD3P3_CPU IE GPIO34 I/O/T GPIO34 I/O/T FSPICS0 I1/O/T SUBSPICS0 O/T SPIIO5 I1/O/T
49 U0TXD IO VDD3P3_CPU WPU, IE WPU, IE U0TXD O GPIO43 I/O/T CLK_OUT1 O
50 U0RXD IO VDD3P3_CPU WPU, IE WPU, IE U0RXD I1 GPIO44 I/O/T CLK_OUT2 O
Submit Documentation Feedback
~~~~

### Supplement page 80

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 81

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 82

~~~~text
https://espressif.com/en/support/documents/pcns?keys=ESP32-S3
Submit Documentation Feedback
~~~~

### Supplement page 83

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 84

~~~~text
Espressif Systems 84
Submit Documentation Feedback
~~~~

### Supplement page 85

~~~~text
Submit Documentation Feedback
~~~~

### Supplement page 86

~~~~text
• Corrected a few typos
Espressif Systems 86
Submit Documentation Feedback
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
ESP32-S3 Series
Xtensa® 32-bit LX7 dual-core microprocessor
2.4 GHz Wi-Fi (IEEE 802.11b/g/n) and Bluetooth® 5 (LE)
Optional 1.8 V or 3.3 V flash and PSRAM in the chip’s package
45 GPIOs
QFN56 (7×7 mm) Package
www.espressif.com
~~~~

### Count supplement page 2

~~~~text
ESP32-S3 is a low-power MCU-based system on a chip (SoC) with integrated 2.4 GHz Wi-Fi and Bluetooth®
Low Energy (Bluetooth LE). It consists of high-performance dual-core microprocessor (Xtensa® 32-bit LX7), a
ULP coprocessor, a Wi-Fi baseband, a Bluetooth LE baseband, RF module, and numerous peripherals.
The functional block diagram of the SoC is shown below.
Espressif ESP32-S3 Wi-Fi + Bluetooth® Low Energy SoC
Normal
Wireless Digital Circuits
Wi-Fi MAC Wi-Fi Baseband
Bluetooth LE Link Controller
Bluetooth LE Baseband
Security
Encryption
RSA RNG
RSA_DS
SHA AES
HMAC
Memory PMU
ULP Coprocessor
Peripherals
TWAI®
General-
purpose
Timers
I2S
Counter
LED PWM
Camera
SPI0/1
RMT
DIG ADC
System
Timer
Temperature
Watchdog
Timer
GDMA
LCD
RTC ADC
SD/MMC
Host
MCPWM
USB OTG
eFuse
Controller
2.4 GHz Balun +
Switch
2.4 GHz
2.4 GHz
Transmitter
Fast RC
External
Main Clock
Phase Lock
Watchdog
CPU and Memory
Xtensa® Dual-core 32-bit LX7
Cache
ROM
SRAM
Interrupt
Matrix
Permission
World
Main System
Watchdog
Timers
For more information on power consumption, see Section 4.1.3.5 Power Management Unit (PMU).
~~~~

### Count supplement page 3

~~~~text
• Supports 20 MHz and 40 MHz bandwidth in 2.4 GHz band
• High-power mode with up to 20 dBm transmission power
• Internal co-existence mechanism between Wi-Fi and Bluetooth to share the same antenna
CPU and Memory
• Xtensa® dual-core 32-bit LX7 microprocessor
– Two cores at 240 MHz: 1329.92 CoreMark; 5.54 CoreMark/MHz
• 128-bit data bus and dedicated SIMD instructions
• Single precision floating point unit (FPU)
~~~~

### Count supplement page 4

~~~~text
– ULP-FSM coprocessor
• General DMA controller, with 5 transmit channels and 5 receive channels
• L1 cache
• ROM: 384 KB
• SRAM: 512 KB
• SRAM in RTC: 16 KB
• 4096-bit eFuse memory, up to 1792 bits for users
Peripherals
– 4 strapping GPIOs
– GPIOs allocated for in-package memory:
* 7 GPIOs when both in-package flash and PSRAM are integrated
– Two I2S interfaces
– LCD interface
– 8-bit ~ 16-bit DVP camera interface
– Two general-purpose SPI ports
– TWAI® controller, compatible with ISO 11898-1 (CAN Specification 2.0)
– SD/MMC host controller with 2 slots
– LED PWM controller, up to 8 channels
~~~~

### Count supplement page 5

~~~~text
– RMT (TX/RX)
– Temperature sensor
– 14 capacitive touch sensing IOs
• Timers:
– 52-bit system timer
– Three watchdog timers
individual internal component control
• RTC memory remains powered on in Deep-sleep mode
• Secure boot - permission control on accessing internal and external memory
• Flash encryption - memory encryption and decryption
– AES Accelerator (FIPS PUB 197)
– HMAC Accelerator
– Random Number Generator (RNG)
• Antenna switches, RF balun, power amplifier, low-noise receive amplifier
• Up to +19.5 dBm of power for an 802.11n transmission
~~~~

### Count supplement page 7

~~~~text
Contents
Contents
1 ESP32-S3 Series Comparison 13
1.1 Nomenclature 13
1.2 Comparison 13
1.3 Chip Revision 14
2 Pins 15
2.3 IO Pins 20
2.3.3 Analog Functions 24
2.4 Analog Pins 28
2.5 Power Supply 29
2.5.1 Power Pins 29
2.5.2 Power Scheme 29
2.5.3 Chip Power-up and Reset 30
2.6 Pin Mapping Between Chip and Flash/PSRAM 31
3 Boot Configurations 32
3.1 Chip Boot Mode Control 33
3.2 VDD_SPI Voltage Control 34
3.3 ROM Messages Printing Control 34
3.4 JTAG Signal Source Control 34
4 Functional Description 36
4.1 System 36
4.1.1 Microprocessor and Master 36
4.1.1.1 CPU 36
4.1.1.2 Processor Instruction Extensions (PIE) 36
~~~~

### Count supplement page 8

~~~~text
Contents
4.1.1.3 Ultra-Low-Power Coprocessor (ULP) 37
4.1.2 Memory Organization 38
4.1.2.1 Internal Memory 38
4.1.2.4 eFuse Controller 40
4.1.3.2 Reset 41
4.1.3.4 Interrupt Matrix 42
4.1.3.6 System Timer 44
4.1.3.8 Watchdog Timers 45
4.1.3.9 XTAL32K Watchdog Timers 45
4.1.3.10 Permission Control 45
4.1.3.11 World Controller 46
4.1.3.12 System Registers 47
4.1.4.2 AES Accelerator 48
4.1.4.7 External Memory Encryption and Decryption 49
4.2 Peripherals 51
4.2.1.5 Serial Peripheral Interface (SPI) 53
4.2.1.7 USB 2.0 OTG Full-Speed Interface 55
4.2.1.8 USB Serial/JTAG Controller 56
4.2.1.10 Motor Control PWM (MCPWM) 57
4.2.2.1 SAR ADC 59
~~~~

### Count supplement page 9

~~~~text
4.2.2.2 Temperature Sensor 59
4.3.2.2 Wi-Fi MAC 62
5 Electrical Characteristics 64
7 Packaging 77
Revision History 83
~~~~

### Count supplement page 10

~~~~text
List of Tables
List of Tables
1-1 ESP32-S3 Series Comparison 13
2-2 Power-Up Glitches on Pins 18
2-7 Analog Signals Routed to Analog Functions 24
2-10 Analog Pins 28
2-13 Description of Timing Parameters for Power-up and Reset 30
2-14 Pin Mapping Between Chip and Flash or PSRAM 31
3-1 Default Configuration of Strapping Pins 32
3-4 VDD_SPI Voltage Control 34
3-5 JTAG Signal Source Control 35
6-3 TX EVM Test1 70
~~~~

### Count supplement page 12

~~~~text
4-2 Components and Power Domains 43
~~~~

### Count supplement page 13

~~~~text
H/N H/N
x x
Flash size (MB)
H: High temperature
N: Normal temperature
R
PSRAM size (MB)
H
H
H: High temperature
Part Number1 In-Package Flash 2 In-Package PSRAM Ambient Temp. 3 VDD_SPI Voltage 4 Chip Revision
ESP32-S3FN8 8 MB (Quad SPI)5 — ⚶40 ∼ 85 °C 3.3 V v0.1/v0.2
ESP32-S3RH2 — 2 MB (Quad SPI) ⚶40 ∼ 105 °C 3.3 V v0.2
2For information about in-package flash, see also Section 4.1.2.1 Internal Memory. By default, the SPI flash on the
3Ambient temperature specifies the recommended temperature range of the environment immediately outside an
Espressifchip. ForchipswithOctalSPIPSRAM(ESP32-S3R8,ESP32-S3R8V,andESP32-S3R16V),ifthePSRAMECC
functionisenabled,themaximumambienttemperaturecanbeimprovedto85°C,whiletheusablesizeofPSRAMwill
4For more information on VDD_SPI, see Section 2.5 Power Supply.
5For details about SPI modes, see Section 2.6 Pin Mapping Between Chip and Flash/PSRAM.
6ESP32-S3R2 has been upgraded to ESP32-S3RH2. For more information, see PCN.
~~~~

### Count supplement page 14

~~~~text
As shown in Table 1-1 ESP32-S3 Series Comparison, ESP32-S3 now has multiple chip revisions available on
~~~~

### Count supplement page 15

~~~~text
36
27GPIO21
GPIO19
GPIO18
XTAL_32K_N
XTAL_32K_P
GPIO14
GPIO13
GPIO12
GPIO9
GPIO8
GPIO7
GPIO6
GPIO5
GPIO4
GPIO3
GPIO2
GPIO0
CHIP_PU
LNA_IN
VDDA
XTAL_P
GPIO46
GPIO45
MTMS
MTDI
MTDO
MTCK
GPIO38
VDDA
GPIO37
GPIO36
GPIO35
GPIO33
SPICLK_P
SPID
SPIQ
SPICLK
SPICS0
SPIWP
SPIHD
57 GND
SPICS1
SPICLK_N
~~~~

### Count supplement page 16

~~~~text
the chip package size reasonably small, the number of available pins has to be limited. So the only way to
1 LNA_IN Analog
4 CHIP_PU Analog VDD3P3_RTC
5 GPIO0 IO VDD3P3_RTC WPU, IE WPU, IE IO MUX RTC IO MUX
7 GPIO2 IO VDD3P3_RTC IE IE IO MUX RTC IO MUX Analog
8 GPIO3 IO VDD3P3_RTC IE IE IO MUX RTC IO MUX Analog
9 GPIO4 IO VDD3P3_RTC IO MUX RTC IO MUX Analog
10 GPIO5 IO VDD3P3_RTC IO MUX RTC IO MUX Analog
11 GPIO6 IO VDD3P3_RTC IO MUX RTC IO MUX Analog
12 GPIO7 IO VDD3P3_RTC IO MUX RTC IO MUX Analog
13 GPIO8 IO VDD3P3_RTC IO MUX RTC IO MUX Analog
14 GPIO9 IO VDD3P3_RTC IE IO MUX RTC IO MUX Analog
17 GPIO12 IO VDD3P3_RTC IE IO MUX RTC IO MUX Analog
18 GPIO13 IO VDD3P3_RTC IE IO MUX RTC IO MUX Analog
~~~~

### Count supplement page 17

~~~~text
19 GPIO14 IO VDD3P3_RTC IE IO MUX RTC IO MUX Analog
21 XTAL_32K_P IO VDD3P3_RTC IO MUX RTC IO MUX Analog
24 GPIO18 IO VDD3P3_RTC IE IO MUX RTC IO MUX Analog
25 GPIO19 IO VDD3P3_RTC IO MUX RTC IO MUX Analog
27 GPIO21 IO VDD3P3_RTC IO MUX RTC IO MUX
28 SPICS1 IO VDD_SPI WPU, IE WPU, IE IO MUX
30 SPIHD IO VDD_SPI WPU, IE WPU, IE IO MUX
31 SPIWP IO VDD_SPI WPU, IE WPU, IE IO MUX
32 SPICS0 IO VDD_SPI WPU, IE WPU, IE IO MUX
33 SPICLK IO VDD_SPI WPU, IE WPU, IE IO MUX
34 SPIQ IO VDD_SPI WPU, IE WPU, IE IO MUX
35 SPID IO VDD_SPI WPU, IE WPU, IE IO MUX
36 SPICLK_N IO VDD_SPI/VDD3P3_CPU IE IE IO MUX
37 SPICLK_P IO VDD_SPI/VDD3P3_CPU IE IE IO MUX
38 GPIO33 IO VDD_SPI/VDD3P3_CPU IE IO MUX
40 GPIO35 IO VDD_SPI/VDD3P3_CPU IE IO MUX
41 GPIO36 IO VDD_SPI/VDD3P3_CPU IE IO MUX
42 GPIO37 IO VDD_SPI/VDD3P3_CPU IE IO MUX
43 GPIO38 IO VDD3P3_CPU IE IO MUX
44 MTCK IO VDD3P3_CPU IE 7 IO MUX
45 MTDO IO VDD3P3_CPU IE IO MUX
47 MTDI IO VDD3P3_CPU IE IO MUX
48 MTMS IO VDD3P3_CPU IE IO MUX
51 GPIO45 IO VDD3P3_CPU WPD, IE WPD, IE IO MUX
52 GPIO46 IO VDD3P3_CPU WPD, IE WPD, IE IO MUX
55 VDDA Power
56 VDDA Power
57 GND Power
~~~~

### Count supplement page 18

~~~~text
4. For ESP32-S3R8V and ESP32-S3R16V chip, as the VDD_SPI voltage has been set to 1.8 V, the working voltage for pins SPICLK_N
and SPICLK_P (GPIO47 and GPIO48) would also be 1.8 V, which is different from other GPIOs.
• GPIO17 and GPIO18: 10 mA
• GPIO19 and GPIO20: 40 mA
– By default, the USB function is enabled for USB pins (i.e., GPIO19 and GPIO20), and the pin pull-up is decided by the
USB pull-up. The USB pull-up is controlled by USB_SERIAL_JTAG_DP/DM_PULLUP and the pull-up resistor value is
7. Depends on the value of EFUSE_DIS_PAD_JTAG
Pin Glitch1 Typical Time Period (µs)
GPIO2 Low-level glitch 60
GPIO3 Low-level glitch 60
GPIO4 Low-level glitch 60
GPIO5 Low-level glitch 60
GPIO6 Low-level glitch 60
GPIO7 Low-level glitch 60
GPIO8 Low-level glitch 60
GPIO9 Low-level glitch 60
GPIO12 Low-level glitch 60
GPIO13 Low-level glitch 60
GPIO14 Low-level glitch 60
~~~~

### Count supplement page 19

~~~~text
Pin Glitch1 Typical Time Period (µs)
GPIO18 Low-level glitch 60 High-level glitch 60
GPIO19 Low-level glitch 60 High-level glitch2 60
GPIO20 Pull-down glitch 60 High-level glitch2 60
Pull-downglitch: thepinisataninternalweakpulled-downstatusduringthetimeperiod;
2GPIO19 and GPIO20 pins both have two high-level glitches during chip power-up, each
2 ms respectively for GPIO19 and GPIO20.
~~~~

### Count supplement page 20

~~~~text
ESP32-S3 can be connected to one of the five signals (IO MUX functions, i.e., F0-F4), as listed in Table 2-4 IO
• Some are routed via the GPIO Matrix (GPIO0, GPIO1, etc.), which incorporates internal signal routing
• Some are directly routed from certain peripherals (U0TXD, MTCK, etc.), including UART0/1, JTAG,
SPI0/1, and SPI2 - see Table 2-3 Peripheral Signals Routed via IO MUX.
MTCK Test clock
JTAG interface for debuggingMTDO Test Data Out MTDI Test Data In
MTMS Test Mode Select
SPI0/1 interface (powered by VDD_SPI) for connection to in-package or
off-package flash/PSRAM via the SPI bus. It supports 1-, 2-, 4-line SPI
SPID Master out, slave in
SPIHD Hold
SPIWP Write protect
SPICLK Clock
SPIIO… Data SPI0/1 interface (powered by VDD_SPI or VDD3P3_CPU) for the higher
SPICLK_N_DIFF Negative clock signal Differential clock negative/positive for the SPI bus
SPICLK_P_DIFF Positive clock signal
SUBSPIQ Master in, slave out
SPI0/1 interface (powered by VDD3P3_RTC or VDD3V3_CPU) for
connection to in-package or off-package flash/PSRAM via the SUBSPI
bus. It supports 1-, 2-, 4-line SPI modes
SUBSPIHD Hold
SUBSPIWP Write protect
SUBSPICLK Clock
SUBSPICS… Chip select
SUBSPICLK_N_DIFF Negative clock signal Differential clock negative/positive for the SUBSPI bus
SUBSPICLK_P_DIFF Positive clock signal
~~~~

### Count supplement page 21

~~~~text
FSPIQ Master in, slave out
FSPIHD Hold
FSPIWP Write protect
FSPICLK Clock
Pin No. GPIO 2 F0 Type 3 F1 Type F2 Type F3 Type F4 Type
5 GPIO0 GPIO0 I/O/T GPIO0 I/O/T
7 GPIO2 GPIO2 I/O/T GPIO2 I/O/T
8 GPIO3 GPIO3 I/O/T GPIO3 I/O/T
9 GPIO4 GPIO4 I/O/T GPIO4 I/O/T
10 GPIO5 GPIO5 I/O/T GPIO5 I/O/T
11 GPIO6 GPIO6 I/O/T GPIO6 I/O/T
12 GPIO7 GPIO7 I/O/T GPIO7 I/O/T
13 GPIO8 GPIO8 I/O/T GPIO8 I/O/T SUBSPICS1 O/T
14 GPIO9 GPIO9 I/O/T GPIO9 I/O/T SUBSPIHD I1/O/T FSPIHD I1/O/T
15 GPIO10 GPIO10 I/O/T GPIO10 I/O/T FSPIIO4 I1/O/T SUBSPICS0 O/T FSPICS0 I1/O/T
16 GPIO11 GPIO11 I/O/T GPIO11 I/O/T FSPIIO5 I1/O/T SUBSPID I1/O/T FSPID I1/O/T
17 GPIO12 GPIO12 I/O/T GPIO12 I/O/T FSPIIO6 I1/O/T SUBSPICLK O/T FSPICLK I1/O/T
18 GPIO13 GPIO13 I/O/T GPIO13 I/O/T FSPIIO7 I1/O/T SUBSPIQ I1/O/T FSPIQ I1/O/T
19 GPIO14 GPIO14 I/O/T GPIO14 I/O/T FSPIDQS O/T SUBSPIWP I1/O/T FSPIWP I1/O/T
22 GPIO16 GPIO16 I/O/T GPIO16 I/O/T U0CTS I1
24 GPIO18 GPIO18 I/O/T GPIO18 I/O/T U1RXD I1 CLK_OUT3 O
25 GPIO19 GPIO19 I/O/T GPIO19 I/O/T U1RTS O CLK_OUT2 O
26 GPIO20 GPIO20 I/O/T GPIO20 I/O/T U1CTS I1 CLK_OUT1 O
27 GPIO21 GPIO21 I/O/T GPIO21 I/O/T
28 GPIO26 SPICS1 O/T GPIO26 I/O/T
30 GPIO27 SPIHD I1/O/T GPIO27 I/O/T
31 GPIO28 SPIWP I1/O/T GPIO28 I/O/T
32 GPIO29 SPICS0 O/T GPIO29 I/O/T
33 GPIO30 SPICLK O/T GPIO30 I/O/T
34 GPIO31 SPIQ I1/O/T GPIO31 I/O/T
~~~~

### Count supplement page 22

~~~~text
Pin No. GPIO 2 F0 Type 3 F1 Type F2 Type F3 Type F4 Type
35 GPIO32 SPID I1/O/T GPIO32 I/O/T
36 GPIO48 SPICLK_N_DIFF O/T GPIO48 I/O/T SUBSPICLK_N_DIFF O/T
37 GPIO47 SPICLK_P_DIFF O/T GPIO47 I/O/T SUBSPICLK_P_DIFF O/T
38 GPIO33 GPIO33 I/O/T GPIO33 I/O/T FSPIHD I1/O/T SUBSPIHD I1/O/T SPIIO4 I1/O/T
39 GPIO34 GPIO34 I/O/T GPIO34 I/O/T FSPICS0 I1/O/T SUBSPICS0 O/T SPIIO5 I1/O/T
40 GPIO35 GPIO35 I/O/T GPIO35 I/O/T FSPID I1/O/T SUBSPID I1/O/T SPIIO6 I1/O/T
41 GPIO36 GPIO36 I/O/T GPIO36 I/O/T FSPICLK I1/O/T SUBSPICLK O/T SPIIO7 I1/O/T
42 GPIO37 GPIO37 I/O/T GPIO37 I/O/T FSPIQ I1/O/T SUBSPIQ I1/O/T SPIDQS I0/O/T
43 GPIO38 GPIO38 I/O/T GPIO38 I/O/T FSPIWP I1/O/T SUBSPIWP I1/O/T
44 GPIO39 MTCK I1 GPIO39 I/O/T CLK_OUT3 O SUBSPICS1 O/T
45 GPIO40 MTDO O/T GPIO40 I/O/T CLK_OUT2 O
47 GPIO41 MTDI I1 GPIO41 I/O/T CLK_OUT1 O
48 GPIO42 MTMS I1 GPIO42 I/O/T
50 GPIO44 U0RXD I1 GPIO44 I/O/T CLK_OUT2 O
51 GPIO45 GPIO45 I/O/T GPIO45 I/O/T
52 GPIO46 GPIO46 I/O/T GPIO46 I/O/T
2Regarding highlighted cells, see Section 2.3.4 Restrictions for GPIOs and RTC_GPIOs.
3Each IO MUX function (Fn, n = 0 ~ 4) is associated with a type. The description of type is as follows:
•I1 – input; if the pin is assigned a function other than Fn, the input signal of Fn is always 1.
•I0 – input; if the pin is assigned a function other than Fn, the input signal of Fn is always 0.
~~~~

### Count supplement page 23

~~~~text
• Either work as RTC GPIOs (RTC_GPIO0, RTC_GPIO1, etc.), connected to the ULP coprocessor
• Or connect to RTC peripheral signals (sar_i2c_scl_0, sar_i2c_sda_0, etc.) - see Table 2-5 RTC
No. IO Name 1 F0 F1 F2 F3
5 RTC_GPIO0 RTC_GPIO0 sar_i2c_scl_0
7 RTC_GPIO2 RTC_GPIO2 sar_i2c_scl_1
8 RTC_GPIO3 RTC_GPIO3 sar_i2c_sda_1
9 RTC_GPIO4 RTC_GPIO4
10 RTC_GPIO5 RTC_GPIO5
11 RTC_GPIO6 RTC_GPIO6
12 RTC_GPIO7 RTC_GPIO7
13 RTC_GPIO8 RTC_GPIO8
14 RTC_GPIO9 RTC_GPIO9
17 RTC_GPIO12 RTC_GPIO12
18 RTC_GPIO13 RTC_GPIO13
19 RTC_GPIO14 RTC_GPIO14
24 RTC_GPIO18 RTC_GPIO18
25 RTC_GPIO19 RTC_GPIO19
27 RTC_GPIO21 RTC_GPIO21
2Regarding highlighted cells,seeSection2.3.4 Restrictions for GPIOs
~~~~

### Count supplement page 24

~~~~text
ADC…_CH… ADC1/2 channel … signal ADC1/2 interface
connected to ESP32-S3’s oscillatorXTAL_32K_P Positive clock signal
USB_D- Data - USB OTG and USB Serial/JTAG functionUSB_D+ Data +
Pin No. GPIO 3 F0 F1
6 RTC_GPIO1 TOUCH1 ADC1_CH0
7 RTC_GPIO2 TOUCH2 ADC1_CH1
8 RTC_GPIO3 TOUCH3 ADC1_CH2
9 RTC_GPIO4 TOUCH4 ADC1_CH3
10 RTC_GPIO5 TOUCH5 ADC1_CH4
11 RTC_GPIO6 TOUCH6 ADC1_CH5
12 RTC_GPIO7 TOUCH7 ADC1_CH6
13 RTC_GPIO8 TOUCH8 ADC1_CH7
14 RTC_GPIO9 TOUCH9 ADC1_CH8
17 RTC_GPIO12 TOUCH12 ADC2_CH1
18 RTC_GPIO13 TOUCH13 ADC2_CH2
19 RTC_GPIO14 TOUCH14 ADC2_CH3
24 RTC_GPIO18 ADC2_CH7
25 RTC_GPIO19 USB_D- ADC2_CH8
1 Bold marksthedefaultpinfunctionsinthedefaultboot
mode. Formoreinformationaboutthebootmodeđsee
2This column lists the RTC GPIO names, since analog
3Regarding highlighted cells, see Section 2.3.4 Re-
strictions for GPIOs and RTC_GPIOs.
~~~~

### Count supplement page 25

~~~~text
– Strapping pins – need to be at certain logic levels at startup. See Section 3 Boot Configurations.
Strapping pins are highlighted by Pin Name or configurations At Reset, instead of the pin functions.
~~~~

### Count supplement page 26

~~~~text
• Priority 1 (P1) : Fixed pins connected directly to peripheral signals via IO MUX or RTC IO MUX.
Ifa peripheralinterfacedoesnothavepriority1 pins, such as UART2, it canbeassignedtoanyGPIO pins
– Priority 2 (P2) : GPIO pins can be freely used without restrictions.
– Priority 3 (P3) : GPIO pins should be used with caution, as they may conflict with the following
* GPIO0, GPIO3, GPIO45, GPIO46 : Strapping pins.
* GPIO19, GPIO20 : USB Serial/JTAG interface.
* GPIO39, GPIO40, GPIO41, GPIO42 : JTAG interface.
* GPIO33, GPIO34, GPIO35, GPIO36, GPIO37 : The higher 4 bits data line interface and DQS
interface for the SPI0/1 interface in 8-line SPI mode, and can be GPIO pins if the chip is not
– Priority 4 (P4) : GPIO pins already allocated or not recommended for use, as described in Section
* GPIO26, GPIO27, GPIO28, GPIO29, GPIO30, GPIO31, GPIO32 : SPI0/1 interface connected to
• FordetailsaboutwhichperipheralsignalsareconnectedtoIOMUXorRTCIOMUXpins, pleaserefertoSection
~~~~

### Count supplement page 27

~~~~text
2 PinsTable 2-9. Peripheral Pin Assignment
5 GPIO0 GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3) GPIO0 (P3)
6 GPIO1 ADC1_CH0 (P1) TOUCH1 (P1) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2) GPIO1 (P2)
7 GPIO2 ADC1_CH1 (P1) TOUCH2 (P1) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2) GPIO2 (P2)
8 GPIO3 ADC1_CH2 (P1) TOUCH3 (P1) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3) GPIO3 (P3)
9 GPIO4 ADC1_CH3 (P1) TOUCH4 (P1) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2) GPIO4 (P2)
10 GPIO5 ADC1_CH4 (P1) TOUCH5 (P1) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2) GPIO5 (P2)
11 GPIO6 ADC1_CH5 (P1) TOUCH6 (P1) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2) GPIO6 (P2)
12 GPIO7 ADC1_CH6 (P1) TOUCH7 (P1) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2) GPIO7 (P2)
13 GPIO8 ADC1_CH7 (P1) TOUCH8 (P1) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) SUBSPICS1 (P1) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2) GPIO8 (P2)
14 GPIO9 ADC1_CH8 (P1) TOUCH9 (P1) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) SUBSPIHD (P1) FSPIHD (P1) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2) GPIO9 (P2)
15 GPIO10 ADC1_CH9 (P1) TOUCH10 (P1) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) SUBSPICS0 (P1) FSPICS0 (P1) FSPIIO4 (P1) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2) GPIO10 (P2)
16 GPIO11 ADC2_CH0 (P1) TOUCH11 (P1) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) SUBSPID (P1) FSPID (P1) FSPIIO5 (P1) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2) GPIO11 (P2)
17 GPIO12 ADC2_CH1 (P1) TOUCH12 (P1) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) SUBSPICLK (P1) FSPICLK (P1) FSPIIO6 (P1) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2) GPIO12 (P2)
18 GPIO13 ADC2_CH2 (P1) TOUCH13 (P1) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) SUBSPIQ (P1) FSPIQ (P1) FSPIIO7 (P1) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2) GPIO13 (P2)
19 GPIO14 ADC2_CH3 (P1) TOUCH14 (P1) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) SUBSPIWP (P1) FSPIWP (P1) FSPIDQS (P1) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2) GPIO14 (P2)
21 XTAL_32K_P ADC2_CH4 (P1) U0RTS (P1) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2) GPIO15 (P2)
22 XTAL_32K_N ADC2_CH5 (P1) U0CTS (P1) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2) GPIO16 (P2)
23 GPIO17 ADC2_CH6 (P1) GPIO17 (P2) U1TXD (P1) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2) GPIO17 (P2)
24 GPIO18 ADC2_CH7 (P1) GPIO18 (P2) U1RXD (P1) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2) GPIO18 (P2)
25 GPIO19 USB_D- (P1) USB_D- (P1) ADC2_CH8 (P1) GPIO19 (P3) U1RTS (P1) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3) GPIO19 (P3)
26 GPIO20 USB_D+ (P1) USB_D+ (P1) ADC2_CH9 (P1) GPIO20 (P3) U1CTS (P1) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3) GPIO20 (P3)
27 GPIO21 GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2) GPIO21 (P2)
28 SPICS1 GPIO26 (P4) GPIO26 (P4) SPICS1 (P1) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4) GPIO26 (P4)
30 SPIHD GPIO27 (P4) GPIO27 (P4) SPIHD (P1) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4) GPIO27 (P4)
31 SPIWP GPIO28 (P4) GPIO28 (P4) SPIWP (P1) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4) GPIO28 (P4)
32 SPICS0 GPIO29 (P4) GPIO29 (P4) SPICS0 (P1) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4) GPIO29 (P4)
33 SPICLK GPIO30 (P4) GPIO30 (P4) SPICLK (P1) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4) GPIO30 (P4)
34 SPIQ GPIO31 (P4) GPIO31 (P4) SPIQ (P1) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4) GPIO31 (P4)
35 SPID GPIO32 (P4) GPIO32 (P4) SPID (P1) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4) GPIO32 (P4)
36 SPICLK_N GPIO48 (P2) GPIO48 (P2) SPICLK_N_DIFF (P1) SUBSPICLK_N_DIFF (P1) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2) GPIO48 (P2)
37 SPICLK_P GPIO47 (P2) GPIO47 (P2) SPICLK_P_DIFF (P1) SUBSPICLK_P_DIFF (P1) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2) GPIO47 (P2)
38 GPIO33 GPIO33 (P3) GPIO33 (P3) SPIIO4 (P1) SUBSPIHD (P1) GPIO33 (P3) FSPIHD (P1) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3) GPIO33 (P3)
39 GPIO34 GPIO34 (P3) GPIO34 (P3) SPIIO5 (P1) SUBSPICS0 (P1) GPIO34 (P3) FSPICS0 (P1) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3) GPIO34 (P3)
40 GPIO35 GPIO35 (P3) GPIO35 (P3) SPIIO6 (P1) SUBSPID (P1) GPIO35 (P3) FSPID (P1) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3) GPIO35 (P3)
41 GPIO36 GPIO36 (P3) GPIO36 (P3) SPIIO7 (P1) SUBSPICLK (P1) GPIO36 (P3) FSPICLK (P1) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3) GPIO36 (P3)
42 GPIO37 GPIO37 (P3) GPIO37 (P3) SPIDQS (P1) SUBSPIQ (P1) GPIO37 (P3) FSPIQ (P1) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3) GPIO37 (P3)
43 GPIO38 GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) SUBSPIWP (P1) GPIO38 (P2) FSPIWP (P1) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2) GPIO38 (P2)
44 MTCK MTCK (P1) MTCK (P1) MTCK (P1) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) SUBSPICS1 (P1) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3) GPIO39 (P3)
45 MTDO MTDO (P1) MTDO (P1) MTDO (P1) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3) GPIO40 (P3)
47 MTDI MTDI (P1) MTDI (P1) MTDI (P1) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3) GPIO41 (P3)
48 MTMS MTMS (P1) MTMS (P1) MTMS (P1) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3) GPIO42 (P3)
49 U0TXD U0TXD (P1) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3) GPIO43 (P3)
51 GPIO45 GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3) GPIO45 (P3)
52 GPIO46 GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3) GPIO46 (P3)
55 VDDA
~~~~

### Count supplement page 29

~~~~text
Pin No. Pin Name Direction Power Domain/Other IO Pins 5
2 VDD3P3 Input Analog power domain
3 VDD3P3 Input Analog power domain
2For recommended and maximum voltage and current, see Section 5.1 Absolute Maximum
3ToconfigureVDD_SPIasinputoroutput,see ESP32-S3 Technical Reference Manual>Chap-
ter Low-power Management.
4To configure output voltage, see Section 3.2 VDD_SPI Voltage Control and Section 5.3
5RTCIOpinsarethosepoweredbyVDD3P3_RTCandsoon,asshowninFigure2-2 ESP32-S3
~~~~

### Count supplement page 30

~~~~text
VIL_nRST
tSTBL tRST
tSTBL
Time reserved for the power rails of VDDA, VDD3P3,
VDD3P3_RTC,andVDD3P3_CPUtostabilizebeforetheCHIP_PU
tRST
Time reserved for CHIP_PU to stay below VIL_nRST to reset the
~~~~

### Count supplement page 31

~~~~text
Forchipvariantswithin-packageflash/PSRAM(seeTable1-1 ESP32-S3 Series Comparison),thepinsallocated
30 SPIHD HOLD# SIO3 HOLD# SIO3 HOLD# SIO3 DQ3 DQ3
31 SPIWP WP# SIO2 WP# SIO2 WP# SIO2 DQ2 DQ2
34 SPIQ DO SO/SIO1 DO SO/SIO1 DO SO/SIO1 DQ1 DQ1
35 SPID DI SI/SIO0 DI SI/SIO0 DI SI/SIO0 DQ0 DQ0
38 GPIO33 DQ4 DQ4
39 GPIO34 DQ5 DQ5
40 GPIO35 DQ6 DQ6
41 GPIO36 DQ7 DQ7
1 CS0 is for in-package flash
2CS1 is for in-package PSRAM
~~~~

### Count supplement page 32

~~~~text
3 Boot Configurations
~~~~

### Count supplement page 33

~~~~text
tSU
Setup time isthetimereservedforthepowerrailstostabilizebe-
fore the CHIP_PU pin is pulled high to activate the chip. 0
tH
Hold time is the time reserved for the chip to read the strapping
VIH_nRST
VIH
tSU tH
2JointDownloadBootmodesupportsthefollowing
~~~~

### Count supplement page 34

~~~~text
• (Default) 3.3 V supplied by VDD3P3_RTC via RSPI
2See Section 2.5.2 Power Scheme.
TheROMmessagesprintingtoUARTorUSBSerial/JTAGcontrollercanberespectivelydisabledbyconfiguring
ThestrappingpinGPIO3canbeusedtocontrolthesourceofJTAGsignalsduringtheearlybootprocess. This
~~~~

### Count supplement page 35

~~~~text
2JTAG pins refer to MTDI, MTCK, MTMS, and MTDO.
~~~~

### Count supplement page 36

~~~~text
• 16-bit/24-bit instruction set providing high code density
• 32-bit customized instruction set and 128-bit data bus that provide high computing performance
• Trace function with TRAX compressor, up to 16 KB trace memory
For information about the Xtensa® Instruction Set Architecture, please refer to
Xtensa® Instruction Set Architecture (ISA) Summary.
~~~~

### Count supplement page 37

~~~~text
ULP coprocessor in the RTC slow memory to access RTC GPIO, RTC peripheral devices, RTC timers and
otheronfinitestatemachine(ULP-FSM).TheclockofthecoprocessorsistheinternalfastRCoscillator.
anotherfiveindependentchannelsforreceiving. ThesetenchannelsaresharedbyperipheralsthathaveDMA
~~~~

### Count supplement page 38

~~~~text
Reserved
Reserved
Reserved
Reserved
Reserved
Reserved
Data bus
Data bus
★ Accessible by ULP co-processor
~~~~

### Count supplement page 39

~~~~text
AfterESP32-S3isinitialized,firmwarecancustomizethemappingofexternalRAMorflashintotheCPUaddressspace.
• Lock function
~~~~

### Count supplement page 40

~~~~text
– Provides one configuration register IO_MUX_GPIOn_REG for each GPIO pin. The pin can be
~~~~

### Count supplement page 41

~~~~text
• Internal fast RC oscillator (typically about 17.5 MHz, adjustable)
• PLL clock
~~~~

### Count supplement page 42

~~~~text
The RTC slow clock is used for RTC counter, RTC watchdog and low-power controller. It has three possible
4.1.3.4 Interrupt Matrix
consumption, and wakeup latency.
• Active mode – The CPU, RF circuits, and all peripherals are on. The chip can process data, receive,
~~~~

### Count supplement page 43

~~~~text
connections can be configured to remain active as RF circuits are periodically switched on when
all wakeup mechanisms: MAC, RTCtimer, or externalinterrupts. Wirelessconnections canremainactive.
+ Switch
Phase Lock
DIG ADC
Optional RTC Peripherals
RSA RSA_DSSHA
~~~~

### Count supplement page 44

~~~~text
Modem-sleep ON ON ON ON ON ON1 ON ON ON ON OFF2
Light-sleep ON ON ON OFF1 ON1 OFF1 ON OFF OFF OFF OFF2
Deep-sleep ON ON1 OFF OFF OFF OFF ON OFF OFF OFF OFF
2If Wireless Digital Circuits are on, RF circuits are periodically switched on when required by internal operation to keep
~~~~

### Count supplement page 48

~~~~text
– Interrupt on completion of computation
SecureBootfeatureusesahardwarerootoftrusttoensureonlysignedfirmware(withRSA-PSSsignature)can
~~~~

### Count supplement page 51

~~~~text
• 1024 x 8-bit RAM shared by TX FIFOs and RX FIFOs of the three UART controllers
~~~~

### Count supplement page 53

~~~~text
• SPI0 usedbyESP32-S3’sGDMAcontrollerandcachetoaccessin-packageoroff-packageflash/PSRAM
~~~~

### Count supplement page 59

~~~~text
ESP32-S3integratestwo12-bitSARADCs andsupportsmeasurementson20channels (analog-enabledpins).
Please note that the ADC2_CH… analog functions (see Table 2-8 Analog Functions) cannot be used with Wi-Fi simul-
taneously.
~~~~

### Count supplement page 60

~~~~text
ESP32-S3touchsensorhasnotpassedtheConductedSusceptibility(CS)testfornow,andthushaslimitedapplication
~~~~

### Count supplement page 61

~~~~text
Theclockgeneratorproducesquadratureclocksignalsof2.4GHzforboththe receiverandthe transmitter. All
~~~~

### Count supplement page 62

~~~~text
• 802.11n MCS0-7 that supports 20 MHz and 40 MHz bandwidth
~~~~

### Count supplement page 63

~~~~text
• LE Ping
~~~~

### Count supplement page 64

~~~~text
5 Electrical Characteristics
5 Electrical Characteristics
Input power pins1 Allowed input voltage ⚶0.3 3.6 V
Ioutput2 Cumulative IO output current — 1500 mA
TSTORE Storage temperature ⚶40 150 °C
2The product proved to be fully functional after all its IO pins were pulled high
while being connected to ground for 24 consecutive hours at ambient tem-
perature of 25 °C.
IV DD 4 Cumulative input current 0.5 — — A
2If VDD3P3_RTC is used to power VDD_SPI (see Section 2.5.2 Power Scheme),
3If writing to eFuses, the voltage on VDD3P3_CPU should not exceed 3.3 V as the
4If you use a single power supply, the recommended output current is 500 mA or
~~~~

### Count supplement page 65

~~~~text
FlashVoltageRegulatorfor1.8Vflash/PSRAM 40 mA
2VDD3P3_RTC must be more than VDD_flash_min + I_flash_max * RSPI;
VIL Low-level input voltage ⚶0.3 — 0.25 × VDD 1 V
IOL
2VOH and VOL are measured using high-impedance load.
~~~~

### Count supplement page 66

~~~~text
2kSPS means kilo samples-per-second.
~~~~

### Count supplement page 68

~~~~text
2Current consumption when all peripheral clocks are enabled. In practice, the current consumption might be
3In Modem-sleep mode, Wi-Fi is clock gated, and the current consumption might be higher when accessing
Light-sleep1 VDD_SPI and Wi-Fi are powered down, and all GPIOs are high-impedance. 240
is powered on2
ULP sensor-monitored pattern3 18
1 InLight-sleepmode,allrelatedSPIpinsarepulledup. ForchipsembeddedwithPSRAM,pleaseadd
2During Deep-sleep, when the ULP co-processor is powered on, peripherals such as GPIO and I2C
3The “ULP sensor-monitored pattern” refers to the mode where the ULP coprocessor or the sensor
worksperiodically. Whentouchsensorsworkwithadutycycleof1%,thetypicalcurrentconsumption
FC Maximum clock frequency 80 — — MHz
TRET Data retention time 20 — — years
TPP Page program time — 0.8 5 ms
TSE Sector erase time (4 KB) — 70 500 ms
~~~~

### Count supplement page 69

~~~~text
TBE1 Block erase time (32 KB) — 0.2 2 s
TBE2 Block erase time (64 KB) — 0.3 3 s
TCE
FC Maximum clock frequency 80 — — MHz
1 JEDECdocumentJEP155statesthat500VHBMallowssafemanufacturingwithastandardESDcontrolprocess.
2JEDECdocumentJEP157statesthat250VCDMallowssafemanufacturingwithastandardESDcontrolprocess.
~~~~

### Count supplement page 70

~~~~text
Unless otherwise stated, the RF tests are conducted with a 3.3 V (±5%) supply at 25 ºC ambient temperature.
802.11n, HT20, MCS0 — 19.5 —
802.11n, HT40, MCS0 — 19.5 —
Table 6-3. TX EVM Test1
~~~~

### Count supplement page 71

~~~~text
802.11n, HT20, MCS0, @19.5 dBm — ⚶23.0 ⚶5
802.11n, HT40, MCS0, @19.5 dBm — ⚶23.0 ⚶5
802.11n, HT20, MCS0 — ⚶92.6 —
802.11n, HT40, MCS0 — ⚶90.0 —
~~~~

### Count supplement page 73

~~~~text
Max |fn|n=0, 1, 2, ..k — 2.50 — kHz
Max |f0 − fn| — 2.00 — kHz
Max |fn − fn−5| — 1.39 — kHz
|f1 − f0| — 0.80 — kHz
∆ f1avg — 249.00 — kHz
Min ∆ f2max (for at least
99.9% of all ∆ f2max) — 198.00 — kHz
∆ f2avg/∆ f1avg — 0.86 — —
Max |fn|n=0, 1, 2, ..k — 2.50 — kHz
Max |f0 − fn| — 1.90 — kHz
Max |fn − fn−5| — 1.40 — kHz
|f1 − f0| — 1.10 — kHz
∆ f1avg — 499.00 — kHz
Min ∆ f2max (for at least
99.9% of all ∆ f2max) — 416.00 — kHz
∆ f2avg/∆ f1avg — 0.89 — —
Max |fn|n=0, 1, 2, ..k — 0.80 — kHz
Max |f0 − fn| — 0.98 — kHz
|fn − fn−3| — 0.30 — kHz
|f0 − f3| — 1.00 — kHz
~~~~

### Count supplement page 74

~~~~text
∆ f1avg — 248.00 — kHz
Max |f0 − fn| — 0.90 — kHz
|f0 − f3| — 0.34 — kHz
∆ f2avg — 213.00 — kHz
Min ∆ f2max (for at least
99.9% of all ∆ f2max) — 196.00 — kHz
Maximumreceivedsignal@30.8%PER — — 8 — dBm
Co-channel C/I F = F0 MHz — 9 — dB
F = F0 + 1 MHz — ⚶3 — dB
F = F0 – 1 MHz — ⚶3 — dB
F = F0 + 2 MHz — ⚶28 — dB
F = F0 – 2 MHz — ⚶30 — dB
F = F0 + 3 MHz — ⚶31 — dB
F = F0 – 3 MHz — ⚶33 — dB
F > F0 + 3 MHz — ⚶32 — dB
F > F0 – 3 MHz — ⚶36 — dB
~~~~

### Count supplement page 75

~~~~text
Maximumreceivedsignal@30.8%PER — — 3 — dBm
Co-channel C/I F = F0 MHz — 10 — dB
F = F0 + 2 MHz — ⚶8 — dB
F = F0 – 2 MHz — ⚶5 — dB
F = F0 + 4 MHz — ⚶31 — dB
F = F0 – 4 MHz — ⚶33 — dB
F = F0 + 6 MHz — ⚶37 — dB
F = F0 – 6 MHz — ⚶37 — dB
F > F0 + 6 MHz — ⚶40 — dB
F > F0 – 6 MHz — ⚶40 — dB
Maximumreceivedsignal@30.8%PER — — 8 — dBm
Co-channel C/I F = F0 MHz — 6 — dB
F = F0 + 1 MHz — ⚶6 — dB
F = F0 – 1 MHz — ⚶5 — dB
F = F0 + 2 MHz — ⚶32 — dB
F = F0 – 2 MHz — ⚶39 — dB
F = F0 + 3 MHz — ⚶35 — dB
F = F0 – 3 MHz — ⚶45 — dB
F > F0 + 3 MHz — ⚶35 — dB
~~~~

### Count supplement page 76

~~~~text
F > F0 – 3 MHz — ⚶48 — dB
Maximumreceivedsignal@30.8%PER — — 8 — dBm
Co-channel C/I F = F0 MHz — 4 — dB
F = F0 + 1 MHz — ⚶5 — dB
F = F0 – 1 MHz — ⚶5 — dB
F = F0 + 2 MHz — ⚶28 — dB
F = F0 – 2 MHz — ⚶36 — dB
F = F0 + 3 MHz — ⚶36 — dB
F = F0 – 3 MHz — ⚶38 — dB
F > F0 + 3 MHz — ⚶37 — dB
F > F0 – 3 MHz — ⚶41 — dB
~~~~

### Count supplement page 79

~~~~text
14 GPIO9 IO VDD3P3_RTC IE RTC_GPIO9 TOUCH9 ADC1_CH8 GPIO9 I/O/T GPIO9 I/O/T SUBSPIHD I1/O/T FSPIHD I1/O/T
15 GPIO10 IO VDD3P3_RTC IE RTC_GPIO10 TOUCH10 ADC1_CH9 GPIO10 I/O/T GPIO10 I/O/T FSPIIO4 I1/O/T SUBSPICS0 O/T FSPICS0 I1/O/T
16 GPIO11 IO VDD3P3_RTC IE RTC_GPIO11 TOUCH11 ADC2_CH0 GPIO11 I/O/T GPIO11 I/O/T FSPIIO5 I1/O/T SUBSPID I1/O/T FSPID I1/O/T
17 GPIO12 IO VDD3P3_RTC IE RTC_GPIO12 TOUCH12 ADC2_CH1 GPIO12 I/O/T GPIO12 I/O/T FSPIIO6 I1/O/T SUBSPICLK O/T FSPICLK I1/O/T
18 GPIO13 IO VDD3P3_RTC IE RTC_GPIO13 TOUCH13 ADC2_CH2 GPIO13 I/O/T GPIO13 I/O/T FSPIIO7 I1/O/T SUBSPIQ I1/O/T FSPIQ I1/O/T
19 GPIO14 IO VDD3P3_RTC IE RTC_GPIO14 TOUCH14 ADC2_CH3 GPIO14 I/O/T GPIO14 I/O/T FSPIDQS O/T SUBSPIWP I1/O/T FSPIWP I1/O/T
22 XTAL_32K_N IO VDD3P3_RTC RTC_GPIO16 XTAL_32K_N ADC2_CH5 GPIO16 I/O/T GPIO16 I/O/T U0CTS I1
24 GPIO18 IO VDD3P3_RTC IE RTC_GPIO18 ADC2_CH7 GPIO18 I/O/T GPIO18 I/O/T U1RXD I1 CLK_OUT3 O
26 GPIO20 IO VDD3P3_RTC USB_PU USB_PU RTC_GPIO20 USB_D+ ADC2_CH9 GPIO20 I/O/T GPIO20 I/O/T U1CTS I1 CLK_OUT1 O
30 SPIHD IO VDD_SPI WPU, IE WPU, IE SPIHD I1/O/T GPIO27 I/O/T
31 SPIWP IO VDD_SPI WPU, IE WPU, IE SPIWP I1/O/T GPIO28 I/O/T
41 GPIO36 IO VDD_SPI/VDD3P3_CPU IE GPIO36 I/O/T GPIO36 I/O/T FSPICLK I1/O/T SUBSPICLK O/T SPIIO7 I1/O/T
42 GPIO37 IO VDD_SPI/VDD3P3_CPU IE GPIO37 I/O/T GPIO37 I/O/T FSPIQ I1/O/T SUBSPIQ I1/O/T SPIDQS I0/O/T
~~~~

### Count supplement page 80

~~~~text
documentation in the datasheet’s Revision History.
2Watermark will be added to the datasheet title page only when all the product variants covered by this
~~~~

### Count supplement page 81

~~~~text
AbootmodeinwhichuserscandownloadcodeintoflashviatheUARTorotherinterfaces(seeTable3-3
Chip Boot Mode Control>Note),andloadandexecutethedownloadedcodefromtheflashorSRAM33
~~~~

### Count supplement page 82

~~~~text
• ESP32-S3 Technical Reference Manual– DetailedinformationonhowtousetheESP32-S3memoryandperiph-
erals.
• ESP32-S3 Hardware Design Guidelines – Guidelines on how to integrate the ESP32-S3 into your hardware prod-
uct.
• ESP-IDFProgrammingGuideforESP32-S3– ExtensivedocumentationfortheESP-IDFdevelopmentframework.
• ESP32 BBS Forum – Engineer-to-Engineer(E2E)CommunityforEspressifproductswhereyoucanpostquestions,
• ESP Product Selector –FindanEspressifhardwareproductsuitableforyourneedsbycomparingorapplyingfilters.
• Seethetabs Sales Questions, Technical Enquiries, Circuit Schematic & PCB Design Review, Get Samples
~~~~

### Count supplement page 83

~~~~text
• RenamedtheDigitalSignaturemoduleto“RSADigitalSignaturePeripheral
• UpdatedthestatusofESP32-S3R2toEndofLifeandaddedchipvariant
• AddedSection1.3 Chip RevisionandchipversioninformationinTable1-1
signment part for each subsection in Section 4.2 Peripherals
• Updated Figure 4.1.2 Memory Organization in Section 4-1 Address Map-
• Updatedthetemperaturesensor’smeasurementrangeinSection4.2.2.2
• UpdatedthesourcefilelinkfortherecommendedlandpatterninChapter
~~~~

### Count supplement page 84

~~~~text
• UpdatedfeaturedescriptionsinSection Featuresandadjustedtheformat
• UpdateddescriptionsinSection2.3 IO Pins,anddividedSection RTC and
• AdjustedthestructureandsectionorderinSection4 Functional Descrip-
tion, deleted Section Peripheral Pin Configurations, and added the Pin
• UpdatedFigure ESP32-S3 Functional Block DiagramandFigure4-2 Com-
ponents and Power Domains
• AddedthepredefinedsettingsatresetandafterresetforGPIO20inTable
~~~~

### Count supplement page 85

~~~~text
• UpdatedthenotesinSection1 ESP32-S3 Series ComparisonandSection
• UpdatedtheeffectivemeasurementrangeinTable5-5 ADC Characteris-
tics
• AddedanoteaboutthemaximumambienttemperatureofR8serieschips
• Added the information about VDD3P3 power pins to Table 2.2 and Sec-
tion 2.5.2
~~~~

### Count supplement page 86

~~~~text
abled to Table 5-9
• Added“forchip revision0”oncover, infooterandwatermarktoindicate
that the current and previous versions of this datasheet are for chip ver-
sion 0
~~~~

### Count supplement page 87

~~~~text
The Wi-Fi Alliance Member logo is a trademark of the Wi-Fi Alliance. The Bluetooth logo is a registered trademark of Bluetooth SIG.
~~~~
