![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000000_b68d54a5f74ad790139d9113bd50d100e743d5be52e12227e4903da78ed59e17.png)

## UM324xF

Low-power 32-bit MCU: ARM ® Cortex ® -M4 (FPU + DSP), 512 KB eFlash, 160 KB + 4 KB + 32 KB SRAM, USB FS, Gigabit Ethernet, Encryption/Decryption Engines, 19 Timers, RTC, 2 x ADCs, 2 x DACs, Rich Communication and Camera Interfaces

## Product Features

- ⚫ Low power management system
- 2 μA @ 3.0 V Standby mode, RTC running
- 99 μA/MHz @ 3.0V @ 204 MHz Run mode
- Integrated RTC, LPTIM, IWDT and LPUART
- Low power modes: Sleep, Stop, Standby and DeepStandby
- VBAT supply for RTC and 20 x 32-bit backup registers + optional 4 KB backup SRAM

## ⚫ Processor

- 32-bit ARM Cortex-M4
- Integrated single-precision floating-point unit (FPU)
- Integrated hardware DSP instruction unit
- Memory protection unit (MPU)
- Three-stage pipeline, with a maximum system clock frequency of 204 MHz (240 MHz @ boost mode)
- Single-cycle hardware multiplier
- Integrated hardware divider
- CPU performance reaches 333 DMIPS (1.39 DMIPS/MHz, 240 MHz)
- CoreMark score as high as 826 (3.445 CoreMark/MHz, 240 MHz)
- 4 KB instruction cache and 256-byte data cache, allowing 0-wait-state execution from Flash memory

## ⚫ Memory

- 160 KB SRAM
- 32 KB DMA SRAM
- 4 KB retention SRAM
- 512 KB eFlash

## ⚫ GPIO

- Up to 82 I/O ports with interrupt capability
- Up to 58 I/Os with 5 V tolerance
- ⚫ Reset and power management

- Power-on reset (POR) / Power-down reset (PDR) / Low-voltage detection (LVD) / Brown-out reset (BOR)

## ⚫ Clock

- Crystal oscillator from 1 MHz to 48 MHz
- Internal 48 MHz RC oscillator
- 32.768 kHz crystal oscillator with calibration function
- Internal low-frequency 32 kHz RC oscillator
- 2 x PLLs (supporting integer, fractional and spread spectrum functions), one of which is audio PLL

## ⚫ Communication interfaces

- Up to 6 UART interfaces (supporting 7/8/9 data bits, up to 10.5 Mbps), supporting IrDA control
- Up to 2 USART interfaces, supporting UART/SPI/IrDA/LIN control
- 1 x LPUART
- 3 x I2C interfaces (up to 1 Mbps), supporting SMBus
- 2 x I2S interfaces (supporting I2S/PCM formats)
- Up to 4 general-purpose SPIs (up to 60 MHz)
- Up to 1 x QSPI (up to 102 MHz)
- Up to 50 PWM outputs (with 6 pairs of deadtime complementary outputs)
- 2 x CAN industrial buses, supporting CAN2.0B (up to 1 Mbps)
- One SDIO/SD/eMMC interface operating at 48 MHz
- ⚫ Analog peripherals
- 2 × 12-bit ADCs, up to 5.25 Msps, 16 singleended/differential channels
- 2 × 12-bit DACs, 1 Msps, buffered outputs
- 2 × operational amplifiers (OPAs) supporting single-ended PGA and comparator functions
- Up to 3 analog comparators (ACMP)
- Internal reference voltage sources (VREF) available at 1.5 V, 2 V, 2.5 V and 3 V
- Built-in temperature sensor (TS)
- ⚫ Timer
- 2 × 32-bit high-performance timers (eQCT TM : TIM0/TIM7), each supporting 4 input captures, 3 pairs + 1 PWM output, 3 pairs of dead-time complementary outputs, and break function; supporting PWM precision up to 2 times the system clock frequency, with a maximum precision of 2.08 ns (480 MHz); supporting incremental quadrature encoder and Hall sensor.
- 10 x 32-bit general-purpose timers (TIM1/TIM2/TIM3/TIM4/TIM8/TIM9/TIM10/ TIM11/TIM12/TIM13), each supporting 4 input captures and 4 PWM outputs; supporting PWM precision up to 2 times the system clock frequency, with a maximum precision of 2.08 ns (480 MHz); supporting incremental quadrature encoder and Hall sensor.
- 2 x 32-bit basic timers (TIM5/TIM6), able to trigger D/A conversion output
- 2 x 16-bit low-power timers (LPTIM0/LPTIM1), each supporting 1 PWM output
- 1 x low-power IWDT, resettable/interruptible
- 1 x window watchdog timer (WWDT)
- 1 x 24-bit SysTick timer
- ⚫ Real-time clock (RTC)
- Hardware perpetual calendar (with seconds, minutes, hours, weekday, date, month and year displayed in BCD format), with calibration supported
- ⚫ High-speed interfaces
- One Ethernet controller with DMA, supporting 10M/100M/1000M Ethernet (RGMII/RMII/MII interfaces)
- One USB interface, supporting full-speed USB FS device interface (with integrated PHY)
- ⚫ Camera and display interfaces
- LCD parallel interface, compatible with Intel 8080 mode
- 8-bit to 14-bit DCMI with a data transfer rate up to 54 MB/s
- ⚫ Hardware acceleration co-processor
- Cordic accelerator (sin, cos, arctan, square root, multiplication, division, etc.)
- ⚫ Hardware encryption/decryption engine
- Hardware encryption/decryption: for AES (128/256) and SHA256
- Random number generator
- CRC calculation unit
- ⚫ Security
- Anti-copy board to prevent programs in eFlash from being pirated
- Hardware acceleration for data verification algorithms: CRC16CCITT/CRC32
- 128-bit UUID
- ⚫ Electrical parameters
- Operating voltage: 1.8 ~ 3.6 V
- Operating temperature: -40 ~ 105°C
- ⚫ Moisture sensitivity level: MSL-3
- ⚫ Development support
- Built-in Bootloader: supporting USB/UART download, and application updates via ISP and IAP
- JTAG to SWD mode for online debugging and downloading
- Complete SDK and EVB HDK

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000001_74c27272d340c90b3bb7ad7765d78acac9ddb4831146b4a4101fe02477920780.png)

## ⚫ Ordering information

| Type        | Part No.                                                           |
|-------------|--------------------------------------------------------------------|
| 512KB Flash | UM3241F-VCT6 (LQFP100) UM3241F-RCT6 (LQFP64) UM3242F-RET6 (LQFP64) |

## Contents

| Product Introduction .......................................................................................................................................   | Product Introduction .......................................................................................................................................                                                      |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.1 Functional Block                                                                                                                                           | 1 Diagram................................................................................................................. 3                                                                                      |
| 1.2 Configuration Table                                                                                                                                        | ............................................................................................................................ 4                                                                                    |
| Functional Overview ........................................................................................................................................ 6 | Functional Overview ........................................................................................................................................ 6                                                    |
| 2.1                                                                                                                                                            | Core ...................................................................................................................................................... 6                                                     |
| 2.2                                                                                                                                                            | Hardware Memory Accelerator ...................................................................................................... 6                                                                              |
| 2.3                                                                                                                                                            | Memory ................................................................................................................................................... 6                                                      |
| 2.3.1 Embedded Flash                                                                                                                                           | ..................................................................................................................... 7                                                                                           |
| 2.3.2                                                                                                                                                          | Embedded SRAM ................................................................................................................... 7                                                                               |
| 2.4 Nested Vectored Interrupt Controller (NVIC) ............................................................................                                   | 7                                                                                                                                                                                                                 |
| 2.5 Clock Architecture                                                                                                                                         | ............................................................................................................................... 8                                                                                 |
| 2.6 Reset                                                                                                                                                      | ...................................................................................................................................................... 9                                                          |
| 2.7                                                                                                                                                            | Power Management Unit (PMU) .................................................................................................. 10                                                                                 |
| 2.8 Boot Mode                                                                                                                                                  | ........................................................................................................................................... 13                                                                    |
| 2.9 Direct Memory Access Controller (DMA)                                                                                                                      | .................................................................................. 13                                                                                                                             |
| 2.10 Universal                                                                                                                                                 | Asynchronous Receiver Transmitter (UART) ........................................................ 14                                                                                                              |
| 2.11 Universal Synchronous / Asynchronous                                                                                                                      | Receiver Transmitter (USART) ....................... 15                                                                                                                                                           |
| 2.12                                                                                                                                                           | Low-power Universal Asynchronous Receiver Transmitter (LPUART) .......................... 17                                                                                                                      |
| 2.13                                                                                                                                                           | General-purpose Input/Output (GPIO) ...................................................................................... 18                                                                                     |
| 2.14                                                                                                                                                           | Timer / Counter (TIMx) .................................................................................................................... 18                                                                    |
| 2.15 Low-power Timer                                                                                                                                           | (LPTIM) ............................................................................................................. 20                                                                                          |
| 2.16 Inter-integrated Circuit (I2C) Interface                                                                                                                  | ...................................................................................... 21                                                                                                                         |
| 2.17 Real-time clock (RTC)                                                                                                                                     | ...................................................................................................................... 21                                                                                         |
| 2.18 Inter-integrated Sound (I2S) Interface                                                                                                                    | ...................................................................................... 21                                                                                                                         |
| 2.19 Controller Area Network (CAN)                                                                                                                             | .................................................................................................... 23                                                                                                           |
| 2.20 Serial Peripheral Interface (SPI)                                                                                                                         | .................................................................................................... 23                                                                                                           |
| 2.21 Quad-SPI Controller                                                                                                                                       | (QSPI)............................................................................................................ 24                                                                                             |
| 2.22 Independent                                                                                                                                               | (IWDT)....................................................................................... 26                                                                                                                  |
|                                                                                                                                                                | Watchdog Timer                                                                                                                                                                                                    |
| 2.23 System                                                                                                                                                    | Window Watchdog (WWDT) ......................................................................................... 26                                                                                               |
| 2.24                                                                                                                                                           | Hardware Acceleration Co-processor (CORDIC) ................................................................... 27                                                                                                |
| 2.25 Secure Digital Input and Output (SDIO)                                                                                                                    | .................................................................................... 27                                                                                                                           |
| 2.26 Digital Camera Interface (DCMI)                                                                                                                           | .................................................................................................. 28                                                                                                             |
| 2.27                                                                                                                                                           | External Memory Controller (EMC) ............................................................................................. 28                                                                                 |
| 2.28 Ethernet Media Access Controller (EMAC) 2.29                                                                                                              | ............................................................................... 29 Random Number Generator (RNG) ............................................................................................. 30 |

| 2.30                                                                                                                                                  | Advanced                                                                                                                                                  | Encryption and Decryption Algorithm Accelerator (AES) .............................. 31                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2.31                                                                                                                                                  | Secure Hash Algorithm Accelerator (SHA) ...............................................................................                                   | 31                                                                                                                                                    |
| 2.32                                                                                                                                                  | Universal Serial Bus Full-speed Device Interface (USB) ......................................................                                             | 32                                                                                                                                                    |
| 2.33                                                                                                                                                  | Analog-to-digital Converter (ADC).............................................................................................                            | 33                                                                                                                                                    |
| 2.34                                                                                                                                                  | Digital-to-analog Converter (DAC) .............................................................................................                           | 34                                                                                                                                                    |
| 2.35                                                                                                                                                  | Operational Amplifier (OPA) ..........................................................................................................                    | 35                                                                                                                                                    |
| 2.36                                                                                                                                                  | Analog Comparator (ACMP) ..........................................................................................................                       | 35                                                                                                                                                    |
| 2.37                                                                                                                                                  | Temperature Sensor (TS) ................................................................................................................                  | 36                                                                                                                                                    |
| 2.38                                                                                                                                                  | Security System ..................................................................................................................................        | 36                                                                                                                                                    |
| 2.38.1                                                                                                                                                | UID.............................................................................................................................................          | 36                                                                                                                                                    |
|                                                                                                                                                       | 2.38.2 CRC16/32 Hardware Cyclic Redundancy Check Code ...........................................                                                         | 36                                                                                                                                                    |
| 2.39 Debugging and Programming System .......................................................................................                         | 2.39 Debugging and Programming System .......................................................................................                             | 37                                                                                                                                                    |
| Pin Definition and Description ................................................................................................................... 38 | Pin Definition and Description ................................................................................................................... 38     | Pin Definition and Description ................................................................................................................... 38 |
| 3 3.1                                                                                                                                                 | Pin Definition .......................................................................................................................................    | 38                                                                                                                                                    |
| 3.2                                                                                                                                                   | Pin Description ....................................................................................................................................      | 41                                                                                                                                                    |
| 3.3                                                                                                                                                   | Alternate Function.............................................................................................................................           | 50                                                                                                                                                    |
| 4                                                                                                                                                     | Electrical Characteristics .............................................................................................................................. | 55                                                                                                                                                    |
| 4.1                                                                                                                                                   | Test Condition .....................................................................................................................................      | 55                                                                                                                                                    |
|                                                                                                                                                       | 4.1.1 Minimum and Maximum Values ......................................................................................                                   | 55                                                                                                                                                    |
| 4.1.2                                                                                                                                                 | Typical Value .........................................................................................................................                   | 55                                                                                                                                                    |
| 4.1.3                                                                                                                                                 | Typical Curve .........................................................................................................................                   | 55                                                                                                                                                    |
| 4.1.4                                                                                                                                                 | Power Supply Scheme ........................................................................................................                              | 56                                                                                                                                                    |
| 4.2                                                                                                                                                   | Absolute Maximum Ratings ...........................................................................................................                      | 56                                                                                                                                                    |
| 4.3                                                                                                                                                   | Operating Condition .........................................................................................................................             | 58                                                                                                                                                    |
| 4.3.1                                                                                                                                                 | General Operating Condition ..........................................................................................                                    | 58                                                                                                                                                    |
| 4.3.2 4.3.3                                                                                                                                           | Operating Condition at Power-up / Power-down ................................................... Characteristics of Embedded Reset                        | 59 and Power Control Module ....................... 59                                                                                                |
| 4.3.4                                                                                                                                                 | Internal Reference Voltage...............................................................................................                                 | 60                                                                                                                                                    |
| 4.3.5                                                                                                                                                 | Supply Current Characteristics .......................................................................................                                    | 61                                                                                                                                                    |
| 4.3.6                                                                                                                                                 | External Clock Source Characteristics ..........................................................................                                          | 65                                                                                                                                                    |
| 4.3.7                                                                                                                                                 | Internal Clock Source Characteristics ...........................................................................                                         | 66                                                                                                                                                    |
| 4.3.8                                                                                                                                                 | Wake-up Time from Low-power Mode .......................................................................                                                  | 66                                                                                                                                                    |
| 4.3.9                                                                                                                                                 | PLL Characteristics ..............................................................................................................                        | 67                                                                                                                                                    |
| 4.3.10 4.3.11                                                                                                                                         | Flash Memory Characteristics Absolute Maximum Ratings (Electrical Sensitivity) ..................................................                         | ......................................................................................... 67 68                                                       |
| 4.3.12                                                                                                                                                | I/O Port Characteristics......................................................................................................                            | 68                                                                                                                                                    |
| 4.3.13                                                                                                                                                | ADC                                                                                                                                                       | Electrical Characteristics ......................................................................................... 69                               |

|    | 4.3.14                                                                                                                                                                 | DAC Electrical Characteristics ......................................................................................... 70                                            |
|----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    | 4.3.15                                                                                                                                                                 | Operational Amplifier (OPA) Characteristics ............................................................. 70                                                           |
|    | 4.3.16                                                                                                                                                                 | Analog Comparator (ACMP) Electrical Characteristics .......................................... 71                                                                      |
|    | 4.3.17                                                                                                                                                                 | Temperature Sensor (TS) Characteristics ................................................................... 72                                                         |
|  5 | Package Outline .............................................................................................................................................. 73      | Package Outline .............................................................................................................................................. 73      |
|    | 5.1                                                                                                                                                                    | LQFP100 (14 * 14 mm) .................................................................................................................... 73                           |
|    | 5.2                                                                                                                                                                    | LQFP64 (10 * 10 mm) ....................................................................................................................... 74                         |
|  6 | Revision History .............................................................................................................................................. 75     | Revision History .............................................................................................................................................. 75     |
|  7 | Contact Us......................................................................................................................................................... 76 | Contact Us......................................................................................................................................................... 76 |

## 1 Product Introduction

The UM324xF series of chips are general-purpose microprocessors with high performance and low power consumption, based on the ARM ® Cortex ® -M4 core. The M4 core implements a full set of DSP (digital signal processing) instructions and features a floating-point unit (FPU) and a memory protection unit (MPU). The typical system clock frequency is 204 MHz (240 MHz @ boost mode). The built-in FLASH has a maximum capacity of 512 KB, while the SRAM has a maximum capacity of 160 KB, with 32 KB dedicated to DMA SRAM. They are available at a wide supply voltage of 1.8 V to 3.6 V and in the industrial temperature range from -40°C to 105°C.

The UM324xF series chips feature a rich set of peripherals, including:

- ⚫ 1 x USB FS device interface
- ⚫ 1 x SDIO/SD/eMMC interface
- ⚫ 1 x 10/100M/1000M Ethernet interface
- ⚫ 1 x external high-speed memory interface (EMC)
- ⚫ 2 x 12-bit high-speed ADCs
- ⚫ 2 x 12-bit DACs
- ⚫ Built-in temperature sensor
- ⚫ 3 x comparators
- ⚫ 2 x operational amplifiers
- ⚫ 2 x USARTs
- ⚫ 6 x UARTs
- ⚫ 4 x SPIs

- ⚫ 3 x I2C interfaces
- ⚫ 2 x I2S interfaces
- ⚫ 2 x watchdog timers
- ⚫ 2 x CAN bus interfaces
- ⚫ 1 x QSPI
- ⚫ 14 x counters/timers (including advanced controllers and general-purpose timers)
- ⚫ 1 x low-power UART (LPUART)
- ⚫ 2 x low-power timers (LPTIMx)
- ⚫ 1 x 32-bit RTC clock and counter
- ⚫ Up to 82 channels of general-purpose input/output (GPIO) ports
- ⚫ Digital camera interface (DCMI) and I8080 LCD display interface
- ⚫ Integrated hardware CORDIC module (supporting sin, cos, arctan, square root, multiplication, and division)
- ⚫ Built-in encryption/decryption engine (including AES, SHA, etc.)
- ⚫ 1 x random number generator (RNG) that can generate random keys

## Applications:

- ⚫ Motor
- ⚫ QR code recognition
- ⚫ Intelligent door lock
- ⚫ Gateway
- ⚫ Printer
- ⚫ IoT, etc.

## 1.1 Functional Block Diagram

Figure 1-1: Functional Block Diagram

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000002_55f6a7fd64155390207e99e85acb7c30e0340a586fd9874d64da52008068d33b.png)

## 1.2 Configuration Table

Table 1-1: Configuration Table

| Part No. - Flash (KB)    | Part No. - Flash (KB)   | UM3241F-RCT6 - 512   | UM3242F-RET6 - 512   | UM3241F-VCT6 - 512   |
|--------------------------|-------------------------|----------------------|----------------------|----------------------|
| SRAM (KB)                | System                  | 160 (128 + 32)       | 160 (128 + 32)       | 160 (128 + 32)       |
| SRAM (KB)                | Backup                  | 4                    | 4                    | 4                    |
| DMA SRAM (KB)            | DMA SRAM (KB)           | 32                   | 32                   | 32                   |
| Timer                    | General-purpose timer   | 10 (32 bits)         | 10 (32 bits)         | 10 (32 bits)         |
| Timer                    | Advanced control timer  | 2 (32 bits)          | 2 (32 bits)          | 2 (32 bits)          |
| Timer                    | Basic timer             | 2 (32 bits)          | 2 (32 bits)          | 2 (32 bits)          |
| Timer                    | SysTick                 | Yes                  | Yes                  | Yes                  |
| Timer                    | IWDT                    | Yes                  | Yes                  | Yes                  |
| Timer                    | WWDT                    | Yes                  | Yes                  | Yes                  |
| Timer                    | LPTIM                   | 2                    | 2                    | 2                    |
| Timer                    | PWM channels            | 36                   | 36                   | 50                   |
| Communication interfaces | SPI                     | 3                    | 3                    | 4                    |
| Communication interfaces | I2S                     | 2                    | 2                    | 2                    |
| Communication interfaces | I2C                     | 3                    | 3                    | 3                    |
| Communication interfaces | USART                   | 2                    | 2                    | 2                    |
| Communication interfaces | UART                    | 5                    | 5                    | 6                    |
| Communication interfaces | LPUART                  | 1                    | 1                    | 1                    |
| Communication interfaces | CAN (2.0 B)             | 2                    | 2                    | 2                    |
| Communication interfaces | USB FS device           | 1                    | 1                    | 1                    |
| Communication interfaces | SDIO                    | 1                    | 1                    | 1                    |
| QSPI                     |                         | No                   | No                   | 1                    |
| Ethernet                 | Ethernet                | GbE/FE               | GbE/FE               | GbE/FE               |
| RTC                      | RTC                     | 1                    | 1                    | 1                    |
| DCMI                     | DCMI                    | 1                    | 1                    | 1                    |
| I8080 LCD interface      | I8080 LCD interface     | No                   | No                   | 1                    |
| EMC                      | EMC                     | No                   | No                   | 1                    |
| GPIO                     | GPIO                    | 51                   | 51                   | 82                   |

| Part No.                                                  |                                   | UM3241F-RCT6                  | UM3242F-RET6                               | UM3241F-VCT6   |
|-----------------------------------------------------------|-----------------------------------|-------------------------------|--------------------------------------------|----------------|
| Analog 12-bit ADC Channels                                | 2 16                              | No                            | No                                         | No             |
| OPA (PGA) ACMP                                            | Yes 2                             | 3                             | Yes                                        | Yes            |
| Cordic Hardware CRC                                       | Yes                               | Yes                           | Yes                                        | Yes            |
| encryption/ decryption engine SHA (256) Maximum Operating | Yes boost mode)                   | Yes 204 MHz                   | (240 MHz @ 1.8-3.6 V                       | Yes 204 MHz    |
| Operating Package                                         | / -40-+125°C LQFP100 (14 * 14 mm) | Ambient Junction LQFP64 (10 * | temperature: -40-+85°C temperature: 10 mm) | -40-+105°C     |

## 2 Functional Overview

## 2.1 Core

The ARM Cortex™-M4F processor, the latest generation of embedded processors, is developed based on the Cortex™-M3 core, with strengthened computational capabilities, newly-added FPU, DSP and parallel computing instructions, delivering superior performance of 1.39 DMIPS/MHz. The combination of its efficient signal processing capabilities with the low power consumption, low cost, and ease of use of the Cortex-M series processors makes it ideal for applications requiring a mix of control and signal processing capabilities that are easy to use.

The ARM Cortex™-M4F is a 32-bit RISC processor with outstanding code efficiency.

## 2.2 Hardware Memory Accelerator

The memory accelerator optimized for the industrial-standard ARM Cortex™-M4F is provided with a 4KB instruction cache and a 256-byte data cache. It balances the inherent performance advantage of the ARM® Cortex™-M4F over the traditional Flash memory technologies, which requires the processor to wait for the Flash memory at higher operating frequencies. Based on Core-Mark benchmark, the performance achieved thanks to this accelerator is equivalent to 0-wait-state program execution from Flash memory at a CPU frequency of up to 240 MHz.

## 2.3 Memory

The chip integrates embedded Flash and embedded SRAM.

## 2.3.1 Embedded Flash

The chip integrates a 512 KB eFlash for storing programs and data.

## 2.3.2 Embedded SRAM

## Main features:

- ⚫ Up to 160KB of system SRAM, including 128KB of SRAM0, which can be accessed by CPU with 0 wait cycle
- ⚫ 4KB of backup SRAM
- ⚫ 32KB of DMA SRAM dedicated to DMA, supporting write operations by both CPU and DMA while read operation only by DMA

## 2.4 Nested Vectored Interrupt Controller (NVIC)

The nested vectored interrupt controller is able to handle multiple maskable interrupt channels (excluding the 16 Cortex TM -M4F interrupt lines) and 16 priority levels.

- ⚫ Tightly coupled NVIC gives low-latency interrupt processing
- ⚫ Interrupt vector entry address goes directly into the core
- ⚫ Tightly coupled NVIC interface
- ⚫ Allowing early processing of interrupts
- ⚫ Handling of late-arriving higher-priority interrupts
- ⚫ Supporting interrupt tail chaining
- ⚫ Automatic saving of processor state
- ⚫ Automatic restoration upon interrupt return, with no additional instruction overhead

This module provides flexible interrupt management with minimal interrupt latency.

## 2.5 Clock Architecture

Figure 2-1: Clock Architecture Diagram

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000003_0360432d66fd9a13de6fbc077ab2cdee9c2871c936284479e998c1d4ab18525a.png)

Four different sources can be used to drive the system clock:

- ⚫ High-precision internal RCH of 48 MHz
- ⚫ Internal RCL of 32 kHz
- ⚫ External crystal XTL of 32.768 kHz
- ⚫ External crystal XTH

There are two internal PLLs for system, audio and USB clocks.

The clock controller distributes the clocks coming from different oscillators to the core and the peripherals. It features a 48 MHz internal RC oscillator (RCH), an external high-speed crystal oscillator (XTH), a 32 kHz internal RC oscillator (RCL), an external low-speed crystal oscillator (XTL), two PLLs, an XTH monitor, clock prescaler, clock multiplexer and clock gating circuitry.

AHB, APB and Cortex TM -M4 are derived from the system clock (SYS\_CLK), and the clock source of SYS\_CLK can be XTH, RCH, PLL, or RCL/XTL with a low frequency of 32 kHz. The independent watchdog is clocked from a low-frequency RCL or XTL, and the RTC is clocked from RCL or XTL.

## 2.6 Reset

The chip reset modes are shown in the following table:

Table 2-1: Reset Mode

| Reset Mode                                | Trigger Condition                                                             |
|-------------------------------------------|-------------------------------------------------------------------------------|
| Power-on and power-down reset (POR & PDR) | Power-on/power-down of VDDH (1.8-3.6 V) and power-on of internal core voltage |
| RESETN pin reset                          | Low-level input on the external RESETN pin                                    |
| Brownout reset (BOR)                      | VDDH drops below the VBOR threshold                                           |
| Low voltage detection reset (LVD)         | VDDH drops below the VLVD threshold                                           |
| Window watchdog timer reset (WWDT)        | -                                                                             |
| Independent watchdog timer reset (IWDT)   | -                                                                             |

| Reset Mode                                   | Trigger Condition                                                                                                            |
|----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| Power-down wakeup reset                      | Reset triggered by setting the power-down mode, with the core waking up from the reset state after a power-down wakeup event |
| Software reset                               | -                                                                                                                            |
| External high-speed oscillator failure reset | Reset triggered when the external high-speed oscillator stops abnormally                                                     |

## 2.7 Power Management Unit (PMU)

The chip supports single power supply and VBAT backup power supply. It requires an external operating supply voltage between 1.8 V and 3.6 V, and a digital circuit operating voltage generated by the built-in LDO.

VDDH: 1.8-3.6 V, the VDDH pin supplies power to the I/O, the internal regulator and some analog IPs.

VDDA: 1.8-3.6 V, the VDDA pin supplies power to analog IPs such as ADC/DAC.

VBAT: 1.8-3.6 V, the VBAT pin supplies power to always-on modules such as BKSRAM and RTC in Standby mode.

It also supports multiple low-power modes: Sleep mode, Stop mode, Standby mode, and DeepStandby mode.

Table 2-2: Low-power Modes Summary

| Power Mode                                  | Descriptions                                                          | Entry Condition                                           | Wakeup Source                                      |
|---------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------|----------------------------------------------------|
| Run mode                                    | All supplies are powered on, and the high-speed clock remains active. | -                                                         | -                                                  |
| Sleep mode All powered on, with the M4 core | supplies are 1.                                                       | PMU_STANDBY_EN = 0, PMU_MODE[1:0] = 00, PMU_BKSRAMOFF = 0 | 1. Wake-up by any GPIO interrupt 2. Wake-up by any |

| Power Mode    | Descriptions                                                                                                                                         | Entry Condition                                                                                                               | Wakeup Source                                                                                                                                                                                                                                                   |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|               | high-speed clock off and other peripherals on.                                                                                                       | 2. EFC_Sys_Mode = 0 3. WFI/WFE                                                                                                | peripheral interrupt 3. Wake-up by reset (RESETN, IWDT reset) 1. Wake-up by any GPIO                                                                                                                                                                            |
| Stop mode     | All supplies are powered on, with the high-speed clock off and the 32 kHz low- speed clock on.                                                       | 1. PMU_STANDBY_EN = 0, PMU_MODE[1:0] = 01, PMU_BKSRAMOFF = 0 2. EFC_Sys_Mode = 0 3. Set SLEEPDEEP = 1 for M4 core. 4. WFI/WFE | interrupt 2. Wake-up by RTC alarm interrupt, RTC timestamp and tamper interrupts 3. Wake-up by IWDT reset or interrupt 4. Wake-up by external LPUART 5. Wake-up by LPTIM0- 1 timing                                                                             |
| Standby0 mode | The CORE domain is powered off, the BBU domain is kept on, and the 32 kHz low- speed clock remains active. BKSRAM/IWDT/ LPTIM/LPUART are powered on. | 1. PMU_STANDBY_EN = 1, PMU_MODE[1:0] = 10, PMU_BKSRAMOFF = 0 2. EFC_Sys_Mode = 1 3. Set SLEEPDEEP = 1 for M4 core. 4. WFI/WFE | 1. Wake-up by external pins PA0, PA2, PC0, PC2 and PC3 2. Wake-up by RTC alarm interrupt, RTC timestamp and tamper interrupts 3. Wake-up by LPTIM0- 1 timing 4. Wake-up by LPUART (only PC2) 5. Wake-up by IWDT reset or interrupt 6. Wake-up by reset (RESETN) |
| Standby1 mode | The CORE domain is powered off, the BBU domain is kept on, and the 32 kHz low- speed clock                                                           | 1. PMU_STANDBY_EN = 1, PMU_MODE[1:0] = 10, PMU_BKSRAMOFF = 1 2. EFC_Sys_Mode = 1 3. Set SLEEPDEEP = 1 for M4 core. 4. WFI/WFE | 1. Wake-up by external pins of PA0, PA2, PC0, PC2, PC3 and PC13 2. Wake-up by RTC alarm interrupt, RTC timestamp and tamper interrupts                                                                                                                          |

| Power Mode         | Descriptions                                                                                                                                                                    | Entry Condition                                                                                                                          | Wakeup Source                                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| DeepStandby mode 0 | remains active. BKSRAM/IWDT/ LPTIM/LPUART are powered off. The CORE domain is powered off, the BBU domain is kept on, and the 32 kHz low- speed clock is inactive.              | 1. PMU_STANDBY_EN = 1, PMU_MODE[1:0] = 11, PMU_BKSRAMOFF = 0 2. EFC_Sys_Mode = 1 3. Set SLEEPDEEP = 1 for M4 core.                       | 3. Wake-up by reset (RESETN) 1. Wake-up by external pins of PA0, PA2, PC0, PC2, PC3 and PC13 2. Wake-up by reset (RESETN) |
| DeepStandby mode 1 | BKSRAM/IWDT/ LPTIM/LPUART are powered on. The CORE domain is powered off, the BBU domain is kept on, and the 32 kHz low- speed clock is inactive. BKSRAM/IWDT/L PTIM/LPUART are | 4. WFI/WFE 1. PMU_STANDBY_EN = 1, PMU_MODE[1:0] = 11, PMU_BKSRAMOFF = 1 2. EFC_Sys_Mode = 1 3. Set SLEEPDEEP = 1 for M4 core. 4. WFI/WFE | 1. Wake-up by external pins of PA0, PA2, PC0, PC2, PC3 and PC13 2. Wake-up by reset (RESETN)                              |
| Power-off mode     | powered off. All supplies are powered off.                                                                                                                                      | Powering off external VDDH & VBAT                                                                                                        | Power on                                                                                                                  |

## Notes:

- ⚫ The BBU domain includes RTC, backup register and PMU logic.
- ⚫ Sleep mode and stop mode support IO retention.
- ⚫ Standby mode and DeepStandby mode do not support IO retention, except for the IOs used
- for external wake-up, other IOs are in high-impedance state. After wake-up, the IO pins are in the power-on reset state.

## 2.8 Boot Mode

The system executes from address 0x0000\_0000 upon power-on of the chip.

Table 2-3: Boot Mode

|   BOOT1 (PB2) |   BOOT0 | Boot                      |
|---------------|---------|---------------------------|
|             0 |       0 | Boot from main Flash      |
|             1 |       0 | Reserved                  |
|             0 |       1 | Boot from system memory   |
|             1 |       1 | Boot from SRAM (reserved) |

Note: Operating the BOOT\_SOURCE address in the user area can directly boot from main Flash, which speeds up the chip power-on time.

## 2.9 Direct Memory Access Controller (DMA)

The DMA is used to provide high-speed data transfer between peripherals and memory as well as from memory to memory. Data can be quickly moved by DMA without any CPU actions, which keeps the CPU resources free for other operations, thus improving the system efficiency.

The chip embeds two DMA controllers (DMA0 /DMA1), supporting a total of 16 channels.

Main features:

- ⚫ Can control data transfer among multiple modules
- ⚫ Memory-to-memory, memory-to-peripheral, peripheral-to-memory, and peripheral-toperipheral data transfers
- ⚫ Each controller is provided with 8 DMA channels.
- ⚫ Configurable bit width and block length of data transfer
- ⚫ Each channel with 4 x 32-bit FIFOs

- ⚫ Block length up to 4095
- ⚫ Supporting fixed and incremental source address transfers
- ⚫ Supporting fixed and incremental destination address transfers

## 2.10 Universal Asynchronous Receiver Transmitter (UART)

UART is a widely used serial communication interface that supports full-duplex communication. The UART converts parallel data from memory or a processor into serial data for transmission to an external UART receiver, or it converts serial data received from an external UART device into parallel data for the processor. UART supports serial communication with external interface devices.

## Main features:

- ⚫ 16-byte hardware FIFO
- ⚫ Baud rate supports both integer and fractional division
- ⚫ CTS/RTS flow control
- ⚫ Error start bit detection
- ⚫ Frame interrupt detection
- ⚫ Circuit-break detection
- ⚫ Setting of data bit width (5-9 bits) and number of stop bits (1 bit, 1.5 bits and 2 bits)
- ⚫ Fixed parity, even/odd parity or no parity for data
- ⚫ IrDA 1.0 protocol with baud rate ranging from 9.6 k to 115.2 k
- ⚫ DMA operation

## 2.11 Universal Synchronous / Asynchronous Receiver Transmitter (USART)

USART provides a complete full-duplex universal synchronous / asynchronous serial link. To ensure the highest standard, the data frame format can be programmed in a wide range (data length, parity, number of stop bits, etc.) This receiver implements detection of parity error, frame error and overflow error. Receiver timeout allows handling of frames with variable lengths, and transmitter time protection facilitates communication with slow remote devices. Multiprocessor communication can also be supported by address bit processing in reception and transmission. Main features:

- ⚫ Programmable baud rate generator
- ⚫ 5-bit to 9-bit full-duplex synchronous or asynchronous serial communication
- 1, 1.5 or 2 stop bits in asynchronous mode; or 1 or 2 stop bits in synchronous mode
- Parity generation and error detection
- Frame error detection and overflow error detection
- MSB first or LSB first for data transfer
- Optional open-circuit mark generation and detection
- Receiver sampling rate of 8 or 16 times the baud rate
- Optional hardware handshake RTS - CTS
- Receiver timeout and transmitter time protection
- Optional multipoint mode with address generation and detection
- ⚫ IrDA modulation/demodulation
- Communication rate up to 115.2 kbps

## ⚫ SPI mode

- Master or slave
- Programmable serial clock phase and polarity
- SPI serial clock (SCK) frequency up to 1/2 of the internal clock frequency
- ⚫ LIN mode
- Complying with LIN1.3 and LIN2.0 specifications
- Master or slave
- Handling frames of up to 256 data bytes
- Response data length configurable or automatically defined by the identifier
- Self-synchronization in slave node configuration
- Automatic processing and verification of "Synch Break" and "Synch Field"
- Detection of "Synch Break" even if it is partially overlapped with a data byte
- Automatic identifier parity calculation, transmission and verification
- Parity transmission and verification can be disabled
- Automatic checksum calculation, transmission and verification
- Checksum transmission and verification can be disabled
- Supporting both "Classic" and "Enhanced" checksum types
- Complete LIN error checking and reporting
- ⚫ DMA operation

## 2.12 Low-power Universal Asynchronous Receiver Transmitter (LPUART)

LPUART is a low-power UART that supports data reception at a maximum baud rate of 9600 Hz when operating at 32 kHz clock.

## Main features:

- ⚫ Asynchronous data transmission and reception
- ⚫ Standard UART frame format
- 1 start bit
- 7 or 8 data bits
- Odd parity, even parity or no parity bit
- 1 or 2 stop bits
- ⚫ Operating with a 32768 Hz XTL clock or a 32 kHz RCL clock, supporting baud rates from 300 to 9600 Hz
- ⚫ Programmable data polarity
- ⚫ Interrupt flags
- Receive buffer full flag
- Receive buffer overflow flag
- Receive frame format error flag
- Receive parity bit error flag
- Start detection flag

- Data matching flag
- Transmission complete flag
- ⚫ Wake-up in low-power mode
- Wake-up on RXD falling edge interrupt
- Wake-up on start bit detection
- Wake-up on completion of receiving 1 byte
- Wake-up on matching 1 byte of data

## 2.13 General-purpose Input/Output (GPIO)

Up to 82 GPIOs are available. Each port is controlled by an independent control register bit. They support edge-triggered interrupts and level-triggered interrupts to wake up the chip from various low-power modes to run mode. They are integrated with pull-up and pull-down resistors with Schmitt trigger input filtering function. The output drive capability is configurable, with a maximum current drive capability of 12 mA. The 82 GPIOs support external asynchronous interrupts, wherein, 58 GPIOs can support 5 V withstand voltage input.

## 2.14 Timer / Counter (TIMx)

2 x 32-bit high-performance timers (eQCT TM : TIM0/ TIM7), each timer supports 4 input captures, 3 pairs + 1 PWM output, 3 pairs of dead-time complementary outputs, break function, PWM precision at twice the system clock frequency; and supports incremental quadrature encoder and Hall sensor.

10 x 32-bit general-purpose timers (TIM1/ TIM2/ TIM3/ TIM4 / TIM8/ TIM9/ TIM10/ TIM11/

TIM12/ TIM13): each timer supports 4 input captures and 4 PWM outputs, PWM precision at twice the system clock frequency; and supports incremental quadrature encoder and Hall sensor.

2 x 32-bit basic timers (TIM5/ TIM6): able to trigger DAC output.

The timer functions are compared as follows:

Table 2-4: Timer Function Comparison

| Timer Type             | Timer                                                 |   Resolution | Type              | Prescaler Factor                | DMA Request Generation   |   Capture/ Compare Channels | Complementary Output   |
|------------------------|-------------------------------------------------------|--------------|-------------------|---------------------------------|--------------------------|-----------------------------|------------------------|
| Advanced timer         | TIM0 TIM7                                             |           32 | Up, down, up/down | Any integer between 1 and 65536 | Y                        |                           4 | Y                      |
| General- purpose timer | TIM1 TIM2 TIM3 TIM4 TIM8 TIM9 TIM10 TIM11 TIM12 TIM13 |           32 | Up, down, up/down | Any integer between 1 and 65536 | Y                        |                           4 | N                      |
| Basic timer            | TIM5 TIM6                                             |           32 | Up                | Any integer between 1 and 65536 | Y                        |                           0 | N                      |
| Low- power timer       | LPTIM0 LPTIM1                                         |           16 | Up                | Any integer between 1 and 65536 | N                        |                           1 | N                      |

## 2.15 Low-power Timer (LPTIM)

LPTIM is a 16-bit low-power timer/counter module running in always-on power domain. By selecting suitable clock source, LPTIM is able to keep running in various low-power modes with extremely low power consumption. LPTIM can be used as an external pulse counter in lowpower mode even with no internal clock source. Also, in combination with an external input trigger signal, LPTIM is able to realize timeout wake-up from low-power modes.

## Main features:

- ⚫ 16-bit up counter
- ⚫ 3-bit asynchronous prescaler with 8 possible dividing factors (1, 2, 4, 8, 16, 32, 64, 128)
- ⚫ Selectable clock sources:
- Internal clock sources: LSCLK (XTL or RCL), CLK1HZ, APB0 (PCLK0)
- External clock source: LPTIMx\_IN
- ⚫ 16-bit compare register
- ⚫ 16-bit target register
- ⚫ Software/hardware trigger
- ⚫ Configurable input polarity
- ⚫ External pulse counting with no clock source
- ⚫ Externally triggered timeout wake-up from low-power modes
- ⚫ 16-bit PWM

## 2.16 Inter-integrated Circuit (I2C) Interface

The device embeds three I2Cs (I2C0/I2C1/I2C2), supporting master and slave modes.

Main features:

- ⚫ Master receive/transmit, slave receive/transmit
- ⚫ Up to 1 Mbps operating rate
- ⚫ 7-bit and 10-bit addressing mode
- ⚫ Interrupt polling
- ⚫ RX FIFO and TX FIFO with a depth of 2 bytes each
- ⚫ DMA acceleration

## 2.17 Real-time clock (RTC)

The RTC supports calendar with subsecond, seconds, minutes, hours, week day, date, month and year displayed in BCD (binary-coded decimal) format; and also supports an alarm, a periodic wake-up source, a tamper detector and an 80-byte backup register.

## 2.18 Inter-integrated Sound (I2S) Interface

The Inter-IC Sound Bus (I2S) is a standardized communication interface developed by Philips for use in many (super) large-scale IC-based systems, especially in many digital stereo audio systems.

Main features:

- ⚫ Master and slave modes

- ⚫ Simplex transmitting, simplex receiving, duplex transceiving
- ⚫ Philips standard, left-justified and right-justified standards, PCM (with short and long frame) standard
- ⚫ Configurable audio channel length: 16 or 32 bits
- ⚫ Configurable audio data length: 8, 16, 24 or 32 bits
- ⚫ For non-PCM standard, both stereo and mono audio data are available.
- ⚫ The stereo audio data can be transmitted via left channel first or via right channel first.
- ⚫ The mono audio data can be transmitted via left channel or right channel.
- ⚫ For non-PCM standard, the polarity of WS is optional.
- ⚫ For non-PCM standard, the moment of switching between SD and WS is optional on the rising or falling edge of SCK; while for PCM standard, it is fixed on the rising edge of SCK.
- ⚫ Built-in 8-word TX FIFO and RX FIFO (1 word = 32 bits), each can store 16 pieces of 16-bit data or 8 pieces of 32-bit data.
- ⚫ MCLK generated by PLL is required when audio block is defined as master at 256 times the audio sampling rate (Fs), which is typically 8/11.025/16/22.05/24/32/44.1/48/96/192 kHz.
- ⚫ If interrupt is enabled, the following conditions will trigger an interrupt:
- TX FIFO with enough space
- RX FIFO with enough data
- TX FIFO underrun
- RX FIFO overflow
- ⚫ DMA operation

## 2.19 Controller Area Network (CAN)

The CAN controller being compliant with CAN2.0A/B protocol can be used in the fields of automotive electronics and industrial control.

## Main features:

- ⚫ In compliant with CAN2.0A/B protocol
- ⚫ Supporting CAN format
- ⚫ Up to 8 bytes data frame
- ⚫ Up to 1 Mbps in CAN2.0B
- ⚫ 64-byte RX FIFO
- ⚫ 16-byte TX FIFO
- ⚫ Transfer stop available
- ⚫ Readable error counter

## 2.20 Serial Peripheral Interface (SPI)

The synchronous serial interface supports both master and slave modes. It also supports DMA hardware data transfer.

SPI is widely used to provide an economical board-level interface between different devices such as EEPROM, FLASH, micro-controller, DAC, ADC, etc.

## Main features:

- ⚫ Configurable master or slave mode

- ⚫ Supporting serial full duplex, half duplex, simplex transmitting and simplex receiving in both master and slave modes
- ⚫ Configurable 16-bit SPI clock frequency control register: SCK frequency up to fPCLK/2 in master mode while up to fPCLK/4 in slave mode
- ⚫ Configurable SCK polarity and phase
- ⚫ Configurable SPI Motorola mode or TI mode
- ⚫ Configurable data transmission or reception order of MSB first or LSB first
- ⚫ Configurable character length from 4 to 32 bits, defaulting to 8 bits
- ⚫ Supporting data concatenation to fully utilize FIFO space
- ⚫ Featuring 8-level 32-bit wide TX FIFO and RX FIFO
- ⚫ Programmable software- or hardware-controlled chip select
- ⚫ DMA operation

## 2.21 Quad-SPI Controller (QSPI)

The QSPI is a specialized communication interface targeting single, dual or quad SPI Flash memories.

Main features:

- ⚫ Memory-mapped direct-access mode for Flash data transfer and code execution from Flash memory
- ⚫ Software-triggered indirect-access mode for low-latency and non-processor-intensive Flash data transfer

- ⚫ DMA operation
- ⚫ Software-accessible APB Flash control register set can execute any Flash command, including data transfers of up to 8 bytes per transaction
- ⚫ Supporting XIP (Execute in Place), also known as continuous mode
- ⚫ Supporting single-SPI, dual-SPI and quad-SPI modes
- ⚫ Programmable device size
- ⚫ Programmable write protection zones preventing system-initiated writes
- ⚫ Programmable inter-transfer delays
- ⚫ Allowing direct software access to underlying TX and RX FIFOs in traditional mode, bypassing higher-layer processes
- ⚫ Supporting an independent asynchronous SPI communication reference clock
- ⚫ Serial clock with configurable polarity
- ⚫ Programmable baud rate generator supports generation of different device clocks
- ⚫ With features for enhancing the capture mechanism of high-speed data reading
- ⚫ Optional use of an adjusted clock to further enhance read data capture
- ⚫ Programmable interrupt generation
- ⚫ Supporting one external device

## 2.22 Independent Watchdog Timer (IWDT)

The watchdog timer can generate a non-maskable interrupt or reset when the counter reaches the given timeout value. It can be used to regain control when the system fails to respond as expected due to software errors or external device failures.

Main features:

- ⚫ 32-bit downcounter with programmable load
- ⚫ Independent watchdog timer enabled
- ⚫ Interrupt generation logic with interrupt masking
- ⚫ Software runaway protection lock register
- ⚫ Software-initiated function: reset enable/disable setting in WDT control register
- ⚫ Register configuration to pause timer counting when the CPU is suspended during debugging

## 2.23 System Window Watchdog (WWDT)

The system window watchdog is a watchdog running synchronously with CPU, aiming at monitoring the running status of CPU in real time, so that it can reset CPU in the case of abnormal operation to avoid unpredictable consequences.

To ensure synchronization and real-time performance, the WWDT operates using the PCLK clock, with an internal prescaler circuit to generate a synchronous counting enable signal.

Main features:

- ⚫ In up-counting mode, the counter counts from 0 to the overflow time.

- ⚫ The window period is defined as the period when the counter is greater than or equal to 50% of the overflow time.
- ⚫ With early warning interrupt function, which triggers an interrupt at 75% of the overflow time.

## 2.24 Hardware Acceleration Co-processor (CORDIC)

The CORDIC provides hardware acceleration of certain mathematical functions such as 𝑚 ⋅ sin𝜃, 𝑚 ⋅ cos𝜃, atan2(y, x), √𝑥 2 +𝑦2, 𝑦 ⋅ 𝑥, y/x, sinh𝑤, cosh𝑤, tanh-1(𝑦/𝑥), ln𝑥, √x, etc.

Main features:

- ⚫ 24-bit CORDIC rotation engine
- ⚫ AHB interface supporting input and output of 16-bit and 32-bit data

## 2.25 Secure Digital Input and Output (SDIO)

As a data transfer interface, SDIO controller compliant with SD and eMMC standard protocols can be used as the master controller of SD card reader and eMMC card reader, and also supports secure digital I/O.

Main features:

- ⚫ SD2.0 and eMMC4.4.1 protocols
- ⚫ Built-in FIFO with a width of 32 bits and a depth of 16, can stop the clock at overrun and underrun
- ⚫ CRC generation and verification
- ⚫ Programmable baud rate Programmable baud rates, with a clock division ratio to meet the

requirements for communication at various baud rates

- ⚫ Clock control switching
- ⚫ Card detection
- ⚫ Card write protection
- ⚫ Supporting SDIO interrupts in 1-bit, 4-bit, and 8-bit modes
- ⚫ Block size ranging from 1 to 65536 bytes
- ⚫ DMA transfer

## 2.26 Digital Camera Interface (DCMI)

The DCMI can receive 8/10/12/14-bit data streams from the camera and supports multiple formats and JPEG transfers.

Main features:

- ⚫ 8/10/12/14-bit DVP interface
- ⚫ Hardware/embedded code synchronization
- ⚫ Continuous/single frame mode
- ⚫ Window cropping function
- ⚫ Built-in DMA data transfer

## 2.27 External Memory Controller (EMC)

The module supports SRAM, NOR FLASH and I80 interface functions. The EMC is responsible for controlling the transfer of information between the internal local bus and the external memory module (synchronous or asynchronous). Additionally, this module can also be used as a TFT-LCD controller to support TFT-LCD with 8080 interface.

Main features:

- ⚫ Off-chip SRAM and NOR Flash extensions
- ⚫ 8080 TFT-LCD control
- ⚫ Write protection
- ⚫ Configurable 8-bit/16-bit external interface
- ⚫ Configurable waiting time for read and write operations

## 2.28 Ethernet Media Access Controller (EMAC)

The EMAC can receive and transmit Ethernet data, complying with the IEEE 802.3-2002 standard.

Main features:

- ⚫ Supporting external PHY interface for data transfer rates of 10M/100M/1000M bit/s
- ⚫ Supporting MII, RMII, and RGMII interfaces
- ⚫ Full-duplex and half-duplex operation modes
- ⚫ Configuring and managing PHY devices using MDIO interface
- ⚫ Supports Ethernet timestamping (IEEE 1588-2002), providing a 64-bit timestamp for each frame in the transmit or receive state
- ⚫ Preamble and start -of-frame delimiter (SFD) being inserted in the transmit path and removed in the receive path

- ⚫ Validity detection of frame length supported for discarding ultra-long and ultra-short frames
- ⚫ CRC check on incoming frames for discarding frames with errors
- ⚫ CRC check on outgoing frames
- ⚫ Short frame padding
- ⚫ Statistical counting of received and transmitted frames
- ⚫ Filtering of broadcast, multicast and unicast frames
- ⚫ Configurable rate-limiting processing for control messages, IP messages, and broadcast or multicast messages
- ⚫ Packet filtering
- ⚫ Enqueuing interrupt and timeout interrupt
- ⚫ Receive and transmit packets buffering
- ⚫ Supporting energy-efficient Ethernet (EEE)
- ⚫ Two independent 2K-byte FIFOs for transmission and reception respectively

## 2.29 Random Number Generator (RNG)

The RNG is capable of delivering true random numbers. RNG is capable of delivering true random numbers from random seeds.

## 2.30 Advanced Encryption and Decryption Algorithm

## Accelerator (AES)

The AES module encrypts or decrypts data using AES-128 or AES-256 algorithm defined in Federal information processing standards (FIPS) publication 197.

## Main features:

- ⚫ Cipher key lengths of 128 or 256 bits
- ⚫ Supporting multiple chaining modes: CBC, ECB, ETR, CCM, CMAC and GCM
- ⚫ Supporting encryption and decryption
- ⚫ All data is in big-endian order according to AES regulations.
- ⚫ Separate interfaces for key and message: low-capacity interface for key, and FIFO interacting with the interface for data input and output
- ⚫ Using DMA for data input and output
- ⚫ Instant key expansion available, no additional storage space required
- ⚫ For a message, only packet-based encryption and decryption are supported, while message switching is not supported.
- ⚫ Supporting three-key mode

## 2.31 Secure Hash Algorithm Accelerator (SHA)

The SHA module can implement the SHA-256 algorithm defined in FIPS publication 180-4.

## Main features:

- ⚫ 256-bit ICV length
- ⚫ Information in external storage shall be in little-endian order with double words aligned
- ⚫ Using a 32 x 32-bit input data FIFO
- ⚫ Using DMA for data input

## 2.32 Universal Serial Bus Full-speed Device Interface (USB)

The USB device controller is a device interface compatible with the USB 2.0 full-speed protocol. It is used in conjunction with the USB PHY to support communication between the chip and the USB HOST.

## Main features:

- ⚫ Compatible with USB1.1 and USB2.0 full-speed protocols
- ⚫ 4 general-purpose bidirectional transfer endpoints (EP1, EP2, EP3, EP4)
- ⚫ Endpoints with a maximum packet length of 64 bytes, and supporting both memory and FIFO accesses
- ⚫ FIFO mode supporting 32-bit access
- ⚫ Memory access mode: 8-bit, 16-bit, 32-bit
- ⚫ Suspend, resume and remote wake-up functions
- ⚫ Hardware toggle comparison and software control functions
- ⚫ Interrupt generation for data transfer on each endpoint
- ⚫ Interrupt enabled for bus reset, suspend and resume
- ⚫ Optional CRC error reply with NAK

- ⚫ Automatic reply with NAK for data packets exceeding the maximum packet length (64 bytes)
- ⚫ USB device reply with NAK for the next IN operation if the host does not reply with ACK for the IN operation
- ⚫ Supporting detection of lost EOP in token packets and data packets, and optional automatic NAK response for lost EOP

## 2.33 Analog-to-digital Converter (ADC)

The device embeds two 12-bit SAR ADCs with the sampling rate of 5.25 Msps, supporting single-ended and differential inputs, and capable of measuring 16 external channels and 1 internal channel.

Main features:

- ⚫ 12-bit successive approximation ADC
- ⚫ ADC supply: 1.8-3.6 V; ADC input range: VREF- ≤ VIN ≤ VREF+
- ⚫ Optional VREF reference: VDDA, internal reference voltage VREF of 1.5/2.0/2.5/3 V, or external input VREFP
- ⚫ The two ADCs can be used in conjunction with the internal operational amplifier (OPA) to amplify the signal before sampling or as buffers.
- ⚫ Trigger mode: triggered by software configuration register, or internal timer event (rising edge, falling edge or both edges), or GPIOA interrupt
- ⚫ Conversion modes: single-shot mode, continuous mode, discontinuous mode, dual-ADC cooperative mode
- ⚫ Regular and injection sequences: A regular group is composed of up to 16 channel

conversions, and an injected group is composed of up to 4 channel conversions. Both groups consist of a sequence of conversions that can be done on any channel and in any order. The injection sequence has higher priority over the regular sequence.

- ⚫ It is able to continuously handle multiple times (2, 4, 8, 16, 32, 64 or 128 times) sampling conversions on one or some channels and calculate the average.
- ⚫ It is provided with an analog watchdog for monitoring the conversion result.
- ⚫ Each channel has an independent data register, which can be uniformly set to clear data automatically after reading.
- ⚫ Each of the ADCs is provided with a 32-level deep and 16-bit wide RX FIFO for storing the conversion results of the regular and injection conversions.
- ⚫ DMA mode supported

## 2.34 Digital-to-analog Converter (DAC)

Two independent DAC modules can be used to convert 12-bit digital signals into analog voltage signal outputs.

Main features:

- ⚫ 8-bit or 12-bit digital input
- ⚫ Simultaneous update of conversion data for two converters
- ⚫ Generation of triangular waves and noise waves
- ⚫ DMA operation
- ⚫ External trigger to update conversion data

## 2.35 Operational Amplifier (OPA)

Main features:

- ⚫ Supporting OPA function
- ⚫ Supporting single-ended PGA (programmable gain amplifier) function with internal feedback resistors in 1/2/4/8x gain settings, and supporting PGA function with external feedback resistors in 1/2/4/8/16/32/64x gain settings
- ⚫ Can be used as an analog comparator
- ⚫ Can be used as a buffer to cooperate with ADC

## 2.36 Analog Comparator (ACMP)

The ACMP module is used to compare the magnitudes of two input analog voltages and output a high or low level based on the comparison result. When the voltage at the "INP" input pin is higher than that at the "INM" input pin, the comparator outputs a high level; when the voltage at the "INP" input pin is lower than that at the "INM" input pin, the comparator outputs a low level.

Main features:

- ⚫ The analog comparator output can generate an interrupt.

## 2.37 Temperature Sensor (TS)

The temperature sensor (TS) generates a voltage that varies linearly with temperature. It is internally connected to the ADC input channel which is used to convert the sensor output voltage into a digital value.

## 2.38 Security System

## 2.38.1 UID

Each chip is shipped with a 16-byte unique device identifier, including wafer lot information, chip coordinate information, etc.

## 2.38.2 CRC16/32 Hardware Cyclic Redundancy Check Code

The CRC controller can perform cyclic redundancy calculations using various polynomials.

Main features:

- ⚫ Supporting the following polynomials:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- ⚫ Input data types: byte, half-word, word
- ⚫ The input data can be reversed by bit, half-word, byte, initial value and result value.

## 2.39 Debugging and Programming System

The debugging and programming system features are as follows:

## ⚫ Embedded debugging system

The embedded debugging solution provides a full-featured real-time debugger with standard and mature debugging development software such as Keil/IAR, supporting 4 hardware breakpoints and multiple soft breakpoints.

## ⚫ Online programming mode

Online programming is supported, and several milliseconds after reset it is in ISP mode, followed by user mode.

## ⚫ High security

The encrypted embedded debugging solution provides a full-featured real-time debugger.

## 3 Pin Definition and Description

## 3.1 Pin Definition

The chip comes in a variety of packages. The pin functions are configured by the IO control register, and all pins except the power pin and the RESETN pin are configured with alternate functions. After system reset, the pin functions will be set to their default values.

Note: The final package may have minor differences in some pins.

Figure 3-1: LQFP100 Pinout Diagram

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000004_4e4c07a8348ccdd2568c9021db74c14ffaceca38da8b957406603c6b59b9b1da.png)

Figure 3-2: LQFP64 Pinout Diagram (UM3242F-RET6)

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000005_cfc483d2b68f2a3c6e4b62f81d4b7089e90b0e55c0e27397dead223b5e599e47.png)

Figure 3-3: LQFP64 Pinout Diagram (UM3241F-RCT6)

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000006_887ad3b26d2c4c41d1d12be1a0eaeb6451d62dc3def32b2e86acc15295f20d57.png)

## 3.2 Pin Description

Table 3-1: Abbreviation Definition

| Name               | Abbreviation                                                                                                                           | Definition                                                                                                                             |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Pin Name           | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name. | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name. |
| Type               | S                                                                                                                                      | Power supply pin                                                                                                                       |
| Type               | I                                                                                                                                      | Input-only pin                                                                                                                         |
| Type               | I/O                                                                                                                                    | Input/output pin                                                                                                                       |
| I/O structure      | FT                                                                                                                                     | 5 V tolerant I/O with fail-safe support                                                                                                |
| I/O structure      | TTa                                                                                                                                    | 3.3 V tolerant I/O with fail-safe support, directly connected to ADC, etc.                                                             |
| I/O structure      | B                                                                                                                                      | Dedicated BOOT0 pin                                                                                                                    |
| I/O structure      | RST                                                                                                                                    | Input reset pin with weak pull-up resistor                                                                                             |
| Alternate function | Function selected through GPIOx_AFR register                                                                                           | Function selected through GPIOx_AFR register                                                                                           |
| Optional function  | Function directly selected/enabled through peripheral registers                                                                        | Function directly selected/enabled through peripheral registers                                                                        |
| Note               | Unless otherwise specified in notes, all IOs are set to floating input (analog function, high-impedance state) during and after reset. | Unless otherwise specified in notes, all IOs are set to floating input (analog function, high-impedance state) during and after reset. |

Table 3-2: Pin Definition

| Pin No.        | Pin No.   |                        | Type   | I/O Structure   |                   | Optional Alternate Function                               | Optional Alternate Function   | Note                                                                                                       |
|----------------|-----------|------------------------|--------|-----------------|-------------------|-----------------------------------------------------------|-------------------------------|------------------------------------------------------------------------------------------------------------|
| LQFP100        | LQFP64    | Pin Name (After Reset) | Type   | I/O Structure   | Fail-safe Support | Alternate function                                        | Optional function             | Note                                                                                                       |
| 1              | -         | PE2                    | I/O    | FT              | Yes               | TRACECK/ ETH_TXD3/ EMC_A10                                | -                             | -                                                                                                          |
| 2              | -         | PE3                    | I/O    | FT              | Yes               | TRACED0/ TIM8_CH3/ SPI3_SCK/ EMC_A11                      | -                             | -                                                                                                          |
| 3              | -         | PE4                    | I/O    | FT              | Yes               | TRACED1/ LPTIM1_OUT/ TIM8_CH4/ SPI3_NSS/ EMC_A12/ DCMI_D4 | -                             | -                                                                                                          |
| 4              | -         | PE5                    | I/O    | FT              | Yes               | TRACED2/ TIM8_CH1/ SPI3_MISO/ EMC_A13/ DCMI_D6            | -                             | -                                                                                                          |
| 5              | -         | PE6                    | I/O    | FT              | Yes               | TRACED3/ TIM8_CH2/ SPI3_MOSI/ EMC_A14/ DCMI_D7            | -                             | -                                                                                                          |
| 6              | 1         | VBAT                   | S      | -               | -                 | -                                                         | -                             | When this pin is not used, connect an external capacitor to ground.                                        |
| 7              | 2         | PC13- TAMPER-RTC       | I/O    | TTa             | Yes               | -                                                         | TAMPER- RTC/ WKUP             | It only supports the tamper function and GPIO function. When RESETN=0, this pin has an internal pull-down. |
| 8              | 3         | PC14-XTL_IN            | I/O    | TTa             | Yes               | -                                                         | XTL_IN                        | -                                                                                                          |
| 9              | 4         | PC15-XTL_OUT           | I/O    | TTa             | Yes               | -                                                         | XTL_OUT                       | -                                                                                                          |
| 10/ 27/ 74/ 99 | 18/ 63    | VSS                    | S -    |                 | - -               |                                                           | -                             | -                                                                                                          |

| Pin No. - LQFP100       | Pin No. - LQFP64   | Pin Name (After Reset)   | Type   | I/O Structure   | Fail-safe Support   | Optional Alternate Function - Alternate function                         | Optional Alternate Function - Optional function   | Note                        |
|-------------------------|--------------------|--------------------------|--------|-----------------|---------------------|--------------------------------------------------------------------------|---------------------------------------------------|-----------------------------|
| 11/ 19/ 28/ 50/ 75/ 100 | 19/ 32/ 48/ 64     | VDDH                     | S      | -               | -                   | -                                                                        | -                                                 | -                           |
| 12                      | 5                  | PH0-XTH_IN               | I/O    | TTa             | -                   | -                                                                        | XTH_IN                                            | -                           |
| 13                      | 6                  | PH1-XTH_OUT              | I/O    | TTa             | -                   | -                                                                        | XTH_OUT                                           | -                           |
| 14                      | 7                  | RESETN                   | I      | RST             | -                   | -                                                                        | -                                                 | Default to pull-up          |
| 15                      | 8                  | PC0                      | I/O    | TTa             | Yes                 | LPTIM0_IN/ TIM4_CH1/ USART6_CTS/ EMC_A4                                  | ADC_IN10/ ACMP2_INM                               | -                           |
| 16                      | 9                  | PC1                      | I/O    | TTa             | Yes                 | LPTIM0_OUT/ TIM4_CH2/ USART6_RTS/ ETH_MDC/ EMC_A5/ EVENTOUT              | ADC_IN11/ ACMP2_INP                               | -                           |
| 17                      | 10                 | PC2                      | I/O    | TTa             | Yes                 | LPUART_RX/ TIM4_CH3/ SPI1_MISO/ I2S0_EXTSD/ USART6_TX/ ETH_TXD2/ EMC_A6  | ADC_IN12                                          | -                           |
| 18                      | 11                 | PC3                      | I/O    | TTa             | Yes                 | LPTIM0_TRIG/ TIM4_CH4/ SPI1_MOSI/ I2S0_SD/ USART6_RX/ ETH_TX_CLK/ EMC_A7 | ADC_IN13                                          | -                           |
| 20                      | -                  | VSSA/ VERFN (VREF-)      | S      | -               | -                   | -                                                                        | -                                                 | VREF- is the same as VREFN. |
| 21                      | 12                 | VREFP (VREF+)            | S      | -               | -                   | -                                                                        | -                                                 | VREF+ is the same as VREFP. |

|   Pin No. - LQFP100 |   Pin No. - LQFP64 | Pin Name (After Reset)                                 | Type   | I/O Structure   | Fail-safe Support   | Optional Alternate Function - Alternate function                                       | Optional Alternate Function - Optional function   | Note                                                     |
|---------------------|--------------------|--------------------------------------------------------|--------|-----------------|---------------------|----------------------------------------------------------------------------------------|---------------------------------------------------|----------------------------------------------------------|
|                     |                 12 | VSSA/ VERFN (VREF-) (Only applicable to UM3241F- RCT6) | S      | -               | -                   | -                                                                                      | -                                                 | VREF- is the same as VREFN.                              |
|                  22 |                 13 | VDDA                                                   | S      | -               | -                   | -                                                                                      | -                                                 | -                                                        |
|                  23 |                 14 | PA0                                                    | I/O    | TTa             | Yes                 | TIM1_CH1_ETR/ TIM4_CH1/ TIM7_ETR/ UART1_CTS/ UART3_TX/ USART6_CTS/ ETH_CRS             | ADC_IN0/ OPA0_VINP                                | -                                                        |
|                  24 |                 15 | PA1                                                    | I/O    | TTa             | Yes                 | TIM1_CH2/ TIM4_CH2/ UART1_RTS/ UART3_RX/ USART6_RTS/ ETH_RX_CLK/ ETH_REF_50M/ EVENTOUT | ADC_IN1/ OPA0_VINM                                | -                                                        |
|                  25 |                 16 | PA2                                                    | I/O    | TTa             | Yes                 | TIM1_CH3/ TIM4_CH3/ TIM8_CH1/ UART1_TX/ UART3_CTS/ USART6_TX/ QSPI_CSN/ ETH_MDIO       | ADC_IN2                                           | -                                                        |
|                  26 |                 17 | PA3                                                    | I/O    | TTa             | Yes                 | TIM1_CH4/ TIM4_CH4/ TIM8_CH2/ UART1_RX/ UART3_RTS/ USART6_RX/ ETH_COL                  | ADC_IN3/ OPA0_VOUT                                | -                                                        |
|                  29 |                 20 | PA4                                                    | I/O    | TTa             | No                  | LPUART_TX/ TIM0_CH3/ SPI0_NSS/ SPI2_NSS/ I2S1_WS/ USART6_CK/ DCMI_HSYNC                | DAC0_OUT                                          | Note 2; cannot be used as an external ADC input channel. |
|                  30 |                 21 | PA5                                                    | I/O    | TTa             | Yes                 | TIM1_CH1_ETR/ TIM0_CH4/ TIM7_CH1N/ SPI0_SCK/ TIM12_CH2                                 | DAC1_OUT                                          | Note 2; cannot be used as an external ADC input channel. |
|                  31 |                 22 | PA6                                                    | I/O    | TTa             | Yes                 | TIM0_BKIN/ TIM2_CH1/ TIM7_BKIN/ SPI0_MISO/ TIM12_CH1/ DCMI_PIXCLK                      | ADC_IN6/ OPA1_VINP                                | -                                                        |
|                  32 |                 23 | PA7                                                    | I/O    | TTa             | Yes                 | TIM0_CH1N/ TIM2_CH2/ TIM7_CH1N/ SPI0_MOSI/ TIM13_CH1/ ETH_RX_DV/ EVENTOUT              | ADC_IN7/ OPA1_VINM                                | -                                                        |

| Pin No.   | Pin No.   | Pin Name      | Type   | I/O Structure   | Fail-safe   | Optional Alternate Function                                                             | Optional Alternate Function   | Note                                                         |
|-----------|-----------|---------------|--------|-----------------|-------------|-----------------------------------------------------------------------------------------|-------------------------------|--------------------------------------------------------------|
| LQFP100   | LQFP64    | (After Reset) | Type   | I/O Structure   | Support     | Alternate function                                                                      | Optional function             | Note                                                         |
| 33        | 24        | PC4           | I/O    | TTa             | Yes         | CLK1HZ/ TIM9_CH1/ USART6_CK/ ETH_RXD0/ EMC_A8                                           | ADC_IN14/ ACMP1_INM           | -                                                            |
| 34        | 25        | PC5           | I/O    | TTa             | Yes         | RTC_VLD_ON/ TIM9_CH2/ USART7_CTS/ ETH_RXD1/ EMC_A9                                      | ADC_IN15/ ACMP1_INP           | -                                                            |
| 35        | 26        | PB0           | I/O    | TTa             | Yes         | TIM0_CH2N/ TIM2_CH3/ TIM7_CH2N/ TIM12_CH3/ ETH_RXD2                                     | ADC_IN8/ OPA1_VOUT            | -                                                            |
| 36        | 27        | PB1           | I/O    | TTa             | Yes         | TIM0_CH3N/ TIM2_CH4/ TIM7_CH3N/ TIM12_CH4/ ETH_RXD3/ EVENTOUT                           | ADC_IN9/ ACMP0_INM            | -                                                            |
| 37        | 28        | PB2           | I/O    | TTa             | Yes         | TIM9_CH3/ TIM12_CH1                                                                     | ACMP0_INP                     | BOOT1 as an input connected to pull-down resistor by default |
| 38        | -         | PE7           | I/O    | FT              | Yes         | TIM0_ETR/ TIM13_CH2/ EMC_D4/ EVENTOUT                                                   | -                             | -                                                            |
| 39        | -         | PE8           | I/O    | FT              | Yes         | TIM0_CH1N/ TIM13_CH3/ EMC_D5                                                            | -                             | -                                                            |
| 40        | -         | PE9           | I/O    | FT              | Yes         | TIM0_CH1/ EMC_D6                                                                        | -                             | -                                                            |
| 41        | -         | PE10          | I/O    | FT              | Yes         | TIM0_CH2N/ TIM13_CH4/ QSPI_SCK/ EMC_D7                                                  | -                             | -                                                            |
| 42        | -         | PE11          | I/O    | FT              | Yes         | TIM0_CH2/ EMC_D8/ QSPI_CSN                                                              | -                             | -                                                            |
| 43        | -         | PE12          | I/O    | FT              | Yes         | TIM0_CH3N/ TIM13_CH1/ QSPI_DIO0/ EMC_D9/ EVENTOUT                                       | -                             | -                                                            |
| 44        | -         | PE13          | I/O    | FT              | -           | TIM0_CH3/ QSPI_DIO1/ EMC_D10                                                            | -                             | -                                                            |
| 45        | -         | PE14          | I/O    | FT              | -           | TIM0_CH4/ QSPI_DIO2/ EMC_D11                                                            | -                             | -                                                            |
| 46        | -         | PE15          | I/O    | FT              | Yes         | TIM0_BKIN/ QSPI_DIO3/ EMC_D12                                                           | -                             | -                                                            |
| 47        | 29        | PB10          | I/O    | FT              | Yes         | TIM1_CH3/ LPUART_RX/ I2C1_SCL/ SPI1_SCK/ I2S0_CK/ UART2_TX/ QSPI_SCK/ ETH_RX_ER/ EMC_A0 | -                             | -                                                            |

| Pin No. - LQFP100   | Pin No. - LQFP64   | Pin Name - (After Reset)   | Type   | I/O - Structure   | Fail-safe Support   | Optional Alternate Function - Alternate function                                                  | Optional Alternate Function - Optional function   | Note   |
|---------------------|--------------------|----------------------------|--------|-------------------|---------------------|---------------------------------------------------------------------------------------------------|---------------------------------------------------|--------|
| 48                  | 30                 | PB11                       | I/O    | FT                | Yes                 | TIM1_CH4/ LPUART_TX/ I2C1_SDA/ UART2_RX/ ETH_TX_EN/ EMC_A1                                        | -                                                 | -      |
| 49/ 73              | 31/ 47             | Vcap                       | S      | -                 | -                   | -                                                                                                 | -                                                 | -      |
| 51                  | 33                 | PB12                       | I/O    | FT                | Yes                 | TIM0_BKIN/ I2C1_SDA/ SPI1_NSS/ I2S0_WS/ UART5_CTS/ CAN1_RX/ TIM11_CH3/ ETH_TXD0/ EMC_A2/ EVENTOUT | -                                                 | -      |
| 52                  | 34                 | PB13                       | I/O    | FT                | Yes                 | TIM0_CH1N/ SPI1_SCK/ I2S0_CK/ UART2_CTS/ UART5_RTS/ CAN1_TX/ TIM11_CH4/ ETH_TXD1/ EMC_A3          | -                                                 | -      |
| 53                  | 35                 | PB14                       | I/O    | FT                | Yes                 | TIM0_CH2N/ TIM7_CH2N/ I2C1_SCL/ SPI1_MISO/ I2S0_EXTSD/ UART2_RTS/ TIM11_CH1                       | -                                                 | -      |
| 54                  | 36                 | PB15                       | I/O    | FT                | Yes                 | TIM0_CH3N/ TIM7_CH3N/ I2C1_SDA/ SPI1_MOSI/ I2S0_SD/ TIM11_CH2                                     | -                                                 | -      |
| 55                  | -                  | PD8                        | I/O    | FT                | Yes                 | UART2_TX/ TIM12_CH2/ EMC_D13                                                                      | -                                                 | -      |
| 56                  | -                  | PD9                        | I/O    | FT                | Yes                 | UART2_RX/ TIM12_CH3/ EMC_D14                                                                      | -                                                 | -      |
| 57                  | -                  | PD10                       | I/O    | FT                | Yes                 | LPTIM1_IN/ TIM12_CH4/ EMC_D15                                                                     | -                                                 | -      |
| 58                  | -                  | PD11                       | I/O    | FT                | Yes                 | LPTM1_TRIG/ UART2_CTS/ EMC_A16                                                                    | -                                                 | -      |
| 59                  | -                  | PD12                       | I/O    | FT                | Yes                 | TIM3_CH1/ UART2_RTS/ EMC_A17/ EVENTOUT                                                            | -                                                 | -      |
| 60                  | -                  | PD13                       | I/O    | FT                | Yes                 | TIM3_CH2/ EMC_A18                                                                                 | -                                                 | -      |
| 61                  | -                  | PD14                       | I/O    | FT                | Yes                 | TIM3_CH3/ EMC_D0                                                                                  | -                                                 | -      |
| 62                  | -                  | PD15                       | I/O    | FT                | Yes                 | TIM3_CH4/ EMC_D1                                                                                  | -                                                 | -      |
| 63                  | 37                 | PC6                        | I/O    | FT                | Yes                 | TIM2_CH1/ TIM7_CH1/ I2S0_MCLK/ UART5_TX/ USART7_TX/ SDIO_D6/ DCMI_D0                              | -                                                 | -      |

| Pin No.   | Pin No.   | Pin Name (After   | Type   | I/O Structure   |                   | Optional Alternate Function                                                    | Optional Alternate Function   | Note                                            |
|-----------|-----------|-------------------|--------|-----------------|-------------------|--------------------------------------------------------------------------------|-------------------------------|-------------------------------------------------|
| LQFP100   | LQFP64    | Reset)            | Type   | I/O Structure   | Fail-safe Support | Alternate function                                                             | Optional function             | Note                                            |
| 64        | 38        | PC7               | I/O    | FT              | Yes               | TIM2_CH2/ TIM7_CH2/ I2S1_MCLK/ UART5_RX/ USART7_RX/ SDIO_D7/ DCMI_D1/ EVENTOUT | -                             | -                                               |
| 65        | 39        | PC8               | I/O    | FT              | Yes               | TIM2_CH3/ TIM7_CH3/ USART7_CK/ SDIO_D0/ DCMI_D2                                | -                             | -                                               |
| 66        | 40        | PC9               | I/O    | FT              | Yes               | MCO1/ TIM2_CH4/ TIM7_CH4/ I2C2_SDA/ USART7_RTS/ SDIO_D1/ DCMI_D3               | -                             | -                                               |
| 67        | 41        | PA8               | I/O    | FT              | Yes               | MCO0/ TIM0_CH1/ I2C2_SCL                                                       | -                             | -                                               |
| 68        | 42        | PA9               | I/O    | FT              | Yes               | TIM0_CH2/ I2C2_SDA/ UART0_TX/ DCMI_D0                                          | -                             | -                                               |
| 69        | 43        | PA10              | I/O    | FT              | Yes               | TIM0_CH3/ UART0_RX/ DCMI_D1                                                    | -                             | -                                               |
| 70        | 44        | PA11              | I/O    | TTa             | -                 | TIM0_CH4/ UART0_CTS/ CAN0_RX                                                   | USB_DM                        | -                                               |
| 71        | 45        | PA12              | I/O    | TTa             | -                 | TIM0_ETR/ UART0_RTS/ CAN0_TX/ EVENTOUT                                         | USB_DP                        | -                                               |
| 72        | 46        | PA13              | I/O    | FT              | Yes               | SWDIO-JTMS                                                                     | -                             | Default SWDIO with an internal pull-up resistor |
| 76        | 49        | PA14              | I/O    | FT              | Yes               | SWCLK-JTCK                                                                     | -                             | Default SWCLK with an internal pull-up resistor |
| 77        | 50        | PA15              | I/O    | FT              | Yes               | JTDI/ TIM1_CH1_ETR/ TIM9_CH2/ SPI0_NSS/ SPI2_NSS/ I2S1_WS                      | -                             | Default JTDI with an internal pull- up resistor |
| 78        | 51        | PC10              | I/O    | FT              | Yes               | TIM9_CH4/ I2S1_CK/ SPI2_SCK/ UART2_TX/ UART3_TX/ SDIO_D2/ DCMI_D8              | -                             | -                                               |
| 79        | 52        | PC11              | I/O    | FT              | Yes               | TIM9_CH3/ I2S1_EXTSD/ SPI2_MISO/ UART2_RX/ UART3_RX/ SDIO_D3/ DCMI_D4          | -                             | -                                               |
| 80        | 53        | PC12              | I/O    | FT              | Yes               | I2C2_SCL/ I2S1_SD/ SPI2_MOSI/ UART4_TX/ SDIO_CK/ DCMI_D9/ EVENTOUT             | -                             | -                                               |
| 81        | -         | PD0               | I/O    | FT              | Yes               | CAN0_RX/ EMC_D2/ DCMI_D12                                                      | -                             | -                                               |

|   Pin No. - LQFP100 | Pin No. - LQFP64   | Pin Name (After Reset)   | Type   | I/O - Structure   | Fail-safe Support   | Optional Alternate Function - Alternate function                                         | Optional Alternate Function - Optional function   | Note                                                    |
|---------------------|--------------------|--------------------------|--------|-------------------|---------------------|------------------------------------------------------------------------------------------|---------------------------------------------------|---------------------------------------------------------|
|                  82 | -                  | PD1                      | I/O    | FT                | Yes                 | CAN0_TX/ EMC_D3/ DCMI_D13/ EVENTOUT                                                      | -                                                 | -                                                       |
|                  83 | 54                 | PD2                      | I/O    | FT                | Yes                 | TIM2_ETR/ TIM10_CH2/ I2C2_SDA/ UART4_RX/ ETH_CLK125M_IN/ SDIO_CMD/ DCMI_D11              | -                                                 | -                                                       |
|                  84 | -                  | PD3                      | I/O    | FT                | Yes                 | TIM10_CH3/ UART1_CTS/ QSPI_CSN/ EMC_A15                                                  | -                                                 | -                                                       |
|                  85 | -                  | PD4                      | I/O    | FT                | Yes                 | TIM10_CH4/ UART1_RTS/ QSPI_DIO0/ EMC_OEN                                                 | -                                                 | -                                                       |
|                  86 | -                  | PD5                      | I/O    | FT                | Yes                 | TIM10_CH1/ UART1_TX/ QSPI_DIO1/ EMC_WEN                                                  | -                                                 | -                                                       |
|                  87 | -                  | PD6                      | I/O    | FT                | Yes                 | TIM10_CH3/ UART1_RX/ QSPI_DIO2/ ETH_TX_ER/ EMC_RS                                        | -                                                 | -                                                       |
|                  88 | -                  | PD7                      | I/O    | FT                | Yes                 | TIM12_CH1/ QSPI_DIO3/ EMC_CS_N0/ EVENTOUT                                                | -                                                 | -                                                       |
|                  89 | 55                 | PB3                      | I/O    | FT                | Yes                 | JTDO-TRACESWO/ TIM1_CH2/ SPI0_SCK/ SPI2_SCK/ I2S1_CK/ USART7_CK/ TIM12_CH2               | -                                                 | Default JTDO, input floating                            |
|                  90 | 56                 | PB4                      | I/O    | FT                | Yes                 | NJRST/ TIM2_CH1/ SPI0_MISO/ SPI2_MISO/ I2S1_EXTSD/ USART7_TX/ SDIO_CD                    | -                                                 | Default NJRST, input, with an internal pull-up resistor |
|                  91 | 57                 | PB5                      | I/O    | FT                | Yes                 | TIM2_CH2/ I2C0_SDA/ SPI0_MOSI/ SPI2_MOSI/ I2S1_SD/ USART7_RX/ CAN1_RX/ SDIO_WP/ DCMI_D10 | -                                                 | -                                                       |
|                  92 | 58                 | PB6                      | I/O    | FT                | Yes                 | TIM3_CH1/ I2C0_SCL/ UART0_TX/ USART7_CTS/ CAN1_TX/ SDIO_RSTN/ DCMI_D5                    | -                                                 | -                                                       |
|                  93 | 59                 | PB7                      | I/O    | FT                | Yes                 | TIM3_CH2/ I2C0_SDA/ UART0_RX/ USART7_RTS/ DCMI_VSYNC/ EVENTOUT                           | -                                                 | -                                                       |
|                  94 | 60                 | BOOT0                    | I      | B                 | Yes                 | -                                                                                        | -                                                 | An external pull-up or pull-down resistor is required.  |
|                  95 | 61                 | PB8                      | I/O    | FT                | Yes                 | TIM3_CH3/ TIM9_CH1/ I2C0_SCL/ CAN0_RX/ ETH_TXD3/ SDIO_D4/ DCMI_D6                        | -                                                 | -                                                       |

|   Pin No. - LQFP100 | LQFP64   | Pin Name (After - Reset)   | Type   | I/O - Structure   | Fail-safe Support   | Optional Alternate Function - Alternate function                            | Optional Alternate Function - Optional function   | Note   |
|---------------------|----------|----------------------------|--------|-------------------|---------------------|-----------------------------------------------------------------------------|---------------------------------------------------|--------|
|                  96 | 62       | PB9                        | I/O    | FT                | Yes                 | TIM3_CH4/ TIM10_CH1/ I2C0_SDA/ SPI1_NSS/ I2S0_WS/ CAN0_TX/ SDIO_D5/ DCMI_D7 | -                                                 | -      |
|                  97 | -        | PE0                        | I/O    | FT                | Yes                 | TIM3_ETR/ EMC_DQM0/ DCMI_D2                                                 | -                                                 | -      |
|                  98 | -        | PE1                        | I/O    | FT                | Yes                 | EMC_DQM1/ DCMI_D3/ EVENTOUT                                                 | -                                                 | -      |

## Notes:

1. PC13, PC14, and PC15 are powered by a power switch. Due to the limited sink current capability of the switch (3 mA), the following limitations apply when using GPIO PC13 to PC15 in output mode:
2. ⚫ The speed must not exceed 2 MHz, and the maximum load is 30 pF.
3. ⚫ These IOs shall not be used as current sources (e.g., for driving LEDs).
2. When PA4 and PA5 are used as GPIOs, it is not recommended to enable the pull-up resistor function. When they are used as ADC input channels for sampling, it is necessary to ensure that the analog signal being sampled is strong, otherwise, it is not recommended to use them as ADC input channels.

## 3.3 Alternate Function

Table 3-3: Pin Alternate Function of Port A

| AF0 - Port SYS   | AF1 - TIM0/1/ LPUART   | AF2 - TIM0/2/4   | AF3 - TIM7/8/9   | AF4 - I2C2   | AF5 - SPI0   | AF6 - SPI2   | AF7 - UART0/1/ I2S1   | AF8 - UART3 /I2S1   | AF9 - CAN0/USART6 /TIM12/13   | AF10 - QSPI   | AF11 - ETH               | AF12 - -   | AF13 - DCMI   | AF14 AF15 - -   | AF14 AF15 - EVENTOUT   |
|------------------|------------------------|------------------|------------------|--------------|--------------|--------------|-----------------------|---------------------|-------------------------------|---------------|--------------------------|------------|---------------|-----------------|------------------------|
| PA0 -            | TIM1_CH1_ETR           | TIM4_CH1         | TIM7_ETR         | -            | -            | -            | UART1_CTS             | UART3_TX            | USART6_CTS                    | -             | ETH_CRS                  | -          | -             | -               | -                      |
| PA1 -            | TIM1_CH2               | TIM4_CH2         | -                | -            | -            | -            | UART1_RTS             | UART3_RX            | USART6_RTS                    | -             | ETH_RX_CLK (ETH_REF_50M) | -          | -             | -               | EVENTOUT               |
| PA2 -            | TIM1_CH3               | TIM4_CH3         | TIM8_CH1         | -            | -            | -            | UART1_TX              | UART3_CTS           | USART6_TX                     | QSPI_CSN      | ETH_MDIO                 | -          | -             | -               | -                      |
| PA3 -            | TIM1_CH4               | TIM4_CH4         | TIM8_CH2         | -            | -            | -            | UART1_RX              | UART3_RTS           | USART6_RX                     | -             | ETH_COL                  | -          | -             | -               | -                      |
| PA4 -            | LPUART_TX              | TIM0_CH3         | -                | -            | SPI0_NSS     | SPI2_NSS     | -                     | I2S1_WS             | USART6_CK                     | -             | -                        | -          | DCMI_HSYNC    | -               | -                      |
| PA5 -            | TIM1_CH1_ETR           | TIM0_CH4         | TIM7_CH1N        | -            | SPI0_SCK     | -            | -                     | -                   | TIM12_CH2                     | -             | -                        | -          | -             | -               | -                      |
| PA6 -            | TIM0_BKIN              | TIM2_CH1         | TIM7_BKIN        | -            | SPI0_MISO    | - -          |                       | -                   | TIM12_CH1                     | -             | -                        | -          | DCMI_PIXCK    | -               | -                      |
| PA7 -            | TIM0_CH1N              | TIM2_CH2         | TIM7_CH1N        | -            | SPI0_MOSI    | - -          |                       | -                   | TIM13_CH1                     | -             | ETH_RX_DV                | -          | -             | -               | EVENTOUT               |
| Port A PA8       | MCO0 TIM0_CH1          | -                | -                | I2C2_SCL     | -            | -            | -                     | -                   | -                             | -             | -                        | -          | -             | -               | -                      |
| PA9 -            | TIM0_CH2               | -                | -                | I2C2_SDA     | -            | -            | UART0_TX              | -                   | -                             | -             | -                        | -          | DCMI_D0       | -               | -                      |
| PA10 -           | TIM0_CH3               | -                | -                | -            | -            | -            | UART0_RX              | -                   | -                             | -             | -                        | -          | DCMI_D1       | -               | -                      |
| PA11 -           | TIM0_CH4               | -                | -                | -            | -            | -            | UART0_CTS             | -                   | CAN0_RX                       | -             | -                        | -          | -             | -               | -                      |
| PA12 -           | TIM0_ETR               | -                | -                | -            | - -          |              | UART0_RTS             | -                   | CAN0_TX                       | -             | -                        | -          | -             | -               | EVENTOUT               |
| PA13             | JTMS SWDIO -           | -                | -                | - -          | -            | -            |                       | -                   | -                             | -             | -                        | -          | -             | -               | -                      |
| PA14 JTCK        | SWCLK -                | -                | -                | -            | -            | - -          |                       | -                   | -                             | -             | -                        | -          | -             | -               | -                      |
| PA15 JTDI        | TIM1_CH1_ETR           | -                | TIM9_CH2         | -            | SPI0_NSS     | SPI2_NSS     | I2S1_WS               | -                   | -                             | -             | -                        | -          | -             | -               | -                      |

Table 3-4: Pin Alternate Function of Port B

| AF0 - Port SYS     | AF1 - TIM0/1   | AF2 - TIM2/3/ LPUART   | AF3 - TIM7/9/10   | AF4 - I2C0/1   | AF5 - SPI0/SPI1   | AF6 - SPI2/I2S0   | AF7 - UART0//2/ I2S1   | AF8 - UART5 USART7   | AF9 - CAN0/1/ TIM11/12   | AF10 - TIM11/ QSPI   | AF11 - ETH   | AF12 - EMC/ SDIO   | AF13 - DCMI   | AF14 AF15 - -   | AF14 AF15 - EVENTOUT   |
|--------------------|----------------|------------------------|-------------------|----------------|-------------------|-------------------|------------------------|----------------------|--------------------------|----------------------|--------------|--------------------|---------------|-----------------|------------------------|
| PB0 -              | TIM0_CH2N      | TIM2_CH3               | TIM7_CH2N         | -              | -                 | -                 | -                      | -                    | TIM12_CH3 -              |                      | ETH_RXD2     | -                  | -             | -               | -                      |
| PB1 -              | TIM0_CH3N      | TIM2_CH4               | TIM7_CH3N         | -              | -                 | -                 | -                      | -                    | TIM12_CH4 -              |                      | ETH_RXD3     | -                  | -             | -               | EVENTOUT               |
| PB2 -              | -              | -                      | TIM9_CH3          | -              | -                 | -                 | -                      | -                    | TIM12_CH1                | -                    | -            | -                  | -             | -               | -                      |
| PB3 JTDO/ TRACESWO | TIM1_CH2       | -                      | -                 | -              | SPI0_SCK          | SPI2_SCK          | I2S1_CK                | USART7_CK            | TIM12_CH2                | -                    | -            | -                  | -             | -               | -                      |
| PB4 NJTRST         | -              | TIM2_CH1               | -                 | -              | SPI0_MISO         | SPI2_MISO         | I2S1_EXTSD             | USART7_TX            | -                        | -                    | -            | SDIO_CD            | -             | -               | -                      |
| PB5 -              | -              | TIM2_CH2               | -                 | I2C0_SDA       | SPI0_MOSI         | SPI2_MOSI         | I2S1_SD                | USART7_RX            | CAN1_RX                  | -                    | -            | SDIO_WP            | DCMI_D10      | -               | -                      |
| PB6 -              | -              | TIM3_CH1               | -                 | I2C0_SCL       | -                 | -                 | UART0_TX               | USART7_CTS           | CAN1_TX                  | -                    | -            | SDIO_RSTN          | DCMI_D5       | -               | -                      |
| Port B PB7 -       | -              | TIM3_CH2               | -                 | I2C0_SDA       | -                 | -                 | UART0_RX               | USART7_RTS -         |                          | -                    | -            | -                  | DCMI_VSYNC    | -               | EVENTOUT               |
| PB8 -              | -              | TIM3_CH3               | TIM9_CH1          | I2C0_SCL       | -                 | -                 | -                      | -                    | CAN0_RX                  | -                    | ETH_TXD3     | SDIO_D4            | DCMI_D6       | -               | -                      |
| PB9 -              | -              | TIM3_CH4               | TIM10_CH1         | I2C0_SDA       | SPI1_NSS          | I2S0_WS           | -                      | -                    | CAN0_TX                  | -                    | -            | SDIO_D5            | DCMI_D7       | -               | -                      |
| PB10 -             | TIM1_CH3       | LPUART_RX              | -                 | I2C1_SCL       | SPI1_SCK          | I2S0_CK           | UART2_TX               | -                    | -                        | QSPI_SCK             | ETH_RX_ER    | EMC_A0             | -             | -               | -                      |
| PB11 -             | TIM1_CH4       | LPUART_TX              | -                 | I2C1_SDA       | -                 | -                 | UART2_RX               | -                    | -                        | -                    | ETH_TX_EN    | EMC_A1             | -             | -               | -                      |
| PB12 -             | TIM0_BKIN      | -                      | -                 | I2C1_SDA       | SPI1_NSS          | I2S0_WS           | -                      | UART5_CTS            | CAN1_RX                  | TIM11_CH3            | ETH_TXD0     | EMC_A2             | -             | -               | EVENTOUT               |
| PB13 -             | TIM0_CH1N -    |                        | -                 | -              | SPI1_SCK          | I2S0_CK           | UART2_CTS              | UART5_RTS            | CAN1_TX                  | TIM11_CH4            | ETH_TXD1     | EMC_A3             | -             | -               | -                      |
| PB14 -             | TIM0_CH2N      | -                      | TIM7_CH2N         | I2C1_SCL       | SPI1_MISO         | I2S0_EXTSD        | UART2_RTS              | -                    | TIM11_CH1 -              |                      | -            | -                  | -             | -               | -                      |
| PB15 -             | TIM0_CH3N      | -                      | TIM7_CH3N         | I2C1_SDA       | SPI1_MOSI         | I2S0_SD           | -                      | -                    | TIM11_CH2 -              |                      | -            | -                  | -             | -               | -                      |

Table 3-5: Pin Alternate Function of Port C

| Port      | AF0 - SYS   | AF1 - LPUART/ LPTIM0-1   | AF2 - TIM2/4   | AF3 - TIM7/9   | AF4 - I2C2   | AF5 - SPI1/ I2S0/1   | AF6 - SPI2/ I2S0/1   | AF7 - UART2   | AF8 - UART3/4/5   | AF9 - USART6/7   | AF10 - -   | AF11 - ETH   | AF12 - EMC/ SDIO   | AF13 - DCMI     | AF14 - -   | AF15 - EVENTOUT   |
|-----------|-------------|--------------------------|----------------|----------------|--------------|----------------------|----------------------|---------------|-------------------|------------------|------------|--------------|--------------------|-----------------|------------|-------------------|
| PC0       | -           | LPTIM0_IN                | TIM4_CH1       | -              | -            | -                    | -                    | -             | -                 | USART6_CTS       | -          | -            | EMC_A4 -           | EMC_A4 -        | -          | -                 |
| PC1       | -           | LPTIM0_OUT               | TIM4_CH2       | -              | -            | -                    | -                    | -             | -                 | USART6_RTS       | -          | ETH_MDC      | EMC_A5 -           | EMC_A5 -        | -          | EVENTOUT          |
| PC2       | -           | LPUART_RX                | TIM4_CH3       | -              | -            | SPI1_MISO            | I2S0_EXTSD           | -             | -                 | USART6_TX        | -          | ETH_TXD2     | EMC_A6 -           | EMC_A6 -        | -          | -                 |
| PC3       | -           | LPTIM0_TRIG              | TIM4_CH4       | -              | -            | SPI1_MOSI            | I2S0_SD              | -             | -                 | USART6_RX        | --         | ETH_TX_CLK   | EMC_A7 -           | EMC_A7 -        | -          | -                 |
| PC4       | CLK1HZ      | -                        | -              | TIM9_CH1       | -            | -                    | -                    | -             | -                 | USART6_CK        | -          | ETH_RXD0     | EMC_A8 -           | EMC_A8 -        | -          | -                 |
| PC5       | RTC_VLD_ON  | -                        | -              | TIM9_CH2       | -            | -                    | -                    | -             | -                 | USART7_CTS       | -          | ETH_RXD1     | EMC_A9 -           | EMC_A9 -        | -          | -                 |
| PC6       | -           | -                        | TIM2_CH1       | TIM7_CH1       | -            | I2S0_MCLK            | -                    | -             | UART5_TX          | USART7_TX        | -          | -            | SDIO_D6 DCMI_D0    | SDIO_D6 DCMI_D0 | -          | -                 |
| C PC7 PC8 | -           | -                        | TIM2_CH2       | TIM7_CH2       | -            | -                    | I2S1_MCLK            | -             | UART5_RX          | USART7_RX        | -          | -            | SDIO_D7 DCMI_D1    | SDIO_D7 DCMI_D1 | -          | EVENTOUT          |
| Port      | -           | -                        | TIM2_CH3       | TIM7_CH3       | -            | -                    | -                    | -             | -                 | USART7_CK        | -          | -            | SDIO_D0 DCMI_D2    | SDIO_D0 DCMI_D2 | -          | -                 |
| PC9       | MCO1        | -                        | TIM2_CH4       | TIM7_CH4       | I2C2_SDA     | -                    | -                    | -             | -                 | USART7_RTS       | -          | -            | SDIO_D1 DCMI_D3    | SDIO_D1 DCMI_D3 | -          | -                 |
| PC10      | -           | -                        | -              | TIM9_CH4       | -            | I2S1_CK              | SPI2_SCK             | UART2_TX      | UART3_TX          | -                | -          | -            | SDIO_D2 DCMI_D8    | SDIO_D2 DCMI_D8 | -          | -                 |
| PC11      | -           | -                        | -              | TIM9_CH3       | -            | I2S1_EXTSD           | SPI2_MISO            | UART2_RX      | UART3_RX          | -                | -          | -            | SDIO_D3 DCMI_D4    | SDIO_D3 DCMI_D4 | -          | -                 |
| PC12      | -           | -                        | -              | -              | I2C2_SCL     | I2S1_SD              | SPI2_MOSI            | -             | UART4_TX          | -                | -          | -            | SDIO_CK DCMI_D9    | SDIO_CK DCMI_D9 | -          | EVENTOUT          |
| PC13      | -           | -                        | -              | -              | -            | -                    | -                    | -             | -                 | -                | -          | -            | - -                | - -             | -          | -                 |
| PC14      | -           | -                        | -              | -              | -            | -                    | -                    | -             | -                 | -                | -          | -            | - -                | - -             | -          | -                 |
| PC15      | -           | -                        | -              | -              | -            | -                    | -                    | -             | -                 | -                | -          | -            | - -                | - -             | -          | -                 |

Table 3-6: Pin Alternate Function of Port D

| Port     | AF0 - -   | AF1 - LPTIM1   | AF2 - TIM2/3   | AF3 - TIM10   | AF4 - I2C2   | AF5 - -   | AF6 AF7 - -   | UART1/2   | AF8 - UART4   | AF9 - CAN0/TIM12   | AF10 - QSPI   | AF11 - ETH     | AF12 - EMC/ SDIO   | AF13 - DCMI   | AF14 - -   | AF15 - EVENTOUT   |
|----------|-----------|----------------|----------------|---------------|--------------|-----------|---------------|-----------|---------------|--------------------|---------------|----------------|--------------------|---------------|------------|-------------------|
| PD0      | -         | -              | -              | -             | -            | -         | - -           |           | -             | CAN0_RX            | -             | -              | EMC_D2             | DCMI_D12      | -          | -                 |
| PD1      | -         | -              | -              | -             | -            | -         | - -           |           | -             | CAN0_TX            | -             | -              | EMC_D3             | DCMI_D13      | -          | EVENTOUT          |
| PD2      | -         | -              | TIM2_ETR       | TIM10_CH2     | I2C2_SDA     | -         | - -           |           | UART4_RX      | -                  | -             | ETH_CLK125M_IN | SDIO_CMD           | DCMI_D11      | -          | -                 |
| PD3      | -         | -              | -              | TIM10_CH3     | -            | -         | -             | UART1_CTS | -             | -                  | QSPI_CSN      | -              | EMC_A15            | -             | -          | -                 |
| PD4      | -         | -              | -              | TIM10_CH4     | -            | -         | -             | UART1_RTS | -             | -                  | QSPI_DIO0     | -              | EMC_OEN            | -             | -          | -                 |
| PD5      | -         | -              | -              | TIM10_CH1     | -            | -         | -             | UART1_TX  | -             | -                  | QSPI_DIO1     | -              | EMC_WEN            | -             | -          | -                 |
| PD6      | -         | -              | -              | TIM10_CH3     | -            | -         | -             | UART1_RX  | -             | -                  | QSPI_DIO2     | ETH_TX_ER      | EMC_RS             | -             | -          | -                 |
| Port PD7 | -         | -              | -              | -             | -            | -         | - -           |           | -             | TIM12_CH1          | QSPI_DIO3     | -              | EMC_CS_N0          | -             | -          | EVENTOUT          |
| D PD8    | -         | -              | -              | -             | -            | -         | -             | UART2_TX  | -             | TIM12_CH2          | -             | -              | EMC_D13            | -             | -          | -                 |
| PD9      | -         | -              | -              | -             | -            | -         | -             | UART2_RX  | -             | TIM12_CH3          | -             | -              | EMC_D14            | -             | -          | -                 |
| PD10     | -         | LPTIM1_IN      | -              | -             | -            | -         | -             | -         | -             | TIM12_CH4          | -             | -              | EMC_D15            | -             | -          | -                 |
| PD11     | -         | LPTIM1_TRIG    | -              | -             | -            | -         | -             | UART2_CTS | -             | -                  | -             | -              | EMC_A16            | -             | -          | -                 |
| PD12     | -         | -              | TIM3_CH1       | -             | -            | -         | -             | UART2_RTS | -             | -                  | -             | -              | EMC_A17            | -             | -          | EVENTOUT          |
| PD13     | -         | -              | TIM3_CH2       | -             | -            | -         | - -           |           | -             | -                  | -             | -              | EMC_A18            | -             | -          | -                 |
| PD14     | -         | -              | TIM3_CH3       | -             | -            | -         | - -           |           | -             | -                  | -             | -              | EMC_D0             | -             | -          | -                 |
| PD15     | -         | -              | TIM3_CH4       | -             | -            | -         | - -           |           | -             | -                  | -             | -              | EMC_D1             | -             | -          | -                 |

Table 3-7: Pin Alternate Function of Port E

| Port       | AF0 AF1 - SYS TIM0/LPTIM1   | AF2 - TIM3   | AF3 - TIM8   | AF4 - -   | AF5 - -   | AF6 - SPI3   | AF7 - -   | AF8 - -   | AF9 - TIM13   | AF10 - QSPI   | AF11 - ETH   | AF12 - EMC   | AF13 - DCMI   | AF14 - -   | AF15 - EVENTOUT   |
|------------|-----------------------------|--------------|--------------|-----------|-----------|--------------|-----------|-----------|---------------|---------------|--------------|--------------|---------------|------------|-------------------|
| PE0        | - -                         | TIM3_ETR     | -            | -         | -         | -            | -         | -         | -             | -             | -            | EMC_DQM0     | DCMI_D2       | -          | -                 |
| PE1        | - -                         | -            | -            | -         | -         | -            | -         | -         | -             | -             | -            | EMC_DQM1     | DCMI_D3       | -          | EVENTOUT          |
| PE2        | TRACECLK -                  | -            | -            | -         | -         | -            | -         | -         | -             | -             | ETH_TXD3     | EMC_A10      | -             | -          | -                 |
| PE3        | TRACED0 -                   | -            | TIM8_CH3     | -         | -         | SPI3_SCK     | -         | -         | -             | -             | -            | EMC_A11      | -             | -          | -                 |
| PE4        | TRACED1 LPTIM1_OUT          | -            | TIM8_CH4     | -         | -         | SPI3_NSS     | -         | -         | -             | -             | -            | EMC_A12      | DCMI_D4       | -          | -                 |
| PE5        | TRACED2 -                   | -            | TIM8_CH1     | -         | -         | SPI3_MISO    | -         | -         | -             | -             | -            | EMC_A13      | DCMI_D6       | -          | -                 |
| PE6        | TRACED3 -                   | -            | TIM8_CH2     | -         | -         | SPI3_MOSI    | -         | -         | -             | -             | -            | EMC_A14      | DCMI_D7       | -          | -                 |
| PE7        | - TIM0_ETR                  | -            | -            | -         | -         | -            | -         | -         | TIM13_CH2     | -             | -            | EMC_D4       | -             | -          | EVENTOUT          |
| Port E PE8 | -                           | TIM0_CH1N -  | -            | -         | -         | -            | -         | -         | TIM13_CH3     | -             | -            | EMC_D5       | -             | -          | -                 |
| PE9        | - TIM0_CH1                  | -            | -            | -         | -         | -            | -         | -         | -             | -             | -            | EMC_D6       | -             | -          | -                 |
| PE10       | - TIM0_CH2N                 | -            | -            | -         | -         | -            | -         | -         | TIM13_CH4     | QSPI_SCK      | -            | EMC_D7       | -             | -          | -                 |
| PE11       | - TIM0_CH2                  | -            | -            | -         | -         | -            | -         | -         | -             | QSPI_CSN      | -            | EMC_D8       | -             | -          | -                 |
| PE12       | - TIM0_CH3N                 | -            | -            | -         | -         | -            | -         | -         | TIM13_CH1     | QSPI_DIO0     | -            | EMC_D9       | -             | -          | EVENTOUT          |
| PE13       | - TIM0_CH3                  | -            | -            | -         | -         | -            | -         | -         | -             | QSPI_DIO1     | -            | EMC_D10      | -             | -          | -                 |
| PE14       | - TIM0_CH4                  | -            | -            | -         | -         | -            | -         | -         | -             | QSPI_DIO2     | -            | EMC_D11      | -             | -          | -                 |
| PE15       | - TIM0_BKIN                 | -            | -            | -         | -         | -            | -         | -         | -             | QSPI_DIO3     | -            | EMC_D12      | -             | -          | -                 |

Table 3-8: Pin Alternate Function of Port H

| Port       | AF0   | AF1   | AF2   | AF3   | AF4   | AF5   | AF6   | AF7   | AF8   | AF9   | AF10   | AF11   | AF12   | AF13   | AF14   | AF15   |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|--------|--------|--------|--------|--------|--------|
|            | -     | -     | -     | -     | -     | -     | -     | -     | -     | -     | -      | -      | -      | -      | -      | -      |
|            | PH0 - | -     | -     | -     | -     | -     | -     | -     | -     | -     | -      | -      | -      | -      | -      | -      |
| Port H PH1 | -     | -     | -     | -     | -     | -     | -     | -     | -     | -     | -      | -      | -      | -      | -      | -      |

## 4 Electrical Characteristics

## 4.1 Test Condition

Unless otherwise specified, all voltages are referenced to Vss.

## 4.1.1 Minimum and Maximum Values

Unless otherwise specified, all products are tested on the production line at TA=25℃. The maximum and minimum values support the worst-case environmental temperature, supply voltage, and clock frequency as specified.

Notes below each table indicate that data are obtained through comprehensive evaluation, design simulation, or process characteristics, and not tested on the production line. Based on comprehensive evaluation, the maximum and minimum values are derived from sample testing by taking the average value and adding or subtracting three times the standard deviation (average ± 3σ).

## 4.1.2 Typical Value

Unless otherwise specified, typical data are measured based on TA = 25 °C and VDDH = VDDA = 3.3 V. They are given only as design guidelines.

## 4.1.3 Typical Curve

Unless otherwise specified, all typical curves are given only as design guidelines and are not tested.

## 4.1.4 Power Supply Scheme

The chip supports single power supply and VBAT backup power supply. It requires an external operating supply voltage between 1.8 V and 3.6 V, and a digital circuit operating voltage generated by the built-in LDO.

The system power supply scheme is shown below.

Figure 4-1: Block Diagram of Power Supply Scheme

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000007_ecb1a06ec31325c22f5ed6bc6d3ca765634ae5e34214ccef5aee8424924b6f63.png)

## 4.2 Absolute Maximum Ratings

Stresses above the absolute maximum ratings listed in Table 4-1, Table 4-2 and Table 4-3 may cause permanent damage to the device. These are stress ratings only and functional operation of the device at these conditions is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Table 4-1: Voltage Characteristics

| Symbol                 | Description                                                | Min.    | Max.     | Unit   |
|------------------------|------------------------------------------------------------|---------|----------|--------|
| VDDH - VSS             | External main supply voltage (including VDDA and VDDH) (1) | -0.3    | 4        | V      |
| VIN                    | Input voltage on 5 V tolerant pin (3)                      | VSS-0.3 | 5.5      | V      |
| VIN                    | Input voltage on other pins (2)                            | VSS-0.3 | VDDH+0.3 | V      |
| &#124;ΔVDDx&#124;      | Voltage difference between different supply pins           | -       | 50       | mV     |
| &#124;VSSX - VSS&#124; | Voltage difference between different ground pins           | -       | 50       | mV     |

## Notes:

1. All power supply (VDDH, VDDA) and ground (VSS, VSSA) pins must always be connected to an external power supply system in the permitted range.
2. VIN shall not exceed its maximum value. Refer to Table 4-2 for current characteristics.
3. When a 5.5 V voltage is applied to the 5 V tolerant pin, VDDH must not be lower than 2.25 V.

Table 4-2: Current Characteristics

| Symbol        | Description                                                              | Max. (1)   | Unit   |
|---------------|--------------------------------------------------------------------------|------------|--------|
| IVDDH         | Total current through the VDDH/VDDA power lines (supply current) (1) (3) | 200        |        |
| IVSS          | Total current through the VSS ground lines (sink current) (1) (3)        | 200        |        |
| IIO           | Output sink current on any I/O and control pins                          | 12         | mA     |
| IIO           | Output current on any I/O and control pins                               | -12        |        |
| IINJ(PIN) (2) | Injection current on NRST pin                                            | -5         |        |
| IINJ(PIN) (2) | Injection current on other pins                                          | ±5         |        |

## Notes:

1. All power supply (VDDH, VDDA) and ground (VSS, VSSA) pins must always be connected to an external power supply system in the permitted range.
2. When VIN &gt; VDDH, there is a forward injection current; when VIN &lt; VSS, there is a reverse injection current. IINJ(PIN) shall not exceed its maximum value. Refer to Table 4-1 for voltage characteristics.

3. When the maximum current occurs, the maximum allowable voltage drop for VDDH is 0.1 × VDDH.

Table 4-3: Temperature Characteristics

| Symbol   | Description                  | Value    | Unit   |
|----------|------------------------------|----------|--------|
| Tstg     | Storage temperature range    | -40-+150 | °C     |
| TJ       | Maximum junction temperature | 125      | °C     |

## 4.3 Operating Condition

Static parameter table (applicable temperature range: TA = -40°C-+105°C).

## 4.3.1 General Operating Condition

Table 4-4: General Operating Condition

| Symbol   | Parameter                        | Condition                        |   Min. | Typ.   |   Max. | Unit   |
|----------|----------------------------------|----------------------------------|--------|--------|--------|--------|
| fHCLK    | Internal AHB clock frequency     | -                                |      0 | 204    |    240 |        |
| fPCLK0   | Internal APB0 clock frequency    | -                                |      0 | 102    |    120 |        |
| fPCLK1   | Internal APB1 clock frequency    | -                                |      0 | 204    |    240 | MHz    |
| fPCLK2   | Internal APB2 clock frequency    | -                                |      0 | 204    |    240 |        |
| fPCLK3   | Internal APB3 clock frequency    | -                                |      0 | 51     |     60 |        |
| VDDH     | Standard operating voltage       | -                                |    1.8 | -      |    3.6 | V      |
| VDDA     | Analog section operating voltage | Must be the same as VDDH voltage |    1.8 | -      |    3.6 | V      |
| TA       | Ambient temperature              | -                                |    -40 | -      |    105 | °C     |
| TJ       | Junction temperature range       | -                                |    -40 | -      |    125 | °C     |

Note: It is recommended to use the same power supply for VDDH and VDDA. During power-up and normal operation, the maximum allowable difference between VDDH and VDDA is 300 mV.

## 4.3.2 Operating Condition at Power-up / Power-down

Table 4-5: Operating Condition at Power-up / Power-down

| Symbol   | Parameter      | Condition                                      |   Min. | Max.   | Unit   |
|----------|----------------|------------------------------------------------|--------|--------|--------|
| tVDDH    | VDDH rise time | The power supply voltage rises from 0 to VDDH. |     20 | ∞      | μs/V   |
| tVDDH    | VDDH fall time | The power supply voltage falls from VDDH to 0. |     80 | ∞      | μs/V   |

## 4.3.3 Characteristics of Embedded Reset and Power Control Module

Table 4-6: Characteristics of Embedded Reset and Power Control Module

| Symbol   | Type                                    | Condition        |   Typical Voltage | Unit   |
|----------|-----------------------------------------|------------------|-------------------|--------|
| VPDR     |                                         | PDRS[1:0] = 00   |              1.57 | V      |
| VPDR     |                                         | PDRS[1:0] = 01   |              1.77 | V      |
| VPDR     | PDR rising trigger point                | PDRS[1:0] = 10   |              1.87 | V      |
| VPDR     |                                         | PDRS[1:0] = 11   |              1.97 | V      |
| VPDR     | PDR falling trigger point               | PDRS[1:0] = 00   |              1.49 | V      |
| VPDR     | PDR falling trigger point               | PDRS[1:0] = 01   |              1.67 | V      |
| VPDR     | PDR falling trigger point               | PDRS[1:0] = 10   |              1.77 | V      |
| VPDR     | Hysteresis voltage of PDR trigger point | PDRS[1:0] = 11   |              1.87 | V      |
| VPDR     | Hysteresis voltage of PDR trigger point | PDRS[1:0] = 00   |              0.08 | V      |
| VPDR     | Hysteresis voltage of PDR trigger point | PDRS[1:0] = 01   |               0.1 | V      |
| VPDR     | Hysteresis voltage of PDR trigger point | PDRS[1:0] = 10   |               0.1 | V      |
| VPDR     | Hysteresis voltage of PDR trigger point | PDRS[1:0] = 11   |               0.1 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0000 |              1.56 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0001 |              1.66 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0010 |              1.75 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0011 |              1.85 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0100 |              1.95 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0101 |              2.05 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0110 |              2.14 | V      |
| VBOR     | BOR trigger point                       | BORS[3:0] = 0111 |              2.24 | V      |

| Symbol   | Type              | Condition        | Typical Voltage               | Unit   |
|----------|-------------------|------------------|-------------------------------|--------|
| VLVD     | LVD trigger point | BORS[3:0] = 1000 | 2.34 2.43 2.53 2.63 2.73 2.83 | V      |
| VLVD     | LVD trigger point | BORS[3:0] = 1001 |                               | V      |
| VLVD     | LVD trigger point | BORS[3:0] = 1010 |                               | V      |
| VLVD     | LVD trigger point | BORS[3:0] = 1011 |                               | V      |
| VLVD     | LVD trigger point | BORS[3:0] = 1100 |                               | V      |
| VLVD     | LVD trigger point | BORS[3:0] = 1101 |                               | V      |
| VLVD     | LVD trigger point | BORS[3:0] = 1110 | 2.92                          | V      |
| VLVD     | LVD trigger point | BORS[3:0] = 1111 | 3.02                          | V      |
|          |                   | LVDS[3:0] = 0000 | 1.59                          |        |
|          |                   | LVDS[3:0] = 0001 | 1.68                          |        |
|          |                   | LVDS[3:0] = 0010 | 1.78                          |        |
|          |                   | LVDS[3:0] = 0011 | 1.88                          |        |
|          |                   | LVDS[3:0] = 0100 | 1.98                          |        |
|          |                   | LVDS[3:0] = 0101 | 2.08                          |        |
|          |                   | LVDS[3:0] = 0110 | 2.18                          |        |
|          |                   | LVDS[3:0] = 0111 | 2.28                          |        |
|          |                   | LVDS[3:0] = 1000 | 2.38                          |        |
|          |                   | LVDS[3:0] = 1001 | 2.48                          |        |
|          |                   | LVDS[3:0] = 1010 | 2.58                          |        |
|          |                   | LVDS[3:0] = 1011 | 2.67                          |        |
|          |                   | LVDS[3:0] = 1100 | 2.77                          |        |
|          |                   | LVDS[3:0] = 1101 | 2.87                          |        |
|          |                   | LVDS[3:0] = 1110 | 2.97                          |        |
|          |                   | LVDS[3:0] = 1111 | 3.07                          |        |

Note: Guaranteed by design, not tested in production.

## 4.3.4 Internal Reference Voltage

Table 4-7: Internal Reference Voltage

| Symbol   | Parameter                  | Condition                        | Min.     |   Typ. | Max.     | Unit   |
|----------|----------------------------|----------------------------------|----------|--------|----------|--------|
| VREFINT  | Internal reference voltage | VREF_SEL[1:0] = 00, VDDA > 1.8 V | TYP-0.9% |    1.5 | TYP+0.4% | V      |
| VREFINT  | Internal reference voltage | VREF_SEL[1:0] = 01, VDDA > 2.5 V | TYP-0.9% |      2 | TYP+0.4% | V      |

| Symbol   | Parameter                | Condition                        | Min.     |   Typ. | Max.     | Unit   |
|----------|--------------------------|----------------------------------|----------|--------|----------|--------|
|          |                          | VREF_SEL[1:0] = 10, VDDA > 3 V   | TYP-0.9% |    2.5 | TYP+0.4% |        |
|          |                          | VREF_SEL[1:0] = 11, VDDA > 3.3 V | TYP-0.9% |      3 | TYP+0.4% |        |
| Vcap     | External pin capacitance | -                                | -        |      1 | -        | μF     |

## Notes:

1. When using the internal VREF output as the reference voltage, an external capacitor (typically 1 μF) must be connected to the VREFP pin.
2. The internal VREF output is used as VREF for internal ADC/DAC/ACMP, etc.
3. If an accurate VREF input is provided externally (via pin VREFP), the internal VREF shall be turned off.

## 4.3.5 Supply Current Characteristics

Table 4-8: Supply Current Characteristics

| Symbol   | Parameter                  | Condition                                                     |   fHCLK (MHz) |   Max. - TA = -40 ℃ |   Max. - TA = 25 ℃ |   Max. - TA = 85 ℃ | Max. - Unit TA = 105 ℃   |
|----------|----------------------------|---------------------------------------------------------------|---------------|---------------------|--------------------|--------------------|--------------------------|
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |           240 |                60.3 |               65.3 |               82.4 | 93.1                     |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |           204 |               58.03 |              61.76 |              76.44 | 87.04                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |           168 |               48.26 |              51.74 |              66.13 | 76.71                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |           150 |               43.31 |              46.71 |              61.03 | 71.53                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |           144 |               41.82 |              45.21 |              59.46 | 69.99                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |           120 |               35.43 |              38.58 |              52.70 | 63.11                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |            90 |               27.08 |              30.10 |              43.99 | mA 54.35                 |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |            60 |               18.95 |              21.69 |              35.38 | 45.58                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |            48 |               15.80 |              18.49 |              32.06 | 42.28                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |            24 |                9.30 |              11.78 |              25.18 | 35.33                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |            16 |                7.12 |               9.57 |              22.95 | 33.12                    |
| IDD      | Supply current in run mode | All peripherals enabled, running while (1) + memcopy in flash |            12 |                6.05 |               8.45 |              21.74 | 31.85                    |
| IDD      | Supply current in run mode | All peripherals                                               |           240 |                18.2 |               23.9 |               38.2 | 50.3                     |

| Symbol   | Parameter   | Condition                                                        |   fHCLK (MHz) |   Max. - TA = -40 ℃ |   Max. - TA = 25 ℃ |   Max. - TA = 85 ℃ |   Max. - TA = 105 ℃ | Unit   |
|----------|-------------|------------------------------------------------------------------|---------------|---------------------|--------------------|--------------------|---------------------|--------|
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |           204 |               16.72 |              19.90 |              33.92 |               44.33 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |           168 |               13.96 |              17.06 |              30.96 |               41.41 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |           150 |               12.63 |              15.65 |              29.53 |               39.89 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |           144 |               12.32 |              15.34 |              29.21 |               39.64 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |           120 |               10.55 |              13.52 |              27.38 |               37.69 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |            90 |                8.12 |              11.09 |              24.84 |               35.14 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |            60 |                5.85 |               8.73 |              22.44 |               32.67 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |            48 |                4.64 |               7.50 |              21.15 |               31.39 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |            24 |                2.84 |               5.64 |              19.20 |               29.46 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |            16 |                2.24 |               5.01 |              18.58 |               28.84 |        |
|          |             | disabled, only EFC enabled, running while (1) + memcopy in flash |            12 |                1.93 |               4.71 |              18.26 |               28.48 |        |

## Notes:

1. APB1 = APB2 = 1/2 AHB, APB0 = APB3 = 1/4 AHB.
2. fHCLK &gt; 48 MHz is derived from PLL0 multiplication and fHCLK ≤ 48 MHz is derived from RCH division.
3. Operating at 240 MHz in boost mode (core operating voltage is 1.2 V)
4. The normal core operating voltage is 1.1 V.

Table 4-9: Typical Value in Low-power Mode

| Symbol   | Parameter                   | Condition                                                                                                                                                                      | Typical Value - TA = -40 ℃   |   Typical Value - TA = 25 ℃ | Typical Value - TA = 105 ℃   | Unit   |
|----------|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-----------------------------|------------------------------|--------|
| IDD_Stop | Supply current in Stop mode | Low-speed clock is enabled, RTC is running, independent watchdog is enabled, and high- frequency clocks PLL / XTH / RCH are stopped. CPU, IO, SRAM, etc. are retained, and the | -                            |                           1 | -                            | mA     |

| Symbol       | Parameter                       | Condition program before wake-up (low-voltage operation)                                                                                                                                                     | Typical Value - TA = -40 ℃   |   Typical Value - TA = 25 ℃ | Typical Value - TA = 105 ℃   | Unit   |
|--------------|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-----------------------------|------------------------------|--------|
| IDD_Standby0 | Supply current in Standby0 mode | can be continued after rapid wake-up. External low-speed clock is enabled, RTC is running, backup registers and 4 KB backup SRAM are retained, independent watchdog is enabled, LPTIM0/LPTIM1 and LPUART are | -                            |                         4.2 | -                            | μA     |
| IDD_Standby0 | Supply current in Standby0 mode | disabled. External low-speed clock is enabled, RTC is running, backup registers and 4 KB backup SRAM are retained, independent watchdog is disabled, LPTIM0/LPTIM1 and LPUART are disabled.                  | -                            |                           4 | -                            | μA     |
| IDD_Standby0 |                                 | Internal low-speed clock is enabled, RTC is running, backup registers and 4 KB backup SRAM are retained, independent watchdog is disabled, LPTIM0/LPTIM1 and LPUART are disabled.                            | -                            |                        3.81 | -                            | μA     |
| IDD_Standby1 | Supply current in Standby1 mode | External low-speed clock is enabled, RTC is running, backup registers are retained, 4 KB                                                                                                                     | -                            |                        2.17 | -                            | μA     |

| Symbol                  | Parameter                           | Condition                                                                                                                                                                                          | Typical Value - TA = -40 ℃   |   Typical Value - TA = 25 ℃ | Typical Value - TA = 105 ℃   | Unit   |
|-------------------------|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-----------------------------|------------------------------|--------|
|                         |                                     | backup SRAM is not retained, independent watchdog is disabled, LPTIM0/LPTIM1 and LPUART are disabled.                                                                                              |                              |                             |                              |        |
|                         |                                     | Internal low-speed clock is enabled, RTC is running, backup registers are retained, 4 KB backup SRAM is not retained, independent watchdog is disabled, LPTIM0/LPTIM1 and LPUART are disabled.     | -                            |                        1.98 | -                            | μA     |
| IDD_DeepStandby0        | Supply current in DeepStandby0 mode | Both external and internal low-speed clocks are disabled, RTC does not run, backup registers and 4-KB backup SRAM are retained, independent watchdog is disabled. Powered by VDDH                  | -                            |                        3.34 | -                            | μA     |
| IDD_DeepStandby1        | Supply current in DeepStandby1 mode | Both external and internal low-speed clocks are disabled, RTC does not run, backup registers are retained, 4 KB backup SRAM is not retained, and independent watchdog is disabled. Powered by VDDH | -                            |                        1.59 | -                            | μA     |
| IDD_DeepStandby1 (VBAT) | Supply current in                   | Both external and internal low-speed clocks                                                                                                                                                        | -                            |                        1.11 | -                            | μA     |

| Symbol   | Parameter         | Condition                                                                                                                                                                  | Typical Value - TA = -40 ℃   | Typical Value - TA = 25 ℃   | Typical Value - TA = 105 ℃   | Unit   |
|----------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-----------------------------|------------------------------|--------|
|          | DeepStandby1 mode | are disabled, RTC does not run, backup registers are retained, 4 KB backup SRAM is not retained, and independent watchdog is disabled. VDDH switched off; powered by VBAT. |                              |                             |                              |        |

## 4.3.6 External Clock Source Characteristics

## 4.3.6.1 External High-speed Clock Source (HSE / XTH)

Table 4-10: HSE/XTH Characteristics

| Symbol   | Parameter            | Condition        |   Min. | Typ.   |   Max. | Unit   |
|----------|----------------------|------------------|--------|--------|--------|--------|
| fXTH_IN  | Oscillator frequency | XTH_SF[1:0] = 00 |      1 | -      |      4 | MHz    |
| fXTH_IN  | Oscillator frequency | XTH_SF[1:0] = 01 |    4.1 | -      |     12 | MHz    |
| fXTH_IN  | Oscillator frequency | XTH_SF[1:0] = 10 |   12.1 | -      |     24 | MHz    |
| fXTH_IN  | Oscillator frequency | XTH_SF[1:0] = 11 |   24.1 | -      |     48 | MHz    |

## Notes:

1. The resonator characteristics are given by the crystal/ceramic resonator manufacturer.
2. Guaranteed by design rather than test in production.

## 4.3.6.2 External Low-speed Clock Source (LSE/XTL)

Table 4-11: LSE/XTL Characteristics

| Symbol   | Parameter            | Condition          | Min.   |   Typ. | Max.   | Unit   |
|----------|----------------------|--------------------|--------|--------|--------|--------|
| fXTL_IN  | Oscillator frequency | -                  | -      | 32.768 | -      | kHz    |
| tSU(XTL) | Startup time         | VDDH is stabilized | -      |    500 | -      | ms     |
| IDD      | Operating current    | -                  | -      |    200 | -      | nA     |
| CL1/CL2  | External capacitance | -                  | -      |     20 | -      | pF     |

## 4.3.7 Internal Clock Source Characteristics

## 4.3.7.1 High-speed Internal RC Oscillator (RCH)

Table 4-12: RCH Characteristics

| Symbol   | Parameter                             | Condition                                  | Min.   | Typ.   | Max.   | Unit   |
|----------|---------------------------------------|--------------------------------------------|--------|--------|--------|--------|
| fRCH     | Frequency                             | VDDH = 3.3 V, TA = 25°C, after calibration | -      | 48     | -      | MHz    |
| ACCRCH   | Accuracy of RCH oscillator            | VDDH = 3.3 V, TA = -40-105°C               | -1.5   | -      | 2      | %      |
| tSU(RCH) | Startup time of RCH oscillator        | -                                          | -      | 16     | -      | μs     |
| IDD(RCH) | Current consumption of RCH oscillator | -                                          | -      | 80     | -      | μA     |

## 4.3.7.2 Low-speed Internal RC Oscillator (RCL)

Table 4-13: RCL Characteristics

| Symbol   | Parameter                             | Condition                                  | Min.   | Typ.   | Max.   | Unit   |
|----------|---------------------------------------|--------------------------------------------|--------|--------|--------|--------|
| fRCL     | Frequency                             | VDDH = 3.3 V, TA = 25°C, after calibration | -      | 32     | -      | kHz    |
| ACCRCL   | Accuracy of RCL oscillator            | VDDH = 3.3 V TA = -40-105°C                | -1.5   | -      | 2      | %      |
| tSU(RCL) | Startup time of RCL oscillator        | -                                          | -      | -      | 500    | μs     |
| IDD(RCL) | Current consumption of RCL oscillator | -                                          | -      | 200    | -      | nA     |

## 4.3.8 Wake-up Time from Low-power Mode

Table 4-14: Wake-up Time

| Symbol      | Parameter                       |   Typical Value | Unit   |
|-------------|---------------------------------|-----------------|--------|
| tWUSleep    | Wake-up time from Sleep mode    |               5 | HCLK   |
| tWUStop     | Wake-up time from Stop mode     |               3 | μs     |
| tWUStandby0 | Wake-up time from Standby0 mode |             320 | μs     |
| tWUStandby1 | Wake-up time from Standby1 mode |             410 | μs     |

## 4.3.9 PLL Characteristics

Table 4-15: PLL Characteristics

| Symbol   | Parameter                                                                                        | Min.   | Typ.   | Max.   | Unit   |
|----------|--------------------------------------------------------------------------------------------------|--------|--------|--------|--------|
| fPLL_IN  | PLL reference input clock                                                                        | 0.9    | -      | 100    | MHz    |
| fPLL_IN  | PLL input clock duty cycle                                                                       | 40     | 50     | 60     | -      |
| fVCO_OUT | VCO output clock                                                                                 | 300    | -      | 600    | MHz    |
| fPLL_OUT | PLL output clock (fVCO_OUT/P)                                                                    | 42.9   | -      | 600    | MHz    |
| tLOCK    | PLL lock time (input reference clock 4 MHz)                                                      | -      | -      | 150    | μs     |
| Jitter   | RMS (cycle-to-cycle jitter) @ PLL clock output 240 MHz (integer mode)                            | -      | 15     | -      | ps     |
| Jitter   | RMS (cycle-to-cycle jitter) @ PLL clock output 240 MHz (fractional mode or spread-spectrum mode) | -      | 18     | -      | ps     |
| IPLL     | Operating current of PLL                                                                         | -      | -      | 0.5    | mA     |

## Notes:

1. Guaranteed by design, not tested in production.
2. Fractional frequency division can be used for audio and other applications.
3. Spread-spectrum function helps to reduce electromagnetic interference.

## 4.3.10 Flash Memory Characteristics

Table 4-16: Flash Memory Characteristics

| Symbol   | Parameter                  | Min.   | Typ.   | Max.   | Unit   |
|----------|----------------------------|--------|--------|--------|--------|
| tprog    | 32-bit programming time    | -      | 41     | -      | μs     |
| tERASE   | Page (8K bytes) erase time | -      | 12     | 16     | ms     |
| tME      | Mass erase time            | -      | -      | 16     | ms     |
| NEND     | Endurance (erase count)    | -      | -      | 10     | kcycle |
| tRET     | Data retention period      | -      | -      | 10     | years  |

Note: Guaranteed by characterization test results, not tested in production.

## 4.3.11 Absolute Maximum Ratings (Electrical Sensitivity)

Using specific measurement methods, the chip is stressed to determine its performance in terms of electrical sensitivity.

## 4.3.11.1 Static Latch-up (LU)

Table 4-17: Electrical Sensitivity

| Symbol   | Parameter             | Condition                          | Type       |
|----------|-----------------------|------------------------------------|------------|
| LU       | Static latch-up class | TA = +105°C, conforming to JESD78E | Class II A |

## 4.3.12 I/O Port Characteristics

Table 4-18: I/O DC Characteristics at 3.3 V VDDH

| Symbol   | Parameter                            | Condition                              | Min.   | Typ.   | Max.   | Uni t   |
|----------|--------------------------------------|----------------------------------------|--------|--------|--------|---------|
| VIL      | Input low voltage                    | -                                      | VSS    | -      | 0.8    | V       |
| VIH      | Input high voltage                   | -                                      | 2      | -      | VDDH   | V       |
| VOL      | Output low voltage                   | -                                      | VSS    | -      | 0.4    | V       |
| VOH      | Output high voltage                  | -                                      | 2.4    | -      | VDDH   | V       |
| Vhys     | Schmitt trigger hysteresis voltage   | -                                      | 200    | -      | -      | mV      |
| Ilkg     | Input leakage current                | VDDH = Maximum VPAD = 0 or VPAD = VDDH | -1     | -      | 1      | μA      |
| RPU      | Weak pull-up equivalent resistance   | VDDH = 3.3 V, VIN = VSS                | 9      | -      | 19.4   | kΩ      |
| RPD      | Weak pull-down equivalent resistance | VDDH = 3.3 V, VIN = VDDH               | 6.7    | -      | 16     | kΩ      |

Table 4-19: I/O DC Characteristics at 1.8 V VDDH

| Symbol   | Parameter           | Condition   | Min.     | Typ.   | Max.     | Unit   |
|----------|---------------------|-------------|----------|--------|----------|--------|
| VIL      | Input low voltage   | -           | VSS      | -      | 0.3*VDDH | V      |
| VIH      | Input high voltage  | -           | 0.7*VDDH | -      | VDDH     | V      |
| VOL      | Output low voltage  | -           | VSS      | -      | 0.2*VDDH | V      |
| VOH      | Output high voltage | -           | 0.8*VDDH | -      | VDDH     | V      |

| Symbol   | Parameter                            | Condition                              | Min.     | Typ.   | Max.   | Unit   |
|----------|--------------------------------------|----------------------------------------|----------|--------|--------|--------|
| Vhys     | Schmitt trigger hysteresis voltage   | -                                      | 0.1*VDDH | -      | -      | mV     |
| Ilkg     | Input leakage current                | VDDH = Maximum VPAD = 0 or VPAD = VDDH | -1       | -      | 1      | μA     |
| RPU      | Weak pull-up equivalent resistance   | VDDH = 3.3 V, VIN = VSS                | 11.2     | -      | 32.4   | kΩ     |
| RPD      | Weak pull-down equivalent resistance | VDDH = 3.3 V, VIN = VDDH               | 9.4      | -      | 32.4   | kΩ     |

## 4.3.13 ADC Electrical Characteristics

Table 4-20: ADC Electrical Characteristics

| Symbol     | Parameter                             | Condition                        | Min.   | Typ.   | Max.   | Unit   |
|------------|---------------------------------------|----------------------------------|--------|--------|--------|--------|
| VDDA       | Analog supply voltage                 | Using external reference voltage | 1.8    | -      | 3.6    | V      |
| VREF+      | Positive reference voltage            | -                                | 1.8    | -      | VDDA   | V      |
| VREF-      | Negative reference voltage            | -                                | -      | 0      | -      | V      |
| fADC       | ADC clock frequency                   | -                                | -      | -      | 84     | MHz    |
| fs         | Sampling rate                         | 1.8 V ≤ VDDA ≤ 3.6 V             | -      | -      | 5.25   | Msps   |
| Resolution | Resolution                            | -                                | -      | 12     | -      | bit    |
| VAIN       | Conversion voltage range              | -                                | 0      | -      | VREF+  | V      |
| CIN        | Input capacitance                     | -                                | -      | 6      | -      | pf     |
| SNR        | Signal-to-noise-and- distortion ratio | SNR @ 30 kHz                     | -      | 64     | -      | dB     |
| THD        | -                                     | THD @ 30 kHz                     | -      | -65    | -      | dB     |
| DNL        | -                                     | DNL                              | -1     | ±0.6   | 1.5    | LSB    |
| INL        | -                                     | INL                              | -3     | ±1.5   | 2      | LSB    |
| ENOB       | -                                     | ENOB @ 30 kHz                    | -      | 10     | -      | Bits   |

Note: Guaranteed by design, not tested in production.

## 4.3.14 DAC Electrical Characteristics

Table 4-21: DAC Electrical Characteristics

| Symbol     | Parameter                            | Min.     | Typ.                    | Max.      | Unit   |
|------------|--------------------------------------|----------|-------------------------|-----------|--------|
| VDDA       | Analog supply voltage                | 1.8      | 3.3                     | 3.6       | V      |
| RL         | Load resistance with buffer enabled  | 5        | -                       | -         | kΩ     |
| CL         | Load capacitance                     | -        | -                       | 50        | pF     |
| DAC_OUT    | DAC_OUT voltage with buffer disabled | 0        | -                       | VREF+     | V      |
| DAC_OUT    | DAC_OUT voltage with buffer enabled  | 0.2      | -                       | VREF+-0.2 | V      |
| VREF+      | -                                    | TYP-0.1% | 1.5/2.0/2.5/3.0 or VDDA | TYP+0.1%  | V      |
| VREF-      | -                                    | -        | -                       | 0         | V      |
| Resolution | Resolution                           | -        | 12                      | -         | bit    |
| FS         | Sampling rate                        | -        | -                       | 1         | MHz    |
| SNR        | -                                    | -        | 65                      | -         | dB     |
| THD        | -                                    | -        | 65                      | -         | dB     |
| DNL        | Differential non linearity           | -        | 2                       | -         | LSB    |
| INL        | Integral non linearity               | -        | 4                       | -         | LSB    |

Note: Guaranteed by design, not tested in production.

## 4.3.15 Operational Amplifier (OPA) Characteristics

Table 4-22: OPA Characteristics

| Symbol   | Parameter               | Min.   | Typ.   | Max.   | Unit   |
|----------|-------------------------|--------|--------|--------|--------|
| VDDA     | Operating voltage       | 1.8    | -      | 3.6    | V      |
| TA       | Ambient temperature     | -40    | -      | 105    | °C     |
| IDDA     | Operating current       | -      | 5      | -      | mA     |
| CMIR     | Common mode input range | 0      | -      | VDDA   | V      |
| RLOAD    | Load resistance         | 600    | -      | -      | Ω      |
| CLOAD    | Load capacitance        | -      | 6      | 30     | pF     |

| Symbol   | Parameter                                                    | Min.   | Typ.   | Max.   | Unit   |
|----------|--------------------------------------------------------------|--------|--------|--------|--------|
| Mode     | OPA mode supported Comparator mode Unit buffer mode PGA mode | -      | -      | -      | -      |

Note: Guaranteed by design, not tested in production.

## 4.3.16 Analog Comparator (ACMP) Electrical Characteristics

Table 4-23: ACMP Electrical Characteristics

| Symbol   | Parameter                                 | Condition                            | Min.   | Typ.   | Max.   | Unit   |
|----------|-------------------------------------------|--------------------------------------|--------|--------|--------|--------|
| VDDA     | Analog supply voltage                     | -                                    | 1.8    | -      | 3.6    | V      |
| VIN      | Input voltage range                       | -                                    | 0      | -      | VDDA   | V      |
| tSTART   | Comparator startup time                   | -                                    | -      | -      | 10     | μs     |
| tDR      | Comparator rising-edge propagation delay  | VDDA = 3.3 V, VIN = 5 mV             | 0.8    | -      | 2.6    | μs     |
| tDF      | Comparator falling-edge propagation delay | VDDA = 3.3 V, VIN = 5 mV             | 6.7    | -      | 17.9   | μs     |
| VOFFSET  | Comparator input offset error             | Comparator input offset error        | -      | -      | ±10    | mV     |
| Vhys     | Comparator hysteresis voltage             | CHYS[1:0] = 00                       | -      | 0      | -      | mV     |
| Vhys     | Comparator hysteresis voltage             | CHYS[1:0] = 01                       | -      | 10.5   | -      | mV     |
| Vhys     | Comparator hysteresis voltage             | CHYS[1:0] = 10                       | -      | 20.5   | -      | mV     |
| Vhys     | Comparator hysteresis voltage             | CHYS[1:0] = 11                       | -      | 30.5   | -      | mV     |
| IDDA     | Operating current                         | Normal operation (CEN = 1, CLPM = 0) | -      | -      | 5      | μA     |

Note: Guaranteed by design, not tested in production.

## 4.3.17 Temperature Sensor (TS) Characteristics

Table 4-24: Temperature Sensor Characteristics

| Symbol   | Parameter                             | Min.   | Typ.   | Max.   | Unit   |
|----------|---------------------------------------|--------|--------|--------|--------|
| TL       | Linearity with respect to temperature | -      | ±1     | ±3     | ºC     |
| tSTART   | Start-up time                         | -      | 10     | -      | μs     |

Note: Guaranteed by characterization test results, not tested in production.

## 5 Package Outline

## 5.1 LQFP100 (14 * 14 mm)

Figure 5-1: LQFP100 Package Outline Drawing

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000008_d2f48fda9fe60591adce1ffe13d33e1b5b3b1f701e9676166f2f4df1c8d32a9c.png)

## 5.2 LQFP64 (10 * 10 mm)

Figure 5-2: LQFP64 Package Outline Drawing

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000009_cc955f7afd3bf8e591c2724026f91b12315c50289059390e520c46b2006bcb06.png)

## 6 Revision History

| Version   | Date        | Description                                                                                                                                                                                                                                                                             |
|-----------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| V1.0      | Dec-01-2022 | Initial release.                                                                                                                                                                                                                                                                        |
| V1.1      | Dec-08-2023 | 1. Updated the part No. 2. Updated the configuration table. 3. Updated the chapter Pin Description.                                                                                                                                                                                     |
| V1.2      | Apr-07-2024 | 1. Deleted the models UM3241F-REU6 (QFN64), UM3241F-CET6 (LQFP48), UM3241F-HEU6 (QFN40), and UM3241F-CEU6 (QFN48) and their related information. 2. Updated some descriptions in "Table 2-2: Low-power Modes Summary".                                                                  |
| V1.2.1    | Aug-20-2025 | 1. Added the description "supporting incremental quadrature encoder and Hall sensor" for some timers. 2. Regarding "Table 4-15: PLL Characteristics", modified the maximum values for both the VCO and PLL output clocks to 600 MHz. 3. Updated the package outline drawing for LQFP64. |
| V1.2.2    | Jun-09-2026 | Updated the minimum character length to 4 in "2.20 Serial Peripheral Interface (SPI)".                                                                                                                                                                                                  |

## 7 Contact Us

![Image](UM324xF_Datasheet_V1.2.2_artifacts/image_000010_b6dd3f5335c72af1c7943aa6304061078b21df9363d7e70e8c778759bd6d6e80.png)

Company: Unicmicro (Guangzhou) Co., Ltd.

Address:

Guangzhou: 12/F, Building B2, Grandtek IC Center, No. 18 Science Avenue, Huangpu District,

Guangzhou, Guangdong

Postcode: 510700

TEL: +86-020-31600229

Shanghai: No. 1509, Building 2, 1077 ZuChongZhi Road, Zhangjiang High-Tech Park, Pudong

District, Shanghai

Postcode: 201210

TEL: +86-021-50307225

[Email: sales@unicmicro.com](mailto:gxwdz@unicmicro.com)

[Website: www.unicmicro.com](http://www.unicmicro.com/)

The information herein is the exclusive property of Unicmicro (Guangzhou) Co., Ltd. (hereinafter referred to as Unicmicro). No part of this document may be copied, transmitted or transcribed without prior written permission of Unicmicro. Unicmicro makes no warranty, either express, implied or statutory, regarding the information set forth herein, and shall not be liable for any direct or indirect loss in connection with or arising out of the performance or use of this document or any information on the products herein. In addition, the product specifications and information given in this document are for reference only, and are subject to change without prior notice.
---

## Source notes
- Source: `Unicmicro/UM324xF_Datasheet_V1.2.2.pdf`
- Main text: Docling standard pipeline (layout, tables); figures in `UM324xF_Datasheet_V1.2.2_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
Confidentiality level: external use
~~~~

### Supplement page 4

~~~~text
V1.2.2 Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. I
~~~~

### Supplement page 5

~~~~text
V1.2.2 Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. II
~~~~

### Supplement page 6

~~~~text
V1.2.2 Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. III
~~~~

### Supplement page 7

~~~~text
V1.2.2 Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 1
~~~~

### Supplement page 8

~~~~text
V1.2.2 Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 2
~~~~

### Supplement page 9

~~~~text
V1.2.2 Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 3
NVICFPU
BOR&PVD
AHB2APB Bridge 0 AHB2APB Bridge 1
DACC0/1
SRAM1
AHB2APB Bridge 2
ADCC0/1
RC OSC/XTAL OSC
RCM
SYSCFG
AHB2APB Bridge
CordicUSB FS Device
~~~~

### Supplement page 10

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 4
~~~~

### Supplement page 11

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 5
~~~~

### Supplement page 12

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 6
~~~~

### Supplement page 13

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 7
~~~~

### Supplement page 14

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 8
CLK32K
（PLL1) I2S_DIV
XTL32K
XTAL32K
RCL32K
~~~~

### Supplement page 15

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 9
~~~~

### Supplement page 16

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 10
~~~~

### Supplement page 17

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 11
~~~~

### Supplement page 18

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 12
~~~~

### Supplement page 19

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 13
~~~~

### Supplement page 20

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 14
~~~~

### Supplement page 21

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 15
~~~~

### Supplement page 22

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 16
~~~~

### Supplement page 23

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 17
~~~~

### Supplement page 24

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 18
~~~~

### Supplement page 25

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 19
~~~~

### Supplement page 26

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 20
~~~~

### Supplement page 27

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 21
~~~~

### Supplement page 28

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 22
~~~~

### Supplement page 29

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 23
~~~~

### Supplement page 30

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 24
~~~~

### Supplement page 31

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 25
~~~~

### Supplement page 32

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 26
~~~~

### Supplement page 33

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 27
~~~~

### Supplement page 34

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 28
~~~~

### Supplement page 35

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 29
~~~~

### Supplement page 36

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 30
~~~~

### Supplement page 37

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 31
~~~~

### Supplement page 38

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 32
~~~~

### Supplement page 39

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 33
~~~~

### Supplement page 40

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 34
~~~~

### Supplement page 41

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 35
~~~~

### Supplement page 42

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 36
➢ x16 + x12 + x5 + 1
➢ x16 + x15 + x2 + 1
➢ x32 + x26 + x23 + x22 + x16 + x12 + x11 + x10 + x8 + x7 + x5 + x4 + x2 + x1 + 1
~~~~

### Supplement page 43

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 37
~~~~

### Supplement page 44

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 38
~~~~

### Supplement page 45

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 39
~~~~

### Supplement page 46

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 40
~~~~

### Supplement page 47

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 41
~~~~

### Supplement page 48

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 42
~~~~

### Supplement page 49

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 43
~~~~

### Supplement page 50

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 44
~~~~

### Supplement page 51

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 45
~~~~

### Supplement page 52

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 46
~~~~

### Supplement page 53

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 47
~~~~

### Supplement page 54

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 48
~~~~

### Supplement page 55

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 49
~~~~

### Supplement page 56

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 50
~~~~

### Supplement page 57

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 51
~~~~

### Supplement page 58

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 52
~~~~

### Supplement page 59

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 53
~~~~

### Supplement page 60

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 54
~~~~

### Supplement page 61

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 55
~~~~

### Supplement page 62

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 56
（MLDO)
(LPLDO)
VDDCORE domain
~~~~

### Supplement page 63

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 57
~~~~

### Supplement page 64

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 58
~~~~

### Supplement page 65

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 59
~~~~

### Supplement page 66

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 60
~~~~

### Supplement page 67

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 61
~~~~

### Supplement page 68

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 62
~~~~

### Supplement page 69

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 63
~~~~

### Supplement page 70

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 64
~~~~

### Supplement page 71

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 65
~~~~

### Supplement page 72

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 66
~~~~

### Supplement page 73

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 67
~~~~

### Supplement page 74

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 68
~~~~

### Supplement page 75

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 69
~~~~

### Supplement page 76

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 70
~~~~

### Supplement page 77

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 71
~~~~

### Supplement page 78

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 72
~~~~

### Supplement page 79

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 73
~~~~

### Supplement page 80

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 74
~~~~

### Supplement page 81

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 75
~~~~

### Supplement page 82

~~~~text
V1.2.2  Copyright  2026 Unicmicro (Guangzhou) Co., Ltd. 76
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
Low-power 32-bit MCU: ARM®Cortex®-M4 (FPU + DSP), 512 KB eFlash, 160 KB +
4 KB + 32 KB SRAM, USB FS, Gigabit Ethernet, Encryption/Decryption Engines,
19 Timers, RTC, 2 x ADCs, 2 x DACs, Rich Communication and Camera Interfaces
Product Features
⚫ Low power management system
- 2 μA @ 3.0 V Standby mode, RTC running
- 99 μA/MHz @ 3.0V @ 204 MHz Run mode
- Integrated RTC, LPTIM, IWDT and LPUART
- VBAT supply for RTC and 20 x 32-bit backup
registers + optional 4 KB backup SRAM
- 32-bit ARM Cortex-M4
- Integrated single-precision floating-point unit
- Memory protection unit (MPU)
- CPU performance reaches 333 DMIPS (1.39
- CoreMark score as high as 826 (3.445
- 4 KB instruction cache and 256-byte data
- Up to 58 I/Os with 5 V tolerance
- Power-on reset (POR) / Power-down
- Crystal oscillator from 1 MHz to 48 MHz
which is audio PLL
- Up to 6 UART interfaces (supporting 7/8/9
data bits, up to 10.5 Mbps), supporting
- 1 x LPUART
- 3 x I2C interfaces (up to 1 Mbps),
~~~~

### Count supplement page 2

~~~~text
- Up to 4 general-purpose SPIs (up to 60 MHz)
- Up to 1 x QSPI (up to 102 MHz)
- Up to 50 PWM outputs (with 6 pairs of dead-
time complementary outputs)
- 2 × 12-bit ADCs, up to 5.25 Msps, 16 single-
ended/differential channels
- 2 × 12-bit DACs, 1 Msps, buffered outputs
single-ended PGA and comparator functions
- Up to 3 analog comparators (ACMP)
- Internal reference voltage sources (VREF)
available at 1.5 V, 2 V, 2.5 V and 3 V
- Built-in temperature sensor (TS)
- 2 × 32-bit high-performance timers (eQCTTM:
TIM0/TIM7), each supporting 4 input captures, 3
sensor.
(TIM1/TIM2/TIM3/TIM4/TIM8/TIM9/TIM10/
TIM11/TIM12/TIM13), each supporting 4 input
trigger D/A conversion output
- 2 x 16-bit low-power timers (LPTIM0/LPTIM1),
- 1 x low-power IWDT,
- 1 x window watchdog timer (WWDT)
- 1 x 24-bit SysTick timer
- One USB interface, supporting full-speed
USB FS device interface (with integrated
PHY)
- 8-bit to 14-bit DCMI with a data transfer
rate up to 54 MB/s
- Hardware encryption/decryption: for AES
- CRC calculation unit
verification algorithms: CRC16-
CCITT/CRC32
- Operating temperature: -40 ~ 105°C
~~~~

### Count supplement page 3

~~~~text
512KB Flash
UM3241F-VCT6 (LQFP100)
UM3241F-RCT6 (LQFP64)
UM3242F-RET6 (LQFP64)
~~~~

### Count supplement page 4

~~~~text
UM324xF Datasheet  Contents
Contents
1 Product Introduction ....................................................................................................................................... 1
2.1 Core  ...................................................................................................................................................... 6
2.3.1 Embedded Flash ..................................................................................................................... 7
2.3.2 Embedded SRAM ................................................................................................................... 7
2.6 Reset  ...................................................................................................................................................... 9
2.7 Power Management Unit (PMU) .................................................................................................. 10
2.8 Boot Mode ........................................................................................................................................... 13
2.9 Direct Memory Access Controller (DMA) .................................................................................. 13
2.11 Universal Synchronous / Asynchronous Receiver Transmitter (USART) ....................... 15
2.12 Low-power Universal Asynchronous Receiver Transmitter (LPUART) .......................... 17
2.13 General-purpose Input/Output (GPIO) ...................................................................................... 18
2.16 Inter-integrated Circuit (I2C) Interface ...................................................................................... 21
2.19 Controller Area Network (CAN) .................................................................................................... 23
2.21 Quad-SPI Controller (QSPI)............................................................................................................ 24
2.22 Independent Watchdog Timer (IWDT)....................................................................................... 26
2.24 Hardware Acceleration Co-processor (CORDIC) ................................................................... 27
2.26 Digital Camera Interface (DCMI) .................................................................................................. 28
2.28 Ethernet Media Access Controller (EMAC) ............................................................................... 29
2.29 Random Number Generator (RNG) ............................................................................................. 30
~~~~

### Count supplement page 5

~~~~text
UM324xF Datasheet  Contents
2.30 Advanced Encryption and Decryption Algorithm Accelerator (AES) .............................. 31
2.31 Secure Hash Algorithm Accelerator (SHA) ............................................................................... 31
2.32 Universal Serial Bus Full-speed Device Interface (USB) ...................................................... 32
2.33 Analog-to-digital Converter (ADC)............................................................................................. 33
2.34 Digital-to-analog Converter (DAC) ............................................................................................. 34
2.35 Operational Amplifier (OPA) .......................................................................................................... 35
2.36 Analog Comparator (ACMP) .......................................................................................................... 35
2.37 Temperature Sensor (TS) ................................................................................................................ 36
3.2 Pin Description .................................................................................................................................... 41
4 Electrical Characteristics .............................................................................................................................. 55
4.1.4 Power Supply Scheme ........................................................................................................ 56
4.3.2 Operating Condition at Power-up / Power-down ................................................... 59
4.3.5 Supply Current Characteristics ....................................................................................... 61
4.3.9 PLL Characteristics .............................................................................................................. 67
4.3.11 Absolute Maximum Ratings (Electrical Sensitivity) .................................................. 68
4.3.13 ADC Electrical Characteristics ......................................................................................... 69
~~~~

### Count supplement page 6

~~~~text
4.3.14 DAC Electrical Characteristics ......................................................................................... 70
4.3.15 Operational Amplifier (OPA) Characteristics ............................................................. 70
5 Package Outline .............................................................................................................................................. 73
~~~~

### Count supplement page 7

~~~~text
UM324xF Datasheet  Product Introduction
1 Product Introduction
low power consumption, based on the ARM® Cortex® -M4 core. The M4 core implements a full
~~~~

### Count supplement page 8

~~~~text
UM324xF Datasheet  Product Introduction
⚫ 2 x CAN bus interfaces
⚫ 2 x low-power timers (LPTIMx)
⚫ 1 x random number generator (RNG) that can generate random keys
~~~~

### Count supplement page 9

~~~~text
128KB
SRAM0 EMC QSPI
32bit AHB Bus
PLL
POR&PDR
12bit SAR ADC
12bit DAC
UART1
USART6
UART3/4
SPI0
UART2/5
I2C0~2
TIM1~6
32KB
APB1 Bus
APB0 Bus
Temp Sensor
DMA1
SPI1~3
I2S0~1
TIM0/7
APB2 Bus
LDO
CAN0
CAN1
APB3 Bus
DMA0
UART0
4KB
BKSRAM
USART7
(A~H)
32KB
SRAM2
~~~~

### Count supplement page 10

~~~~text
Backup  4
GPIO 51 51 82
~~~~

### Count supplement page 11

~~~~text
Maximum CPU frequency 204 MHz (240 MHz @ boost mode)
Ambient temperature: -40–+85°C / -40–+105°C
~~~~

### Count supplement page 12

~~~~text
The ARM Cortex™-M4F processor, the latest generation of embedded processors, is developed
based on the Cortex™-M3 core, with strengthened computational capabilities, newly-added
~~~~

### Count supplement page 14

~~~~text
SYS PLL
（PLL0)
AHB_DIV
APB0_DIV
APB1_DIV
XTH
HCLK(SYS_CLK) M4/AHB
APB0
PCLK0
PCLK1 APB1
clk_pll
12M/24M/48M clk_sys_pre
RCOSC 48M
(RCH)
Audio PLL
（PLL1) I2S_DIV
(AUDIO) I2S0/1
(XTL)
RCOSC 32K
(RCL)
APB2_DIV
APB3_DIV
PCLK2
PCLK3
APB2
APB3
RCH_DIV
HCLK
PCLK1
PCLK2
HCLK
AHB_CLK
PCLK2
~~~~

### Count supplement page 15

~~~~text
⚫ High-precision internal RCH of 48 MHz
⚫ Internal RCL of 32 kHz
⚫ External crystal XTL of 32.768 kHz
Power-on/power-down of VDDH (1.8–3.6 V)
RESETN pin reset Low-level input on the external RESETN pin
Brownout reset (BOR) VDDH drops below the VBOR threshold
Low voltage detection reset (LVD) VDDH drops below the VLVD threshold
~~~~

### Count supplement page 16

~~~~text
The chip supports single power supply and VBAT backup power supply. It requires an external
VDDH: 1.8–3.6 V, the VDDH pin supplies power to the I/O, the internal regulator and some
VDDA: 1.8–3.6 V, the VDDA pin supplies power to analog IPs such as ADC/DAC.
VBAT: 1.8–3.6 V, the VBAT pin supplies power to always-on modules such as BKSRAM and RTC
~~~~

### Count supplement page 17

~~~~text
(RESETN, IWDT reset)
domain is
BBU domain is
pins PA0, PA2, PC0,
PC2 and PC3
(only PC2)
domain is
pins of PA0, PA2, PC0,
PC2, PC3 and PC13
~~~~

### Count supplement page 18

~~~~text
pins of PA0, PA2, PC0,
PC2, PC3 and PC13
PC2, PC3 and PC13
Powering off external VDDH
⚫ Sleep mode and stop mode support IO retention.
~~~~

### Count supplement page 19

~~~~text
BOOT1 (PB2) BOOT0 Boot
~~~~

### Count supplement page 24

~~~~text
2 x 32-bit high-performance timers (eQCTTM: TIM0/ TIM7), each timer supports 4 input captures,
~~~~

### Count supplement page 26

~~~~text
⚫ 3-bit asynchronous prescaler with 8 possible dividing factors (1, 2, 4, 8, 16, 32, 64, 128)
~~~~

### Count supplement page 28

~~~~text
audio sampling rate (Fs), which is typically 8/11.025/16/22.05/24/32/44.1/48/96/192 kHz.
~~~~

### Count supplement page 33

~~~~text
𝑚 ⋅ cos 𝜃, atan2(y, x), √𝑥2 + 𝑦2, 𝑦 ⋅ 𝑥, y/x, sinh 𝑤, cosh 𝑤, tanh−1(𝑦/𝑥), ln 𝑥, √x, etc.
~~~~

### Count supplement page 39

~~~~text
⚫ Optional VREF reference: VDDA, internal reference voltage VREF of 1.5/2.0/2.5/3 V, or external
input VREFP
~~~~

### Count supplement page 44

~~~~text
PE2
PE3
PE4
PE5
PE6
VSS
VDDH
PA4
PA5
PA6
PA7 BOOT0
PB8
PB9
PE0
PE1
VSS
PC14
PA3
PC4
VDDH
PB7
100 99 98 97 96 95 94 93
PC15
VSS
VDDH
PH0
PH1
PC1
VDDH
VSSA
VREFP
VDDA
PA1
PC5
PB0
PB1
PB2
PE7
PE8
PE9
PE10
PE11
PE12
PE13
PE14
PE15
41 42 43 44 45 46
PB10
PB11
Vcap
VDDH
47 48 49 50
VSS
VDDH
Vcap
PA13
PA12
PA11
PA10
PA9
63
62
PC9
PA8
PC8
PC7
PC6
PD15
PD14
PD13
57
53
52
PD11
PD12
PD10
PD9
PD8
PB15
PB14
PB13
51 PB12
92 91 90 89 88 87 86 85 84 83 82 81 80 79 78 77 76
PD5
PD6
PD7
PB3
PB4
PB5
PB6
PD4
PC10
PC11
PC12
PD0
PD1
PD2
PD3
PA15
PA14
~~~~

### Count supplement page 45

~~~~text
PC14
PC15
PH0
PH1
VSS
VDDH
PA4
PA5
PA6
PA7 PB6
PB7
BOOT0
PB8
PB9
VSS
PA3
PC4
VDDH
PB5
PC1
VREFP
VDDA
PA1
PC5
PB0
PB1
PB2
PB10
Vcap
VDDH
Vcap
VDDH
PA13
PA12
PA11
PA10
PA9
PA8
PC8
PC9
PC7
PC6
PB15
PB14
PB13
PB12
PA15
PC10
PC11
PC12
PD2
PB3
PB4
PA14
PB11
~~~~

### Count supplement page 46

~~~~text
PC14
PC15
PH0
PH1
VSS
PA4
PA5
PA6
PA7 PB6
PB7
PB8
PB9
VSS
PA3
PC4
PB5
PC1
VSSA
PA1
PC5
PB0
PB1
PB10
Vcap
Vcap
PA13
PA12
PA11
PA10
PA9
PA8
PC8
PC9
PC7
PC6
PB15
PB14
PB13
PB12
PA15
PC10
PC11
PC12
PD2
PB3
PB4
PA14
PB11
~~~~

### Count supplement page 48

~~~~text
VSS S - - -  - -
~~~~

### Count supplement page 49

~~~~text
VSSA/
S  -  -  -  - VREF- is the same as VREFN.
~~~~

### Count supplement page 62

~~~~text
IO Ring
Main regulator
~~~~
