![Image](DS_stm32c562ke_artifacts/image_000000_92c86e38eda033dc05bcea7a44471a830e847abb0fdc6d399ba6b210c578ed41.png)

## STM32C562xx

## Datasheet

![Image](DS_stm32c562ke_artifacts/image_000001_9c45da1c47f4f994d14d0188c89d4c873dec81cbf06fcd39a494146f49b5a564.png)

Arm ® Cortex ® -M33 32-bit MCU with FPU, 144 MHz, 593 CoreMark ® , 512-Kbyte dual-bank flash memory, 128-Kbyte RAM, cryptography

![Image](DS_stm32c562ke_artifacts/image_000002_270fe6c03afc04999323f9a998cced47669d7429d8a844064a43c6bc36d400b0.png)

LQFP32 (7 x 7 mm) LQFP48 (7 x 7 mm) LQFP64 (10 x 10 mm) LQFP80 (12 x 12 mm) LQFP100 (14 x 14 mm)

UFQFPN32 (5 x 5 mm) UFQFPN48 (7 x 7 mm)

## Product summary

| STM32C562xx   | STM32C562CE STM32C562KE STM32C562ME STM32C562RE STM32C562VE   |
|---------------|---------------------------------------------------------------|

## Features

Includes ST state-of-the-art patented technology.

## Core

- 32-bit Arm ® Cortex ® -M33 CPU with FPU, frequency up to 144 MHz, MPU, and DSP instructions

## Benchmarks

- 593 CoreMark ® (4.12 CoreMark ® /MHz)

## ART Accelerator

- 8-Kbyte instruction cache enables 0-wait-state execution from flash memory at the CPU's maximum speed

## Memories

- 512-Kbyte flash memory with ECC, 2 banks read-while-write
- 128-Kbyte SRAM including 64-Kbyte with ECC
- 64-Kbyte flash memory area for software EEPROM emulation
- 4.5-Kbyte OTP (one-time programmable)

## Clock, reset, and supply management

- 2.7 V to 3.6 V application supply and I/O
- POR, PDR, and PVD
- Embedded regulator (LDO)
- Internal oscillators: 144 MHz HSI (with +/- 1% accuracy over temperature range [-20 °C : 130°C]), 160/144/100 MHz PSI, 32 kHz LSI
- External oscillators: 4 to 50 MHz HSE, 32.768 kHz LSE
- Low-power modes: Sleep, Stop, and Standby

## DMA controller to offload the CPU

- 2 x LPDMA with 12 channels (8 + 4)

## Analog

- 2 × 12-bit ADC (19 external channels and 2 internal), up to 2.25 MSPS, or up to 4.5 MSPS in dual interleaved mode
- 1 × 12-bit DAC (with output buffer)
- 1 × comparator (with configurable set of inputs)

## Up to 15 timers

- 9 × 16-bit (including 2 × 16-bit advanced motor control, 1 × low-power 16-bit timer available in Stop mode) and 2 × 32-bit timers

![Image](DS_stm32c562ke_artifacts/image_000003_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

- 2 × watchdogs
- 1 × SysTick timer
- RTC with hardware calendar, alarms, and calibration

## Communication interfaces

- Up to 2 × I2C FM + interfaces (SMBus/PMBus)
- 1 × I3C
- Up to 3 × USARTs (ISO7816 interface, LIN, IrDA, modem control, SPI mode), 2 × UARTs, and 1 × LPUART
- Up to 3 × SPIs with muxed with full-duplex I2S for audio class accuracy via external clock and up to 3 × additional SPIs from 3 × USARTs when configured in synchronous mode
- 1 × FDCAN
- 1 × USB 2.0 full-speed host and device

## Low-power modes

- Sleep, Stop, and Standby modes

Up to 86 I/O ports with interrupt capability

HASH (SHA-1, SHA-224, SHA-256), HMAC

## AES accelerator

- 128-bit and 256-bit key length

## Mathematical coprocessor

- CORDIC for trigonometric functions acceleration

1 × True random number generator

Bootloader support on USART, FDCAN, USB, and SPI interfaces

Flexible life-cycle scheme with RDP and password-protected regression

96-bit unique ID

All packages are ECOPACK2 compliant.

![Image](DS_stm32c562ke_artifacts/image_000004_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 1 Introduction

This document provides information on STM32C562xx devices, such as description, functional overview, pin assignment and definition, electrical characteristics, packaging and ordering information.

For information on the Arm ® Cortex ® -M33 core, refer to the Arm ® Cortex ® -M33 Processor Technical Reference Manual, available from the www.arm.com website.

Note:

Arm and Cortex are registered trademarks of Arm Limited (or its subsidiaries or affiliates) in the US and/or elsewhere.

The Arm word and logo are trademarks of Arm Limited (or its subsidiaries) in the US and/or elsewhere. All rights reserved.

![Image](DS_stm32c562ke_artifacts/image_000005_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 2 Description

The STM32C562xx devices are general purpose microcontrollers family (STM32C5 Series) based on the high-performance Arm ® Cortex ® -M33 32-bit RISC core. They operate at a frequency of up to 144 MHz.

The Cortex ® -M33 core features a single-precision floating-point unit (FPU), that supports all the Arm ® single-precision data-processing instructions and all the data types.

The Cortex ® -M33 core also implements a full set of digital signal processing (DSP) instructions and a memory protection unit (MPU) that enhances the application security.

The devices embed high-speed memories (512-Kbyte flash memory and 128-Kbyte SRAM), and an extensive range of enhanced I/Os, peripherals connected to three APB buses, three AHB buses, and a 32-bit multi-AHB bus matrix.

The devices feature several protection mechanisms for embedded flash memory and SRAM: readout protection, write protection, and hide protection areas.

The devices embed several peripherals reinforcing security:

- HASH hardware accelerator
- True random number generator
- AES coprocessor

The devices offer two 12-bit ADCs, one DAC channel, one comparator, a low-power RTC, two 32-bit general-purpose timers, two 16-bit PWM timers dedicated to motor control, four 16-bit general-purpose timers, two 16-bit basic timers, and one 16-bit low-power timer.

The devices also feature standard and advanced communication interfaces such as:

- Two I 2 Cs
- One I 3 C shared with I 2 C
- Three SPIs with muxed full-duplex I2S
- Three USARTs, two UARTs, and one low-power UART
- One FDCAN
- One USB full-speed

The devices operate in the -40 to +125 °C (+140 °C junction) temperature ranges from a 2.7 to 3.6 V power supply.

A comprehensive set of power-saving modes allows the design of low-power applications.

The devices offer multiple packages from 32 to 100 pins.

See Table 1 for the list of peripherals available for each part number.

Table 1. Device features and peripheral counts

| Peripherals                                     | Peripherals                                     | STM32C562KET                | STM32C562KEU                | STM32C562CET                | STM32C562CEU                | STM32C562RET                | STM32C562RETxJ              | STM32C562MET                | STM32C562VET                |
|-------------------------------------------------|-------------------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| Flash memory (Kbytes)                           | Flash memory (Kbytes)                           | 512                         | 512                         | 512                         | 512                         | 512                         | 512                         | 512                         | 512                         |
| SRAM (Kbytes)                                   | SRAM (Kbytes)                                   | 128 (including 64 with ECC) | 128 (including 64 with ECC) | 128 (including 64 with ECC) | 128 (including 64 with ECC) | 128 (including 64 with ECC) | 128 (including 64 with ECC) | 128 (including 64 with ECC) | 128 (including 64 with ECC) |
| ICACHE (Kbytes)                                 | ICACHE (Kbytes)                                 | 8                           | 8                           | 8                           | 8                           | 8                           | 8                           | 8                           | 8                           |
| Flash memory area for EEPROM Emulation (Kbytes) | Flash memory area for EEPROM Emulation (Kbytes) | 64                          | 64                          | 64                          | 64                          | 64                          | 64                          | 64                          | 64                          |
| One-time-programmable (Kbytes)                  | One-time-programmable (Kbytes)                  | 4.5                         | 4.5                         | 4.5                         | 4.5                         | 4.5                         | 4.5                         | 4.5                         | 4.5                         |
|                                                 | General purpose                                 | 6                           | 6                           | 6                           | 6                           | 6                           | 6                           | 6                           | 6                           |
| Timers                                          | Advanced-control                                | 2                           | 2                           | 2                           | 2                           | 2                           | 2                           | 2                           | 2                           |
| Timers                                          | Basic                                           | 2                           | 2                           | 2                           | 2                           | 2                           | 2                           | 2                           | 2                           |

![Image](DS_stm32c562ke_artifacts/image_000006_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## STM32C562xx

| Peripherals                        | Peripherals                        | STM32C562KET      | STM32C562KEU      | STM32C562CET                | STM32C562CEU    | STM32C562RET    | STM32C562RETxJ    | STM32C562MET   | STM32C562VET   |
|------------------------------------|------------------------------------|-------------------|-------------------|-----------------------------|-----------------|-----------------|-------------------|----------------|----------------|
| Timers                             | Low-power                          |                   |                   |                             | 1               |                 |                   |                |                |
| Timers                             | SysTick                            |                   |                   |                             | 1               |                 |                   |                |                |
| Window watchdog                    |                                    |                   |                   |                             | 2               |                 |                   |                |                |
|                                    | SPI (with I2S)                     |                   |                   |                             | 3 (3)           |                 |                   |                |                |
|                                    | I2C                                |                   |                   |                             | 2               |                 |                   |                |                |
|                                    | I3C                                |                   |                   |                             | 1               |                 |                   |                |                |
|                                    | USART                              |                   |                   |                             | 3               |                 |                   |                |                |
| Communication interfaces           | UART                               |                   |                   |                             | 2               |                 |                   |                |                |
| Communication interfaces           | LPUART                             |                   |                   |                             | 1               |                 |                   |                |                |
| Communication interfaces           | USB                                |                   |                   |                             | 1               |                 |                   |                |                |
| Communication interfaces           | FDCAN                              |                   |                   |                             | 1               |                 |                   |                |                |
| Communication interfaces           | TRACE                              | No                | No                | No                          | No              | Yes             | Yes               | Yes            | Yes            |
| CORDIC                             |                                    |                   |                   |                             | Yes             |                 |                   |                |                |
| RTC                                | RTC                                | Yes (without LSE) | Yes (without LSE) | Yes (without LSE)           | Yes             |                 | Yes (without LSE) | Yes            | Yes            |
| Tamper pins                        | Tamper pins                        | 2                 | 2                 | 2                           |                 | 3               | 3                 | 3              | 3              |
| True random number generator (RNG) | True random number generator (RNG) |                   |                   |                             | Yes             |                 |                   |                |                |
| HASH                               | HASH                               |                   |                   |                             | Yes             |                 |                   |                |                |
| AES                                | AES                                |                   |                   |                             | Yes             |                 |                   |                |                |
| GPIOs                              | GPIOs                              | 25                | 27                | 38                          |                 |                 | 52                | 66             | 86             |
| Wake-up pins                       | Wake-up pins                       |                   | 3                 |                             | 4               |                 | 6                 | 6              | 7              |
| 12-bit ADC                         | External                           | 9                 | 10                |                             | 11              |                 | 17                | 18             | 19             |
| channels                           | Internal                           |                   |                   |                             | 2               |                 |                   |                |                |
| 12-bit DAC channels                | 12-bit DAC channels                |                   |                   |                             | 1               |                 |                   |                |                |
| Analog comparator                  | Analog comparator                  |                   |                   |                             | 1               |                 |                   |                |                |
| Maximum CPU frequency (MHz)        | Maximum CPU frequency (MHz)        |                   |                   |                             | 144             |                 |                   |                |                |
| Operating voltage                  | Operating voltage                  |                   |                   |                             | 2.7 V - 3.6 V   |                 |                   |                |                |
| Operating temperature Packages     | Operating temperature Packages     | LQFP32            | UFQFPN32          | Junction temperature LQFP48 | range: UFQFPN48 | -40°C to LQFP64 | +140°C            | LQFP80         | LQFP100        |

Figure 1 shows the general block diagram of the device family.

![Image](DS_stm32c562ke_artifacts/image_000007_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

Figure 1. STM32C562xx block diagram

![Image](DS_stm32c562ke_artifacts/image_000008_a6ea8cfb6fd46bf3dbacdb9786f7893cf4561dc7bfcf220e5fef0dd4192ba0e9.png)

![Image](DS_stm32c562ke_artifacts/image_000009_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 3 Functional overview

## 3.1 Arm ® Cortex ® -M33 with FPU

The Cortex ® -M33 is a highly energy-efficient processor designed for microcontrollers and deeply embedded applications, especially those requiring efficient security.

The Cortex ® processor delivers a high-computational performance with low-power consumption and an advanced response to interrupts.

## It features:

- Memory protection units (MPUs) supporting eight regions
- Floating-point arithmetic functionality with support for single-precision arithmetic

The processor supports a set of DSP instructions that allows an efficient signal processing and a complex algorithm execution.

The Cortex ® -M33 processor features:

- System AHB bus: The system AHB (S-AHB) bus interface is used for any instruction fetch and data access to the memory-mapped SRAM, peripheral, or Vendor\_SYS regions of the Armv8-M memory map.
- Code AHB bus:

The code AHB (C-AHB) bus interface is used for any instruction fetch and data access to the code region of the Armv8-M memory map.

Refer to Figure 1. STM32C562xx block diagram for more details.

![Image](DS_stm32c562ke_artifacts/image_000010_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 3.2 Instruction cache (ICACHE)

The instruction cache (ICACHE) is introduced on the C-AHB code bus of the Cortex ® -M33 processor to improve performance when fetching instructions and data from internal memories. Some specific features, like hit-under-miss and critical-word-first refill policy, allow close to zero-wait-state performance in most use cases.

The ICACHE main features are:

- Bus interface:
- One 32-bit AHB slave port, the execution port (input from Cortex ® -M33 C-AHB code interface)
- One 128-bit AHB master port: master1 port (output to Fast bus of the main AHB bus matrix)
- One 32-bit AHB slave port for control (input from AHB peripherals interconnect, for ICACHE registers access)
- Cache access:
- Zero wait-state on hits
- Hit-under-miss capability: ability to serve processor requests (access to cached data) during an ongoing line refill due to a previous cache miss
- Optimal cache line refill thanks to WRAPw bursts of the size of the cache line (32-bit word size, w, aligned on cache line size)
- n-way set-associative default configuration with the possibility to configure as 1-way, meaning direct-mapped cache, for applications needing a very-low-power consumption profile
- Memory address remap:
- Possibility to remap input addresses falling into up to four memory regions (used to remap aliased code in SRAM memories to the code region, for execution from the C-AHB code interface)
- Replacement and refill:
- pLRU-t replacement policy (pseudo-least-recently-used, based on binary tree), algorithm with the best complexity/performance balance
- Critical-word-first refill policy, minimizing processor stalls
- Possibility to configure burst type of AHB memory transaction for remapped regions: INCRw or WRAPw (size w aligned on cache line size)

## · Performance counters:

The ICACHE implements two performance counters:

- Hit monitor counter (32-bit)
- Miss monitor counter (16-bit)
- Error management:
- Possibility to detect an unexpected cacheable write access, to flag an error, and optionally to raise an interrupt
- Maintenance operation:
- Cache invalidate: full cache invalidation, fast command, noninterruptible

## 3.3 Memory protection unit

The memory protection unit (MPU) is used to manage the CPU accesses to the memory. It also prevents one task to accidentally corrupt the memory or the resources used by any other active task. This memory area is organized into up to eight protected areas.

The MPU is especially helpful for applications where some critical or certified code must be protected against the misbehavior of other tasks. An RTOS (real-time operating system) usually manages the MPU.

If a program accesses a memory location that is prohibited by the MPU, the RTOS can detect it and take action. In an RTOS environment, the kernel can dynamically update the MPU area setting based on the process to be executed.

![Image](DS_stm32c562ke_artifacts/image_000011_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 3.4 Memories

## 3.4.1 Embedded flash memory

The devices feature 512 Kbytes embedded flash memory that is available for storing programs and data. The flash memory interface features:

- Dual-bank operating modes
- Read-while-write (RWW)

This allows a read operation to be performed from one bank while an erase or program operation is performed to the other bank. Each bank contains 32 pages of 8 Kbytes.

The flash memory embeds 4.5-Kbyte OTP (one-time programmable) for user data.

Enhanced flash memory protection mechanisms are available. These mechanisms can be activated by option bytes:

- RDP states for protecting memory content from debug access
- Page group write-protection (WRPG)
- One hide protection area (HDP) per bank that provides temporal isolation for startup code

The whole nonvolatile memory embeds the error correction code (ECC) feature supporting:

- Single-error detection and correction
- Double-error detection
- ECC fail address report

## 3.4.1.1 User data flash memory

The device features 64 Kbytes of user data flash memory split in two banks of 16 × 2-Kbyte sectors offering perfect space for storing EEPROM emulation data.

## 3.4.2 Embedded SRAMs

Two SRAMs are embedded in the STM32C562xx devices.

These SRAMs are made of several blocks that can be powered down in Stop mode to reduce consumption:

- SRAM1: 64 Kbytes
- SRAM2: 64 Kbytes with optional ECC

## 3.5 Boot modes

At startup, the BOOT0 pin allows the system to boot either from the user Flash or from the bootloader. When boot from user Flash is selected, BOOTADD defines the boot address. This address can be locked thanks to BOOT\_LOCK.

The embedded bootloader is located in the system memory, programmed by STMicroelectronics during production. It is used to reprogram the flash memory by using USART, SPI, FDCAN, or USB in device mode through the device firmware upgrade (DFU).

Refer to the application note STM32 microcontroller system memory boot mode (AN2606) for more details.

![Image](DS_stm32c562ke_artifacts/image_000012_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 3.6 Power supply management

The power controller (PWR) main features are:

- Power supplies and supply domains
- Core domain (VCORE)
- VDD domain
- RTC domain
- Analog domain (VDDA)
- System supply voltage regulation
- Voltage regulator (LDO)
- Power supply supervision
- POR/PDR monitor
- PVD monitor
- Power management
- Low-power modes
- Privileged protection

## 3.6.1 Power supply schemes

The devices require a 2.7 V to 3.6 V operating voltage supply VDD.

- VDD = 2.7 V to 3.6 V VDD is the external power supply for the I/Os, the internal regulator, and the system analog such as reset, power management, and internal clocks. It is provided externally through the VDD pins.
- VDDA = VDD VDDA is the analog power supply for ADCs, DACs, and comparator.
- VREF-, VREF+ VREF+ is the input reference voltage for ADCs and DAC. VREF+ can be grounded when ADCs and DAC are not active. VREF- and VREF+ pins are not available on all packages. When not available, they are bonded to VSSA and VDDA, respectively.

The STM32C562xx devices embed a LDO regulator to provide the VCORE supply for digital peripherals, SRAM1, SRAM2, and embedded flash memory. The LDO generates this voltage on VCAP pin connected to an external capacitor of 2.2 μF typical.

The LDO regulator can operate in Stop modes where it may provide two different voltages (voltage scaling).

![Image](DS_stm32c562ke_artifacts/image_000013_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Figure 2. STM32C562xx power supply overview

![Image](DS_stm32c562ke_artifacts/image_000014_4b520daf20e81621e8e417b6e4acd8e9aacae7df5f6b39566917581e1e26a5ee.png)

## 3.6.2 Power supply supervisor

The devices have an integrated power-on reset (POR) / power-down reset (PDR) circuitry:

- Power-on reset (POR) The POR supervisor monitors the VDD power supply and compares it to a fixed threshold. The devices remain in reset mode when VDD is below this threshold.
- Power-down reset (PDR)
- The PDR supervisor monitors the VDD power supply. A reset is generated when VDD drops below a fixed threshold.
- Programmable voltage detector (PVD)

The PVD monitors the VDD power supply by comparing it with a threshold fixed by hardware. An interrupt can be generated when VDD drops below the VPVD threshold and/or when VDD is higher than the VPVD threshold. The interrupt service routine can then generate a warning message and/or put the device into a safe state. The software enables the PVD.

## 3.6.3 Low-power modes

By default, the microcontroller is in Run mode after a system or a power reset. It is up to the user to select one of the low-power modes described below:

- Sleep mode

In Sleep mode, only the CPU is stopped. All peripherals continue to operate and can wake up the CPU when an interrupt/event occurs.

- Stop mode

Stop mode achieves the lowest power consumption while retaining the content of SRAM and registers. All clocks in the VCORE domain are stopped, the PSI, the HSI, and the HSE crystal oscillators are disabled. The LSE or LSI is still running.

The RTC can remain active (Stop mode with RTC, Stop mode without RTC).

The system clock is HSI 144 MHz when exiting stop mode.

Stop 0 mode maintains the regulator output at a nominal voltage of 1.2 V.

Stop 1 mode reduces power consumption by lowering VCORE to 0.95 V, which results in a longer wake-up time and fewer wake-up sources compared to Stop 0 mode.

![Image](DS_stm32c562ke_artifacts/image_000015_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

## · Standby mode

The Standby mode is used to achieve the lowest power consumption with BOR.

The PSI, the HSI, and the HSE crystal oscillators are also switched off.

The RTC can remain active (Standby mode with RTC, Standby mode without RTC).

The state of each I/O during Standby mode can be retained.

After entering Standby mode, SRAMs and register contents are lost except for registers in the RTC domain and Standby circuitry.

The device exits Standby mode in the following cases:

- An external reset with NRST pin
- An IWDG reset
- A WKUP pin event (configurable rising or falling edge)
- An RTC event occurs (alarm, periodic wake-up, timestamp), or in a tamper detection. The tamper detection can be raised either due to external pins or due to an internal failure detection.

The system clock after wake-up is HSI 144 MHz.

## 3.6.4 Reset mode

To improve the consumption under reset, the I/O state under and after reset is "analog state" (the I/O Schmitt trigger is disabled).

## 3.7 Peripheral interconnect matrix

Several peripherals have direct connections between them. These connections allow autonomous communication between them and support the saving of CPU resources (thus power supply consumption). In addition, these hardware connections allow fast and predictable latency.

Depending on the peripherals, these interconnections can operate in Run and Sleep modes.

![Image](DS_stm32c562ke_artifacts/image_000016_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 3.8 Reset and clock controller (RCC)

The clock controller distributes the clocks coming from the different oscillators to the core and to the peripherals. It also manages the clock gating for low-power modes and ensures the clock robustness.

It features:

- Clock prescaler: in order to get the best trade-off between speed and current consumption, the clock frequency to the CPU and peripherals can be adjusted by a programmable prescaler.
- Clock security system: clock sources can be changed safely on the fly in Run mode through a configuration register.
- Clock management: in order to reduce the power consumption, the clock controller can stop the clock to the core, individual peripherals, or memory.
- System clock source: four different clock sources can be used to drive the master clock SYSCLK:
- 4 to 50 MHz high-speed external crystal or ceramic resonator (HSE). The HSE can also be configured in bypass mode for an external clock.
- 144 MHz or 48 MHz on high-speed internal RC oscillator (HSI), trimmable by software
- 144 MHz programmable-speed internal oscillator (PSI)
- Auxiliary clock source: two ultra-low-power clock sources that can be used to drive the real-time clock:
- 32.768 kHz low-speed external crystal (LSE), supporting four drive capability modes. The LSE can also be configured in bypass mode for an external clock.
- 32 kHz low-speed internal RC (LSI), also used to drive the independent watchdog.
- Peripheral clock sources: several peripherals have their own independent clock whatever the system clock. Two dividers, each with a large scale of configurable division factors, can generate independent clocks for the ADCs, USARTx, UARTx, SPIx, I2Cx, I3C1, and FDCAN.
- Startup clock: after reset, the microcontroller restarts by default with an internal 144 MHz clock (HSI). The prescaler ratio and clock source can be changed by the application program as soon as the code execution starts.
- Clock security system (CSS): this feature can be enabled by software. If an HSE clock failure occurs, the master clock automatically switches to HSI and a software interrupt is generated if enabled. LSE failure can also be detected and generates an interrupt.
- Clock-out capability:
- MCO (microcontroller clock output): it outputs one of the internal clocks for external use by the application.
- LSCO (low-speed clock output): it outputs LSI or LSE in all low-power modes.

Several prescalers allow AHB and APB frequencies configuration. The maximum frequency of the AHB and the APB clock domains is 144 MHz.

## 3.9 Clock recovery system (CRS)

The devices embed a special block that allows automatic trimming of the internal 144 MHz oscillator to guarantee its optimal accuracy over the whole device-operational range. This automatic trimming is based on the external synchronization signal. This signal is either derived from USB\_SOF signalization, from an LSE oscillator, from an external signal on the CRS\_SYNC pin or generated by user software. For faster lock-in during startup, automatic-trimming and manual-trimming action can be combined.

## 3.10 General-purpose inputs/outputs (GPIOs)

Each of the GPIO pins can be configured by software as output (push-pull or open-drain), as input (with or without pull-up or pull-down) or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog alternate functions.

After reset, all GPIOs are in Analog mode to reduce power consumption.

The I/Os alternate function configuration can be locked if needed following a specific sequence in order to avoid spurious writing to the I/Os registers.

## 3.11 Multi-AHB bus matrix

A 32-bit multi-AHB bus matrix interconnects all the masters (CPU, LPDMA1, LPDMA2) and the slave peripherals (flash memory, SRAMs, AHB, and APB). It also ensures a seamless and efficient operation even when several high-speed peripherals work simultaneously.

![Image](DS_stm32c562ke_artifacts/image_000017_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 3.12 Low-power direct memory access controller (LPDMA)

The low-power direct memory access (LPDMA) controller is a bus master and system peripheral. The LPDMA is used to perform programmable data transfers between memory-mapped peripherals and/or memories via linked-lists, under the control of an off-loaded CPU.

The LPDMA main features are:

- Single bidirectional AHB master
- Memory-mapped data transfers from a source to a destination:
- Peripheral to memory
- Memory to peripheral
- Memory to memory
- Peripheral to peripheral
- Transfers arbitration based on a 4-grade programmed priority at the channel level:
- One high-priority traffic class for time-sensitive channels (queue 3)
- Three low-priority traffic classes with a weighted round-robin allocation for non-time-sensitive channels (queues 0, 1, 2)
- Per channel event generation on any of the following events: transfer complete, half transfer complete, data transfer error, user setting error, link transfer error, completed suspension, and trigger overrun
- 12 concurrent LPDMA channels (8-channel LPDMA1, 4-channel LPDMA2):
- Intrachannel LPDMA transfers chaining via programmable linked-list into memory, supporting two execution modes: run-to-completion and link step mode
- Intrachannel and interchannel LPDMA transfers chaining via programmable LPDMA input triggers connection to LPDMA task completion events
- Per linked-list item within a channel:
- Separately programmed source and destination transfers
- Programmable data handling between source and destination: byte-based padding or truncation, sign extension, and left/right realignment
- Programmable number of data bytes to be transferred from the source, defining the block level
- Linear source and destination addressing: either fixed or contiguously incremented addressing, programmed at a block level, between successive single transfers
- Programmable LPDMA request and trigger selection
- Programmable LPDMA half-transfer and transfer-complete events generation
- Pointer to the next linked-list item and its data structure in memory, with automatic update of the LPDMA linked-list control registers
- Debug:
- Channel suspend and resume support
- Channel status reporting and event flags
- Privileged/unprivileged support:
- Support for privileged and unprivileged LPDMA transfers, independently at the channel level
- Privileged-aware AHB slave port

Table 2. LPDMA1 channels implementation and usage

| Channel x   | Hardware parameters   | Hardware parameters   |                                                                                                                                                                 |
|-------------|-----------------------|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Channel x   | dma_fifo_size[x]      | dma_addressing[x]     | Features                                                                                                                                                        |
| x = 0 to 7  | 0                     | 0                     | Channel x (x = 0 to 7) is implemented with: · no FIFO. Only a single source transfer cell is internally registered. · fixed/contiguously incremented addressing |

![Image](DS_stm32c562ke_artifacts/image_000018_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Table 3. LPDMA2 channels implementation and usage

| Channel x   |   Hardware parameters - dma_fifo_size[ x] |   Hardware parameters - dma_addressi ng[x] | Features Channel x (x = 0 to 3) is implemented with:                                                                |
|-------------|-------------------------------------------|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| x = 0 to 3  |                                         0 |                                          0 | · no FIFO. Only a single source transfer cell is internally registered. · fixed/contiguously incremented addressing |

Table 4. LPDMA1 and LPDMA2 autonomous mode and wake-up in low-power modes

| Feature   | Low-power modes        |
|-----------|------------------------|
| Wake-up   | LPDMA1/2 in Sleep mode |

## 3.13 Interrupts and events

## 3.13.1 Nested vectored interrupt controller (NVIC)

- 81 maskable interrupt channels (not including the 16 Cortex ® -M33 with FPU interrupt lines)
- 16 programmable priority levels (4 bits of interrupt priority used)
- Low-latency exception and interrupt handling
- Power management control
- Implementation of system control registers

The NVIC and the processor core interface are closely coupled, enabling low-latency interrupt processing and efficient processing of late-arriving interrupts. All interrupts, including the core exceptions, are managed by the NVIC.

## 3.13.2 Extended interrupt and event controller (EXTI)

The extended interrupts and event controller (EXTI) manages the individual CPU and system wake-up through configurable and direct event inputs. It provides wake-up requests to the power control and generates an interrupt request to the CPU NVIC and events to the CPU event input. For the CPU, an additional event generation block (EVG) is needed to generate the CPU event signal.

The EXTI wake-up requests allow the system to wake up from Stop modes.

The interrupt request and event request generation can also be used in Run modes.

The EXTI also includes the EXTI mux I/O port selection.

The EXTI main features are the following:

- 35 input events are supported.
- All event inputs allow the possibility to wake up the system.
- Events that do not have an associated wake-up flag in the peripheral have a flag in the EXTI and generate an interrupt to the CPU from the EXTI.
- Events can be used to generate a CPU wake-up event.

The asynchronous event inputs are classified into two groups:

![Image](DS_stm32c562ke_artifacts/image_000019_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

- Configurable events (signals from I/Os or peripherals able to generate a pulse), with the following features:
- Selectable active trigger edge
- Interrupt pending status register bits independent for the rising and falling edge
- Individual interrupt and event generation mask, used for conditioning the CPU wake-up, interrupt, and event generation
- Software trigger possibility
- EXTI I/O port selection
- Direct events (interrupt and wake-up sources from peripherals having an associated flag which requires to be cleared in the peripheral), with the following features:
- Fixed rising edge active trigger
- No interrupt pending status register bit in the EXTI (the interrupt pending status flag is provided by the peripheral generating the event)
- Individual interrupt and event generation mask, used to condition the CPU wake-up and event generation
- No software trigger possibility

## 3.14 Cyclic redundancy check calculation unit (CRC)

The cyclic redundancy check calculation unit (CRC) calculation unit is used to get a CRC code from 8-, 16-, or 32-bit data word and a generator polynomial.

Among other applications, CRC-based techniques are used to verify data transmission or storage integrity. In the scope of the functional safety standards, they offer a means of verifying the flash memory integrity. The CRC calculation unit helps compute a signature of the software during runtime, to be compared with a reference signature generated at link time and stored at a given memory location.

## 3.15 Analog-to-digital converter (ADC)

The devices embed up to two analog-to-digital converters (ADC).

- ADC1 and ADC2 are tightly coupled and can operate in dual mode (ADC1 is the master).

Each ADC consists of one 12-bit successive approximation analog-to-digital converter. Each ADC has up to 14 multiplexed channels. A/D conversion of the various channels can be performed in single, continuous, scan, or discontinuous mode. The result of the ADC is stored in a left-aligned or right-aligned (default configuration) 32-bit data register.

The ADCs are mapped on the AHB bus to allow fast data handling. The analog watchdog features allow the application to detect if the input voltage goes outside the user-defined high or low thresholds.

A built-in hardware oversampler improves analog performance while off-loading the related computational burden from the CPU. An efficient low-power mode is implemented to allow very low consumption at low frequency.

The ADC main features are:

![Image](DS_stm32c562ke_artifacts/image_000020_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

![Image](DS_stm32c562ke_artifacts/image_000021_a6a8ca4f7165a57714b371ccc709f0379402c7352a4a3ff4638f120e33887ab4.png)

- High-performance features:
- Up to two ADCs which can operate in dual mode
- ADC1 is connected to 12 external channels and two internal channels.
- ADC2 is connected to 14 external channels.
- 12, 10, 8, or 6-bit configurable resolution
- ADC conversion time independent from the AHB bus clock frequency
- Faster conversion time by lowering resolution
- AHB slave bus interface to allow fast data handling
- Channel-wise programmable sampling time
- Flexible sampling time control
- Fixed latency for a trigger to start of sampling
- Up to four injected channels (analog inputs assignment to regular or injected channels is fully configurable)
- Data alignment with in-built data coherency
- Data can be managed by DMA for regular channel conversions
- Four dedicated data registers for the injected channels
- Low-power features:
- Speed adaptive low-power mode to reduce ADC consumption when operating at low frequency
- Allows slow bus frequency application while keeping optimum ADC performance
- Provides automatic control to avoid ADC overrun in low AHB bus clock frequency application (autodelayed mode)
- Oversampler:
- 32-bit data register
- Oversampling ratio adjustable from 2 to 1024
- Programmable data right and left shifts
- Data preconditioning:
- Gain compensation
- Offset compensation
- Analog input channels:
- External analog inputs (per ADC): up to 14 GPIO pads
- One channel for the internal reference voltage (VREFINT)
- One channel for the internal temperature sensor (VSENSE)
- Start-of-conversion can be initiated:
- By software for both regular and injected conversions
- By hardware triggers with configurable polarity (internal timer events or GPIO input events) for both regular and injected conversions
- Conversion modes:
- Each ADC can convert a single channel or can scan a sequence of channels
- Single mode converts selected inputs once per trigger
- Continuous mode converts selected inputs continuously
- Discontinuous mode
- Interrupt generation at ADC ready, the end of sampling, the end of conversion (regular or injected), end of sequence conversion (regular or injected), analog watchdog 1, 2, or 3, or overrun events
- Three analog watchdogs per ADC
- ADC input range: VSSA ≤ VIN ≤ VREF+

![Image](DS_stm32c562ke_artifacts/image_000022_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

Table 5. ADC features

| ADC modes/features          | ADC1        | ADC2        |
|-----------------------------|-------------|-------------|
| Resolution                  | 12 bits     | 12 bits     |
| Maximum sampling-speed      | 2.25 Msps   | 2.25 Msps   |
| Hardware-offset calibration | X           | X           |
| Single-ended inputs         | X           |             |
| Injected channel conversion | X           |             |
| Oversampling                | up to x1024 | up to x1024 |
| Data register               | 32          | bits        |
| DMA support                 | X           |             |
| Offset compensation         | X           |             |
| Gain compensation           | X           |             |
| Number of analog watchdogs  |             | 3           |

## 3.15.1 Analog temperature sensor

The STM32C562xx embed an analog temperature sensor that generates a voltage VSENSE that varies linearly with temperature. The temperature sensor is internally connected to the ADC input channel that is used to convert the sensor output voltage into a digital value.

The sensor provides good linearity but it must be calibrated to obtain a good accuracy of the temperature measurement. As the offset of the temperature sensor varies from chip to chip due to process variation, the uncalibrated internal temperature sensor is suitable for applications that detect temperature changes only.

To improve the accuracy of the temperature sensor measurement, each device is individually factory-calibrated by STMicroelectronics. The temperature sensor factory calibration data are stored by STMicroelectronics in the system memory area, accessible in read-only mode.

## 3.15.2 Internal voltage reference (VREFINT)

The VREFINT provides a stable (bandgap) voltage output for the ADC and the comparator. It is internally connected to ADC input channel.

The precise voltage of VREFINT is individually measured for each part by STMicroelectronics during production test and stored in the system memory area. It is accessible in read-only mode.

## 3.16 Digital to analog converter (DAC)

The DAC module is a 12-bit, voltage output digital-to-analog converter. The DAC can be configured in 8- or 12-bit mode and can be used in conjunction with the DMA controller. In 12-bit mode, the data may be left-aligned or right-aligned.

An input reference pin, VREF+ (shared with others analog peripherals) is available for better resolution.

The DAC\_OUT1 pin can be used as general-purpose input/output (GPIO) when the DAC output is disconnected from the output pad and connected to the on chip peripheral. The DAC output buffer can be optionally enabled to allow a high drive output current. An individual calibration can be applied DAC output channel. The DAC output channels support a low-power mode, the sample and hold mode.

![Image](DS_stm32c562ke_artifacts/image_000023_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## The DAC main features are::

- Left or right data alignment in 12-bit mode
- Synchronized update capability
- Noise-wave and triangular-wave generation
- DMA capability for each channel including DMA underrun error detection
- Double-data DMA capability to reduce the bus activity
- External triggers for conversion
- DAC output-channel buffered/unbuffered modes
- Buffer offset calibration
- DAC output can be disconnected from the DAC\_OUTx output pin
- DAC output connection to on chip peripherals
- Sample and hold mode for low-power operation in Stop mode
- Voltage reference input from VREF+ pin

## 3.17 Low-power comparator (COMP)

The device embeds a low-power comparator (COMP). It can be used for a variety of functions including:

- Wake-up from low-power mode triggered by an analog signal
- Analog signal conditioning
- Cycle-by-cycle current control loop when combined with a PWM output from a timer

## The COMP main features are:

- Selectable inverting analog inputs:
- I/O pins
- DAC channel output
- Internal reference voltage and three submultiple values (1/4, 1/2, 3/4) provided by the scaler (buffered voltage divider)
- I/O pins selectable as noninverting analog inputs
- Programmable hysteresis
- Programmable speed/consumption
- Mapping of outputs to I/Os
- Redirection of outputs to timer inputs for triggering:
- Capture events
- OCREF\_CLR events (for cycle-by-cycle current control)
- Break events for fast PWM shutdowns
- Blanking of comparator outputs
- Interrupt generation capability with wake-up from Sleep and Stop modes (through the EXTI controller)
- Direct interrupt output to the CPU

## 3.18 True random number generator (RNG)

The RNG is a true random number generator that provides full entropy outputs to the application as 32-bit samples. It is composed of a live entropy source (analog) and an internal conditioning component.

The RNG is a NIST SP 800-90B compliant entropy source that can be used to construct a nondeterministic random bit generator (NDRBG).

The RNG can be certified NIST SP800-90B. It has also been tested using the German BSI statistical tests of AIS-31 (T0 to T8).

The RNG main features are the following:

![Image](DS_stm32c562ke_artifacts/image_000024_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

- The RNG delivers 32-bit true random numbers, produced by an analog entropy source conditioned by a NIST SP800-90B approved conditioning stage.
- It can be used as the entropy source to construct a nondeterministic random bit generator (NDRBG).
- In the default configuration, it produces four 32-bit random samples every 412 AHB clock cycles if fAHB &lt; fthreshold (256 RNG clock cycles otherwise).
- It embeds startup and NIST SP800-90B approved continuous health tests (repetition count and adaptive proportion tests), associated with specific error management.
- It can be disabled to reduce power consumption, or enabled with an automatic low power mode (default configuration).
- It has an AMBA ® AHB slave peripheral, accessible through 32-bit word single accesses only (else an AHB bus error is generated, and the write accesses are ignored).

## 3.19 AES hardware accelerator (AES)

The AES hardware accelerator (AES) encrypts or decrypts data in compliance with the advanced encryption standard (AES) defined by NIST.

AES supports ECB, CBC, CTR, GCM, GMAC, and CCM chaining modes for key sizes of 128 or 256 bits.

The peripheral supports DMA single transfers for incoming and outgoing data (two DMA channels are required). The AES main features are:

- Compliant with NIST FIPS publication 197 "Advanced encryption standard (AES)" (November 2001)
- Encryption and decryption with multiple chaining modes:
- Electronic codebook (ECB) mode
- Cipher block chaining (CBC) mode
- Counter (CTR) mode
- Galois counter mode (GCM)
- Galois message authentication code (GMAC) mode
- Counter with CBC-MAC (CCM) mode
- 128-bit data block processing, supporting cipher key lengths of 128-bit and 256-bit
- 51 or 75 clock cycle latency in ECB mode for processing one 128-bit block with, respectively, 128-bit or 256-bit key
- Integrated key scheduler to compute the last round key for ECB/CBC decryption
- 256-bit write-only registers for storing cryptographic keys (eight 32-bit registers)
- 128-bit registers for storing initialization vectors (four 32-bit registers)
- 32-bit buffer for data input and output
- Automatic data flow control supporting two direct memory access (DMA) channels, one for incoming data, one for processed data. Only single transfers are supported.
- Data-swapping logic to support 1-, 8-, 16-, or 32-bit data
- AMBA AHB slave peripheral, accessible through 32-bit word single accesses only. Other access types generate an AHB error, and other than 32-bit writes may corrupt the register content.
- Software (in CPU mode only, not in DMA mode) can suspend a message if AES needs to process another message with a higher priority, then resume the original message.

![Image](DS_stm32c562ke_artifacts/image_000025_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Table 6. AES features

| Modes or features (1)                | AES     |
|--------------------------------------|---------|
| ECB, CBC chaining                    | X       |
| CTR, CCM, GCM chaining               | X       |
| AES 128-bit ECB encryption in cycles | 51      |
| DHUK and BHK key selection           | -       |
| Resistant to side-channel attacks    | -       |
| Shared key between SAES and AES      | X       |
| Key sizes in bits                    | 128/256 |

1. X = supported.

## 3.20 HASH processor (HASH)

The hash processor is a fully compliant implementation of the secure hash algorithm (SHA-1, SHA-2 family) and the HMAC (keyed-hash message authentication code) algorithm. HMAC is suitable for applications requiring message authentication.

The hash processor computes FIPS (Federal Information Processing Standards) approved digests of lengths of 160, 224, and 256 bits for messages of any length less than 2 × 64 bits (for SHA-1, SHA-224, and SHA-256).

The HASH main features are:

- Suitable for data authentication applications, compliant with:
- Federal Information Processing Standards Publication FIPS PUB 180-4, Secure Hash Standard (SHA-1 and SHA-2 family)
- Federal Information Processing Standards Publication FIPS PUB 186-4, Digital Signature Standard (DSS)
- Internet Engineering Task Force (IETF) Request For Comments RFC 2104, HMAC: Keyed-Hashing for Message Authentication and Federal Information Processing Standards Publication FIPS PUB 198-1, The Keyed-Hash Message Authentication Code (HMAC)
- Fast computation of SHA-1, SHA2-224, SHA2-256:
- 82 (respectively 66) clock cycles for processing one 512-bit block of data using SHA-1 (respectively SHA-256) algorithm
- Support for HMAC mode with all supported algorithms
- Corresponding 32-bit words of the digest from consecutive message blocks are added to each other to form the digest of the whole message.
- Automatic 32-bit word swapping to comply with the internal little-endian representation of the input bit-string
- Supported word swapping format: bits, bytes, half-words, and 32-bit words
- Single 32-bit, write-only, input register associated with an internal input FIFO, corresponding to a 64-byte block size (16 × 32 bits)
- Automatic padding to complete the input bit string to fit the digest minimum block size
- AHB slave peripheral, accessible by 32-bit words only (else an AHB error is generated)
- 8 × 32-bit words (H0 to H15) for output message digest
- Automatic data flow control supporting direct memory access (DMA) using one channel
- Support for both single and fixed DMA burst transfers of four words
- Interruptible message digest computation, on a per-block basis
- Reloadable digest registers
- Hashing computation suspend/resume mechanism, including DMA

![Image](DS_stm32c562ke_artifacts/image_000026_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 3.21 Timers and watchdogs

The devices include two advanced control timers, up to eleven general-purpose timers, two basic timers, two low-power timers, two watchdog timers, and one SysTick timer.

The table below compares the features of the advanced control, general-purpose and basic timers.

Table 7. Timer feature comparison

| Timer type       | Timer        | Counter resolution   | Counter type       | Prescaler factor                | DMA request generation   |   Capture / compare channels | Complementary outputs   |
|------------------|--------------|----------------------|--------------------|---------------------------------|--------------------------|------------------------------|-------------------------|
| Advanced control | TIM1, TIM8   | 16 bits              | Up, down, Up/ down | Any integer between 1 and 65536 | Yes                      |                            4 | 4                       |
| General- purpose | TIM2, TIM5   | 32 bits              | Up, down, Up/ down | Any integer between 1 and 65536 | Yes                      |                            4 | No                      |
| General- purpose | TIM12        | 16 bits              | Up                 | Any integer between 1 and 65536 | No                       |                            2 | No                      |
| General- purpose | TIM15        | 16 bits              | Up, down, Up/ down | Any integer between 1 and 65536 | Yes                      |                            2 | 1                       |
| General- purpose | TIM16, TIM17 | 16 bits              | Up, down, Up/ down | Any integer between 1 and 65536 | Yes                      |                            1 | No                      |
| Basic            | TIM6, TIM7   | 16 bits              | Up                 | Any integer between 1 and 65536 | Yes                      |                            0 | No                      |

## 3.21.1 Advanced-control timers (TIM1/TIM8)

The advanced-control timers (TIM1/TIM8) consist of a 16-bit autoreload counter driven by a programmable prescaler.

They may be used for various purposes, including measuring the pulse lengths of input signals (input capture) or generating output waveforms (output compare, PWM, complementary PWM with dead-time insertion).

Pulse lengths and waveform periods can be modulated from a few microseconds to several milliseconds using the timer prescaler and the RCC clock controller prescalers.

## TIM1/TIM8 timer features include:

- 16-bit up, down, up/down autoreload counter
- 16-bit programmable prescaler allowing dividing (also "on the fly") the counter clock frequency by any factor from 1 to 65536
- Seven independent channels for:
- Input capture (except channels 5, 6, and 7)
- Output compare
- PWM generation (edge- and center-aligned mode)
- One-pulse mode output
- Complementary outputs with programmable dead-time
- Synchronization circuit to control the timer with external signals and to interconnect several timers together
- Repetition counter to update the timer registers only after a given number of cycles of the counter
- Two break inputs to put the timer's output signals in a safe user-selectable configuration
- Interrupt/DMA generation on the following events:
- Update: counter overflow/underflow, counter initialization (by software or internal/external trigger)
- Trigger event (counter start, stop, initialization, or count by internal/external trigger)
- Input capture
- Output compare
- Incremental encoders, quadrature encoders, and hall-sensors support
- Trigger input for external clock or cycle-by-cycle current management
- ADC synchronization for jitter-free sampling points

![Image](DS_stm32c562ke_artifacts/image_000027_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 3.21.2 General-purpose timers (TIM2/TIM5/TIM12/TIM15/TIM16/TIM17)

The general-purpose timers (TIMx) consist of a 16-bit or 32-bit autoreload counter driven by a programmable prescaler.

They can be used for various purposes, including measuring the pulse lengths of input signals (input capture) or generating output waveforms (output compare and PWM).

Pulse lengths and waveform periods can be modulated from a few microseconds to several milliseconds using the timer prescaler and the RCC clock controller prescalers.

General-purpose TIMx timer features include:

- 16-bit or 32-bit up, down, up/down autoreload counter
- 16-bit programmable prescaler used to divide (also "on the fly") the counter clock frequency by any factor between 1 and 65535
- Up to four independent channels for:
- Input capture
- Output compare
- PWM generation (edge- and center-aligned modes)
- One-pulse mode output
- Synchronization circuit to control the timer with external signals and to interconnect several timers
- Interrupt/DMA generation on the following events:
- Update: counter overflow/underflow, counter initialization (by software or internal/external trigger)
- Trigger event (counter start, stop, initialization, or count by internal/external trigger)
- Input capture
- Output compare
- Supports incremental (quadrature) encoder and hall-sensor circuitry for positioning purposes
- Trigger input for external clock or cycle-by-cycle current management
- ADC synchronization for jitter-free sampling points

## 3.21.3 Basic timers (TIM6/TIM7)

The basic timers (TIM6/TIM7) consist of a 16-bit autoreload counter driven by a programmable prescaler. They can be used as generic timers for time-base generation.

The basic timer can also be used for triggering the digital-to-analog converter. This is done with the trigger output of the timer.

The timers are completely independent and do not share any resources.

Basic timer (TIM6/TIM7) features include:

- 16-bit autoreload upcounter
- 16-bit programmable prescaler used to divide (also "on the fly") the counter clock frequency by any factor between 1 and 65535
- Synchronization circuit to trigger the DAC
- Interrupt/DMA generation on the update event: counter overflow
- ADC synchronization for jitter-free sampling points

## 3.21.4 Low-power timers (LPTIM1)

The LPTIM is a 16-bit timer that benefits from the ultimate developments in power consumption reduction. Thanks to its diversity of clock sources, the LPTIM can keep running in all power modes except for Standby mode. Given its capability to run even with no internal clock source, the LPTIM can be used as a pulse counter, which can be useful in some applications. The LPTIM capability to wake up the system from low-power modes makes it suitable to realize timeout functions with extremely low-power consumption.

![Image](DS_stm32c562ke_artifacts/image_000028_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

The low-power timer supports the following features:

- 16-bit up counter with 16-bit auto reload register
- 3-bit prescaler with eight possible dividing factors (1, 2, 4, 8, 16, 32, 64, 128)
- Selectable clock
- Internal clock sources: LSE, LSI, HSI, or APB clock
- External clock source over LPTIM input (working with no LP oscillator running, used by pulse counter application)
- 16-bit ARR auto reload register
- 16-bit capture/compare register
- Continuous/one-shot mode
- Selectable software/hardware input trigger
- Programmable digital glitch filter
- Configurable output: pulse, PWM
- Configurable I/O polarity
- Encoder mode
- Repetition counter
- Up to two independent channels for:
- Input capture
- PWM generation (edge-aligned mode)
- One-pulse mode output
- Interrupt generation on ten events
- DMA request generation on the following events:
- Update event
- Input capture

## 3.21.5 Independent watchdog (IWDG)

The independent watchdog (IWDG) peripheral offers a high safety level due to its capability to detect malfunctions caused by software or hardware failures.

The IWDG is clocked by an independent clock and remains active even if the main clock fails.

Additionally, the watchdog function is performed in the VDD voltage domain, allowing the IWDG to remain functional even in low-power modes.

The IWDG main features are:

- 12-bit down-counter
- Dual voltage domain, thus enabling operation in low-power modes
- Independent clock
- Early wake-up interrupt generation
- Reset generation:
- In case of timeout
- In case of refresh outside the expected window

## 3.21.6 Window watchdog (WWDG)

The system window watchdog (WWDG) is used to detect the occurrence of a software fault, usually generated by external interference or unforeseen logical conditions, which causes the application program to abandon its normal sequence.

The watchdog circuit generates a reset on the expiry of a programmed time period unless the program refreshes the contents of the down-counter before the T6 bit is cleared. A reset is also generated if the 7-bit down-counter value (in the control register) is refreshed before the down-counter reaches the window register value. This implies that the counter must be refreshed in a limited window.

The WWDG clock is prescaled from the APB clock and has a configurable time window that can be programmed to detect abnormally late or early application behavior.

The WWDG is best suited for applications requiring the watchdog to react within an accurate timing window.

The WWDG main features are:

![Image](DS_stm32c562ke_artifacts/image_000029_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

- Programmable free-running down-counter
- Conditional reset:
- Reset (if watchdog activated) when the down-counter value becomes lower than 0x40
- Reset (if watchdog activated) if the down-counter is reloaded outside the window
- Early wake-up interrupt (EWI): triggered (if enabled and the watchdog activated) when the down-counter is equal to 0x40

## 3.21.7 SysTick timer

The Cortex ® -M33 embeds one SysTick timer.

This timer is dedicated to real-time operating systems, but can also be used as a standard down counter. It features:

- A 24-bit down counter
- Auto reload capability
- Maskable system interrupt generation when the counter reaches 0
- Programmable clock source

## 3.22 Real-time clock (RTC), tamper and backup registers

## 3.22.1 Real-time clock (RTC)

The real-time clock (RTC) supports the following features:

- Calendar with subsecond, seconds, minutes, hours (12 or 24 format), weekday, date, month, year, in BCD (binary-coded decimal) format
- Binary mode with 32-bit free-running counter
- Automatic correction for 28, 29 (leap year), 30, and 31 days of the month
- Two programmable alarms
- On-the-fly correction from 1 to 32767 RTC clock pulses. This can be used to synchronize it with a controller clock.
- Reference clock detection: a more precise second source clock (50 or 60 Hz) can be used to enhance the calendar precision.
- Digital calibration circuit with 0.95 ppm resolution, to compensate for quartz crystal inaccuracy
- Timestamp feature that can be used to save the calendar content. This function can be triggered by an event on the timestamp pin, or by a tamper event.
- 17-bit auto-reload wake-up timer (WUT) for periodic events with programmable resolution and period
- Privilege protection support:
- Alarm A, alarm B, wake-up timer, and timestamp individual privileged protection

The RTC is functional in all low-power modes when it is clocked by the LSE.

All RTC events (alarm, wake-up timer, timestamp) can generate an interrupt and wake up the device from the low-power modes.

## 3.22.2 Tamper and backup registers (TAMP)

The antitamper detection circuit is used to protect sensitive data from external attacks. Thirty-two 32-bit backup registers are retained in all low-power modes. The backup registers, as well as other secrets in the device, are protected by this antitamper detection circuit with three tamper pins and six internal tampers. The external tamper pins can be configured for edge detection or level detection with or without filtering.

The TAMP main features are:

![Image](DS_stm32c562ke_artifacts/image_000030_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

![Image](DS_stm32c562ke_artifacts/image_000031_a6a8ca4f7165a57714b371ccc709f0379402c7352a4a3ff4638f120e33887ab4.png)

- A tamper detection can optionally erase the backup registers, SRAM2, ICACHE, and cryptographic peripherals. The device resources protected by tamper are named "device secrets".
- 32 × 32-bit backup registers
- Up to three tamper pins for three external tamper detection events:
- Passive tampers: Ultralow-power edge or level detection with internal pull-up hardware management
- Configurable digital filter
- Six internal tamper events to protect against transient attacks
- Each tamper can be configured in two modes:
- Confirmed mode: immediate erase of secrets on tamper detection, including backup registers erase
- Potential mode: most of the secrets erase following a tamper detection are launched by software
- Any tamper detection can generate an RTC timestamp event
- Tamper configuration and backup registers privilege protection

## 3.23 Inter-integrated circuit interface (I2C)

The device embeds two I2C interfaces. Refer to Table 8 for feature implementation.

The I 2 C bus interface handles communications between the microcontroller and the serial I 2 C bus. It controls all I 2 C bus-specific sequencing, protocol, arbitration, and timing.

It supports Standard-mode (Sm), Fast-mode (Fm), and Fast-mode Plus (Fm+).

The I2C peripheral is also system management bus (SMBus) and power management bus (PMBus ® ) compatible. It can use DMA to reduce the CPU load.

The I²C peripheral supports:

- I²C-bus specification rev03 compatibility:
- Controller and target modes
- Multicontroller capability
- Standard-mode (up to 100 kHz)
- Fast-mode (up to 400 kHz)
- Fast-mode Plus (up to 1 MHz)
- 7-bit and 10-bit addressing mode
- Multiple 7-bit target addresses (2 addresses, 1 with configurable mask)
- All 7-bit addresses acknowledge mode
- General call
- Programmable setup and hold times
- Easy-to-use event management
- Clock stretching (optional)
- 1-byte buffer with DMA capability
- Programmable analog and digital noise filters
- SMBus specification rev 3.0 compatibility:
- Hardware PEC (packet error checking) generation and verification with ACK control
- Command and data acknowledge control
- Address resolution protocol (ARP) support
- Host and device support - SMBus alert
- Timeouts and idle condition detection
- PMBus rev 1.3 standard compatibility
- Independent clock
- Wake-up from Stop mode on address match

![Image](DS_stm32c562ke_artifacts/image_000032_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

Table 8. I2C implementation

| Features (1)                                                       | I2C1   | I2C2   |
|--------------------------------------------------------------------|--------|--------|
| Standard-mode (up to 100 Kbit/s)                                   | X      | X      |
| Fast mode (up to 400 Kbit/s)                                       | X      | X      |
| Fast mode plus (Fm+) with 20 mA output drive I/Os (up to 1 Mbit/s) | X      | X      |
| Programmable analog and digital noise filters                      | X      | X      |
| SMBus/PMBus hardware support                                       | X      | X      |
| Independent clock                                                  | X      | X      |
| Wake-up capability                                                 | X      | X      |

1. X = supported.

## 3.24 Improved inter-integrated circuit interface (I3C)

The I3C interface handles communication between this device and others, such as sensors and the host processor, connected on an I3C bus.

An I3C bus is a two-wire, serial single-ended, multidrop bus, intended to improve a legacy I 2 C bus.

The I3C SDR-only peripheral implements all the features required by the MIPI ® I3C specification v1.1. It can control all I3C bus-specific sequencing, protocol, arbitration, and timing, and can act as a controller (formerly known as master) or as a target (formerly known as slave). When acting as a controller, the I3C peripheral improves the features of the I2C interface while preserving some backward compatibility: it allows an I 2 C target to operate on an I3C bus in legacy I 2 C fast mode (Fm) or legacy I 2 C fast mode plus (Fm+), provided that the latter does not perform clock stretching. The I3C peripheral can be used with DMA to offload the CPU.

The I3C peripheral supports:

![Image](DS_stm32c562ke_artifacts/image_000033_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

![Image](DS_stm32c562ke_artifacts/image_000034_a6a8ca4f7165a57714b371ccc709f0379402c7352a4a3ff4638f120e33887ab4.png)

- MIPI ® I3C specification v1.1, as:
- I3C SDR-only primary controller
- I3C SDR-only secondary controller
- I3C SDR-only target
- I3C SCL bus clock frequency up to 12.5 MHz
- Registers configuration from the host application via the APB target port
- Queued data transfers:
- Transmit FIFO (TX-FIFO) for data bytes/words to be transmitted on the I3C bus
- Receive FIFO (RX-FIFO) for received data bytes/words on the I3C bus
- For each FIFO, optional DMA mode with a dedicated DMA channel
- Queued control/status transfers, when controller:
- Control FIFO (C-FIFO) for control words to be sent on the I3C bus
- Optional status FIFO (S-FIFO) for status words as received on the I3C bus
- For each FIFO, optional DMA mode with a dedicated DMA channel
- Messages:
- Legacy I²C read/write messages to legacy I 2 C targets in Fm/Fm+
- I3C SDR read/write private messages
- I3C SDR broadcast CCC messages
- I3C SDR read/write direct CCC messages
- Frame-level management, when controller:
- Optional C-FIFO and TX-FIFO preload
- Multiple messages encapsulation
- Optional arbitrable header generation on the I3C bus
- HDR exit pattern generation on the I3C bus for error recovery
- Programmable bus timing, when controller:
- SCL high and low period
- SDA hold time
- Bus free (minimum) time
- Bus available/idle condition time
- Clock stall time
- Target-initiated requests management:
- Simultaneous support up to four targets, when controller
- In-band interrupts, with programmable IBI payload (up to four bytes), with pending read notification support
- Bus control request, with recovery flow support and hand-off delay
- Hot-join mechanism
- HDR exit pattern detection, when target
- Bus error management:
- CEx with x = 0, 1, 2, 3 when controller
- TEx with x = 0, 1, ... , 6 when target
- Bus control switch error and recovery
- Target reset
- Individual programmable event-based management:
- Per-event identification with flag reporting and clear control
- Host application notification via flag polling, and/or via interrupt with a per-event programmable enable
- Error type identification

![Image](DS_stm32c562ke_artifacts/image_000035_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

- Wake-up from Stop mode(s), as controller:
- On an in-band interrupt without payload
- On a hot-join request
- On a controller-role request
- Wake-up from Stop mode(s), as target:
- On a reset pattern
- On a missed start
- Multiclock domain management:
- Separate APB clock and kernel clock, driven from independently programmed clock sources via the RCC, in addition to SCL clock
- Minimum operating frequency for the kernel clock and the APB clock vs. the application-driven SCL clock

Table 9. I3C peripheral controller/target features versus MIPI ® v1.1

| Features (1)                        | MIPI ® I3C v1.1   | I3C peripheral when controller   | I3C peripheral when target   | Comments                                                                                                                      |
|-------------------------------------|-------------------|----------------------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| I3CSDR message                      | X                 | X                                | X                            | -                                                                                                                             |
| Legacy I 2 C message (Fm/Fm+)       | X                 | X                                | -                            | Mandatory when controller and the I3C bus is mixed with (external) legacy I 2 C target(s). Optional in MIPI v1.1 when target. |
| HDR DDR message                     | X                 | -                                | -                            | Optional in MIPI v1.1                                                                                                         |
| HDR-TSL/TSP, HDR-BT                 | X                 | -                                | -                            | Optional in MIPI v1.1                                                                                                         |
| Dynamic address assignment          | X                 | X                                | X                            | -                                                                                                                             |
| Static address                      | X                 | X                                | -                            | No (intended) support of I3C peripheral as a target on an I 2 C bus.                                                          |
| Grouped addressing                  | X                 | X                                | -                            | Optional in MIPI v1.1                                                                                                         |
| CCCs                                | X                 | X                                | X                            | Mandatory CCCs and some optional CCCs are supported.                                                                          |
| Error detection and recovery        | X                 | X                                | X                            | -                                                                                                                             |
| In-band interrupt (with MDB)        | X                 | X                                | X                            | -                                                                                                                             |
| Secondary controller                | X                 | X                                | X                            | -                                                                                                                             |
| Hot-join mechanism                  | X                 | X                                | X                            | -                                                                                                                             |
| Target reset                        | X                 | X                                | X                            | -                                                                                                                             |
| Synchronous timing control          | X                 | X                                | -                            | Optional in MIPI v1.1                                                                                                         |
| Asynchronous timing control 0       | X                 | X                                | -                            | Optional in MIPI v1.1                                                                                                         |
| Asynchronous timing control 1, 2, 3 | X                 | -                                | -                            | Optional in MIPI v1.1                                                                                                         |
| Device-to-device tunneling          | X                 | X                                | -                            | Optional in MIPI v1.1                                                                                                         |
| Multilane data transfer             | X                 | X                                | -                            | Optional in MIPI v1.1                                                                                                         |
| Monitoring device early termination | X                 | -                                | -                            | Optional in MIPI v1.1                                                                                                         |

1. X = supported.

![Image](DS_stm32c562ke_artifacts/image_000036_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 3.25 Universal synchronous/asynchronous receiver transmitter (USART/UART) and low-power universal asynchronous receiver transmitter (LPUART)

The devices have four embedded universal synchronous receiver transmitters (USART1/2/3), three universal asynchronous receiver transmitters (UART4/5), and one low-power universal asynchronous receiver transmitter (LPUART1).

Table 10. USART, UART, and LPUART features

| Features (1)                                 | USART1/2/3       | UART4/5          | LPUART1          |
|----------------------------------------------|------------------|------------------|------------------|
| Hardware flow control for modem              | X                | X                | X                |
| Continuous communication using DMA           | X                | X                | X                |
| Multiprocessor communication                 | X                | X                | X                |
| Synchronous mode (controller/target)         | X                | -                | -                |
| Smartcard mode                               | X                | -                | -                |
| Single-wire half-duplex communication        | X                | X                | X                |
| IrDA SIR ENDEC block                         | X                | X                | -                |
| LIN mode                                     | X                | X                | -                |
| Dual-clock domain and wake-up from Stop mode | X (2)            | X (2)            | X (2)            |
| Receiver timeout interrupt                   | X                | X                | -                |
| Modbus communication                         | X                | X                | -                |
| Autobaud rate detection                      | X                | X                | -                |
| Driver enable                                | X                | X                | X                |
| USART data length                            | 7, 8, and 9 bits | 7, 8, and 9 bits | 7, 8, and 9 bits |
| Tx/Rx FIFO                                   | X                | X                | X                |
| Tx/Rx FIFO size                              | 8 bytes          | 8 bytes          | 8 bytes          |

1. X = supported.

2. Wake-up supported from Stop mode.

## 3.25.1 Universal synchronous/asynchronous receiver transmitter (USART/UART)

The USART offers a flexible means to perform full-duplex data exchange with external equipment requiring an industry standard NRZ asynchronous serial data format. A very wide range of baud rates can be achieved through a fractional baud rate generator.

The USART supports both synchronous one-way and half-duplex single-wire communications, as well as LIN (local interconnection network), Smartcard protocol, IrDA (infrared data association) SIR ENDEC specifications, and modem operations (CTS/RTS). Multiprocessor communications are also supported.

High-speed data communications are possible by using the DMA (direct memory access) for multibuffer configuration.

![Image](DS_stm32c562ke_artifacts/image_000037_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## The USART main features are:

- Full-duplex asynchronous communication
- NRZ standard format (mark/space)
- Configurable oversampling method by 16 or 8 to achieve the best compromise between speed and clock tolerance
- Baud rate generator systems
- Two internal FIFOs for transmit and receive data
- Each FIFO can be enabled/disabled by software and come with a status flag.
- A common programmable transmit and receive baud rate
- Dual-clock domain with dedicated kernel clock for peripherals independent from PCLK
- Auto baud rate detection
- Programmable data word length (7, 8, or 9 bits)
- Programmable data order with MSB-first or LSB-first shifting
- Configurable stop bits (one or two stop bits)
- Synchronous controller/target mode and clock output/input for synchronous communications
- SPI controller transmission underrun error flag
- Single-wire half-duplex communications
- Continuous communications using DMA
- Received/transmitted bytes are buffered in reserved SRAM using centralized DMA
- Separate enable bits for transmitter and receiver
- Separate signal polarity control for transmission and reception
- Swappable Tx/Rx pin configuration
- Hardware flow control for modem and RS-485 transceiver
- Communication control/error detection flags
- Parity control:
- Transmits parity bit
- Checks parity of received data byte
- Interrupt sources with flags
- Multiprocessor communications: wake-up from Mute mode by idle line detection or address mark detection
- Wake-up from Stop capability
- LIN controller synchronous break send capability and LIN target break detection capability
- 13-bit break generation and 10/11-bit break detection when USART is hardware configured for LIN
- IrDA SIR encoder decoder supporting 3/16-bit duration for Normal mode
- Smartcard mode
- Supports the T = 0 and T = 1 asynchronous protocols for smartcards as defined in the ISO/ IEC 7816-3 standard
- 0.5 and 1.5 stop bits for Smartcard operation
- Support for Modbus communication
- Timeout feature
- CR/LF character recognition

## 3.25.2 Low-power universal asynchronous receiver transmitter (LPUART)

The LPUART is a UART, which enables bidirectional UART communications with a limited power consumption. Only a 32.768 kHz LSE clock is required to enable UART communications up to 9600 bauds. Higher baud rates can be reached when the LPUART is clocked by clock sources different from the LSE clock.

Even when the microcontroller is in low-power mode, the LPUART can wait for an incoming UART frame while having an extremely low energy consumption. The LPUART includes all necessary hardware support to make asynchronous serial communications possible with minimum power consumption.

It supports half-duplex single-wire communications and modem operations (CTS/RTS).

It also supports multiprocessor communications. The direct memory access (DMA) can be used for data transmission/reception.

![Image](DS_stm32c562ke_artifacts/image_000038_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## The LPUART main features are:

- Full-duplex asynchronous communications
- NRZ standard format (mark/space)
- Programmable baud rate
- From 300 bauds to 9600 bauds using a 32.768 kHz clock source
- Higher baud rates can be achieved by using a higher frequency clock source
- Two internal FIFOs to transmit and receive data Each FIFO can be enabled/disabled by software and come with status flags for FIFOs states.
- Dual-clock domain with dedicated kernel clock for peripherals independent from PCLK
- Programmable data word length (7 or 8 or 9 bits)
- Programmable data order with MSB-first or LSB-first shifting
- Configurable stop bits (one or two stop bits)
- Single-wire half-duplex communications
- Continuous communications using DMA
- Received/transmitted bytes are buffered in reserved SRAM using centralized DMA
- Separate enable bits for transmitter and receiver
- Separate signal polarity control for transmission and reception
- Swappable Tx/Rx pin configuration
- Hardware flow control for modem and RS-485 transceiver
- Transfer detection flags:
- Receive buffer full
- Transmit buffer empty
- Busy and end of transmission flags
- Parity control:
- Transmits parity bit
- Checks parity of received data byte
- Four error detection flags:
- Overrun error
- Noise detection
- Frame error
- Parity error
- Interrupt sources with flags
- Multiprocessor communications: wake-up from Mute mode by idle line detection or address mark detection
- Wake-up from Stop mode

## 3.26 Serial peripheral interface (SPI)/Inter-integrated sound interfaces (I2S)

The devices embed three serial peripheral interfaces (SPI) that can be used to communicate with external devices while using the specific synchronous protocol. The SPI protocol supports half-duplex, full-duplex, and simplex synchronous, serial communication with external devices.

Table 11. SPI features

| SPI feature                | SPI2S1, SPI2S2, SPI2S3 (full feature set instances)   |
|----------------------------|-------------------------------------------------------|
| Data size                  | Configurable from 4 to 32-bit                         |
| CRC computation            | CRC polynomial length configurable from 5 to 32-bit   |
| Size of FIFOs              | 16 × 8-bit                                            |
| Number of transferred data | Unlimited, expandable                                 |
| I2S feature                | Yes                                                   |

![Image](DS_stm32c562ke_artifacts/image_000039_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

The serial peripheral interface (SPI) can be used to communicate with external devices while using the specific synchronous protocol. The SPI protocol supports half-duplex, full-duplex, and simplex synchronous, serial communication with external devices. The interface can be configured as master or slave and can operate in multimaster or multislave configurations. The device configured as master provides a communication clock (SCK) to the slave device. The slave select (SS) and ready (RDY) signals can be applied optionally just to set up communication with a specific slave and to ensure it handles the data flow properly. The Motorola ® data format is used by default, but some other specific modes are supported as well.

The SPI main features are:

- Full-duplex synchronous transfers on three lines
- Half-duplex synchronous transfer on two lines (with bidirectional data line)
- Simplex synchronous transfers on two lines (with unidirectional data line)
- From 4-bit up to 32-bit data size selection
- Multimaster or multislave mode capability
- Dual clock domain, the peripheral kernel clock is independent from the APB bus clock
- Baud rate prescaler up to kernel frequency/2 or bypass from RCC in master mode
- Protection of configuration and setting
- Hardware or software management of SS for both master and slave
- Adjustable minimum delays between data and between SS and data flow
- Configurable SS signal polarity and timing, MISO × MOSI swap capability
- Programmable clock polarity and phase
- Programmable data order with MSB-first or LSB-first shifting
- Programmable number of data within a transaction to control SS and CRC
- Dedicated transmission and reception flags with interrupt capability
- SPI Motorola and TI format support
- Hardware CRC can verify the integrity of the communication at the end of a transaction by:
- Adding CRC value in Tx mode
- Automatic CRC error checking for Rx mode
- Error detection with interrupt capability in case of data overrun, CRC error, data underrun, mode fault, and frame error, depending on the operating mode
- Two 8-bit width embedded Rx and Tx FIFOs (FIFO size depends on instance)
- Configurable FIFO thresholds (data packing)
- Capability to handle data streams by system DMA controller
- Configurable behavior at slave underrun condition (support of cascaded circular buffers)
- Optional status pin RDY signaling that the slave device is ready to handle the data flow

The I2S main features are:

![Image](DS_stm32c562ke_artifacts/image_000040_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

- Full duplex communication
- Simplex communication (only transmitter or receiver)
- Master or slave operations
- 8-bit programmable linear prescaler
- Data length can be 16, 24, or 32 bits
- Channel length can be 16 or 32 in master, any value in slave
- Programmable clock polarity
- Error flags signaling for improved reliability: Underrun, overrun, and frame errors
- Embedded Rx and Tx FIFOs
- Supported I2S protocols:
- I2S Philips standard
- MSB-justified standard (left-justified)
- LSB-justified standard (right-justified)
- PCM standard (with short and long frame synchronization)
- Data ordering programmable (LSB or MSB first)
- DMA capability for transmission and reception
- Master clock can be output to drive an external audio component:
- FMCK = 256 × FWS for all I2S modes
- FMCK = 128 × FWS for all PCM modes

## 3.27 Controller area network (FDCAN)

The controller area network (CAN) subsystem consists of one CAN module, a shared message RAM memory, and a configuration block.

The modules (FDCAN) are compliant with ISO 11898-1: 2015 (CAN protocol specification version 2.0 part A, B) and CAN FD protocol specification version 1.0.

A 0.8-Kbyte message RAM implements filters, receives FIFOs, transmits event FIFOs, and transmits FIFOs.

The FDCAN main features are:

- Conform with CAN protocol version 2.0 part A, B, and ISO 11898-1: 2015, -4
- CAN FD with maximum 64 data bytes supported
- CAN error logging
- AUTOSAR and J1939 support
- Improved acceptance filtering
- Two receive FIFOs of three payloads each (up to 64 bytes per payload)
- Separate signaling on reception of high priority messages
- Configurable transmit FIFO/queue of three payloads (up to 64 bytes per payload)
- Configurable transmit event FIFO
- Programmable loop-back test mode
- Maskable module interrupts
- Two clock domains: APB bus interface and CAN core kernel clock
- Power-down support

## 3.28 Universal serial bus full-speed host/device interface (USB)

The USB peripheral implements an interface between a full-speed USB 2.0 bus and the APB2 bus. USB suspend and resume are supported, which permits stopping the device clocks for low-power consumption.

The USB main features are:

![Image](DS_stm32c562ke_artifacts/image_000041_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

- USB specification version 2.0 full-speed compliant
- Supports both host and device modes
- Configurable number of endpoints from 1 to 8
- Dedicated packet buffer memory (SRAM) of 2048 bytes
- Cyclic redundancy check (CRC) generation/checking, non-return-to-zero inverted (NRZI) encoding/ decoding, and bit-stuffing
- Isochronous transfers support
- Double-buffered bulk/isochronous endpoint/channel support
- USB suspend and resume operations
- Frame-locked clock pulse generation
- USB 2.0 link power management support (device mode only)
- Battery charging specification revision 1.2 support (device mode only)
- USB connect/disconnect capability (controllable embedded pull-up resistor on USB\_DP line)

## 3.29 Development support

## 3.29.1 Serial-wire/JTAG debug port (SWJ-DP)

The Arm ® SWJ-DP interface is embedded and is a combined JTAG and serial-wire debug port that enables either a serial wire debug or a JTAG probe to be connected to the target.

Debug is performed using two pins only instead of five required by the JTAG (JTAG pins can be reused as GPIO with alternate function): the JTAG TMS and TCK pins are shared with SWDIO and SWCLK, respectively, and a specific sequence on the TMS pin is used to switch between JTAG-DP and SW-DP.

## 3.29.2 Embedded Trace Macrocell ™

The Arm ® Embedded Trace Macrocell ™ (ETM) provides a greater visibility of the instruction and data flow inside the CPU core by streaming compressed data at a very high rate from the devices through a small number of ETM pins to an external hardware trace port analyzer (TPA) device.

Real-time instruction and data flow activity be recorded and then formatted for display on the host computer that runs the debugger software. TPA hardware is commercially available from common development tool vendors.

The ETM operates with third party debugger software tools.

![Image](DS_stm32c562ke_artifacts/image_000042_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 4 Pinouts/ballouts, pin description, and alternate functions

## 4.1 Pinout/ballout schematics

Figure 3. LQFP32 pinout

Package top view

Figure 4. UFQFPN32 pinout

![Image](DS_stm32c562ke_artifacts/image_000043_a4479f26835c58989de1575c08c4f9135db1ed23b1f276a95bcdfc42c7e9704c.png)

Package top view

![Image](DS_stm32c562ke_artifacts/image_000044_2e38c8c94b7811feb3bfd63a4052121b94f508245f38d447f908cf1781a6ac09.png)

Note: There is an exposed die pad on the underside of the UFQFPN package. This backside pad must be connected and soldered to PCB ground.

DT74256V2

Figure 5. LQFP48 pinout

![Image](DS_stm32c562ke_artifacts/image_000045_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

## Package top view

Figure 6. UFQFPN48 pinout

![Image](DS_stm32c562ke_artifacts/image_000046_2ab31a893dce6cf54f5dd6d8b8724c8009a080375295e1cbdf3f1e6f1d3c4561.png)

Package top view

![Image](DS_stm32c562ke_artifacts/image_000047_02bd445fb878f5b44d522b772b1112893baf39030e565da9c34b8ec61ced4aec.png)

Note: There is an exposed die pad on the underside of the UFQFPN package. This backside pad must be connected and soldered to PCB ground.

DT74259V1

Figure 7. LQFP64 pinout

![Image](DS_stm32c562ke_artifacts/image_000048_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Package top view

Figure 8. LQFP64 alternative pinout

![Image](DS_stm32c562ke_artifacts/image_000049_6c5e5758f554cc1a2db507a7b534fe5e0725b716324d8f133a3fa9597178eb73.png)

Package top view

![Image](DS_stm32c562ke_artifacts/image_000050_5f3b869d3bdf7100fffd2aa475deadefc3a81bea9b58ba7aa00cc5a9001c79ae.png)

Note: Pinout for STM32C55xRxTxJ part number.

DT76174V1

Figure 9. LQFP80 pinout

![Image](DS_stm32c562ke_artifacts/image_000051_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Package top view

![Image](DS_stm32c562ke_artifacts/image_000052_d64e68b176fb261ca03f06a1a185636751ec38ad1a8acfd2c82919505808c90a.png)

Figure 10. LQFP100 pinout

![Image](DS_stm32c562ke_artifacts/image_000053_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

Package top view

![Image](DS_stm32c562ke_artifacts/image_000054_a26a2b175ed496075f9848ef75a6b29b5d249fc29c6a4b1e822243408a28fa60.png)

## 4.2 Pin description

Table 12. Legend/abbreviations used in the pinout table

| Name                                                             | Abbreviation Definition Unless otherwise specified in   | Pin name brackets below the pin name, the pin function during and after reset is the same as the actual pin name.   |
|------------------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Input-only pin                                                   |                                                         |                                                                                                                     |
| I/O                                                              | Pin type I Input/output pin                             | S                                                                                                                   |
|                                                                  | Supply pin                                              | FT                                                                                                                  |
| 5 V-tolerant I/O                                                 |                                                         | TT                                                                                                                  |
| 3.6 V-tolerant I/O                                               | RST                                                     | Bidirectional reset pin with embedded weak pull-up resistor                                                         |
|                                                                  |                                                         | Options for TT and FT I/Os (1)                                                                                      |
|                                                                  | I/O structure I/O with analog switch                    | _a function supplied by VDDA                                                                                        |
|                                                                  |                                                         | _t Tamper I/O                                                                                                       |
|                                                                  | _f I/O fm+ capable                                      | _u I/O with USB function                                                                                            |
|                                                                  | Notes                                                   | Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset.                   |
|                                                                  | Pin functions                                           | Alternate functions                                                                                                 |
| Functions selected through GPIOx_AFR registers                   | Additional functions                                    | Additional functions                                                                                                |
| Functions directly selected/enabled through peripheral registers |                                                         |                                                                                                                     |

1. The related I/O structures in the table below are a concatenation of various options. Examples: FT, TT\_a.

![Image](DS_stm32c562ke_artifacts/image_000055_e79238f629c49c9689b3aca4ab633bac3e72492699d5591385954d6e41c930ba.png)

Table 13. STM32C562xx pin/ball definition

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                   | Additional functions              |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|---------------------------------------------------------------------------------------|-----------------------------------|
| -                     | -                       | 1                     | 1                       | 1                     | 1                                            | 1                     |                      1 | PE2                               | I/O        | FT              | -       | TRACECLK, LPTIM1_IN2, SPI3_SCK/I2S3_CK, EVENTOUT                                      | -                                 |
| -                     | -                       | -                     | -                       | -                     | 2                                            | 2                     |                      2 | PE3                               | I/O        | FT              | -       | TRACED0, TIM15_BKIN, USART1_RX, EVENTOUT                                              | -                                 |
| -                     | -                       | -                     | -                       | -                     | 3                                            | -                     |                      3 | PE4                               | I/O        | FT              | -       | TRACED1, TIM15_CH1N, SPI3_NSS/I2S3_WS, USART1_TX, EVENTOUT                            | -                                 |
| -                     | -                       | -                     | -                       | -                     | 4                                            | -                     |                      4 | PE5                               | I/O        | FT              | -       | TRACED2, TIM15_CH1, SPI3_MISO/I2S3_SDI, USART1_CK, EVENTOUT                           | -                                 |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                      5 | PE6                               | I/O        | FT              | -       | TRACED3, TIM1_BKIN2, TIM15_CH2, SPI3_MOSI/ I2S3_SDO, USART1_CTS/ USART1_NSS, EVENTOUT | WKUP3                             |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                      6 | PH15                              | I/O        | FT              | -       | USART1_RTS, EVENTOUT                                                                  | -                                 |
| -                     | -                       | 2                     | 2                       | 2                     | -                                            | 3                     |                      7 | PC13                              | I/O        | FT_t            | (2)(3)  | FDCAN1_TX, EVENTOUT                                                                   | TAMP_IN1, RTC_OUT1/ RTC_TS, WKUP4 |
| 2                     | 2                       | 3                     | 3                       | 3                     | -                                            | 4                     |                      8 | PC14-OSC32_IN (OSC32_IN)          | I/O        | FT              | (2)     | TIM12_CH1, FDCAN1_RX, EVENTOUT                                                        | OSC32_IN                          |
| -                     | -                       | 4                     | 4                       | 4                     | -                                            | 5                     |                      9 | PC15- OSC32_OUT (OSC32_OUT)       | I/O        | FT              | (2)     | TIM12_CH2, EVENTOUT                                                                   | OSC32_OUT                         |
| -                     | -                       | -                     | -                       | -                     | -                                            | 6                     |                     10 | VSS                               | S          | -               | -       | -                                                                                     | -                                 |
| -                     | -                       | -                     | -                       | -                     | -                                            | 7                     |                     11 | VDD                               | S          | -               | -       | -                                                                                     | -                                 |
| 2                     | 2                       | 5                     | 5                       | 5                     | 5                                            | 8                     |                     12 | PH0-OSC_IN (PH0)                  | I/O        | FT_f            | -       | I2C1_SDA, EVENTOUT                                                                    | OSC_IN                            |
| 3                     | 3                       | 6                     | 6                       | 6                     | 6                                            | 9                     |                     13 | PH1-OSC_OUT (PH1)                 | I/O        | FT_f            | -       | I2C1_SCL, EVENTOUT                                                                    | OSC_OUT                           |
| 4                     | 4                       | 7                     | 7                       | 7                     | 7                                            | 10                    |                     14 | NRST                              | I/O        | RST             | -       | -                                                                                     | -                                 |

![Image](DS_stm32c562ke_artifacts/image_000056_e79238f629c49c9689b3aca4ab633bac3e72492699d5591385954d6e41c930ba.png)

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                                 | Additional functions                            |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|-------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| -                     | -                       | -                     | -                       | 8                     | 8                                            | 11                    |                     15 | PC0                               | I/O        | FT_a            | -       | SPI2_RDY, TIM16_BKIN, EVENTOUT                                                                                                      | ADC1_IN8                                        |
| -                     | -                       | -                     | -                       | 9                     | 9                                            | 12                    |                     16 | PC1                               | I/O        | FT_ta           | -       | TRACED0, SPI2_MOSI/ I2S2_SDO, EVENTOUT                                                                                              | ADC1_IN9, ADC2_IN9, TAMP_IN2, WKUP6             |
| -                     | -                       | -                     | -                       | 10                    | 10                                           | 13                    |                     17 | PC2                               | I/O        | FT_a            | -       | PWR_CSLEEP, TIM17_CH1, SPI2_MISO/I2S2_SDI, EVENTOUT                                                                                 | ADC1_IN10, ADC2_IN10                            |
| -                     | -                       | -                     | -                       | 11                    | 11                                           | 14                    |                     18 | PC3                               | I/O        | FT_a            | -       | PWR_CSTOP, LPUART1_TX, SPI2_MOSI/I2S2_SDO, EVENTOUT                                                                                 | ADC1_IN11, ADC2_IN11                            |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     19 | PH4                               | I/O        | FT_a            | -       | EVENTOUT                                                                                                                            | ADC2_IN12                                       |
| -                     | -                       | 8                     | 8                       | 12                    | 12                                           | 15                    |                     20 | VREF-                             | S          | -               | -       | -                                                                                                                                   | -                                               |
| 5                     | 5                       | 9                     | 9                       | 13                    | 13                                           | 16                    |                     21 | VREF+                             | S          | -               | -       | -                                                                                                                                   | -                                               |
| -                     | -                       | -                     | -                       | -                     | -                                            | 17                    |                     22 | PH5                               | I/O        | FT_a            | -       | EVENTOUT                                                                                                                            | ADC2_IN13                                       |
| 6                     | 6                       | 10                    | 10                      | 14                    | 14                                           | 18                    |                     23 | PA0                               | I/O        | FT_ta           | -       | TIM2_CH1, TIM5_CH1, TIM8_ETR, TIM15_BKIN, SPI2_RDY, SPI3_RDY, USART2_CTS/USART2_NSS, UART4_TX, SPI2_NSS/I2S2_WS, TIM2_ETR, EVENTOUT | ADC1_IN0, ADC2_IN0, COMP1_INP1, TAMP_IN2, WKUP1 |
| 7                     | 7                       | 11                    | 11                      | 15                    | 15                                           | 19                    |                     24 | PA1                               | I/O        | FT_ta           | -       | TIM2_CH2, TIM5_CH2, TIM8_BKIN, TIM15_CH1N, LPTIM1_IN1, USART2_RTS, UART4_RX, EVENTOUT                                               | ADC1_IN1, ADC2_IN1, TAMP_IN3                    |
| 8                     | 8                       | 12                    | 12                      | 16                    | 16                                           | 20                    |                     25 | PA2                               | I/O        | FT_ta           | -       | TIM2_CH3, TIM5_CH3, LPUART1_RX, TIM15_CH1, LPTIM1_IN2, USART2_TX, EVENTOUT                                                          | ADC1_IN2, ADC2_IN2, TAMP_IN3, WKUP2             |
| 9                     | 9                       | 13                    | 13                      | 17                    | 17                                           | 21                    |                     26 | PA3                               | I/O        | FT_a            | -       | TIM2_CH4, TIM5_CH4, LPUART1_TX, TIM15_CH2, SPI2_NSS/I2S2_WS, SPI3_MOSI/ I2S3_SDO, USART2_RX, COMP1_OUT, EVENTOUT                    | ADC1_IN3, ADC2_IN3                              |

![Image](DS_stm32c562ke_artifacts/image_000057_0351e4a14dfbb0a86d231d079fc36f3d117e261f64c9f517849a02400f46636d.png)

STM32C562xx STM32C562xx STM32C562xx STM32C562xx STM32C562xx STM32C562xx

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   |   Pin number - LQFP64 |   Pin number - LQFP64 alternative pinout (1) |   Pin number - LQFP80 |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                 | Additional functions   |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|---------------------------------------------------------------------------------------------------------------------|------------------------|
| -                     | -                       | -                     | -                       |                    18 |                                           18 |                    22 |                     27 | VSS                               | S          | -               | -       | -                                                                                                                   | -                      |
| -                     | -                       | -                     | -                       |                    19 |                                           19 |                    23 |                     28 | VDD                               | S          | -               | -       | -                                                                                                                   | -                      |
| 10                    | 10                      | 14                    | 14                      |                    20 |                                           20 |                    24 |                     29 | PA4                               | I/O        | TT_a            | -       | TIM5_ETR, SPI3_MOSI/ I2S3_SDO, SPI1_NSS/I2S1_WS, SPI3_NSS/I2S3_WS, USART2_CK, EVENTOUT                              | ADC1_IN4, DAC1_OUT1    |
| 11                    | 11                      | 15                    | 15                      |                    21 |                                           21 |                    25 |                     30 | PA5                               | I/O        | FT_a            | -       | TIM2_CH1, TIM1_CH3, TIM8_CH1N, SPI1_SCK/ I2S1_CK, SPI2_SCK/I2S2_CK, USART1_CTS/USART1_NSS, TIM2_ETR, EVENTOUT       | ADC1_IN5, COMP1_INM3   |
| 12                    | 12                      | 16                    | 16                      |                    22 |                                           22 |                    26 |                     31 | PA6                               | I/O        | FT_a            | -       | TIM1_BKIN, TIM5_CH1, TIM8_BKIN, SPI1_MISO/ I2S1_SDI, USART1_TX, LPUART1_RTS, EVENTOUT                               | ADC1_IN6               |
| 13                    | 13                      | 17                    | 17                      |                    23 |                                           23 |                    27 |                     32 | PA7                               | I/O        | FT_a            | -       | TIM1_CH1N, TIM5_CH2, TIM8_CH1N, TIM15_CH1, SPI1_MOSI/I2S1_SDO, SPI2_MISO/I2S2_SDI, USART1_RX, LPUART1_CTS, EVENTOUT | ADC1_IN7               |
| -                     | -                       | -                     | -                       |                    24 |                                           24 |                    28 |                     33 | PC4                               | I/O        | FT_a            | -       | TIM2_CH4, TIM8_BKIN, I2S1_MCK, USART3_RX, TIM16_CH1, EVENTOUT                                                       | ADC2_IN4, COMP1_INM1   |
| -                     | -                       | -                     | -                       |                    25 |                                           25 |                    29 |                     34 | PC5                               | I/O        | FT_a            | -       | TIM1_CH4N, TIM8_BKIN2, TIM16_CH1N, COMP1_OUT, EVENTOUT                                                              | ADC2_IN5               |
| 14                    | 14                      | 18                    | 18                      |                    26 |                                           26 |                    30 |                     35 | PB0                               | I/O        | FT_a            | -       | TIM1_CH2N, TIM5_CH3, TIM8_CH2N, SPI3_MISO/ I2S3_SDI, USART2_TX, UART4_CTS, EVENTOUT                                 | ADC2_IN6, COMP1_INP2   |
| -                     | 15                      | 19                    | 19                      |                    27 |                                           27 |                    31 |                     36 | PB1                               | I/O        | FT_a            | -       | TIM1_CH3N, TIM5_CH4, TIM8_CH3N, SPI3_SCK/ I2S3_CK, SPI2_NSS/I2S2_WS, USART3_RX, COMP1_OUT, EVENTOUT                 | ADC2_IN7, COMP1_INM2   |

![Image](DS_stm32c562ke_artifacts/image_000058_0351e4a14dfbb0a86d231d079fc36f3d117e261f64c9f517849a02400f46636d.png)

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                        | Additional functions       |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------------------|----------------------------|
| -                     | -                       | 20                    | 20                      | 28                    | 28                                           | 32                    |                     37 | PB2                               | I/O        | FT_a            | -       | RTC_OUT2, TIM8_CH4N, SPI1_RDY, LPTIM1_CH1, SPI2_SCK/I2S2_CK, SPI3_MOSI/ I2S3_SDO, EVENTOUT | ADC2_IN8, COMP1_INP3, LSCO |
| -                     | -                       | -                     | -                       | -                     | -                                            | 33                    |                     38 | PE7                               | I/O        | FT              | -       | TIM1_ETR, EVENTOUT                                                                         | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | 34                    |                     39 | PE8                               | I/O        | FT              | -       | TIM1_CH1N, EVENTOUT                                                                        | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | 35                    |                     40 | PE9                               | I/O        | FT              | -       | TIM1_CH1, EVENTOUT                                                                         | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | 36                    |                     41 | PE10                              | I/O        | FT              | -       | TIM1_CH2N, EVENTOUT                                                                        | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     42 | PE11                              | I/O        | FT              | -       | TIM1_CH2, SPI1_RDY, EVENTOUT                                                               | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     43 | PE12                              | I/O        | FT              | -       | TIM1_CH3N, COMP1_OUT, EVENTOUT                                                             | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     44 | PE13                              | I/O        | FT              | -       | TIM1_CH3, EVENTOUT                                                                         | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     45 | PE14                              | I/O        | FT              | -       | TIM1_CH4, EVENTOUT                                                                         | -                          |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     46 | PE15                              | I/O        | FT              | -       | TIM1_BKIN, TIM1_CH4N, EVENTOUT                                                             | -                          |
| -                     | -                       | 21                    | 21                      | 29                    | 29                                           | 37                    |                     47 | PB10                              | I/O        | FT_f            | -       | TIM2_CH3, TIM8_CH1, LPTIM1_IN1, I2C2_SCL, SPI2_SCK/I2S2_CK, USART3_TX, EVENTOUT            | -                          |
| 15                    | 16                      | 22                    | 22                      | 30                    | 30                                           | 38                    |                     48 | VCAP                              | S          | -               | -       | -                                                                                          | -                          |
| 16                    | -                       | 23                    | 23                      | 31                    | 31                                           | 39                    |                     49 | VSS                               | S          | -               | -       | -                                                                                          | -                          |
| 17                    | 17                      | 24                    | 24                      | 32                    | 32                                           | 40                    |                     50 | VDD                               | S          | -               | -       | -                                                                                          | -                          |
| -                     | -                       | 25                    | 25                      | 33                    | 33                                           | 41                    |                     51 | PB12                              | I/O        | FT_f            | -       | TIM1_BKIN, TIM8_CH3, I2C2_SDA, SPI2_NSS/I2S2_WS, USART3_CK, FDCAN1_RX, UART5_RX, EVENTOUT  | -                          |

![Image](DS_stm32c562ke_artifacts/image_000059_e79238f629c49c9689b3aca4ab633bac3e72492699d5591385954d6e41c930ba.png)

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                                                 | Additional functions   |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| -                     | -                       | 26                    | 26                      | 34                    | 34                                           | 42                    |                     52 | PB13                              | I/O        | FT              | -       | TIM1_CH1N, TIM8_CH2, LPTIM1_CH1, I2C2_SMBA, SPI2_SCK/I2S2_CK, USART3_CTS/USART3_NSS, LPUART1_RX, FDCAN1_TX, UART5_TX, EVENTOUT                      | -                      |
| -                     | -                       | 27                    | 27                      | 35                    | 35                                           | 43                    |                     53 | PB14                              | I/O        | FT              | -       | TIM1_CH2N, TIM12_CH1, TIM8_CH2N, USART1_TX, SPI2_MISO/I2S2_SDI, USART3_RTS, UART4_RTS, EVENTOUT                                                     | -                      |
| 18                    | 18                      | 28                    | 28                      | 36                    | 36                                           | 44                    |                     54 | PB15                              | I/O        | FT              | -       | RTC_REFIN, TIM1_CH3N, TIM12_CH2, TIM8_CH3N, USART1_RX, SPI2_MOSI/ I2S2_SDO, SPI1_MOSI/ I2S1_SDO, SPI3_MOSI/ I2S3_SDO, UART4_CTS, UART5_RX, EVENTOUT | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     55 | PD8                               | I/O        | FT              | -       | USART3_TX, EVENTOUT                                                                                                                                 | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     56 | PD9                               | I/O        | FT              | -       | USART3_RX, EVENTOUT                                                                                                                                 | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     57 | PD10                              | I/O        | FT              | -       | MCO2, LPTIM1_CH2, USART3_CK, EVENTOUT                                                                                                               | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     58 | PD11                              | I/O        | FT              | -       | LPTIM1_IN2, USART3_CTS/ USART3_NSS, UART4_RX, EVENTOUT                                                                                              | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 45                    |                     59 | PD12                              | I/O        | FT              | -       | LPTIM1_IN1, TIM8_CH1N, I3C1_SCL, USART3_RTS, UART4_TX, EVENTOUT                                                                                     | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 46                    |                     60 | PD13                              | I/O        | FT              | -       | LPTIM1_CH1, TIM8_CH2N, I3C1_SDA, EVENTOUT                                                                                                           | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 47                    |                     61 | PD14                              | I/O        | FT              | -       | TIM8_CH3N, EVENTOUT                                                                                                                                 | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 48                    |                     62 | PD15                              | I/O        | FT              | -       | TIM8_CH4N, EVENTOUT                                                                                                                                 | -                      |
| -                     | -                       | -                     | -                       | 37                    | 37                                           | 49                    |                     63 | PC6                               | I/O        | FT              | -       | TIM5_CH1, TIM8_CH1, I2S2_MCK, EVENTOUT                                                                                                              | -                      |

![Image](DS_stm32c562ke_artifacts/image_000060_e79238f629c49c9689b3aca4ab633bac3e72492699d5591385954d6e41c930ba.png)

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                               | Additional functions   |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|-----------------------------------------------------------------------------------------------------------------------------------|------------------------|
| -                     | -                       | -                     | -                       | 38                    | 38                                           | 50                    |                     64 | PC7                               | I/O        | FT              | -       | TIM5_CH2, TIM8_CH2, I2S3_MCK, EVENTOUT                                                                                            | -                      |
| -                     | -                       | -                     | -                       | 39                    | 39                                           | 51                    |                     65 | PC8                               | I/O        | FT              | -       | TRACED1, TIM5_CH3, TIM8_CH3, UART5_RTS, EVENTOUT                                                                                  | -                      |
| -                     | -                       | -                     | -                       | 40                    | 40                                           | 52                    |                     66 | PC9                               | I/O        | FT_f            | -       | MCO2, TIM5_CH4, TIM8_CH4, AUDIOCLK, UART5_CTS, I2C1_SDA, EVENTOUT                                                                 | -                      |
| 19                    | 19                      | 29                    | 29                      | 41                    | 41                                           | 53                    |                     67 | PA8                               | I/O        | FT_f            | -       | MCO1, TIM1_CH1, I3C1_SDA, TIM8_BKIN2, TIM15_CH2, SPI1_RDY, SPI2_MOSI/ I2S2_SDO, USART1_CK, TIM5_CH4, I2C1_SCL, TIM2_CH4, EVENTOUT | -                      |
| 20                    | 20                      | 30                    | 30                      | 42                    | 42                                           | 54                    |                     68 | PA9                               | I/O        | FT              | -       | MCO2, TIM1_CH2, I3C1_SCL, LPUART1_TX, TIM15_CH1N, SPI2_SCK/I2S2_CK, USART1_TX, TIM5_ETR, I2C1_SMBA, TIM8_CH2N, EVENTOUT           | -                      |
| -                     | -                       | 31                    | 31                      | 43                    | 43                                           | 55                    |                     69 | PA10                              | I/O        | FT              | -       | TIM1_CH3, LPUART1_RX, USART1_RX, EVENTOUT                                                                                         | -                      |
| 21                    | 21                      | 32                    | 32                      | 44                    | 44                                           | 56                    |                     70 | PA11                              | I/O        | FT_fu           | -       | TIM1_CH4, LPUART1_CTS, USART2_TX, SPI2_NSS/ I2S2_WS, UART4_RX, USART1_CTS/USART1_NSS, I2C2_SCL, FDCAN1_RX, EVENTOUT               | USB_DM                 |
| 22                    | 22                      | 33                    | 33                      | 45                    | 45                                           | 57                    |                     71 | PA12                              | I/O        | FT_fu           | -       | TIM1_ETR, LPUART1_RTS, USART2_RX, SPI2_SCK/ I2S2_CK, UART4_TX, USART1_RTS, I2C2_SDA, FDCAN1_TX, EVENTOUT                          | USB_DP                 |
| 23                    | 23                      | 34                    | 34                      | 46                    | 46                                           | 58                    |                     72 | PA13 (JTMS/ SWDIO)                | I/O        | FT              | (4)     | JTMS/SWDIO, COMP1_OUT, EVENTOUT                                                                                                   | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     73 | PH3                               | I/O        | FT              | -       | EVENTOUT                                                                                                                          | -                      |

![Image](DS_stm32c562ke_artifacts/image_000061_e79238f629c49c9689b3aca4ab633bac3e72492699d5591385954d6e41c930ba.png)

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                                                   | Additional functions   |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| -                     | -                       | 35                    | 35                      | 47                    | 47                                           | 59                    |                     74 | VSS                               | S          | -               | -       | -                                                                                                                                                     | -                      |
| -                     | -                       | 36                    | 36                      | 48                    | 48                                           | 60                    |                     75 | VDD                               | S          | -               | -       | -                                                                                                                                                     | -                      |
| 24                    | 24                      | 37                    | 37                      | 49                    | 49                                           | 61                    |                     76 | PA14 (JTCK/ SWCLK)                | I/O        | FT              | (4)     | JTCK/SWCLK, EVENTOUT                                                                                                                                  | -                      |
| 25                    | 25                      | 38                    | 38                      | 50                    | 50                                           | 62                    |                     77 | PA15(JTDI)                        | I/O        | FT              | (4)     | JTDI, TIM2_CH1, TIM1_CH2N, LPTIM1_ETR, I2C2_SMBA, SPI1_NSS/I2S1_WS, SPI3_NSS/ I2S3_WS, USART2_CK, UART4_RTS, USART1_TX, TIM8_CH4N, TIM2_ETR, EVENTOUT | -                      |
| -                     | -                       | -                     | -                       | 51                    | 51                                           | 63                    |                     78 | PC10                              | I/O        | FT              | -       | TIM8_CH1N, I3C1_SCL, SPI3_SCK/I2S3_CK, USART3_TX, UART4_TX, EVENTOUT                                                                                  | -                      |
| -                     | -                       | -                     | -                       | 52                    | 52                                           | 64                    |                     79 | PC11                              | I/O        | FT              | -       | TIM8_CH2N, I3C1_SDA, SPI3_MISO/I2S3_SDI, USART3_RX, UART4_RX, EVENTOUT                                                                                | -                      |
| -                     | -                       | -                     | -                       | 53                    | 53                                           | 65                    |                     80 | PC12                              | I/O        | FT              | -       | TRACED3, TIM15_CH1, TIM8_CH3N, SPI3_MOSI/ I2S3_SDO, USART3_CK, UART5_TX, EVENTOUT                                                                     | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 66                    |                     81 | PD0                               | I/O        | FT              | -       | TIM8_CH4N, UART4_RX, FDCAN1_RX, EVENTOUT                                                                                                              | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 67                    |                     82 | PD1                               | I/O        | FT              | -       | UART4_TX, FDCAN1_TX, EVENTOUT                                                                                                                         | -                      |
| -                     | -                       | -                     | -                       | 54                    | 54                                           | 68                    |                     83 | PD2                               | I/O        | FT              | -       | TRACED2, TIM15_BKIN, UART5_RX, EVENTOUT                                                                                                               | WKUP7                  |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     84 | PD3                               | I/O        | FT              | -       | SPI2_SCK/I2S2_CK, USART2_CTS/USART2_NSS, EVENTOUT                                                                                                     | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     85 | PD4                               | I/O        | FT              | -       | USART2_RTS, EVENTOUT                                                                                                                                  | -                      |

![Image](DS_stm32c562ke_artifacts/image_000062_0351e4a14dfbb0a86d231d079fc36f3d117e261f64c9f517849a02400f46636d.png)

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   |   Pin number - LQFP100 | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                                                                            | Additional functions   |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     86 | PD5                               | I/O        | FT              | -       | TIM1_CH4N, SPI2_RDY, USART2_TX, FDCAN1_TX, EVENTOUT                                                                                                                            | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     87 | PD6                               | I/O        | FT              | -       | SPI3_MOSI/I2S3_SDO, USART2_RX, EVENTOUT                                                                                                                                        | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | -                     |                     88 | PD7                               | I/O        | FT              | -       | SPI1_MOSI/I2S1_SDO, SPI3_MISO/I2S3_SDI, USART2_CK, EVENTOUT                                                                                                                    | -                      |
| 26                    | 26                      | 39                    | 39                      | 55                    | 55                                           | 69                    |                     89 | PB3 (JTDO/ TRACESWO)              | I/O        | FT_f            | (4)     | JTDO/TRACESWO, TIM2_CH2, TIM5_CH3, I2C2_SDA, SPI1_SCK/ I2S1_CK, SPI3_SCK/ I2S3_CK, LPUART1_TX, I2C2_SCL, CRS_SYNC, USART3_TX, TIM8_CH1, UART5_RTS, EVENTOUT                    | -                      |
| 27                    | 27                      | 40                    | 40                      | 56                    | 56                                           | 70                    |                     90 | PB4 (NJTRST)                      | I/O        | FT_f            | (4)     | NJTRST, TIM5_CH1, I3C1_SCL, LPTIM1_CH2, SPI1_MISO/ I2S1_SDI, SPI3_MISO/I2S3_SDI, SPI2_NSS/I2S2_WS, LPUART1_CTS, I2C2_SDA, TIM16_BKIN, USART3_RX, TIM8_CH2, UART5_CTS, EVENTOUT | -                      |
| 28                    | 28                      | 41                    | 41                      | 57                    | 57                                           | 71                    |                     91 | PB5                               | I/O        | FT              | -       | TIM17_BKIN, TIM5_CH2, I3C1_SDA, I2C1_SMBA, SPI1_MOSI/I2S1_SDO, SPI3_MOSI/I2S3_SDO, LPUART1_RTS, FDCAN1_RX, USART3_CK, TIM8_CH3, UART5_RX, EVENTOUT                             | -                      |
| 29                    | 29                      | 42                    | 42                      | 58                    | 58                                           | 72                    |                     92 | PB6                               | I/O        | FT_f            | -       | I3C1_SCL, I2C1_SCL, SPI3_MISO/I2S3_SDI, USART1_TX, LPUART1_TX, FDCAN1_TX, TIM16_CH1N, USART3_CTS/USART3_NSS, TIM8_CH4, UART5_TX, EVENTOUT                                      | -                      |

![Image](DS_stm32c562ke_artifacts/image_000063_e79238f629c49c9689b3aca4ab633bac3e72492699d5591385954d6e41c930ba.png)

| Pin number - LQFP32   | Pin number - UFQFPN32   | Pin number - LQFP48   | Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - LQFP64 alternative pinout (1)   | Pin number - LQFP80   | Pin number - LQFP100   | Pin name (function after reset)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                 | Additional functions   |
|-----------------------|-------------------------|-----------------------|-------------------------|-----------------------|----------------------------------------------|-----------------------|------------------------|-----------------------------------|------------|-----------------|---------|---------------------------------------------------------------------------------------------------------------------|------------------------|
| 30                    | 30                      | 43                    | 43                      | 59                    | 59                                           | 73                    | 93                     | PB7                               | I/O        | FT_f            | -       | TIM17_CH1N, I3C1_SDA, I2C1_SDA, SPI3_SCK/I2S3_CK, USART1_RX, LPUART1_RX, FDCAN1_TX, TIM16_CH1, USART3_RTS, EVENTOUT | WKUP5                  |
| -                     | 31                      | 44                    | 44                      | 60                    | 60                                           | 74                    | 94                     | PH2-BOOT0                         | I/O        | FT              | -       | MCO1, TIM17_CH1N, LPTIM1_IN2, FDCAN1_RX, EVENTOUT                                                                   | -                      |
| 31                    | -                       | -                     | -                       | -                     | -                                            | -                     | -                      | PB8-BOOT0                         | I/O        | FT_f            | -       | TIM17_CH1, I3C1_SCL, I2C1_SCL, SPI3_NSS/I2S3_WS, UART4_RX, FDCAN1_RX, EVENTOUT                                      | -                      |
| -                     | 32                      | 45                    | 45                      | 61                    | 61                                           | 75                    | 95                     | PB8                               | I/O        | FT_f            | -       | TIM17_CH1, I3C1_SCL, I2C1_SCL, SPI3_NSS/I2S3_WS, UART4_RX, FDCAN1_RX, EVENTOUT                                      | -                      |
| -                     | -                       | 46                    | 46                      | 62                    | 62                                           | 76                    | 96                     | PB9                               | I/O        | FT              | -       | I3C1_SDA, I2C1_SDA, SPI2_NSS/ I2S2_WS, SPI3_SCK/ I2S3_CK, UART4_TX, FDCAN1_TX, EVENTOUT                             | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 77                    | 97                     | PE0                               | I/O        | FT              | -       | LPTIM1_ETR, SPI3_RDY, FDCAN1_RX, EVENTOUT                                                                           | -                      |
| -                     | -                       | -                     | -                       | -                     | -                                            | 78                    | 98                     | PE1                               | I/O        | FT              | -       | LPTIM1_IN2, FDCAN1_TX, EVENTOUT                                                                                     | -                      |
| 32                    | -                       | 47                    | 47                      | 63                    | 63                                           | 79                    | 99                     | VSS                               | S          | -               | -       | -                                                                                                                   | -                      |
| 1                     | 1                       | 48                    | 48                      | 64                    | 64                                           | 80                    | 100                    | VDD                               | S          | -               | -       | -                                                                                                                   | -                      |

1. Pinout for STM32C562RETxJ part number.

2. After a RTC domain reset, PC13, PC14, and PC15 operate as GPIOs. Their function depends on the content of the RTC registers that are not reset by the system reset. For details on how to manage these GPIOs, refer to the backup domain and RTC register descriptions in the product reference manual

3. PC13 port toggling might disturbs low speed crystal connected on LSE PC14 and PC15. Refer to product Errata for more details.
4. After reset, this pin is configured as JTAG/SWD alternate functions. The internal pull-up on PA15, PA13, PB4 pins and the internal pull-down on PA14 pin are activated.

![Image](DS_stm32c562ke_artifacts/image_000064_47083a9f9467668869371b3a9f94f70b77897d135249e9c7384d354e0092e673.png)

## 4.3

Table 14. Alternate functions

| Port   |      | AF0 - SYS      | AF1 - LPTIM1/ TIM1/2/17   | AF2 - I3C1/ TIM1/5/8/12/15   | AF3 - I3C1/LPTIM1/ LPUART1/ TIM1/5/8   | AF4 - I2C1/2/I3C1/ LPTIM1/SPI1/ I2S1/SPI3/ I2S3/ TIM15/ USART1/2   | AF5 - I3C1/LPTIM1/ SPI1/I2S1/ SPI2/I2S2/ SPI3/ I2S3/SYS   | AF6 - SPI1/I2S1/ SPI2/I2S2/ SPI3/I2S3/ UART4   | AF7 - SPI2/I2S2/ SPI3/I2S3/ USART1/2/3   | AF8 - I2C2/ LPUART1/ TIM5/UART4/5   | AF9 - FDCAN1/ I2C1/2/ SPI2/I2S2   | AF10 - CRS/TIM8/16   | AF11 - USART1/3        | AF12 - -   | AF13 - TIM8   | AF14 - COMP/ TIM2/UART5   | AF15 - SYS   |
|--------|------|----------------|---------------------------|------------------------------|----------------------------------------|--------------------------------------------------------------------|-----------------------------------------------------------|------------------------------------------------|------------------------------------------|-------------------------------------|-----------------------------------|----------------------|------------------------|------------|---------------|---------------------------|--------------|
| Port A | PA0  | -              | TIM2_CH1                  | TIM5_CH1                     | TIM8_ETR                               | TIM15_BKIN                                                         | SPI2_RDY                                                  | SPI3_RDY                                       | USART2_CTS/ USART2_NSS                   | UART4_TX                            | SPI2_NSS/ I2S2_WS                 | -                    | -                      | -          | -             | TIM2_ETR                  | EVENTOUT     |
|        | PA1  | -              | TIM2_CH2                  | TIM5_CH2                     | TIM8_BKIN                              | TIM15_CH1N                                                         | LPTIM1_IN1                                                | -                                              | USART2_RTS                               | UART4_RX                            | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA2  | -              | TIM2_CH3                  | TIM5_CH3                     | LPUART1_RX                             | TIM15_CH1                                                          | LPTIM1_IN2                                                | -                                              | USART2_TX                                | -                                   | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA3  | -              | TIM2_CH4                  | TIM5_CH4                     | LPUART1_TX                             | TIM15_CH2                                                          | SPI2_NSS/ I2S2_WS                                         | SPI3_MOSI/ I2S3_SDO                            | USART2_RX                                | -                                   | -                                 | -                    | -                      | -          | -             | COMP1_OUT                 | EVENTOUT     |
|        | PA4  | -              | -                         | TIM5_ETR                     | -                                      | SPI3_MOSI/ I2S3_SDO                                                | SPI1_NSS/ I2S1_WS                                         | SPI3_NSS/ I2S3_WS                              | USART2_CK                                | -                                   | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA5  | -              | TIM2_CH1                  | TIM1_CH3                     | TIM8_CH1N                              | -                                                                  | SPI1_SCK/ I2S1_CK                                         | SPI2_SCK/ I2S2_CK                              | USART1_CTS/ USART1_NSS                   | -                                   | -                                 | -                    | -                      | -          | -             | TIM2_ETR                  | EVENTOUT     |
|        | PA6  | -              | TIM1_BKIN                 | TIM5_CH1                     | TIM8_BKIN                              | -                                                                  | SPI1_MISO/ I2S1_SDI                                       | -                                              | USART1_TX                                | LPUART1_RTS                         | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA7  | -              | TIM1_CH1N                 | TIM5_CH2                     | TIM8_CH1N                              | TIM15_CH1                                                          | SPI1_MOSI/ I2S1_SDO                                       | SPI2_MISO/ I2S2_SDI                            | USART1_RX                                | LPUART1_CTS                         | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA8  | MCO1           | TIM1_CH1                  | I3C1_SDA                     | TIM8_BKIN2                             | TIM15_CH2                                                          | SPI1_RDY                                                  | SPI2_MOSI/ I2S2_SDO                            | USART1_CK                                | TIM5_CH4                            | I2C1_SCL                          | -                    | -                      | -          | -             | TIM2_CH4                  | EVENTOUT     |
|        | PA9  | MCO2           | TIM1_CH2                  | I3C1_SCL                     | LPUART1_TX                             | TIM15_CH1N                                                         | SPI2_SCK/ I2S2_CK                                         | -                                              | USART1_TX                                | TIM5_ETR                            | I2C1_SMBA                         | -                    | -                      | -          | TIM8_CH2N     | -                         | EVENTOUT     |
|        | PA10 | -              | TIM1_CH3                  | -                            | LPUART1_RX                             | -                                                                  | -                                                         | -                                              | USART1_RX                                | -                                   | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA11 | -              | TIM1_CH4                  | -                            | LPUART1_CTS                            | USART2_TX                                                          | SPI2_NSS/ I2S2_WS                                         | UART4_RX                                       | USART1_CTS/ USART1_NSS                   | I2C2_SCL                            | FDCAN1_RX                         | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA12 | -              | TIM1_ETR                  | -                            | LPUART1_RTS                            | USART2_RX                                                          | SPI2_SCK/ I2S2_CK                                         | UART4_TX                                       | USART1_RTS                               | I2C2_SDA                            | FDCAN1_TX                         | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA13 | JTMS/SWDIO     | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                      | -          | -             | COMP1_OUT                 | EVENTOUT     |
|        | PA14 | JTCK/SWCLK     | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PA15 | JTDI           | TIM2_CH1                  | TIM1_CH2N                    | LPTIM1_ETR                             | I2C2_SMBA                                                          | SPI1_NSS/ I2S1_WS                                         | SPI3_NSS/ I2S3_WS                              | USART2_CK                                | UART4_RTS                           | -                                 | -                    | USART1_TX              | -          | TIM8_CH4N     | TIM2_ETR                  | EVENTOUT     |
|        | PB0  | -              | TIM1_CH2N                 | TIM5_CH3                     | TIM8_CH2N                              | -                                                                  | SPI3_MISO/ I2S3_SDI                                       | -                                              | USART2_TX                                | UART4_CTS                           | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
|        | PB1  | -              | TIM1_CH3N                 | TIM5_CH4                     | TIM8_CH3N                              | SPI3_SCK/ I2S3_CK                                                  | SPI2_NSS/ I2S2_WS                                         | -                                              | USART3_RX                                | -                                   | -                                 | -                    | -                      | -          | -             | COMP1_OUT                 | EVENTOUT     |
|        | PB2  | RTC_OUT2       | -                         | -                            | TIM8_CH4N                              | SPI1_RDY                                                           | LPTIM1_CH1                                                | SPI2_SCK/ I2S2_CK                              | SPI3_MOSI/ I2S3_SDO                      | -                                   | -                                 | -                    | -                      | -          | -             | -                         | EVENTOUT     |
| B      | PB3  | JTDO/ TRACESWO | TIM2_CH2                  | -                            | TIM5_CH3                               | I2C2_SDA                                                           | SPI1_SCK/ I2S1_CK                                         | SPI3_SCK/ I2S3_CK                              | -                                        | LPUART1_TX                          | I2C2_SCL                          | CRS_SYNC             | USART3_TX              | -          | TIM8_CH1      | UART5_RTS                 | EVENTOUT     |
| Port   | PB4  | NJTRST         | -                         | TIM5_CH1                     | I3C1_SCL                               | LPTIM1_CH2                                                         | SPI1_MISO/ I2S1_SDI                                       | SPI3_MISO/ I2S3_SDI                            | SPI2_NSS/ I2S2_WS                        | LPUART1_CTS                         | I2C2_SDA                          | TIM16_BKIN           | USART3_RX              | -          | TIM8_CH2      | UART5_CTS                 | EVENTOUT     |
|        | PB5  | -              | TIM17_BKIN                | TIM5_CH2                     | I3C1_SDA                               | I2C1_SMBA                                                          | SPI1_MOSI/ I2S1_SDO                                       | -                                              | SPI3_MOSI/ I2S3_SDO                      | LPUART1_RTS                         | FDCAN1_RX                         | -                    | USART3_CK              | -          | TIM8_CH3      | UART5_RX                  | EVENTOUT     |
|        | PB6  | -              | -                         | -                            | I3C1_SCL                               | I2C1_SCL                                                           | -                                                         | SPI3_MISO/ I2S3_SDI                            | USART1_TX                                | LPUART1_TX                          | FDCAN1_TX                         | TIM16_CH1N           | USART3_CTS/ USART3_NSS | -          | TIM8_CH4      | UART5_TX                  | EVENTOUT     |
|        | PB7  | -              | TIM17_CH1N                | -                            | I3C1_SDA                               | I2C1_SDA                                                           | -                                                         | SPI3_SCK/ I2S3_CK                              | USART1_RX                                | LPUART1_RX                          | FDCAN1_TX                         | TIM16_CH1            | USART3_RTS             | -          | -             | -                         | EVENTOUT     |

![Image](DS_stm32c562ke_artifacts/image_000065_e79238f629c49c9689b3aca4ab633bac3e72492699d5591385954d6e41c930ba.png)

| Port   |         | AF0 - SYS   | AF1 - LPTIM1/ TIM1/2/17   | AF2 - I3C1/ TIM1/5/8/12/15   | AF3 - I3C1/LPTIM1/ LPUART1/ TIM1/5/8   | AF4 - I2C1/2/I3C1/ LPTIM1/SPI1/ I2S1/SPI3/ I2S3/ TIM15/ USART1/2   | AF5 - I3C1/LPTIM1/ SPI1/I2S1/ SPI2/I2S2/ SPI3/ I2S3/SYS   | AF6 - SPI1/I2S1/ SPI2/I2S2/ SPI3/I2S3/ UART4   | AF7 - SPI2/I2S2/ SPI3/I2S3/ USART1/2/3   | AF8 - I2C2/ LPUART1/ TIM5/UART4/5   | AF9 - FDCAN1/ I2C1/2/ SPI2/I2S2   | AF10 - CRS/TIM8/16   | AF11 - USART1/3   | AF12 - -   | AF13 - TIM8   | AF14 - COMP/ TIM2/UART5   | AF15 - SYS   |
|--------|---------|-------------|---------------------------|------------------------------|----------------------------------------|--------------------------------------------------------------------|-----------------------------------------------------------|------------------------------------------------|------------------------------------------|-------------------------------------|-----------------------------------|----------------------|-------------------|------------|---------------|---------------------------|--------------|
| Port B | PB8     | -           | TIM17_CH1                 | -                            | I3C1_SCL                               | I2C1_SCL                                                           | -                                                         | SPI3_NSS/ I2S3_WS                              | -                                        | UART4_RX                            | FDCAN1_RX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port B | PB9     | -           | -                         | -                            | I3C1_SDA                               | I2C1_SDA                                                           | SPI2_NSS/ I2S2_WS                                         | SPI3_SCK/ I2S3_CK                              | -                                        | UART4_TX                            | FDCAN1_TX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port B | PB10    | -           | TIM2_CH3                  | TIM8_CH1                     | LPTIM1_IN1                             | I2C2_SCL                                                           | SPI2_SCK/ I2S2_CK                                         | -                                              | USART3_TX                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port B | PB12    | -           | TIM1_BKIN                 | TIM8_CH3                     | -                                      | I2C2_SDA                                                           | SPI2_NSS/ I2S2_WS                                         | -                                              | USART3_CK                                | -                                   | FDCAN1_RX                         | -                    | -                 | -          | -             | UART5_RX                  | EVENTOUT     |
| Port B | PB13    | -           | TIM1_CH1N                 | TIM8_CH2                     | LPTIM1_CH1                             | I2C2_SMBA                                                          | SPI2_SCK/ I2S2_CK                                         | -                                              | USART3_CTS/ USART3_NSS                   | LPUART1_RX                          | FDCAN1_TX                         | -                    | -                 | -          | -             | UART5_TX                  | EVENTOUT     |
| Port B | PB14    | -           | TIM1_CH2N                 | TIM12_CH1                    | TIM8_CH2N                              | USART1_TX                                                          | SPI2_MISO/ I2S2_SDI                                       | -                                              | USART3_RTS                               | UART4_RTS                           | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port B | PB15    | RTC_REFIN   | TIM1_CH3N                 | TIM12_CH2                    | TIM8_CH3N                              | USART1_RX                                                          | SPI2_MOSI/ I2S2_SDO                                       | SPI1_MOSI/ I2S1_SDO                            | SPI3_MOSI/ I2S3_SDO                      | UART4_CTS                           | -                                 | -                    | -                 | -          | -             | UART5_RX                  | EVENTOUT     |
| Port C | PC0     | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | SPI2_RDY                                 | -                                   | -                                 | TIM16_BKIN           | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC1     | TRACED0     | -                         | -                            | -                                      | -                                                                  | SPI2_MOSI/ I2S2_SDO                                       | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC2     | PWR_CSLEEP  | TIM17_CH1                 | -                            | -                                      | -                                                                  | SPI2_MISO/ I2S2_SDI                                       | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC3     | PWR_CSTOP   | -                         | -                            | LPUART1_TX                             | -                                                                  | SPI2_MOSI/ I2S2_SDO                                       | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC4     | -           | TIM2_CH4                  | -                            | TIM8_BKIN                              | -                                                                  | I2S1_MCK                                                  | -                                              | USART3_RX                                | -                                   | -                                 | TIM16_CH1            | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC5     | -           | TIM1_CH4N                 | -                            | TIM8_BKIN2                             | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | TIM16_CH1N           | -                 | -          | -             | COMP1_OUT                 | EVENTOUT     |
| Port C | PC6     | -           | -                         | TIM5_CH1                     | TIM8_CH1                               | -                                                                  | I2S2_MCK                                                  | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC7     | -           | -                         | TIM5_CH2                     | TIM8_CH2                               | -                                                                  | -                                                         | I2S3_MCK                                       | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC8     | TRACED1     | -                         | TIM5_CH3                     | TIM8_CH3                               | -                                                                  | -                                                         | -                                              | -                                        | UART5_RTS                           | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC9     | MCO2        | -                         | TIM5_CH4                     | TIM8_CH4                               | -                                                                  | AUDIOCLK                                                  | -                                              | -                                        | UART5_CTS                           | I2C1_SDA                          | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC10    | -           | -                         | -                            | TIM8_CH1N                              | I3C1_SCL                                                           | -                                                         | SPI3_SCK/ I2S3_CK                              | USART3_TX                                | UART4_TX                            | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC11    | -           | -                         | -                            | TIM8_CH2N                              | I3C1_SDA                                                           | -                                                         | SPI3_MISO/ I2S3_SDI                            | USART3_RX                                | UART4_RX                            | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC12    | TRACED3     | -                         | TIM15_CH1                    | TIM8_CH3N                              | -                                                                  | -                                                         | SPI3_MOSI/ I2S3_SDO                            | USART3_CK                                | UART5_TX                            | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC13    | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | FDCAN1_TX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC14    | -           | -                         | TIM12_CH1                    | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | FDCAN1_RX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port C | PC15    | -           | -                         | TIM12_CH2                    | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PD0     | -           | -                         | -                            | TIM8_CH4N                              | -                                                                  | -                                                         | -                                              | -                                        | UART4_RX                            | FDCAN1_RX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PD1     | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | UART4_TX                            | FDCAN1_TX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD2     | TRACED2     | -                         | -                            | -                                      | TIM15_BKIN                                                         | -                                                         | -                                              | -                                        | UART5_RX                            | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD3     | -           | -                         | -                            | -                                      | -                                                                  | SPI2_SCK/ I2S2_CK                                         | -                                              | USART2_CTS/ USART2_NSS                   | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD4     | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | USART2_RTS                               | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D |         |             |                           |                              |                                        |                                                                    |                                                           |                                                |                                          |                                     |                                   |                      | -                 |            |               |                           | EVENTOUT     |
| Port D | PD5 PD6 | - -         | TIM1_CH4N -               | - -                          | - -                                    | - -                                                                | SPI2_RDY SPI3_MOSI/ I2S3_SDO                              | - -                                            | USART2_TX USART2_RX                      | - -                                 | FDCAN1_TX -                       | - -                  | -                 | - -        | - -           | - -                       | EVENTOUT     |

![Image](DS_stm32c562ke_artifacts/image_000066_0351e4a14dfbb0a86d231d079fc36f3d117e261f64c9f517849a02400f46636d.png)

| Port   |      | AF0 - SYS   | AF1 - LPTIM1/ TIM1/2/17   | AF2 - I3C1/ TIM1/5/8/12/15   | AF3 - I3C1/LPTIM1/ LPUART1/ TIM1/5/8   | AF4 - I2C1/2/I3C1/ LPTIM1/SPI1/ I2S1/SPI3/ I2S3/ TIM15/ USART1/2   | AF5 - I3C1/LPTIM1/ SPI1/I2S1/ SPI2/I2S2/ SPI3/ I2S3/SYS   | AF6 - SPI1/I2S1/ SPI2/I2S2/ SPI3/I2S3/ UART4   | AF7 - SPI2/I2S2/ SPI3/I2S3/ USART1/2/3   | AF8 - I2C2/ LPUART1/ TIM5/UART4/5   | AF9 - FDCAN1/ I2C1/2/ SPI2/I2S2   | AF10 - CRS/TIM8/16   | AF11 - USART1/3   | AF12 - -   | AF13 - TIM8   | AF14 - COMP/ TIM2/UART5   | AF15 - SYS   |
|--------|------|-------------|---------------------------|------------------------------|----------------------------------------|--------------------------------------------------------------------|-----------------------------------------------------------|------------------------------------------------|------------------------------------------|-------------------------------------|-----------------------------------|----------------------|-------------------|------------|---------------|---------------------------|--------------|
|        | PD7  | -           | -                         | -                            | -                                      | -                                                                  | SPI1_MOSI/ I2S1_SDO                                       | SPI3_MISO/ I2S3_SDI                            | USART2_CK                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PD8  | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | USART3_TX                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PD9  | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | USART3_RX                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD10 | MCO2        | LPTIM1_CH2                | -                            | -                                      | -                                                                  | -                                                         | -                                              | USART3_CK                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD11 | -           | LPTIM1_IN2                | -                            | -                                      | -                                                                  | -                                                         | -                                              | USART3_CTS/ USART3_NSS                   | UART4_RX                            | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD12 | -           | LPTIM1_IN1                | -                            | TIM8_CH1N                              | -                                                                  | I3C1_SCL                                                  | -                                              | USART3_RTS                               | UART4_TX                            | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD13 | -           | LPTIM1_CH1                | -                            | TIM8_CH2N                              | -                                                                  | I3C1_SDA                                                  | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD14 | -           | -                         | -                            | TIM8_CH3N                              | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port D | PD15 | -           | -                         | -                            | TIM8_CH4N                              | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| E      | PE0  | -           | LPTIM1_ETR                | -                            | -                                      | -                                                                  | -                                                         | SPI3_RDY                                       | -                                        | -                                   | FDCAN1_RX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| E      | PE1  | -           | LPTIM1_IN2                | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | FDCAN1_TX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| E      | PE2  | TRACECLK    | LPTIM1_IN2                | -                            | -                                      | -                                                                  | SPI3_SCK/ I2S3_CK                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| E      | PE3  | TRACED0     | -                         | -                            | -                                      | TIM15_BKIN                                                         | -                                                         | -                                              | USART1_RX                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| E      | PE4  | TRACED1     | -                         | -                            | -                                      | TIM15_CH1N                                                         | SPI3_NSS/ I2S3_WS                                         | -                                              | USART1_TX                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| E      | PE5  | TRACED2     | -                         | -                            | -                                      | TIM15_CH1                                                          | SPI3_MISO/ I2S3_SDI                                       | -                                              | USART1_CK                                | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE6  | TRACED3     | TIM1_BKIN2                | -                            | -                                      | TIM15_CH2                                                          | SPI3_MOSI/ I2S3_SDO                                       | -                                              | USART1_CTS/ USART1_NSS                   | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE7  | -           | TIM1_ETR                  | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE8  | -           | TIM1_CH1N                 | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE9  | -           | TIM1_CH1                  | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE10 | -           | TIM1_CH2N                 | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE11 | -           | TIM1_CH2                  | -                            | -                                      | SPI1_RDY                                                           | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE12 | -           | TIM1_CH3N                 | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | COMP1_OUT                 | EVENTOUT     |
| Port   | PE13 | -           | TIM1_CH3                  | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE14 | -           | TIM1_CH4                  | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port   | PE15 | -           | TIM1_BKIN                 | -                            | TIM1_CH4N                              | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PH0  | -           | -                         | -                            | -                                      | I2C1_SDA                                                           | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PH1  | -           | -                         | -                            | -                                      | I2C1_SCL                                                           | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PH2  | MCO1        | TIM17_CH1N                | -                            | LPTIM1_IN2                             | -                                                                  | -                                                         | -                                              | -                                        | -                                   | FDCAN1_RX                         | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port H | PH3  | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port H | PH4  | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
| Port H | PH5  | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | -                                        | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |
|        | PH15 | -           | -                         | -                            | -                                      | -                                                                  | -                                                         | -                                              | USART1_RTS                               | -                                   | -                                 | -                    | -                 | -          | -             | -                         | EVENTOUT     |

![Image](DS_stm32c562ke_artifacts/image_000067_0351e4a14dfbb0a86d231d079fc36f3d117e261f64c9f517849a02400f46636d.png)

![Image](DS_stm32c562ke_artifacts/image_000068_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 5 Electrical characteristics

## 5.1 Parameter conditions

Unless otherwise specified, all voltages are referenced to VSS.

## 5.1.1 Minimum and maximum values

Unless otherwise specified the minimum and maximum values are guaranteed in the worst conditions of junction temperature, supply voltage and frequencies by tests in production on 100 % of the devices with an junction temperature at TJ = 25 °C and TJ = TJmax (given by the selected temperature range).

Data based on characterization results, design simulation and/or technology characteristics are indicated in the table footnotes. Based on characterization, the minimum and maximum values refer to sample tests and represent the mean value plus or minus three times the standard deviation (mean ± 3σ).

## 5.1.2 Typical values

Unless otherwise specified, typical data are based on TJ = 25 °C, VDD = 3.3 V (for the 2.7 V ≤ VDD ≤ 3.6 V voltage range). They are given only as design guidelines and are not tested. Typical ADC accuracy values are determined by characterization of a batch of samples from a standard diffusion

lot over the full temperature range, where 95% of the devices have an error less than or equal to the value indicated (mean ± 2σ).

## 5.1.3 Typical curves

Unless otherwise specified, all typical curves are given only as design guidelines and are not tested.

## 5.1.4 Loading capacitor

The loading conditions used for pin parameter measurement are shown in Figure 11.

## 5.1.5 Pin input voltage

The input voltage measurement on a pin of the device is described in Figure 12.

Figure 11. Pin loading conditions

![Image](DS_stm32c562ke_artifacts/image_000069_6a6e5b71e4f86ae263fb3160ce714ff1d5511f074e836fe9e986619fb8a52a37.png)

Figure 12. Pin input voltage

![Image](DS_stm32c562ke_artifacts/image_000070_869ff2deee8d15cb729647f545984b320e7d6a8635cec04cb71d8b1e4a103270.png)

![Image](DS_stm32c562ke_artifacts/image_000071_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.1.6 Power supply scheme

Each power supply pair must be decoupled with filtering ceramic capacitors as shown in the following figures. These capacitors must be placed as close as possible to, or below, the appropriate pins on the underside of the PCB to ensure the proper functionality of the device.

Figure 13. STM32C562xx power supply scheme

![Image](DS_stm32c562ke_artifacts/image_000072_b344ede200a08a09dc055795c33316edfbb775434e6c28b6b2dbc2c94e6375d0.png)

The external capacitor on VCAP pin requires the following characteristics:

- COUT = 2.2 μF
- COUT ESR &lt; 20 mΩ at 3 MHz
- COUT rated voltage ≥ 10 V

![Image](DS_stm32c562ke_artifacts/image_000073_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 5.2 Absolute maximum ratings

Stresses above the absolute maximum ratings listed in Table 15, Table 16, and Table 17 may damage permanently the device. These are stress ratings only and the functional operation of the device at these conditions is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability. Device mission profile (application conditions) is compliant with JEDEC JESD47 qualification standard. Extended mission profiles are available on demand.

Table 15. Voltage characteristics

All main power (VDD) and ground (VSS) pins must always be connected to the external power supply, in the permitted range.

The I/O structure options listed in this table can be a concatenation of options including the option explicitly listed. For instance, TT\_a refers to any TT I/O with \_a option. TT\_xx refers to any TT I/O and FT\_xx refers to any FT I/O.

| Symbols              | Ratings                                                         | Min     | Max                          | Unit   |
|----------------------|-----------------------------------------------------------------|---------|------------------------------|--------|
| VDDX - VSS           | External main supply voltage (including VDD, VDDA and VREF+)    | -0.3    | 4.0                          | V      |
| VIN (1)              | Input voltage on FT_xxx pins                                    | VSS-0.3 | MIN (VDD + 4.0V , 6.0 V) (2) | V      |
| VIN (1)              | Input voltage on TT_xx pins                                     | VSS-0.3 | 4.0                          | V      |
| VREF+-VDDA           | Allowed voltage difference for VREF+ > VDDA                     | -       | 0.4                          | V      |
| &#124;∆VDDX&#124;    | Variations between different VDDX power pins of the same domain | -       | 50.0                         | mV     |
| &#124;VSSx-VSS&#124; | Variations between all the different ground pins                | -       | 50.0                         | mV     |

1. VIN maximum must always be respected. Refer to Table 16 for the maximum allowed injected current values.

2. When the analog option is selected by enabling analog peripheral or the pull-up/pull-down resistors are enabled on a given pin, VIN must not exceed 4 V.
1. All main power (VDD) and ground (VSS) pins must always be connected to the external power supplies, in the permitted range.
2. This current consumption must be correctly distributed over all I/Os and control pins. The total output current must not be sunk/sourced between two consecutive power supply pins, referring to high pin count QFP packages.
3. A negative injection is induced by VIN &lt; VSS. IINJ(PIN) must never be exceeded. Refer also to Table 15 for the minimum allowed input voltage values.
4. Positive injection (when VIN &gt; VDDIOx) is not possible on these I/Os and does not occur for input voltages lower than the specified maximum value.
5. When several inputs are submitted to a current injection, the maximum ∑IINJ(PIN) is the absolute sum of the negative injected currents (instantaneous values).

Table 16. Current characteristics

| Symbol           | Ratings                                                              | Max   | Unit   |
|------------------|----------------------------------------------------------------------|-------|--------|
| ∑IVDD            | Total current into sum of all VDD power lines (source) (1)           | 200   | mA     |
| ∑IVSS            | Total current out of sum of all VSS ground lines (sink) (1)          | 200   | mA     |
| IVDD             | Maximum current into each VDD power pin (source) (1)                 | 100   | mA     |
| IVSS             | Maximum current out of each VSS ground pin (sink) (1)                | 100   | mA     |
| IIO              | Output current sunk by any I/O and control pin                       | 20    | mA     |
| IIO              | Output current sourced by any I/O and control pin                    | 20    | mA     |
| ∑I(PIN)          | Total output current sunk by sum of all I/Os and control pins (2)    | 140   | mA     |
| ∑I(PIN)          | Total output current sourced by sum of all I/Os and control pins (2) | 140   | mA     |
| IINJ(PIN) (3)(4) | Injected current on FT_xx, TT_xx, RST pins                           | -5/0  | mA     |
| ∑IINJ(PIN)       | Total injected current (sum of all I/Os and control pins) (5)        | ±25   | mA     |

![Image](DS_stm32c562ke_artifacts/image_000074_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

Table 17. Thermal characteristics

| Symbol   | Ratings                      | Value       | Unit   |
|----------|------------------------------|-------------|--------|
| TSTG     | Storage temperature range    | -65 to +150 | °C     |
| TJ       | Maximum junction temperature | 150         | °C     |

## 5.3 Operating conditions

## 5.3.1 General operating conditions

Table 18. General operating conditions

| Symbol   | Parameter                                         | Operating conditions    | Min                                                                                                                                                                                      | Typ                                                                                                                                                                                      | Max                                                                                                                                                                                      | Unit   |
|----------|---------------------------------------------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| VDD/VDDA | Standard operating voltage                        | -                       | 2.7 (1)                                                                                                                                                                                  | -                                                                                                                                                                                        | 3.6                                                                                                                                                                                      |        |
| VIN      | I/O Input voltage                                 | All I/O except TT_xx    | VSS-0.3                                                                                                                                                                                  | -                                                                                                                                                                                        | MIN (VDD + 3.6V , 5.5 V) (2)                                                                                                                                                             |        |
| VIN      | I/O Input voltage                                 | TT_xx I/O               | VSS-0.3                                                                                                                                                                                  | -                                                                                                                                                                                        | VDD + 0.3                                                                                                                                                                                | V      |
| VCAP     | Internal regulator ON                             | RUN, SLEEP, STOP0 Modes | 1.15                                                                                                                                                                                     | 1.20                                                                                                                                                                                     | 1.26                                                                                                                                                                                     |        |
| VCAP     | Internal regulator ON                             | STOP1 Mode              | 0.9                                                                                                                                                                                      | 0.95                                                                                                                                                                                     | 1.0                                                                                                                                                                                      |        |
| fHCLK    | AHB clock frequency                               | -                       | -                                                                                                                                                                                        | -                                                                                                                                                                                        | 144                                                                                                                                                                                      | MHz    |
| fPCLK    | APB clock frequency                               | -                       | -                                                                                                                                                                                        | -                                                                                                                                                                                        | 144                                                                                                                                                                                      |        |
| PD       | Power dissipation at TA = 85 °C for suffix 6 (3)  | -                       | See Section 6.9: Package thermal characteristics for application appropriate thermal resistance and package. Power dissipation is then calculated according ambient temperature (TA) and | See Section 6.9: Package thermal characteristics for application appropriate thermal resistance and package. Power dissipation is then calculated according ambient temperature (TA) and | See Section 6.9: Package thermal characteristics for application appropriate thermal resistance and package. Power dissipation is then calculated according ambient temperature (TA) and | mW     |
| PD       | Power dissipation at TA = 125 °C for suffix 3 (3) | -                       | maximum junction temperature (TJ) and selected thermal resistance.                                                                                                                       | maximum junction temperature (TJ) and selected thermal resistance.                                                                                                                       | maximum junction temperature (TJ) and selected thermal resistance.                                                                                                                       | mW     |
| TA       | Ambient temperature for suffix 3 version          | -                       | -40                                                                                                                                                                                      | -                                                                                                                                                                                        | 125                                                                                                                                                                                      | °C     |
| TA       | Ambient temperature for suffix 6 version          | -                       | -40                                                                                                                                                                                      | -                                                                                                                                                                                        | 85                                                                                                                                                                                       | °C     |
| TJ       | Junction temperature range for suffix 3 version   | -                       | -40                                                                                                                                                                                      | -                                                                                                                                                                                        | 140                                                                                                                                                                                      | °C     |
| TJ       | Junction temperature range for suffix 6 version.  | -                       | -40                                                                                                                                                                                      | -                                                                                                                                                                                        | 105                                                                                                                                                                                      | °C     |

1. When RESET is released, the functionality is guaranteed down to PDR minimum voltage.

2. For operation with voltage higher than VDD + 0.3 V, the internal pull-up and pull-down resistors must be disabled. The minimum and maximum input voltage (Vin) must comply with the selected peripheral enabled on the given GPIOs. Refer to the respective peripheral characteristics for details.

3. If TA is lower, higher PD values are allowed as long as TJ does not exceed TJmax (see Section 6.9: Package thermal characteristics).

![Image](DS_stm32c562ke_artifacts/image_000075_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.2 Operating conditions at power-up/power-down

The parameters given in the table below are derived from tests performed under the ambient temperature condition summarized in Table 18.

Table 19. Operating conditions at power-up/power-down

| Symbol   | Parameter          |   Min | Max   | Unit   |
|----------|--------------------|-------|-------|--------|
| tVDD     | VDD rise-time rate |     0 | ∞     | µs/V   |
| tVDD     | VDD fall-time rate |     0 | ∞     | ms/V   |

## 5.3.3 Embedded reset and power control block characteristics

The parameters given in the table below are derived from tests performed under the ambient temperature conditions summarized in Table 18.

Table 20. Embedded reset and power control block characteristics

The values in this table are evaluated by characterization - Not tested in production, unless otherwise specified.

| Symbol           | Parameter                                        | Conditions   | Min   | Typ   | Max   | Unit   |
|------------------|--------------------------------------------------|--------------|-------|-------|-------|--------|
| tRSTTEMPO (1)(2) | Reset temporization after POR released           | VDD rising   | -     | -     | 463   | µs     |
| VPOR/PDR         | Power-on/power-down reset threshold (BORH_EN =0) | Rising edge  | 2.56  | 2.61  | 2.64  | V      |
|                  |                                                  | Falling edge | 2.53  | 2.58  | 2.61  | V      |
| VPVD             | Programmable Voltage Detector threshold          | Rising edge  | 3.00  | 3.04  | 3.08  | V      |
| VPVD             |                                                  | Falling edge | 2.89  | 2.93  | 2.96  | V      |
| Vhyst_POR_PDR    | Hysteresis for power-on/power-down reset         | -            | -     | 30    | -     | mV     |
| Vhyst_PVD        | Hysteresis voltage of PVD                        | -            | -     | 110   | -     | mV     |
| IDD_PVD (2)      | PVD consumption from VDD                         | -            | -     | -     | 0.63  | µA     |

1. Specified by design - Not tested in production.

2. From POR threshold crossing to NRST pull-up resistor activation.

## 5.3.4 Inrush current and inrush electric charge characteristics

The parameters provided in the following table are specified by design simulation and are not tested in production.

## Table 21. Embedded internal voltage reference

The typical values are provided for VDD = 3.3V and for a typical decoupling capacitor value .

The product consumption on VDDCORE is not included in the inrush current and inrush electric charge

| Symbol   | Parameter                                                                               |   Typ | Unit   |
|----------|-----------------------------------------------------------------------------------------|-------|--------|
| IRUSH    | Inrush current during voltage regulator power-on (POR) or wake-up from standby          |    35 | mA     |
| QRUSH    | Inrush electric charge during voltage regulator power-on (POR) or wake-up from standby. |   2.8 | µC     |

![Image](DS_stm32c562ke_artifacts/image_000076_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.5 Embedded voltage reference

The parameters provided in Table 22. Embedded internal voltage reference are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Section 5.3.1.

Table 22. Embedded internal voltage reference

The values in this table are specified by design and not tested in production.

| Symbol             | Parameter                                                     | Conditions                      | Min   | Typ   | Max   | Unit   |
|--------------------|---------------------------------------------------------------|---------------------------------|-------|-------|-------|--------|
| VREFINT            | Internal reference voltages                                   | -40°C < TJ < 140 °C             | 1.180 | 1.217 | 1.250 | V      |
| tS_vrefint (1)(2)  | ADC sampling time when reading the internal reference voltage | -                               | 4.3   | -     | -     | µs     |
| tstart_vrefint (2) | Start time of reference voltage buffer when ADC is enable     | -                               | -     | -     | 4.4   | µs     |
| Irefbuf (2)        | Reference Buffer consumption for ADC                          | VDDA = 3.3 V                    | 9     | 13.5  | 23    | µA     |
| ΔVREFINT (2)       | Internal reference voltage spread over the temperature range  | -40 °C < TJ < 140 °C            | -     | 5     | 15    | mV     |
| Tcoeff             | Average temperature coefficient                               | Average temperature coefficient | -     | 19    | 67    | ppm/°C |
| VDDcoeff           | Average Voltage coefficient                                   | 3.0 V < VDD < 3.6 V             | -     | 10    | 1370  | ppm/V  |

1. The shortest sampling time for the application can be determined by multiple iterations.

2. Specified by design - Not tested in production.

Table 23. Internal reference voltage calibration values

| Symbol      | Parameter                                               | Memory address          |
|-------------|---------------------------------------------------------|-------------------------|
| VREFINT_CAL | Raw data acquired at temperature of 30 °C, VDDA = 3.3 V | 0x08FFF810 - 0x08FFF811 |

## 5.3.6 Supply current characteristics

The current consumption is a function of several parameters and factors such as the operating voltage, ambient temperature, I/O pin loading, device software configuration, operating frequencies, I/O pin switching rate, program location in memory and executed binary code.

The current consumption is measured as described in Current consumption measurement.

## Typical and maximum current consumption

The MCU is placed under the following conditions:

- All I/O pins are in analog input mode.
- All peripherals are disabled except when explicitly mentioned.
- The flash memory access time is adjusted with the minimum wait-state number, depending on the fHCLK frequency (refer to the tables Number of wait states according to CPU clock (HCLK) frequency available in the product reference manual).
- When the peripherals are enabled, fPCLK = fHCLK.

The parameters given in the tables below are derived from tests performed under ambient temperature and supply voltage conditions summarized in Section 5.3.1: General operating conditions. If not specified otherwise, typical data are measured with a VDD supply of 3.0 V, and maximum data are measured at 3.6 V.

![Image](DS_stm32c562ke_artifacts/image_000077_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.6.1 Current consumption in Run mode

## Table 24. Typical and maximum current consumption in Run mode

Evaluated by characterization - not tested in production, unless otherwise stated.

Clocked by HSI at 144 MHz or HSIDIV3 at 48MHz if not otherwise specified.

| Symbol       |                                                           |                                     | fHCLK (MHz)   | Typ   | Max       | Max       | Max        | Max        | Max        | unit   |
|--------------|-----------------------------------------------------------|-------------------------------------|---------------|-------|-----------|-----------|------------|------------|------------|--------|
| Symbol       |                                                           | Parameter Conditions                | fHCLK (MHz)   | Typ   | TJ = 30°C | TJ = 90°C | TJ = 110°C | TJ = 130°C | TJ = 140°C | unit   |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks disabled | Code in Flash, ICACHE 2-            | 144           | 11.5  | 12.00     | 13.50     | 14.50      | 17.00      | 18.50      |        |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks disabled | Ways                                | 48            | 4.1   | 4.35      | 5.75      | 7.15       | 9.45       | 11.00      |        |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks disabled | Code in Flash, ICACHE OFF           | 144           | 9.4   | 10.00     | 11.50     | 12.50      | 15.00      | 16.50      |        |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks disabled | Code in Flash, ICACHE OFF           | 48            | 4.0   | 4.35      | 5.70      | 7.05       | 9.35       | 11.00      |        |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks disabled | Code in SRAM2, ICACHE OFF, FLASH ON | 144           | 9.3   | 9.80      | 11.00     | 12.50      | 15.00      | 16.50      | mA     |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks disabled | Code in SRAM2, ICACHE OFF, FLASH ON | 48            | 3.4   | 3.60      | 5.05      | 6.40       | 8.70       | 10.50      | mA     |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks enabled  | Code in Flash, ICACHE 2- Ways       | 144 (2)       | 23.5  | 24.50     | 25.50     | 27.00      | 29.50      | 31.50      |        |
| IDD(Run) (1) | Supply current in Run mode all peripheral clocks enabled  | Code in Flash, ICACHE OFF           | 144 (2)       | 21.0  | 22.50     | 23.50     | 25.00      | 27.50      | 29.00      |        |

1. Measures done with prefetch enabled.
2. Clocked by PSI at 144 MHz with HSE at 16 MHz in bypass mode.

## Table 25. Typical current consumption in Run mode with CoreMark running from flash memory and SRAM

Evaluated by characterization - not tested in production, unless otherwise stated.

| Symbol       | Parameter                  | Conditions Peripheral                    | SYSCLK source   |   fHCLK (MHz) |   Typ | Unit   |   Typ | Unit   |
|--------------|----------------------------|------------------------------------------|-----------------|---------------|-------|--------|-------|--------|
| IDD(Run) (1) | Supply current in Run mode | Code in Flash, ICACHE 2-WAY, prefetch ON | PSI (2)         |           144 | 12.00 |        | 82.00 | µA/    |
| IDD(Run) (1) | Supply current in Run mode | Code in Flash, ICACHE 1-WAY, prefetch ON | PSI (2)         |           144 |  9.85 |        | 68.50 |        |
| IDD(Run) (1) | Supply current in Run mode | Code in Flash, ICACHE OFF, prefetch ON   | PSI (2)         |           144 |  9.45 |        | 65.50 |        |
| IDD(Run) (1) | Supply current in Run mode | Code in Flash, ICACHE OFF, prefetch OFF  | PSI (2)         |           144 |  8.40 | mA     | 58.50 | MHz    |
| IDD(Run) (1) | Supply current in Run mode | Code in SRAM2, ICACHE 2-WAY              | PSI (2)         |           144 | 11.50 |        | 78.00 |        |
| IDD(Run) (1) | Supply current in Run mode | Code in SRAM2, ICACHE 1-WAY              | PSI (2)         |           144 |  9.35 |        | 65.00 |        |
| IDD(Run) (1) | Supply current in Run mode | Code in SRAM2, ICACHE OFF                | PSI (2)         |           144 |  9.15 |        | 63.50 |        |

1. Measures done with prefetch enabled.
2. Clocked by PSI 144 MHz with HSE at 16 MHz on bypass mode.

## 5.3.6.2 Current consumption in Sleep mode

Table 26. Typical and maximum current consumption in Sleep mode

Evaluated by characterization - Not tested in production. Clocked by HSI at 144MHz of HSIDIV3 at 48MHz.

| Symbol     | Parameter                    | Conditions                     |   fHCLK - (MHz) |   Typ |   Max - TJ = 30 °C |   Max - TJ = 90 °C |   Max - TJ = 110 °C |   Max - TJ = 130 °C |   Max - TJ = 140 °C | Unit   |
|------------|------------------------------|--------------------------------|-----------------|-------|--------------------|--------------------|---------------------|---------------------|---------------------|--------|
| IDD(SLEEP) | Supply current in Sleep mode | All peripheral clocks disabled |             144 |  2.05 |               2.35 |               3.95 |                5.50 |                8.05 |               10.00 |        |
| IDD(SLEEP) | Supply current in Sleep mode | All peripheral clocks disabled |              48 |  0.93 |               1.15 |               2.80 |                4.35 |                6.95 |                8.85 | mA     |
| IDD(SLEEP) | Supply current in Sleep mode | All peripheral clocks enabled  |             144 | 15.00 |              15.50 |              17.00 |               18.50 |               21.00 |               22.50 |        |
| IDD(SLEEP) | Supply current in Sleep mode | All peripheral clocks enabled  |              48 |  5.30 |               5.60 |               7.00 |                8.40 |               11.00 |               12.50 |        |

![Image](DS_stm32c562ke_artifacts/image_000078_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.6.3 Current consumption in Stop mode

Table 27. Typical and maximum current consumption in Stop mode

Evaluated by characterization - not tested in production, unless otherwise stated.

| Symbol    | Parameter    |                      | Conditions   |   Typ |   Max - TJ = 30 °C |   Max - TJ = 90 °C |   Max - TJ = 110 °C |   Max - TJ = 130 °C |   Max - TJ = 140 °C | Unit   |
|-----------|--------------|----------------------|--------------|-------|--------------------|--------------------|---------------------|---------------------|---------------------|--------|
| IDD(STOP) | FLASH ON     | SRAM1/2 ON           | STOP0        |  0.19 |               0.34 |               1.60 |                2.80 |                4.80 |                6.15 |        |
| IDD(STOP) | FLASH ON     | SRAM1/2 ON           | STOP1        |  0.06 |               0.14 |               0.93 |                1.70 |                3.05 |                3.90 |        |
| IDD(STOP) | FLASH IN LOW | SRAM1/2 ON           | STOP0        |  0.17 |               0.32 |               1.60 |                2.75 |                4.75 |                6.10 | mA     |
| IDD(STOP) | FLASH IN LOW | SRAM1/2 ON           | STOP1        |  0.05 |               0.13 |               0.92 |                1.70 |                3.05 |                3.85 | mA     |
| IDD(STOP) | POWER        | SRAM1/2 Powered Down | STOP0        |  0.17 |               0.31 |               1.55 |                2.65 |                4.55 |                5.90 |        |
| IDD(STOP) | FLASH IN LOW | SRAM1/2 Powered Down | STOP1        |  0.05 |               0.12 |               0.82 |                1.50 |                2.70 |                3.55 |        |

## Table 28. Typical and maximum HSIKERON current consumption in Stop mode

Evaluated by characterization - not tested in production, unless otherwise stated.

| Symbol    | Parameter    | Conditions      |        |   Typ |   Max - TJ = 30 °C TJ |   Max - = 90 °C TJ |   Max - = 110 °C |   Max - TJ = 130 °C |   Max - TJ = 140 °C | Unit   |
|-----------|--------------|-----------------|--------|-------|-----------------------|--------------------|------------------|---------------------|---------------------|--------|
| IDD(Stop) | FLASH IN LOW | HSIKERON, STOP0 | HSI144 |  0.49 |                  0.63 |               1.85 |             3.00 |                4.90 |                6.20 | mA     |
| IDD(Stop) | POWER        |                 | HSI48  |  0.38 |                  0.52 |               1.75 |             2.90 |                4.80 |                6.10 |        |

## 5.3.6.4 Current consumption in Standby mode

## Table 29. Typical and maximum current consumption in Standby mode

Evaluated by characterization - not tested in production, unless otherwise stated.

| Symbol       | Parameter                               | RTC and (1) - LSE   |   Typ - 2.7 V |   Typ - 3 V |   Typ - 3.3 V | Max - TJ = 30 °C   | Max - TJ = 90 °C   | Max - TJ = 110 °C   | Max - TJ = 130 °C   | Max - TJ = 140 °C   | Unit   |
|--------------|-----------------------------------------|---------------------|---------------|-------------|---------------|--------------------|--------------------|---------------------|---------------------|---------------------|--------|
| IDD(Standby) | Supply current in Standby               | OFF                 |          2.75 |        2.90 |          3.00 | 3.80               | 9.90               | 18.00               | 36.50               | 51.00               |        |
| IDD(Standby) | mode, IWDG OFF                          | ON                  |          3.10 |        3.25 |          3.40 | -                  | -                  | -                   | -                   | -                   | μA     |
| IDD(Standby) | Supply current in Standby mode, IWDG ON | OFF                 |          3.10 |        3.25 |          3.40 | 5.10               | 10.00              | 18.00               | 37.00               | 51.00               | μA     |
| IDD(Standby) |                                         | ON                  |          3.40 |        3.55 |          3.75 | -                  | -                  | -                   | -                   | -                   | μA     |

1. LSE is in bypass mode at 32.768 KHz.

![Image](DS_stm32c562ke_artifacts/image_000079_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.6.5 Current consumption from peripherals

Table 30. Peripheral current consumption measured in Sleep mode

| Bus       | Peripheral   |   IDD(Typ) | Unit   |
|-----------|--------------|------------|--------|
| AHB1      | SRAM1        |       0.22 | µA/MHz |
| AHB1      | RAMCFG       |       0.70 | µA/MHz |
| AHB1      | ICACHE       |       0.20 | µA/MHz |
| AHB1      | CRC          |       0.70 | µA/MHz |
| AHB1      | FLASH        |       6.26 | µA/MHz |
| AHB1      | LPDMA1       |       1.22 | µA/MHz |
| AHB1      | LPDMA2       |       1.09 | µA/MHz |
| AHB1      | SRAM2        |       0.37 | µA/MHz |
| AHB2 APB1 | RNG          |       0.78 | µA/MHz |
| AHB2 APB1 | HASH         |       0.69 | µA/MHz |
| AHB2 APB1 | AES          |       0.92 | µA/MHz |
| AHB2 APB1 | DAC1         |       0.92 | µA/MHz |
| AHB2 APB1 | ADC12        |       5.51 | µA/MHz |
| AHB2 APB1 | GPIOA        |       0.07 | µA/MHz |
| AHB2 APB1 | GPIOB        |       0.07 | µA/MHz |
| AHB2 APB1 | GPIOC        |       0.09 | µA/MHz |
| AHB2 APB1 | GPIOD        |       0.07 | µA/MHz |
| AHB2 APB1 | GPIOE        |       0.08 | µA/MHz |
| AHB2 APB1 | GPIOH        |       0.06 | µA/MHz |
|           | FDCAN1       |       4.86 | µA/MHz |
|           | CRS          |       0.23 | µA/MHz |
|           | I2C1         |       1.97 | µA/MHz |
|           | I2C2         |       2.00 | µA/MHz |
|           | I3C1         |       0.28 | µA/MHz |
|           | UART4        |       3.47 | µA/MHz |
|           | UART5        |       3.43 | µA/MHz |
|           | USART2       |       3.69 | µA/MHz |
|           | USART3       |       3.62 | µA/MHz |
|           | COMP         |       0.19 | µA/MHz |
|           | SPI2/I2S2    |       1.59 | µA/MHz |
|           | SPI3/I2S3    |       1.50 | µA/MHz |
|           | WWDG         |       0.14 | µA/MHz |
|           | TIM2         |       0.28 | µA/MHz |
|           | TIM5         |       0.31 | µA/MHz |
|           | TIM6         |       0.26 | µA/MHz |
|           | TIM7         |       0.29 | µA/MHz |
|           | TIM12        |       0.27 | µA/MHz |
| APB2      | USB          |       2.11 | µA/MHz |

![Image](DS_stm32c562ke_artifacts/image_000080_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

| Bus   | Peripheral   |   IDD(Typ) | Unit   |
|-------|--------------|------------|--------|
| APB2  | USART1       |       3.39 | µA/MHz |
| APB2  | SPI1/I2S1    |       1.50 | µA/MHz |
| APB2  | TIM1         |       0.30 | µA/MHz |
| APB2  | TIM8         |       0.32 | µA/MHz |
| APB2  | TIM15        |       0.33 | µA/MHz |
| APB2  | TIM16        |       0.31 | µA/MHz |
| APB2  | TIM17        |       0.34 | µA/MHz |
| APB3  | RTC          |       3.47 | µA/MHz |
| APB3  | LPTIM1       |       0.78 | µA/MHz |
| APB3  | LPUART       |       2.68 | µA/MHz |
| APB3  | SBS          |       0.32 | µA/MHz |

![Image](DS_stm32c562ke_artifacts/image_000081_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.7 Wake-up time from low-power modes and voltage scaling transition times

The wake-up times given in the table below are the latency between the event and the execution of the first user instruction.

The device goes in low-power mode after the WFE (wait for event) instruction

## Table 31. Wake-up time from low-power modes

1. Evaluated by characterization - Not tested in production.
2. The wakeup times are measured from the wakeup event to the point in which the application code reads the first instruction.

| Symbol       | Parameter                    | Conditions                            | Wakeup clock   | fHCLK (MHz)   |   Typ | Max   | Unit             |
|--------------|------------------------------|---------------------------------------|----------------|---------------|-------|-------|------------------|
| twu(Sleep)   | Wakeup from Sleep            | Instruction cache enabled or disabled | -              | -             |    16 | 16    | CPU clock cycles |
| twu(Stop)    | Wakeup from Stop 0           | Flash memory in normal mode           | HSI            | 144           |   3.6 | 5     |                  |
| twu(Stop)    | Wakeup from Stop 0           | Flash memory in low-power mode        | HSI            | 144           |   7.2 | 11    |                  |
| twu(Stop)    | Wakeup from Stop 0           | Flash memory in normal mode           | HSIDIV3        | 48            |   5.1 | 7     |                  |
| twu(Stop)    | Wakeup from Stop 0           | Flash memory in low-power mode        | HSIDIV3        | 48            |   8.6 | 13.5  |                  |
| twu(Stop)    | Wakeup from Stop 1 (1)       | Flash memory in normal mode           | HSI            | 144           |  37.0 | 49    | µs               |
| twu(Stop)    | Wakeup from Stop 1 (1)       | Flash memory in low-power mode        | HSI            | 144           |  40.5 | 58    |                  |
| twu(Stop)    | Wakeup from Stop 1 (1)       | Flash memory in normal mode           | HSIDIV3        | 48            |  39.0 | 53    |                  |
| twu(Stop)    | Wakeup from Stop 1 (1)       | Flash memory in low-power mode        | HSIDIV3        | 48            |  42.0 | 61    |                  |
| twu(Standby) | Wakeup from Standby mode (1) | -                                     | HSIDIV3        | 48            |   445 | -     |                  |

1. Those parameters depend on VCAP capacitance value and VCAP voltage at the instant of the wake-up event.

Table 32. Wake-up time using USART/LPUART

| Symbol              | Parameter                                                                                                                                                 | Condition   |   Typ |   Max (1) | Unit   |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|-------|-----------|--------|
| tWUUSART/ tWULPUART | Wake-up time needed to calculate the maximum USART/LPUART baudrate allowing to wake up from Stop mode when USART/LPUART clock source is 48 MHz by HSIDIV3 | Stop 0 mode |   4.8 |       6.6 | µs     |
|                     |                                                                                                                                                           | Stop 1 mode |       |           |        |

1. Specified by design - Not tested in production.

![Image](DS_stm32c562ke_artifacts/image_000082_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.8 External clock timing characteristics

## 5.3.8.1 High-speed external user clock generated from an external source

In bypass mode, the HSE oscillator is switched off and the input pin is a standard GPIO.

The external clock signal has to respect the I/O characteristics in I/O port characteristics. However, the recommended clock input waveform is shown in the figure below.

Table 33. High-speed external user clock characteristics

Specified by design and not tested in production.

| Symbol                    | Parameter                            | Conditions                              | Min             | Typ   | Max            | Unit   |
|---------------------------|--------------------------------------|-----------------------------------------|-----------------|-------|----------------|--------|
| fHSE_ext                  | User external clock source frequency | Digital mode (HSEYBYP = 1, HSEEXT = 1)  | -               | -     | 50             | MHz    |
| fHSE_ext                  | User external clock source frequency | Analolog mode (HSEYBYP = 1, HSEEXT = 0) | 4               | -     | 50             | MHz    |
| VHSEH                     | OSC_IN input pin high-level voltage  | Digital mode (HSEYBYP = 1, HSEEXT = 1)  | 0.7 × VDD       | -     | VDD            | V      |
| VHSEL                     | OSC_IN input pin low-level voltage   | Digital mode (HSEYBYP = 1, HSEEXT = 1)  | VSS             | -     | 0.3 × VDD      | V      |
| tw(HSEH) (1) tw(HSEL) (1) | OSC_IN high or low time              | Digital mode (HSEYBYP = 1, HSEEXT = 1)  | 7               | -     | -              | ns     |
| DuCyHSE                   | OSC_IN duty cycle                    | Digital mode (HSEYBYP = 1, HSEEXT = 1)  | 45              | -     | 55             | %      |
| VHSE_ext_PP (2)           | OSC_IN peak-to-peak amplitude        | Analog mode (HSEBYP = 1, HSEEXT = 0)    | 0.2             | -     | 2/3 VDD        | V      |
| VHSE_ext                  | OSC_IN input range                   | Analog mode (HSEBYP = 1, HSEEXT = 0)    | 0               | -     | VDD            | V      |
| tr(HSE), tf(HSE)          | OSC_IN rise and fall time            | Analog mode (HSEBYP = 1, HSEEXT = 0)    | 0.05 / fext_ext | -     | 0.3 / fext_ext | ns     |

1. There is no specified rise and fall time for a digital input signal, but the VHSEH and VHSEL conditions must be fulfilled .
2. The DC component of the signal must ensure that the signal peaks are located between VDD and VSS.

Figure 14. AC timing diagram for high-speed external clock source (digital mode)

![Image](DS_stm32c562ke_artifacts/image_000083_c0b2ec0931589d4c8d0ac38b859c4c4f12eb0c6bfd8115db62b7f1b77fbfecab.png)

DT67850V3

Figure 15. AC timing diagram for high-speed external clock source (analog mode)

![Image](DS_stm32c562ke_artifacts/image_000084_655914d50438233d02fabb5ded9cff08c2c8a3f5ac98d15ce2d0ad01c94bbe4b.png)

![Image](DS_stm32c562ke_artifacts/image_000085_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.8.2 Low-speed external user clock generated from an external source

In bypass mode, the LSE oscillator is switched off and the input pin is directly connected to the LSE clock detector (LSECSS). The external clock signal has to respect the parameters specified in Table 34, as shown also by the waveforms in Figure 16.

Table 34. Low-speed external user clock characteristics

Specified by design and not tested in production.

| Symbol                  | Parameter                                       | Conditions                                    | Min     | Typ    | Max     | Unit   |
|-------------------------|-------------------------------------------------|-----------------------------------------------|---------|--------|---------|--------|
| fLSE_ext                | User external clock source frequency            | External digital/analog clock                 | -       | 32.768 | 1000    | kHz    |
| VLSEH                   | Digital OSC_IN input high level                 | External digital clock                        | 0.7 VDD | -      | VDD     | V      |
| VLSEL                   | OSC32_IN input pin low level voltage            | External digital clock                        | VSS     | -      | 0.3 VDD | V      |
| tw(LSEH)/tw(LSEL)       | OSC32_IN high or low time                       | External digital clock                        | 250     | -      | -       | ns     |
| Vlsw_H                  | Analog low swing OSC_IN high level              | External analog low swing clock               | 0.6     |        | 1.225   |        |
| Vlsw_L                  | Analog low swing OSC_IN low level               | External analog low swing clock               | 0.35    |        | 0.8     | V      |
| VlswLSE (VLSEH - VLSEL) | Analog low swing OSC_IN peak-to- peak amplitude | External analog low swing clock               | 0.2     |        | 0.875   |        |
| DuCyLSE                 | Analog low swing OSC_IN duty cycle              | External analog Low Swing Clock               | 45      | 50     | 55      | %      |
| trLSE/tfLSE             | Analog low swing OSC_IN rise and fall time      | Externala analog low swing clock 10 % to 90 % | -       | 100    | 200     | ns     |

Figure 16. Low-speed external clock source AC timing diagram

![Image](DS_stm32c562ke_artifacts/image_000086_73ff6d432651bf70566c4ea8c24383a5ad6d09a1bf2ecd8e43ec3ef68d8d0554.png)

![Image](DS_stm32c562ke_artifacts/image_000087_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.8.3 High-speed external clock generated from a crystal/ceramic resonator

The high-speed external (HSE) clock can be supplied with a 4 to 48 MHz crystal/ceramic resonator oscillator. All the information given in this paragraph are based on design simulation results obtained with typical external components specified in the table below.

In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins, in order to minimize the output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

Table 35. 4-50 MHz HSE oscillator characteristics

Specified by design and not tested in production.

| Symbol    | Parameter                   | Operating conditions (1)                  | Min   | Typ   | Max   | Unit   |
|-----------|-----------------------------|-------------------------------------------|-------|-------|-------|--------|
| F         | Oscillator frequency        | -                                         | 4     | -     | 50    | MHz    |
| RF        | Feedback resistor           | -                                         | -     | 200   | -     | kΩ     |
| IDD(HSE)  | HSE current consumption     | During startup (2)                        | -     | -     | 10    |        |
| IDD(HSE)  | HSE current consumption     | VDD = 3 V, Rm = 20 Ω CL=10 pF at 4 MHz    | -     | 0.4   | -     |        |
| IDD(HSE)  | HSE current consumption     | VDD=3 V, Rm = 20 Ω CL = 10 pF at 8 MHz    | -     | 0.4   | -     |        |
| IDD(HSE)  | HSE current consumption     | VDD = 3 V, Rm = 20 Ω CL = 10 pF at 16 MHz | -     | 0.6   | -     | mA     |
| IDD(HSE)  | HSE current consumption     | VDD = 3 V, Rm = 20 Ω CL = 10 pF at 32 MHz | -     | 0.7   | -     |        |
| IDD(HSE)  | HSE current consumption     | VDD = 3 V, Rm = 20 Ω CL=10 pF at 48 MHz   | -     | 1.2   | -     |        |
| Gmcritmax | Maximum critical crystal gm | Startup                                   | -     | -     | 1.5   | mA/V   |
| tSU (3)   | Start-up time               | VDD is stabilized                         | -     | 2     | -     | ms     |

1. Resonator characteristics given by the crystal/ceramic resonator manufacturer.
2. This consumption level occurs during the first 2/3 of the tSU(HSE) startup time.
3. tSU(HSE) is the startup time measured from the moment it is enabled (by software) to a stabilized 8 MHz oscillation is reached. This value is measured for a standard crystal resonator and it can vary significantly with the crystal manufacturer.

Note: For information on selecting the crystal, refer to the application note 'Oscillator design guide for STM8AF/AL/S, STM32 MCUs and MPUs' (AN2867).

Figure 17. Typical application with a 8 MHz crystal

![Image](DS_stm32c562ke_artifacts/image_000088_2847e09797034401282f7f6fe1717d1727cb6824d8b2bca1745901183fc23bc7.png)

(1): REXT value depends on the crystal characteristics.

DT19876V1

![Image](DS_stm32c562ke_artifacts/image_000089_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.8.4 Low-speed external clock generated from a crystal resonator

The low-speed external (LSE) clock can be supplied with a 32.768 kHz crystal resonator oscillator. All the information given in this paragraph are based on design simulation results obtained with typical external components specified in the table below. In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins in order to minimize output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

Table 36. LSE oscillator characteristics (fLSE = 32.768 kHz)

Specified by design and not tested in production.

| Symbol    | Parameter                   | Operating conditions (1)                       | Min   | Typ    | Max   | Unit   |
|-----------|-----------------------------|------------------------------------------------|-------|--------|-------|--------|
| F         | Oscillator frequency        | -                                              | -     | 32.768 | -     | kHz    |
| IDD       | LSE current consumption     | LSEDRV[1:0] = 00, Low drive capability         | -     | 246    | -     | nA     |
| IDD       |                             | LSEDRV[1:0] = 01, Medium low drive capability  | -     | 333    | -     | nA     |
| IDD       |                             | LSEDRV[1:0] = 10, Medium high drive capability | -     | 462    | -     | nA     |
| IDD       |                             | LSEDRV[1:0] = 11, High drive capability        | -     | 747    | -     | nA     |
| Gmcritmax | Maximum critical crystal Gm | LSEDRV[1:0] = 00, Low drive capability         | -     | -      | 0.5   | µA/V   |
| Gmcritmax | Maximum critical crystal Gm | LSEDRV[1:0] = 01, Medium low drive capability  | -     | -      | 0.75  | µA/V   |
| Gmcritmax | Maximum critical crystal Gm | LSEDRV[1:0] = 10, Medium high drive capability | -     | -      | 1.7   | µA/V   |
| Gmcritmax | Maximum critical crystal Gm | LSEDRV[1:0] = 11, High drive capability        | -     | -      | 2.7   | µA/V   |
| tSU (2)   | Startup time                | VDD is stabilized                              | -     | 2      | -     | s      |

1. Refer to the following note and caution paragraphs, and to the application note AN2867 "Oscillator design guide for ST microcontrollers.

2. tSU is the startup time measured from the moment it is enabled (by software) to a stabilized 32.768k Hz oscillation is reached. This value is measured for a standard crystal resonator and it can vary significantly with the crystal manufacturer.

Note:

For information on selecting the crystal, refer to the application note 'Oscillator design guide for STM8AF/AL/S, STM32 MCUs and MPUs' (AN2867).

Figure 18. Typical application with a 32.768 kHz crystal

Resonator with integrated capacitors

![Image](DS_stm32c562ke_artifacts/image_000090_47ad3ac9adef397de92c45691654ec85d334bb4bd747dccdfa7038fc2329aae7.png)

Note: CL1 and CL2 are external load capacitances. Cs (stray capacitance) is the sum of the device OSC32\_IN/OSC32\_OUT pins equivalent parasitic capacitance (CS\_PARA), and the PCB parasitic capacitance.

Note:

An external resistor is not required between OSC32\_IN and OSC32\_OUT and it is forbidden to add one.

DT70418V1

![Image](DS_stm32c562ke_artifacts/image_000091_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.9 Internal clock timing characteristics

The parameters given in the tables below are derived from tests performed under ambient temperature and supply voltage conditions summarized in Table 18. The curves provided are characterization results, not tested in production.

## 5.3.9.1 High-speed internal HSI144 oscillator

Table 37. HSI144 oscillator characteristics

| Symbol                 | Parameter                                                                                                                 | Conditions              | Min    | Typ   | Max    | Unit   |
|------------------------|---------------------------------------------------------------------------------------------------------------------------|-------------------------|--------|-------|--------|--------|
| fHSI (1)               | HSI frequency                                                                                                             | VDD = 3.3 V, TJ = 30 °C | 144.07 | -     | 145.08 | MHz    |
| TRIM (2)               | USER trimming step                                                                                                        | -                       | -      | 0.1   | 0.15   |        |
| USER TRIM COVERAGE (2) | USER TRIMMING Coverage positive                                                                                           | 80 steps                | 5.2%   | 8%    | -      |        |
| USER TRIM COVERAGE (2) | USER TRIMMING Coverage negative                                                                                           | 48 steps                | -3.1%  | -4.8% | -      |        |
| DuCy(HSI) (2)          | Duty Cycle                                                                                                                | -                       | 45     |       | 55     |        |
| ΔTEMP (HSI) (3)        | HSI oscillator frequency drift over temperature (the reference is 144 MHz.)                                               | TJ = -20 to 130 °C      | -1     | -     | 1      | %      |
| ΔTEMP (HSI) (3)        | HSI oscillator frequency drift over temperature (the reference is 144 MHz.)                                               | TJ = -40 to TJmax °C    | -1.5   | -     | 1.5    |        |
| ΔVDD(HSI) (2)(4)       | HSI oscillator frequency drift with VDDSection 5.3.9.1: High-speed internal HSI144 oscillator (5) (the reference is 3.3V) | VDD from 2.7 V to 3.6 V | -      | -     | - 0.1  |        |
| tsu(HSI) (3)           | HSI oscillator start-up time (PSI Off)                                                                                    | -                       | -      | 3     | 4.5    |        |
| tsu(HSI) (3)           | HSI oscillator start-up time (PSI On)                                                                                     | -                       | -      | 0.5   | -      |        |
| tstab (2)              | stabilization time (PSI OFF from Enable)                                                                                  | +/-1% of target freq    | -      | -     | 8      | µs     |
| tstab (2)              | stabilization time (PSI ON from Enable)                                                                                   | +/-1% of target freq    | -      | -     | 0.7    |        |
| IDD(HSI) (2)(6)        | HSI supply regulation block oscillator power consumption                                                                  | -                       | -      | 91    | -      | µA     |
| IDD(HSI) (2)(6)        | HSI oscillator power consumption                                                                                          | -                       | -      | 28    | -      |        |
| NT jitter (2)          | Next transition jitter (7) .                                                                                              | On HSIDIV3              | -      | 52    | 322    |        |
| PT jitter (2)          | Paired transition jitter (8)                                                                                              | On HSIDIV3              | -      | 62    | 394    |        |
| Per jitter (2)         | Period Jitter standard deviation                                                                                          | On HSIS                 |        | 15    |        | ps     |
| Per jitter (2)         | Period Jitter standard deviation                                                                                          | On HSIDIV3              |        | 26    |        | ps     |

1. Tested in production.
2. Specified by design - Not tested in production.
3. Evaluated by characterization - Not tested in production.
4. ΔfHSI = ΔTEMP + ΔVDD
5. These values are obtained by using formula: (Freq(3.6 V) - Freq(3.3 V)) / Freq(3.3 V) or (Freq(3.6 V) - Freq(2.7 V)) / Freq(2.7 V).
6. The supply regulation consumption is common to HSI and PSI. (To be counted once if both oscillators are ON).
7. Jitter measurements are performed without clock source activated in parallel. Typical value is standard deviation, Maximum is peak measure on TIE-8 over 36 cycles.
8. Jitter measurements are performed without clock source activated in parallel. Typical value is standard deviation, Maximum is peak measure on TIE-16 over 36 cycles.

![Image](DS_stm32c562ke_artifacts/image_000092_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Figure 19. HSI frequency versus temperature

![Image](DS_stm32c562ke_artifacts/image_000093_6b48439cdf2e4a9c87734998b3ffdb4ea67f708959b7551902b306e99f974499.png)

![Image](DS_stm32c562ke_artifacts/image_000094_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.9.2 PSI oscillator characteristics

Table 38. PSI oscillator characteristics

| Symbol           | Parameter                                               | Conditions                            | Min (1)   | Typ         | Max                          | Unit   |
|------------------|---------------------------------------------------------|---------------------------------------|-----------|-------------|------------------------------|--------|
|                  |                                                         | If reference is HSE                   | -         | 100         | -                            |        |
|                  |                                                         | at 8, 16, 24, 32 or 48 MHz            | -         | 144         | -                            |        |
|                  |                                                         | or HSIDIV18                           | -         | 160 (2)     | -                            |        |
|                  |                                                         | If reference is HSE at 25 or 50       | -         | 100         | -                            |        |
| fPSI             | PSI potential frequency                                 | MHz                                   | -         | 141.67      | -                            | MHz    |
|                  |                                                         | MHz                                   | -         | 158.33 (2)  | -                            | MHz    |
|                  |                                                         | If reference is LSE at 32 KHz         | -         | 100.008     | -                            | MHz    |
|                  |                                                         | If reference is LSE at 32 KHz         | -         | 144.015     | -                            | MHz    |
|                  |                                                         | If reference is LSE at 32 KHz         | -         | 160.006 (2) | -                            | MHz    |
| DuCy(PSI) (3)    | Duty Cycle                                              | -                                     | 45        |             | 55                           | %      |
| tsu(PSI) (4)     | PSI startup time                                        | On 32 KHz                             | -         | 850         | 1750                         | µs     |
| tsu(PSI) (4)     | PSI startup time                                        | On 8 MHz                              | -         | 25          | 45                           | µs     |
| IDD(PSI) (3) (5) | PSI supply regulation bloc oscillator power consumption | If HSI not ON                         | -         | 91          | -                            |        |
|                  | PSI oscillator power consumption                        | 100 MHz                               | -         | 95          | -                            | µA     |
|                  | PSI oscillator power consumption                        | 144 MHz                               | -         | 68          | -                            | µA     |
|                  | PSI oscillator power consumption                        | 160 MHz                               | -         | 77          | -                            |        |
| NT jitter (3)    | Next transition jitter (6)                              | On PSIDIV3 (48 MHz with 32 kHz CK_IN) | -         | 46.8        | 264                          | ps     |
| NT jitter (3)    |                                                         | On PSIDIV3 (48 MHz with 8 MHz CK_IN)  | -         | 52.6        | 276                          | ps     |
| PT jitter (3)    | Paired transition jitter (7)                            | On PSIDIV3 (48 MHz with 32 kHz CK_IN) | -         | 54.4        | 331                          | ps     |
|                  |                                                         | On PSIDIV3 (48 MHz with 8 MHz CK_IN)  | -         | 60.6        | 367                          | ps     |
|                  |                                                         | On PSIS (100 MHz)                     | -         | 15.5        | -                            | ps     |
|                  |                                                         | On PSIDIV3 (33.33 MHz)                | -         | 27          | -                            | ps     |
| (3)              |                                                         | On PSIS (144 MHz)                     | -         | 14          | -                            | ps     |
| (3)              | Period Jitter standard deviation                        | On PSIDIV3 (48 MHz)                   | -         | 24.5        | -                            | ps     |
| (3)              |                                                         | On PSIS (160 MHz)                     | -         | 13.5        | -                            | ps     |
| (3)              |                                                         | On PSIDIV3 (53.33 MHz)                | -         | 23          | -                            | ps     |
|                  |                                                         | On PSIS                               | -         | -           | 13.7                         | ns     |
| LT jitter (3)    | Long term jitter ethernet                               | (100 MHz with 32 kHz CK_IN) On PSIS   | -         | -           | (RMS) 96.7 (peak) 0.79 (RMS) | ns     |

![Image](DS_stm32c562ke_artifacts/image_000095_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

| Symbol        | Parameter                                        | Conditions                         | Min (1)   | Typ   | Max                    | Unit   |
|---------------|--------------------------------------------------|------------------------------------|-----------|-------|------------------------|--------|
| LT jitter (3) | Long term jitter ethernet Long term jitter FDCAN | (100 MHz with 8 MHz CK_IN )        |           |       | 6.69 (peak)            |        |
| LT jitter (3) |                                                  | On PSIK (40 MHz with 32 kHz CK_IN) | -         | -     | 13.3 (RMS) 83.6 (peak) | ns     |
| LT jitter (3) |                                                  | On PSIK (40 MHz with 8 MHz CK_IN)  |           |       |                        |        |
| LT jitter (3) |                                                  |                                    | -         | -     | 0.775 (RMS)            | ns     |
| LT jitter (3) |                                                  |                                    |           |       | 6.16 (peak)            |        |

1. Tested in production.
2. Frequencies above the supported product's maximum frequency can only be used once divided through PSIK or PSIDIV4 dividers.
3. Specified by design - Not tested in production.
4. Evaluated by characterization - Not tested in production.
5. The supply regulation consumption is common to HSI and PSI. (To be counted once if both oscillators are ON)
6. Jitter measurements are performed without clock source activated in parallel. The typical value refer to the standard deviation, while the maximum is the peak measurement of TIE-8 over 36 cycles.
7. Jitter measurements are performed without clock source activated in parallel. The typical value refer to the standard deviation, while the maximum is the peak measurement of TIE-16 over 36 cycles.

![Image](DS_stm32c562ke_artifacts/image_000096_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.9.3 Low-speed internal (LSI) RC oscillator

Table 39. LSI oscillator characteristics

| Symbol                      | Parameter                                                                         | Conditions                               | Min               | Typ   | Max               | Unit   |
|-----------------------------|-----------------------------------------------------------------------------------|------------------------------------------|-------------------|-------|-------------------|--------|
| fLSI                        | LSI frequency                                                                     | VDD = 3.3 V, TJ = 25°C TJ = -40 to 130°C | 31.4 (1) 29.4 (2) | 32    | 32.6 (1) 33.6 (2) | kHz    |
|                             |                                                                                   | TJ = -40 to 140°C                        | 28.6 (2)          | -     | 33.6 (2)          |        |
| tsu(LSI) (3) tstab(LSI) (3) | LSI oscillator startup time LSI oscillator stabilization time (5% of final value) | - -                                      | -                 | 80    | 130 170           | µs     |
| IDD(LSI) (3)                | LSI oscillator power consumption                                                  |                                          | -                 | 120   | 280               | nA     |
|                             |                                                                                   | -                                        | -                 | 130   |                   |        |

1. Guaranteed by test production.

2. Evaluated by characterization - Not tested in production.
3. Specified by design - Not tested in production.

## 5.3.10 Flash memory characteristics

Table 40. Flash memory characteristics

Specified by design and not tested in production.

| Symbol   | Parameter      | Conditions   | Min   |   Typ | Max   | Unit   |
|----------|----------------|--------------|-------|-------|-------|--------|
| IDD      | Supply current | Word program | -     |     1 | -     |        |
| IDD      | Supply current | Page erase   | -     |   0.8 | -     | mA     |
| IDD      | Supply current | Mass erase   | -     |   0.8 | -     |        |

Table 41. Flash memory programming

| Symbol     | Parameter              | Conditions                 | Min(1)   | Typ   |   Max (1) | Unit   |
|------------|------------------------|----------------------------|----------|-------|-----------|--------|
| tprog      | Word programming time  | 128 bits (user area)       | -        | 20.0  |     160.0 | µs     |
| tprog      | Word programming time  | 16 bits (OTP / EDATA area) | -        | 20.0  |     160.0 | µs     |
| tERASE 8KB | Page (8 KB) erase time | -                          | -        | 2.0   |       2.1 | ms     |
| tERASE 2KB | Page (2 KB) erase time | -                          | -        | 2.0   |       2.1 | ms     |
| tME        | Bank Mass erase time   | -                          | -        | 96.0  |           | ms     |
| tME        | Mass erase time        | -                          | -        | 192.0 |     200.0 | ms     |
| Vprog      | Programming voltage    | -                          | 2.65     | -     |       3.6 | V      |

1. Evaluated by characterization - Not tested in production.

Table 42. Flash memory user and EDATA endurance and data retention

| Symbol   | Parameter      | Conditions                                  |   Min (1) | Unit   |
|----------|----------------|---------------------------------------------|-----------|--------|
| NEND     | Endurance      | TJ = -40 to 140 °C                          |        10 | Kcycle |
| tRET     | Data retention | 1 Kcycle at TJ = 125 °C 1 Kcycle at = 85 °C |        10 | Year   |
| tRET     | Data retention | TJ 10 Kcycle at = 55 °C                     |        30 | Year   |
| tRET     | Data retention | TJ                                          |        30 | Year   |

1. Evaluated by characterization - Not tested in production.

![Image](DS_stm32c562ke_artifacts/image_000097_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.11 EMC characteristics

Susceptibility tests are performed on a sample basis during device characterization.

## Functional EMS (electromagnetic susceptibility)

While a simple application is executed on the device (toggling two LEDs through the I/O ports), the device is stressed by two electromagnetic events until a failure occurs. The failure is indicated by the LEDs as follows:

- Electrostatic discharge (ESD) (positive and negative): applied to all device pins until a functional disturbance occurs. This test is compliant with the IEC 61000-4-2 standard.
- FTB (fast transient voltage burst) (positive and negative): applied to VDD and VSS pins through a 100 pF capacitor, until a functional disturbance occurs. This test is compliant with the IEC 61000-4-4 standard.

A device reset allows normal operations to be resumed.

The test results are given in the table below. They are based on the EMS levels and classes defined in application note EMC design guide for STM8, STM32 and Legacy MCUs (AN1709).

Table 43. EMS characteristics

| Symbol   | Parameter                                                                                                               | Conditions                                                                           | Level/ Class   |
|----------|-------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|----------------|
| VFESD    | Voltage limits to be applied on any I/O pin to induce a functional disturbance                                          | VDD = 3.3 V, TA = 25°C, fHCLK = 144 MHz, LQFP100 package conforming to IEC 61000-4-2 | 2B             |
| VEFTB    | Fast transient voltage burst limits to be applied through 100 pF on VDD and VSS pins to induce a functional disturbance | VDD = 3.3 V, TA = 25°C, fHCLK = 144 MHz, LQFP100 package conforming to IEC 61000-4-4 | 5A             |

## Designing hardened software to avoid noise problems

The EMC characterization and optimization are performed at component level with a typical application environment and simplified MCU software. Note that good EMC performance is highly dependent on the user application and the software in particular.

Therefore it is recommended that the user applies EMC software optimization and prequalification tests in relation with the EMC level requested for the application.

## Software recommendations

The software flowchart must include the management of runaway conditions such as:

- Corrupted program counter
- Unexpected reset
- Critical data corruption (control registers)

## Prequalification trials

Most of the common failures (unexpected reset and program counter corruption) can be reproduced by manually forcing a low state on the NRST pin or the oscillator pins for one second.

To complete these trials, ESD stress can be applied directly on the device, over the range of specification values. When unexpected behavior is detected, the software can be hardened to prevent unrecoverable errors occurring. See application note Software techniques for improving microcontrollers EMC performance (AN1015) for more details.

## Electromagnetic Interference (EMI)

The electromagnetic field emitted by the device is monitored while a simple application is executed (toggling two LEDs through the I/O ports). This emission test is compliant with IEC 61967-2 standard that specifies the test board and the pin loading.

![Image](DS_stm32c562ke_artifacts/image_000098_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

Table 44. EMI characteristics for fHSE = 16 MHz and fHCLK = 144 MHz

| Symbol   | Parameter   | Conditions                                                           | Monitored frequency band   |   Value | Unit   |
|----------|-------------|----------------------------------------------------------------------|----------------------------|---------|--------|
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 ° C, LQFP100 package compliant with IEC 61967-2 | 0.1 MHz to 30 MHz          |      16 | dBμV   |
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 ° C, LQFP100 package compliant with IEC 61967-2 | 30 MHz to 130 MHz          |      -1 | dBμV   |
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 ° C, LQFP100 package compliant with IEC 61967-2 | 130 MHz to 1 GHz           |      21 | dBμV   |
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 ° C, LQFP100 package compliant with IEC 61967-2 | 1 GHz to 2 GHz             |      13 | dBμV   |
| SEMI     | Level (2)   | VDD = 3.6 V, TA = 25 ° C, LQFP100 package compliant with IEC 61967-2 | 0.1 MHz to 2 GHz           |     3.5 | -      |

1. Refer to the EMI radiated test section of the application note EMC design guide for STM8, STM32 and Legacy MCUs (AN1709).
2. Refer to the EMI level classification section of the application note EMC design guide for STM8, STM32 and Legacy MCUs (AN1709).

## 5.3.12 Electrical sensitivity characteristics

Based on three different tests (ESD, latch-up) using specific measurement methods, the device is stressed in order to determine its performance in terms of electrical sensitivity.

## Electrostatic discharge (ESD)

Electrostatic discharges (a positive then a negative pulse separated by 1 second) are applied to the pins of each sample according to each pin combination. The sample size depends on the number of supply pins in the device (3 parts × (n+1) supply pins). This test conforms to the ANSI/JEDEC standard.

Table 45. ESD absolute maximum ratings

Specified by design and not tested in production.

| Symbol    | Ratings                                               | Conditions                                     | Packages                  | Class   | Maximum value (1)   | Unit   |
|-----------|-------------------------------------------------------|------------------------------------------------|---------------------------|---------|---------------------|--------|
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | LQFP100                   | 2       | 3400 (2)            | V      |
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | LQFP80                    | 2       | 3400 (2)            | V      |
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | LQFP64                    | 2       | 3400 (2)            | V      |
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | LQFP64 alternative pinout | 3A      | 4000                | V      |
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | LQFP48                    | 2       | 3400 (2)            | V      |
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | UFQFPN48                  | 2       | 3400 (2)            | V      |
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | LQFP32                    | 2       | 3400 (2)            | V      |
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-001 | UFQFPN32                  | 2       | 3400 (2)            | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | LQFP100                   | C3      | 1000                | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | LQFP80                    | C3      | 1000                | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | LQFP64                    | C3      | 1250                | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | LQFP64 alternative pinout | C3      | 1250                | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | LQFP48                    | C3      | 1250                | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | UFQFPN48                  | C3      | 1250                | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | LQFP32                    | C3      | 1250                | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = 25°C conforming to ANSI/ESDA/JEDEC JS-002 | UFQFPN32                  | C3      | 1250                | V      |

1. Evaluated by characterization - Not tested in production.

2. All pins are characterized at a maximum value of 4000 V, except for PC14, whose maximum value is 3400 V, and PC15, whose maximum value is 3600 V.

![Image](DS_stm32c562ke_artifacts/image_000099_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

## Static latch-up

The following complementary static tests are required on three parts to assess the latch-up performance:

- A supply overvoltage is applied to each power supply pin.
- A current injection is applied to each input, output, and configurable I/O pin.

These tests are compliant with EIA/JESD 78E IC latch-up standard.

Table 46. Electrical sensitivities

| Symbol   | Parameter             | Conditions                      | Class      |
|----------|-----------------------|---------------------------------|------------|
| LU       | Static latch-up class | TA = 130°C conforming to JESD78 | Level II A |

## 5.3.13 I/O current injection characteristics

As a general rule, the current injection to the I/O pins, due to external voltage below VSS or above VDDIOx (for standard, 3.3 V-capable I/O pins) must be avoided during normal product operation. However, in order to give an indication of the robustness of the microcontroller if abnormal injection accidentally happens, some susceptibility tests are performed on a sample basis during the device characterization.

## Functional susceptibility to I/O current injection

While a simple application is executed on the device, the device is stressed by injecting current into the I/O pins programmed in floating-input mode. While this current is injected into the I/O pin, one at a time, the device is checked for functional failures.

The failure is indicated by an out-of-range parameter, such as an ADC error above a certain limit (higher than 5 LSB TUE), out of conventional limits of induced leakage current on adjacent pins (out of the 5 µA/+0 µA range), or other functional failure (for example reset occurrence or oscillator frequency deviation).

The characterization results are given in the table below. The negative induced leakage current is caused by the negative injection. The positive induced leakage current is caused by the positive injection.

## Table 47. I/O current injection susceptibility

The I/O structure options listed in this table can be a concatenation of options including the option explicitly listed. For instance, TT\_a refers to any TT I/O with \_a option. TT\_xx refers to any TT I/O and FT\_xx refers to any FT I/O. Evaluated by characterization - Not tested in production.

| Symbol   |                                                                                           | Functional susceptibility   | Functional susceptibility   | Unit   |
|----------|-------------------------------------------------------------------------------------------|-----------------------------|-----------------------------|--------|
| Symbol   | Description                                                                               | Negative injection          | Positive injection          | Unit   |
| IINJ     | Injected current on PA4 pins                                                              | 0                           | 0                           |        |
| IINJ     | Injected current on PB13, PB14, PB15, PD8, PD9, PD10, PD11, PD12, PD13, PE0, and PE1 pins | 0                           | N/A                         | mA     |
| IINJ     | Injected current on all other pins                                                        | 5                           | N/A                         |        |

![Image](DS_stm32c562ke_artifacts/image_000100_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.14 I/O port characteristics

## General input/output characteristics

Unless otherwise specified, the parameters given in Table 48 are derived from tests performed under the conditions summarized in Table 18. All I/Os are designed as CMOS and TTL-compliant.

For information on GPIO configuration, refer to the application note STM32 GPIO configuration for hardware settings and low-power consumption (AN4899).

## Table 48. I/O static characteristics

The I/O structure options listed in this table can be a concatenation of options including the option explicitly listed. For instance, TT\_a refers to any TT I/O with \_a option. TT\_xx refers to any TT I/O and FT\_xx refers to any FT I/O. All I/Os are CMOS- and TTL-compliant (no software configuration required). Their characteristics cover more than the strict CMOS-technology or TTL parameters. The coverage of these requirements is shown in the figure below.

The minimum and maximum values are specified for a junction temperature (TJ) of 125°C.

| Symbol    | Parameter                                   | Condition                                       | Min                | Typ   | Max               | Unit   |
|-----------|---------------------------------------------|-------------------------------------------------|--------------------|-------|-------------------|--------|
| VIL       | I/O input low level voltage                 | 2.7 V<VDDIOx<3.6 V                              | -                  | -     | 0.3VDD (1)        | V      |
| VIL       | I/O input low level voltage                 | 2.7 V<VDDIOx<3.6 V                              | -                  | -     | 0.4 VDD - 0.1 (2) | V      |
| VIH       | I/O input high level voltage                | 2.7 V < VDDIOx < 3.6 V                          | 0.7VDD (1)         | -     | -                 | V      |
| VIH       | I/O input high level voltage                | 2.7 V < VDDIOx < 3.6 V                          | 0.52VDD + 0.18 (2) | -     | -                 | V      |
| VHYS (2)  | TT_xx, FT_xxx and NRST I/O input hysteresis | 2.7 V < VDDIOx < 3.6 V                          | -                  | 300   | -                 | mV     |
| Ileak (3) | FT_xx Input leakage current (2)             | 0 < VIN ≤ Max(VDDXXX) (4)                       | -                  | -     | ±-200             | nA     |
| Ileak (3) | FT_xx Input leakage current (2)             | Max(VDDXXX) < VIN ≤ Max(VDDXXX + 1 V) (5)(6)(4) | -                  | -     | ±2500             | nA     |
| Ileak (3) | FT_xx Input leakage current (2)             | Max(VDDXXX + 1) < VIN ≤ 5.5 V (5)(6)(4)         | -                  | -     | 750               | nA     |
| Ileak (3) | TT_xx Input leakage current                 | 0 < VIN ≤ Max(VDDXXX + 1 V) (4)                 | -                  | -     | ±200              | nA     |
| RPU       | Weak pull-up equivalent resistor (7)        | VIN = VSS                                       | 30                 | 40    | 50                | kΩ     |
| RPD       | Weak pull-down equivalent resistor (7)      | VIN = VDD                                       | 30                 | 40    | 50                | kΩ     |
| CIO       | I/O pin capacitance                         | -                                               | -                  | 5     | -                 | pF     |

1. Compliant with CMOS requirements.

2. Specified by design - Not tested in production.

3. This parameter represents the pad leakage of the I/O itself. The total product pad leakage is provided by the following formula: ITotal\_Ileak\_max = 10 μA + [number of I/Os where VIN is applied on the pad] × Ilkg max.
4. Max(VDDXXX) is the maximum value of all the I/O supplies.
5. To sustain a voltage higher than the minimum of VDD or VDDA plus 0.3 V, disable the internal pull-up and pull-down resistors.
6. VIN must be less than Max(VDDXXX) + 3.6 V.
7. The pull-up and pull-down resistors are designed with a true resistance in series with a switchable PMOS/NMOS. This PMOS/NMOS contribution to the series resistance is minimal (~10% order).

All I/Os are CMOS- and TTL-compliant (no software configuration required). Their characteristics cover more than the strict CMOS-technology or TTL parameters. The coverage of these requirements is shown in the following figure.

Note:

![Image](DS_stm32c562ke_artifacts/image_000101_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Figure 20. I/O input characteristics (all I/Os)

![Image](DS_stm32c562ke_artifacts/image_000102_34bb5910e1ad9c63e5521f6728d1dae0c3230c629a4438467cdaf1b9f0206085.png)

## Output driving current

The GPIOs (except PC14, PC15) can sink or source up to ± 8 mA, and sink or source up to ± 20 mA (with a relaxed VOL/VOH). PC14, PC15 are limited in source capability: +3 mA shared between the I/Os.

In the user application, the number of I/O pins tat can drive current must be limited to respect the absolute maximum rating specified in Section 5.2: Absolute maximum ratings:

- The sum of the currents sourced by all the I/Os on VDDIOx, plus the maximum consumption of the MCU sourced on VDD, cannot exceed the absolute maximum rating ∑IVDD (see Table 16. Current characteristics).
- The sum of the currents sunk by all the I/Os on VSS, plus the maximum consumption of the MCU sunk on VSS, cannot exceed the absolute maximum rating ∑IVSS (see Table 16. Current characteristics).

## Output voltage levels

Unless otherwise specified, the parameters given in the table below are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Table 18. All I/Os are CMOS- and TTL-compliant (FT or TT unless otherwise specified).

DT76156V1

![Image](DS_stm32c562ke_artifacts/image_000103_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Table 49. Output voltage characteristics (all I/Os except PC14 and PC15)

The I/O structure options listed in this table can be a concatenation of options including the option explicitly listed. For instance, TT\_a refers to any TT I/O with \_a option. TT\_xx refers to any TT I/O and FT\_xx refers to any FT I/O.

TTL and CMOS outputs are compatible with JEDEC standards JESD36 and JESD52.

The IIO current sourced or sunk by the device must always respect the absolute maximum rating specified in Table 16, and the sum of the currents sourced or sunk by all the I/Os (I/O ports and control pins) must always respect the absolute maximum ratings ΣIIO. The minimum and maximum values are specified for a junction temperature (TJ) of 125°C.

| Symbol     | Parameter                                               | Conditions (2)                                               | Min       | Max   | Unit   |
|------------|---------------------------------------------------------|--------------------------------------------------------------|-----------|-------|--------|
| VOL        | Output low-level voltage                                | CMOS port (1) , &#124;IIO&#124; = 8 mA, 2.7 V ≤ VDD ≤ 3.6 V  | -         | 0.4   |        |
| VOH        | Output high-level voltage                               | CMOS port (1) , &#124;IIO&#124; = -8 mA, 2.7 V ≤ VDD ≤ 3.6 V | VDD - 0.4 | -     |        |
| VOL (2)    | Output low-level voltage                                | TTL port (1) ,&#124;IIO&#124; = 8 mA, 2.7 V ≤ VDD ≤ 3.6 V    | -         | 0.4   |        |
| VOH (2)    | Output high-level voltage                               | TTL port (1) ,&#124;IIO&#124; = -8 mA, 2.7 V ≤ VDD ≤ 3.6 V   | 2.4       | -     | V      |
| VOL (2)    | Output low-level voltage                                | &#124;IIO&#124; = 20 mA, 2.7 V ≤ VDD≤ 3.6 V                  | -         | 1.3   |        |
| VOH (2)    | Output high-level voltage                               | &#124;IIO&#124; = -20 mA, 2.7 V ≤ VDD≤ 3.6 V                 | VDD - 1.3 | -     |        |
| VOLFM+ (2) | Output low-level voltage for a FT_f I/O pin in FM+ mode | &#124;IIO&#124; = 20 mA, 2.7 V ≤ VDD ≤ 3.6 V                 | -         | 0.4   |        |

1. TTL and CMOS outputs are compatible with JEDEC standards JESD36 and JESD52.

2. Specified by design - Not tested in production.

## Table 50. Output voltage characteristics for PC14 and PC15

Specified by design and not tested in production.

The minimum and maximum values are specified for a junction temperature TJ = 125°C.

The IIO current sourced or sunk by the device must always comply with the absolute maximum rating specified in Table 16. Current characteristics. Additionally, the sum of the currents sourced or sunk by all the I/Os (I/O ports and control pins) must always comply with the absolute maximum ratings ΣIIO.

| Symbol   | Parameter                 | Conditions(3)                                  | Min       | Max   | Unit   |
|----------|---------------------------|------------------------------------------------|-----------|-------|--------|
| VOL      | Output low level voltage  | CMOS port (1) IIO=0.5 mA 2.7 V≤ VDD ≤3.6 V     | -         | 0.4   |        |
| VOH      | Output high level voltage | CMOS port (1) IIO=-0.5 mA 2.7 V≤ VDD ≤3.6 V    | VDD - 0.4 | -     | V      |
| VOL (2)  | Output low level voltage  | TTL port (1) IIO = 0.5 mA 2.7 V ≤ VDD ≤3.6 V   | -         | 0.4   |        |
| VOH (2)  | Output high level voltage | TTL port (1) IIO = -0.5 mA 2.7 V ≤ VDD ≤ 3.6 V | 2.4       | -     |        |

1. TTL and CMOS outputs are compatible with JEDEC standards JESD36 and JESD52.

2. Specified by design - Not tested in production.

## Output AC characteristics

The definition and values of output AC characteristics are given in Figure 21. Output AC characteristics definition and in the table below respectively.

Unless otherwise specified, the parameters given are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Table 18.

![Image](DS_stm32c562ke_artifacts/image_000104_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Table 51. Output AC characteristics (all I/Os except PC13)

The I/O structure options listed in this table can be a concatenation of options including the option explicitly listed. For instance, TT\_a refers to any TT I/O with \_a option. TT\_xx refers to any TT I/O and FT\_xx refers to any FT I/O.

The I/O speed is configured using the OSPEEDRy[1:0] bits. Refer to the product reference manual for a description of GPIO port configuration register

Specified by design - Not tested in production.

The minimum and maximum values are specified for a junction temperature TJ = 125°C .

|   Speed | Symbol       | Parameter                                                                 | conditions                     | Min   |   Max | Unit   |
|---------|--------------|---------------------------------------------------------------------------|--------------------------------|-------|-------|--------|
|      00 | Fmax (1)     | Maximum frequency                                                         | C = 50 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |     4 |        |
|      00 | Fmax (1)     | Maximum frequency                                                         | C = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |     4 | MHz    |
|      00 | Fmax (1)     | Maximum frequency                                                         | C = 10 pF, 2.7 V≤ VDD ≤ 3.6 V  | -     |     4 |        |
|      00 | tr/tf (2)    | Output high to low level fall time and output low to high level rise time | C = 50 pF, 2.7 V≤ VDD ≤ 3.6 V  | -     |    51 |        |
|      00 | tr/tf (2)    | Output high to low level fall time and output low to high level rise time | C = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    46 | ns     |
|      00 | tr/tf (2)    | Output high to low level fall time and output low to high level rise time | C = 10 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    40 |        |
|      01 | Fmax (1)     | Maximum frequency                                                         | C = 50 pF, 2.7 V≤ VDD ≤ 3.6 V  | -     |    12 |        |
|      01 | Fmax (1)     | Maximum frequency                                                         | C = 30 pF, 2.7 V≤ VDD ≤ 3.6 V  | -     |    12 | MHz    |
|      01 | Fmax (1)     | Maximum frequency                                                         | C = 10 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    12 |        |
|         | tr/tf (2)    | Output high to low level fall time and output low to high level rise time | C = 50 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    19 |        |
|         | tr/tf (2)    | Output high to low level fall time and output low to high level rise time | C = 30 pF, 2.7 V≤ VDD ≤ 3.6 V  | -     |    17 | ns     |
|         | tr/tf (2)    | Output high to low level fall time and output low to high level rise time | C = 10 pF, 2.7 V ≤ VDD ≤3.6 V  | -     |    14 |        |
|      10 | Fmax (1)(3)  | Maximum frequency                                                         | C = 50 pF, 2.7 V≤ VDD ≤ 3.6 V  | -     |    45 |        |
|      10 | Fmax (1)(3)  | Maximum frequency                                                         | C = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    50 | MHz    |
|      10 | Fmax (1)(3)  | Maximum frequency                                                         | C = 10 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    55 |        |
|         | tr/tf (2)(3) | Output high to low level fall time and output low to high level rise time | C = 50 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |     7 |        |
|         | tr/tf (2)(3) | Output high to low level fall time and output low to high level rise time | C = 30 pF, 2.7 V≤ VDD ≤ 3.6 V  | -     |     6 | ns     |
|         | tr/tf (2)(3) | Output high to low level fall time and output low to high level rise time | C = 10 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |     4 |        |
|      11 | Fmax (1)(3)  | Maximum frequency                                                         | C = 50 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    90 |        |
|      11 | Fmax (1)(3)  | Maximum frequency                                                         | C = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |    96 | MHz    |
|      11 | Fmax (1)(3)  | Maximum frequency                                                         | C = 10 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |   110 |        |
|         | tr/tf (2)(3) | Output high to low level fall time and output low to high level rise time | C = 50 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |     5 |        |
|         | tr/tf (2)(3) | Output high to low level fall time and output low to high level rise time | C = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |     4 | ns     |
|         | tr/tf (2)(3) | Output high to low level fall time and output low to high level rise time | C = 10 pF, 2.7 V ≤ VDD ≤ 3.6 V | -     |     3 |        |

1. The maximum frequency is defined with the following conditions: (tr+tf) ≤ 2/3 T

2. The fall and rise times are defined between 90% and 10% and between 10% and 90% of the output waveform, respectively.

3. Compensation system enabled.

![Image](DS_stm32c562ke_artifacts/image_000105_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Figure 21. Output AC characteristics definition

![Image](DS_stm32c562ke_artifacts/image_000106_fcfc3672ecbccd389f230789c7eb85b18ab68d21e52bed3109e288cb60f21107.png)

Maximum frequency is achieved with a duty cycle at (45 - 55%) when loaded by the specified capacitance.

## 5.3.15 NRST pin characteristics

The NRST pin input driver uses the CMOS technology. It is connected to a permanent pullup resistor, RPU.

Unless otherwise specified, the parameters given in the table below are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Table 18.

Table 52. NRST pin characteristics

| Symbol     | Parameter                               | Conditions          | Min          | Typ   | Max          | Unit   |
|------------|-----------------------------------------|---------------------|--------------|-------|--------------|--------|
| VIL(NRST)  | NRST input low-level voltage            | -                   | -            | -     | 0.3 x VDDIOx | V      |
| VIH(NRST)  | NRST input high-level voltage           | -                   | 0.7 x VDDIOx | -     | -            | V      |
| Vhys(NRST) | NRST Schmitt trigger voltage hysteresis | -                   | -            | 200   | -            | mV     |
| RPU        | Weak pull-up equivalent resistor (1)    | VIN = VSS           | 30           | 40    | 50           | kΩ     |
| tF(NRST)   | NRST input filtered pulse               | -                   | -            | -     | 50           | ns     |
| tNF(NRST)  | NRST input not-filtered pulse           | 2.7 V ≤ VDD ≤ 3.6 V | 350          | -     | -            | ns     |

Specified by design and not tested in production.

1. The pull-up is designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance is minimal (~10 % order).
2. (1): The reset network protects the device against parasitic resets.
3. (2): The user must ensure that the level on the NRST pin can go below the VIL(NRST) max level specified in the above table. Otherwise the reset is not taken into account by the device.
4. (3): The external capacitor on NRST must be placed as close as possible to the device.

Figure 22. Recommended NRST pin protection

![Image](DS_stm32c562ke_artifacts/image_000107_189da42b2bfb50228abd279c355db173f1e752200a6d581e3e5c4a842904198a.png)

DT32132V4

DT19878V3

![Image](DS_stm32c562ke_artifacts/image_000108_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.3.16 Extended interrupt and event controller input (EXTI) characteristics

The pulse on the interrupt input must have a minimal length in order to guarantee that it is detected by the event controller.

Table 53. EXTI input characteristics

Specified by design and not tested in production.

| Symbol   | Parameter                        | Conditions   |   Min | Typ   | Max   | Unit   |
|----------|----------------------------------|--------------|-------|-------|-------|--------|
| PLEC     | Pulse length to event controller | -            |    20 | -     | -     | ns     |

## 5.3.17 12-bit analog-to-digital converter ADC characteristics

Unless otherwise specified, the parameters given in Table 54 are values derived from tests performed under ambient temperature, fHCLK frequency, and VDDA supply voltage conditions summarized in Table 18.

Note:

It is recommended to perform a calibration after each power-up.

Specified by design - Not tested in production.

Table 54. 12-bit ADC characteristics

| Symbol                             | Parameter                       | Conditions                       | Conditions                       | Conditions                       | Conditions                       | Conditions                       | Conditions                       | Min   | Typ   | Max   | Unit   |
|------------------------------------|---------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|-------|-------|-------|--------|
| VDDA                               | Analog power supply for ADC ON  | -                                | -                                | -                                | -                                | -                                | -                                | 2.70  | -     | 3.6   | V      |
| VREF+                              | Positive reference voltage      | -                                | -                                | -                                | -                                | -                                | -                                | 2.5   | -     | VDDA  | V      |
| VREF-                              | Negative reference voltage      | -                                | -                                | -                                | -                                | -                                | -                                | VSSA  | VSSA  | VSSA  | V      |
| fADC                               | ADC clock frequency             | 2.7V ≤ VDDA ≤ 3.6 V              | 2.7V ≤ VDDA ≤ 3.6 V              | 2.7V ≤ VDDA ≤ 3.6 V              | 2.7V ≤ VDDA ≤ 3.6 V              | 2.7V ≤ VDDA ≤ 3.6 V              | 2.7V ≤ VDDA ≤ 3.6 V              | 8     | -     | 36    | MHz    |
| fS with RAIN=47 Ω and CPCB = 22 pF | Sampling rate for slow channels | Resolution = 12 bits             | All modes                        | 2.7 V ≤ V DDA ≤ 3.6 V            | -40°C ≤ TJ ≤ 140°C               | fADC= 36 MHz                     | SMP = 2.5                        | -     | 2.25  | -     | MSPS   |
| fS with RAIN=47 Ω and CPCB = 22 pF | Sampling rate for slow channels | Resolution = 10 bits             | All modes                        | 2.7 V ≤ V DDA ≤ 3.6 V            | -40°C ≤ TJ ≤ 140°C               | fADC= 36 MHz                     |                                  | -     | 2.57  | -     | MSPS   |
| fS with RAIN=47 Ω and CPCB = 22 pF | Sampling rate for slow channels | Resolution = 8 bits              | All modes                        | 2.7 V ≤ V DDA ≤ 3.6 V            | -40°C ≤ TJ ≤ 140°C               | fADC= 36 MHz                     |                                  | -     | 3     | -     | MSPS   |
| fS with RAIN=47 Ω and CPCB = 22 pF | Sampling rate for slow channels | Resolution = 6 bits              | All modes                        | 2.7 V ≤ V DDA ≤ 3.6 V            | -40°C ≤ TJ ≤ 140°C               | fADC= 36 MHz                     |                                  | -     | 4.5   | -     | MSPS   |
| tTRIG                              | External trigger period         | Resolution = 12 bits             | Resolution = 12 bits             | Resolution = 12 bits             | Resolution = 12 bits             | Resolution = 12 bits             | Resolution = 12 bits             | 16    | -     | -     | 1/fADC |
| VAIN                               | Conversion voltage range        | -                                | -                                | -                                | -                                | -                                | -                                | 0     | -     | VREF+ | V      |
| RAIN (1)                           | External input impedance        | Resolution = 12 bits, TJ = 140°C | Resolution = 12 bits, TJ = 140°C | Resolution = 12 bits, TJ = 140°C | Resolution = 12 bits, TJ = 140°C | Resolution = 12 bits, TJ = 140°C | Resolution = 12 bits, TJ = 140°C | -     | -     | 110   | Ω      |
| RAIN (1)                           | External input impedance        | Resolution = 12 bits, TJ = 125°C | Resolution = 12 bits, TJ = 125°C | Resolution = 12 bits, TJ = 125°C | Resolution = 12 bits, TJ = 125°C | Resolution = 12 bits, TJ = 125°C | Resolution = 12 bits, TJ = 125°C | -     | -     | 610   | Ω      |
| RAIN (1)                           | External input impedance        | Resolution = 10 bits, TJ = 140°C | Resolution = 10 bits, TJ = 140°C | Resolution = 10 bits, TJ = 140°C | Resolution = 10 bits, TJ = 140°C | Resolution = 10 bits, TJ = 140°C | Resolution = 10 bits, TJ = 140°C | -     | -     | 2305  | Ω      |
| RAIN (1)                           | External input impedance        | Resolution = 10 bits, TJ = 125°C | Resolution = 10 bits, TJ = 125°C | Resolution = 10 bits, TJ = 125°C | Resolution = 10 bits, TJ = 125°C | Resolution = 10 bits, TJ = 125°C | Resolution = 10 bits, TJ = 125°C | -     | -     | 4290  | Ω      |
| RAIN (1)                           | External input impedance        | Resolution = 8 bits, TJ = 140°C  | Resolution = 8 bits, TJ = 140°C  | Resolution = 8 bits, TJ = 140°C  | Resolution = 8 bits, TJ = 140°C  | Resolution = 8 bits, TJ = 140°C  | Resolution = 8 bits, TJ = 140°C  | -     | -     | 11110 | Ω      |
| RAIN (1)                           | External input impedance        | Resolution = 8 bits, TJ = 125°C  | Resolution = 8 bits, TJ = 125°C  | Resolution = 8 bits, TJ = 125°C  | Resolution = 8 bits, TJ = 125°C  | Resolution = 8 bits, TJ = 125°C  | Resolution = 8 bits, TJ = 125°C  | -     | -     | 15860 | Ω      |
| RAIN (1)                           | External input impedance        | Resolution = 6 bits, TJ = 140°C  | Resolution = 6 bits, TJ = 140°C  | Resolution = 6 bits, TJ = 140°C  | Resolution = 6 bits, TJ = 140°C  | Resolution = 6 bits, TJ = 140°C  | Resolution = 6 bits, TJ = 140°C  | -     | -     | 46890 | Ω      |
| RAIN (1)                           | External input impedance        | Resolution = 6 bits, TJ = 125°C  | Resolution = 6 bits, TJ = 125°C  | Resolution = 6 bits, TJ = 125°C  | Resolution = 6 bits, TJ = 125°C  | Resolution = 6 bits, TJ = 125°C  | Resolution = 6 bits, TJ = 125°C  | -     | -     | 79000 | Ω      |

![Image](DS_stm32c562ke_artifacts/image_000109_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

| Symbol         | Parameter                                                    | Conditions                         | Min          | Typ          | Max          | Unit             |
|----------------|--------------------------------------------------------------|------------------------------------|--------------|--------------|--------------|------------------|
| CADC           | Internal sample and hold capacitor                           | -                                  | -            | 3            | -            | pF               |
| tADCVREG_ STUP | ADC LDO startup time                                         | -                                  | -            | -            | 10           | µs               |
| tSTAB          | ADC power-up time                                            | LDO already started                | 1            | -            | -            | conversion cycle |
| tOFF_CAL       | Offset calibration time                                      | -                                  | 85           | 85           | 85           | 1/fADC           |
| tLATR          | Trigger conversion latency for regular and injected channels | Trigger from an asynchronous clock | 3            | -            | 4            | 1/fADC           |
|                |                                                              | Trigger from a synchronous clock   | 3            | 3            | 3            |                  |
| tS             | Sampling time                                                | -                                  | 2.5          | -            | 288.5        |                  |
| tCONV          | Total conversion time (including sampling time)              | N-bits resolution                  | tS + 1.5 + N | tS + 1.5 + N | tS + 1.5 + N |                  |
| IDDA(ADC)      | ADC consumption on VDD, VDDA and VREF                        | fS = 2.25 MSPS                     | -            | 200          | -            | µA               |

1. High temperature generate leakage current on ADC inputs. This current create voltage drop through Rain directly affecting ADC accuracy (worst case when VAIN = VDDA). To limit this effect to a tolerance of 2LSBs, you must respect Rain max tables.

## Table 55. 12-bit ADC accuracy

ADC accuracy values are measured after internal calibration. Resolution = 12 bits, no oversampling. Evaluated by characterization on LQFP100. Packages without a VREF- pad can have degraded specifications. Not tested in production.

| Symbol   | Parameter                            | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------------|-------|-------|-------|--------|
| ET       | Total unadjusted error               | -     | 4     | 5.7   | LSB    |
| EO       | Offset error                         | -     | ±2.5  | ±5    | LSB    |
| EG       | Gain error                           | -     | 2.6   | 6     | LSB    |
| ED       | Differential linearity error         | -1    | -     | 1.3   | LSB    |
| EL       | Integral linearity error             | -3    | ±2.5  | 3     | LSB    |
| ENOB     | Effective number of bits             | -     | 10.7  | -     | bits   |
| SINAD    | Signal-to-noise and distortion ratio | -     | 66    | -     | bits   |
| SNR      | Signal-to-noise ratio                | -     | 68    | -     | dB     |
| THD      | Total harmonic distortion            | -     | -70   | -     | dB     |

![Image](DS_stm32c562ke_artifacts/image_000110_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Figure 23. Minimum sampling time versus RAIN for 12 bits resolution

![Image](DS_stm32c562ke_artifacts/image_000111_dbce319bd75f2557ff4edb183f4c3e6098f3b78e562131c649c9ecfa85ec4898.png)

DT76168V1

Figure 24. Minimum sampling time versus RAIN for 10 bits resolution

![Image](DS_stm32c562ke_artifacts/image_000112_7c7e1866a826ac95a3cf5c3935cbea2d2d4672a5baab45973e7590a0375697cb.png)

DT76167V1

![Image](DS_stm32c562ke_artifacts/image_000113_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Figure 25. Minimum sampling time versus RAIN for 8 bits resolution

![Image](DS_stm32c562ke_artifacts/image_000114_9af3a2e2fb6a1f1b4183abe2320540b8569adb2d317822897316f735243bf87f.png)

RAIN(Ω)

Figure 26. Minimum sampling time versus RAIN for 6 bits resolution

![Image](DS_stm32c562ke_artifacts/image_000115_7c7a2adf6a50c68422cb09ed228c1e719a36ae5689329cb257f0d6272febb7ff.png)

DT76169V1

![Image](DS_stm32c562ke_artifacts/image_000116_d551e6a39f2d00905869cd0848007f06952cfb7706c0b3644bc3e9782cc49773.png)

Figure 27. ADC accuracy characteristics

![Image](DS_stm32c562ke_artifacts/image_000117_a28e92502df74f4b1dc03b7d4bc4ac18933f2e55a924998bfdf1f445a6cf9690.png)

DT19880V6

Figure 28. Typical connection diagram when using the ADC with FT/TT pins featuring analog switch function

![Image](DS_stm32c562ke_artifacts/image_000118_2d922220b29f4ce99c4913b47b0f6cd1ea5d18fa855d61976c29db54449afae0.png)

- (1): Refer to the ADCx characteristic table for the values of RAIN and CADC.
- (2): Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (refer to Section 5.3.14: I/O port characteristics for the value of the pad capacitance). A high Cparasitic value downgrades the conversion accuracy. To remedy this, fADC must be reduced.
- (3): Refer to Section 5.3.14: I/O port characteristics for the values of Ilkg.
- (4): Refer to Section 5.1.6: Power supply scheme.

## General PCB design guidelines

The power-supply decoupling must be performed as shown in the corresponding power-supply scheme. The 100 nF capacitor must be ceramic (good quality) and must be placed as close as possible to the chip.

DT67871V3

![Image](DS_stm32c562ke_artifacts/image_000119_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## 5.3.18 Temperature sensor characteristics

Table 56. Temperature sensor characteristics

| Symbol         | Parameter                                                | Min   | Typ   | Max   | Unit   |
|----------------|----------------------------------------------------------|-------|-------|-------|--------|
| TL (1)         | VSENSE linearity with temperature (from Vsensor voltage) | -     | -     | 3     | °C     |
| Avg_Slope (2)  | Average slope (from Vsense voltage)                      | -     | 2.14  | -     | mV/°C  |
| V30 (3)        | Voltage at 30° C (± 1 ° C)                               | -     | 0.65  | -     | V      |
| tstart_run (1) | Startup time in Run mode (buffer startup)                | -     | -     | 25.2  | µs     |
| tS_temp (1)    | ADC sampling time when reading the temperature           | 13    | -     | -     | µs     |
| Isens (1)      | Sensor consumption                                       | -     | 0.18  | 0.29  | µA     |
| Isensbuf (1)   | Sensor buffer consumption                                | -     | 3.8   | 6.5   | µA     |

1. Specified by design - Not tested in production.
2. Evaluated by characterization - Not tested in production.
3. Measured at VDDA = 3.3 V ± 10 mV. The V30 ADC conversion result is stored in the TS\_CAL1.

Table 57. Temperature sensor calibration values

| Symbol   | Parameter                                                          | Memory address            |
|----------|--------------------------------------------------------------------|---------------------------|
| TS_CAL1  | Temperature sensor raw data acquired value at 30 °C, VDDA = 3.3 V  | 0x08FF F814 - 0x08FF F815 |
| TS_CAL2  | Temperature sensor raw data acquired value at 140 °C, VDDA = 3.3 V | 0x08FF F818 - 0x08FF F819 |

## 5.3.19 Digital-to-analog converter characteristics (DAC)

Table 58. DAC characteristics

| Symbol   | Parameter                                                | Conditions            |                       | Min   | Typ   | Max       | Unit   |
|----------|----------------------------------------------------------|-----------------------|-----------------------|-------|-------|-----------|--------|
| VDDA     | Analog supply voltage                                    |                       | -                     | 2.7   | -     |           |        |
| VREF+    | Positive reference voltage                               |                       | -                     | 2.5   | -     | VDDA      | V      |
| VREF-    | Negative reference voltage                               |                       | -                     | -     | VSSA  | -         |        |
| RL       | Resistive Load                                           | DAC output buffer ON  | connected to VSSA     | 5     | -     | -         |        |
| RL       | Resistive Load                                           | DAC output buffer ON  | connected to VDDA     | 25    | -     | -         | KΩ     |
| RO       | Output Impedance                                         | DAC output buffer OFF | DAC output buffer OFF | 10.3  | 13.00 | 16        |        |
| RBON     | Output impedance sample and hold mode, output buffer ON  | DAC output buffer ON  | VDD = 2.7 V           | -     | -     | 1.6       | KΩ     |
| RBOFF    | Output impedance sample and hold mode, output buffer OFF | DAC output buffer OFF | VDD = 2.7 V           | -     | -     | 17.8      | KΩ     |
| CL       | Capacitive Load                                          | DAC output buffer OFF | DAC output buffer OFF | -     | -     | 50        | pF     |
| CSH      | Capacitive Load                                          | Sample and Hold mode  | Sample and Hold mode  |       | 0.10  | 1         | µF     |
| VDAC_OUT | Voltage on DAC_OUT output                                | DAC output buffer ON  | DAC output buffer ON  | 0.2   | -     | VDDA -0.2 | V      |
| VDAC_OUT | Voltage on DAC_OUT output                                | DAC output buffer OFF | DAC output buffer OFF | 0     | -     | VREF+     |        |

Specified by design and not tested in production.

![Image](DS_stm32c562ke_artifacts/image_000120_6941e62dc6ffaa2aaaab389a5ed147efebf26e12f7d4acc71fa181e678af3d57.png)

## STM32C562xx Electrical characteristics

| Symbol    | Parameter                                                                                                                                                                           | Conditions                                                                         |                                    | Min   | Typ                 | Max   | Unit   |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|------------------------------------|-------|---------------------|-------|--------|
| tSETTLING | Settling time (full scale: for a 12-bit code transition between the lowest and the highest input codes when DAC_OUT reaches the final value of ±0.5LSB, ±1LSB, ±2LSB, ±4LSB, ±8LSB) | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ                             | ±0.5 LSB                           | -     | 1.7                 | 3     |        |
|           |                                                                                                                                                                                     |                                                                                    | ±1 LSB                             | -     | 1.66                | 2.87  |        |
|           |                                                                                                                                                                                     |                                                                                    | ±2 LSB                             | -     | 1.65                | 2.84  |        |
|           |                                                                                                                                                                                     |                                                                                    | ±4 LSB                             | -     | 1.63                | 2.78  | µs     |
|           |                                                                                                                                                                                     |                                                                                    | ±8 LSB                             | -     | 1.61                | 2.7   |        |
|           |                                                                                                                                                                                     | Normal mode, DAC output buffer OFF, ±1 LSB CL = 10 pF                              |                                    | -     | 1.7                 | 2     |        |
| tWAKEUP   | Wakeup time from off state (setting the Enx bit in the DAC Control register) until the ±1LSB final value                                                                            | Normal mode, DAC output buffer ON, CL ≤ 50 pF, RL = 5 kΩ                           |                                    | -     | 5                   | 7.5   | µs     |
|           |                                                                                                                                                                                     | Normal mode, DAC output buffer OFF, CL ≤ 10 pF                                     |                                    | -     | 2                   | 5.0   |        |
| PSRR      | DC VDDA supply rejection ratio                                                                                                                                                      | Normal mode DAC output buffer ON CL ≤ 50 pF, RL = 5 kΩ                             |                                    | -     | -80                 | -28   | dB     |
| tSAMP     | Sampling time in Sample and Hold mode CSH=100nF (Code transition between the lowest input code and the highest input code when DACOUT reaches final value +/- 1LSB)                 | MODE<2:0>_V12 = 100/101 (BUFFER ON)                                                |                                    | -     | 0.7                 | 2.6   |        |
|           |                                                                                                                                                                                     | MODE<2:0>_V12 = 110 (BUFFER OFF)                                                   |                                    | -     | 11.5                | 18.7  | ms     |
|           |                                                                                                                                                                                     | MODE<2:0>_V12=111 BUFFER OFF (DAC_OUT pin not connected, internal connection only) |                                    | -     | 0.3                 | 0.6   | µs     |
| Ileak     | Output leakage current                                                                                                                                                              | -                                                                                  |                                    | -     | -                   | -     | nA     |
| CIint     | Internal sample and hold capacitor                                                                                                                                                  | -                                                                                  |                                    | 1.43  | 1.75                | 2     | pF     |
| tTRIM     | Middle code offset trim time                                                                                                                                                        | DAC output buffer ON                                                               |                                    | 50    | -                   | -     | µs     |
| Voffset   | Middle code offset for 1 trim code step                                                                                                                                             | VREF+ = 3.6 V                                                                      |                                    | -     | 850                 | -     | µV     |
| IDDA(DAC) | DAC quiescent consumption from VDDA                                                                                                                                                 | DAC output buffer ON No (0x800)                                                    | load, middle code                  | -     | 315                 | -     |        |
|           |                                                                                                                                                                                     |                                                                                    | No load, worst code (0xF1C)        | -     | 450                 | -     |        |
|           |                                                                                                                                                                                     | DAC output buffer OFF                                                              | No load, middle/worst code (0x800) | -     | 20                  | -     |        |
|           |                                                                                                                                                                                     | Sample and Hold mode, CSH=100 nF                                                   |                                    | -     | 315*Ton/ (Ton+Toff) | -     |        |
| IDDV(DAC) | DAC consumption from VREF+                                                                                                                                                          | No (0x800)                                                                         | load, middle code                  | -     | 185                 | -     | µA     |
|           |                                                                                                                                                                                     | DAC output buffer ON                                                               | No load, worst code (0xF1C)        | -     | 185                 | -     |        |
|           |                                                                                                                                                                                     | DAC output buffer OFF                                                              | No load, middle/worst code (0x800) | -     | 155                 | -     |        |
|           |                                                                                                                                                                                     | Sample and Hold mode, Buffer ON, CSH=100 nF (worst code)                           |                                    | -     | 185*Ton/ (Ton+Toff) | -     |        |
|           |                                                                                                                                                                                     | Sample and Hold mode, Buffer OFF, CSH=100 nF (worst code)                          |                                    | -     | 155*Ton/ (Ton+Toff) | -     |        |

Figure 29. 12-bit buffered/non-buffered DAC

![Image](DS_stm32c562ke_artifacts/image_000121_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Buffered/non-buffered DAC

![Image](DS_stm32c562ke_artifacts/image_000122_2f6104bc78aebb9a806d0188c3580826bffd6bd04d21c2d8eaa7ceafc03b9e86.png)

(1) The DAC integrates an output buffer that can be used to reduce the output impedance and to drive external loads directly without the use of an external operational amplifier. The buffer can be bypassed by configuring the BOFFx bit in the DAC\_CR register.

DT47959V2

Table 59. DAC accuracy

![Image](DS_stm32c562ke_artifacts/image_000123_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

Specified by design - not tested in production unless otherwise stated.

| Symbol    | Parameter                                            | Conditions                                                  |                                                             | Min   | Typ   | Max   | Unit   |
|-----------|------------------------------------------------------|-------------------------------------------------------------|-------------------------------------------------------------|-------|-------|-------|--------|
| DNL       | Differential non linearity (1)                       | DAC output buffer ON                                        | DAC output buffer ON                                        | -2    | -     | 2     | LSB    |
| DNL       | Differential non linearity (1)                       | DAC output buffer OFF                                       | DAC output buffer OFF                                       | -2    | -     | 2     | LSB    |
| DNL       | Monotonicity                                         | 10 bits                                                     | 10 bits                                                     | -     | -     | -     | -      |
| INL       | Integral non linearity (2)                           | DAC output buffer ON, CL ≤ 50 pF, RL ≥ 5 Ω                  | DAC output buffer ON, CL ≤ 50 pF, RL ≥ 5 Ω                  | -4    | -     | 4     | LSB    |
| INL       | Integral non linearity (2)                           | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | -4    | -     | 4     | LSB    |
| Offset    | Offset error at code 0x800 (2)                       | DAC output buffer ON, CL ≤ 50 pF, RL ≥ 5 Ω                  | VREF+ = 3.6 V                                               | -     | -     | ±12   | LSB    |
| Offset    | Offset error at code 0x800 (2)                       | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | -     | -     | ±8    | LSB    |
| Offset1   | Offset error at code 0x001 (3)                       | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | -     | -     | ±5    | LSB    |
| OffsetCal | Offset error at code 0x800 after factory calibration | DAC output buffer ON, CL ≤ 50 pF, RL ≥ 5 Ω                  | VREF+ = 3.6 V                                               | -     | -     | ±5    | LSB    |
| Gain      | Gain error (4)                                       | DAC output buffer ON,CL ≤ 50 pF, RL ≥ 5 Ω                   | DAC output buffer ON,CL ≤ 50 pF, RL ≥ 5 Ω                   | -     | -     | ±1    | %      |
| Gain      | Gain error (4)                                       | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | DAC output buffer OFF, CL ≤ 50 pF, no RL                    | -     | -     | ±1    | %      |
| TUE       | Total unadjusted error                               | DAC output buffer ON CL≤ 50 pF, RL ≥ 5 kΩ                   | DAC output buffer ON CL≤ 50 pF, RL ≥ 5 kΩ                   | -     | -     | ±30   | LSB    |
| TUE       | Total unadjusted error                               | DAC output buffer OFF CL≤ 50pF, no RL                       | DAC output buffer OFF CL≤ 50pF, no RL                       | -     | -     | ±12   | LSB    |
| TUECal    | Total unadjusted error after calibration             | DAC output buffer ON CL≤ 50pF, RL>=5kΩ                      | DAC output buffer ON CL≤ 50pF, RL>=5kΩ                      | -     | -     | ±23   | LSB    |
| SNR       | Signal-to-noise ratio (5)                            | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ 1 kHz, BW 500KHz | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ 1 kHz, BW 500KHz | -     | 67.8  | -     | dB     |
| SNR       | Signal-to-noise ratio (5)                            | DAC output buffer OFF CL≤ 50pF, no RL 1 kHz, BW 500 KHz     | DAC output buffer OFF CL≤ 50pF, no RL 1 kHz, BW 500 KHz     | -     | 67.8  | -     | dB     |
| THD       | Total harmonic distortion (5)                        | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ, 1 kHz           | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ, 1 kHz           | -     | -78,6 | -     | dB     |
| THD       | Total harmonic distortion (5)                        | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz              | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz              | -     | -78,6 | -     | dB     |
| SINAD     | Signal-to-noise and distortion ratio (5)             | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ, 1 kHz           | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ, 1 kHz           | -     | 67.5  | -     | dB     |
| SINAD     | Signal-to-noise and distortion ratio (5)             | DAC output buffer OFF CL≤ 50 pF, no RL, 1 kHz               | DAC output buffer OFF CL≤ 50 pF, no RL, 1 kHz               | -     | 67.5  | -     | dB     |
| ENOB      | Effective number of bits                             | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ, 1 kHz           | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 kΩ, 1 kHz           | -     | 10.9  | -     | bits   |
| ENOB      | Effective number of bits                             | DAC output buffer OFF CL≤ 50 pF, no RL, 1 kHz               | DAC output buffer OFF CL≤ 50 pF, no RL, 1 kHz               | -     | 10.9  | -     | bits   |

1. Difference between two consecutive codes minus 1 LSB.

2. Difference between the value measured at Code i and the value measured at Code i on a line drawn between Code 0 and last Code 4095.
3. Difference between the value measured at Code (0x001) and the ideal value.
4. Difference between the ideal slope of the transfer function and the measured slope computed from code 0x000 and 0xFFF when the buffer is OFF, and from code giving 0.2 V and (VREF+ - 0.2 V) when the buffer is ON.
5. The signal is -0.5 dBFS with Fsampling=1 MHz.

## 5.3.20 Comparator characteristics

Table 60. COMP characteristics

The input capacitance is negligible compared to the I/O capacitance. Specified by design - not tested in production, unless otherwise stated.

| Symbol   | Parameter                      | Conditions   | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------|--------------|-------|-------|-------|--------|
| VDDA     | Analog supply voltage          | -            | 2.70  | -     | 3.60  |        |
| VIN      | Comparator input voltage range | -            | 0     | -     | VDDA  | V      |
| VBG      | Scaler input voltage           | -            |       | (1)   |       |        |
| VSC      | Scaler offset voltage          | -            | -     | ±5    | ±10   | mV     |

![Image](DS_stm32c562ke_artifacts/image_000124_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

| Symbol        | Parameter                                                                         | Conditions                | Conditions                                  | Min   | Typ   | Max   | Unit   |
|---------------|-----------------------------------------------------------------------------------|---------------------------|---------------------------------------------|-------|-------|-------|--------|
| IDDA(SCALER)  | Scaler static consumption from VDDA                                               | BRG_EN=0 (bridge disable) | BRG_EN=0 (bridge disable)                   | -     | 0.2   | 0.3   | µA     |
| IDDA(SCALER)  | Scaler static consumption from VDDA                                               | BRG_EN=1 (bridge enable)  | BRG_EN=1 (bridge enable)                    | -     | 0.82  | 1     | µA     |
| tSTART_SCALER | Scaler startup time                                                               | -                         | -                                           | -     | 140   | 250   | µs     |
| tSTART        | Comparator startup time to reach propagation delay specification                  | High-speed mode           | High-speed mode                             | -     | 2     | 5     | µs     |
| tSTART        | Comparator startup time to reach propagation delay specification                  | Medium mode               | Medium mode                                 | -     | 5     | 20    | µs     |
| tD (2)        | Propagation delay for 200 mV step with 100 mV overdrive                           | High-speed mode           | High-speed mode                             | -     | 50    | 80    | ns     |
| tD (2)        | Propagation delay for 200 mV step with 100 mV overdrive                           | Medium mode               | Medium mode                                 | -     | 0.5   | 0.9   | µs     |
| tD (2)        | Propagation delay for step > 200 mV with 100 mV overdrive only on positive inputs | High-speed mode           | High-speed mode                             | -     | 50    | 120   | ns     |
| tD (2)        | Propagation delay for step > 200 mV with 100 mV overdrive only on positive inputs | Medium mode               | Medium mode                                 | -     | 0.5   | 1.2   | µs     |
| Voffset       | Comparator offset error                                                           | Full common mode range    | Full common mode range                      | -     | -     | ±20   | mV     |
| Vhys          | Comparator hysteresis                                                             | No hysteresis             | No hysteresis                               | -     | 0     | -     | mV     |
| Vhys          | Comparator hysteresis                                                             | Low hysteresis            | Low hysteresis                              | -     | 10    | -     | mV     |
| Vhys          | Comparator hysteresis                                                             | Medium hysteresis         | Medium hysteresis                           | -     | 20    | -     | mV     |
| Vhys          | Comparator hysteresis                                                             | High hysteresis           | High hysteresis                             | -     | 30    | -     | mV     |
| IDDA(COMP)    | Comparator consumption from VDDA                                                  | Medium mode               | Static                                      | -     | 5     | 9     | µA     |
| IDDA(COMP)    | Comparator consumption from VDDA                                                  | Medium mode               | With 50 kHz ±100 mV overdrive square signal | -     | 6     | -     | µA     |
| IDDA(COMP)    | Comparator consumption from VDDA                                                  | High-speed mode           | Static                                      | -     | 70    | 110   |        |
| IDDA(COMP)    | Comparator consumption from VDDA                                                  | High-speed mode           | With 50 kHz ±100 mV overdrive square signal | -     | 75    | -     |        |

1. Refer to Section 5.3.5: Embedded voltage reference.

2. Evaluated by characterization - Not tested in production.

## 5.3.21 Timer characteristics

The parameters given in Section 5.3.21, Table 62, and Section 5.3.21 are specified by design, not tested in production.

Refer to Table 48. I/O static characteristics for details on the input/output alternate function characteristics (output compare, input capture, external clock, PWM output).

Table 61. TIMx characteristics

| Symbol     | Parameter                                    | Conditions              | Min   | Max              | Unit (1)   |
|------------|----------------------------------------------|-------------------------|-------|------------------|------------|
| tres(TIM)  | Timer resolution time                        | -                       | 1     | -                | tTIMxCLK   |
| tres(TIM)  | Timer resolution time                        | fTIMxCLK = 144 MHz      | 6.9   | -                | ns         |
| fEXT       | Timer external clock frequency on CH1 to CH4 | - fTIMxCLK = 144 MHz    | 0 0   | fTIMxCLK/2 72    | MHz        |
| ResTIM     | Timer resolution                             | TIMx (except TIM2/TIM5) | -     | 16               | bit        |
| ResTIM     | Timer resolution                             | TIM2/TIM5               | -     | 32               | bit        |
| tCOUNTER   | 16-bit counter clock period                  | -                       | 1     | 65536            | tTIMxCLK   |
| tCOUNTER   | 16-bit counter clock period                  | fTIMxCLK = 144 MHz      | 0.007 | 455.1            | µs         |
| tMAX_COUNT | Maximum possible count with 32-bit counter   | -                       | -     | 4, 294, 967, 296 | tTIMxCLK   |
| tMAX_COUNT | Maximum possible count with 32-bit counter   | fTIMxCLK = 144 MHz      | -     | 29.826           | s          |

1. TIMx, is used as a general term in which x stands for 1, 2, 5, 6, 7, 8, 12, 15, 16, 17.

:

Table 62. IWDG min/max timeout period at 32 kHz (LSI)

![Image](DS_stm32c562ke_artifacts/image_000125_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

For the values in this table, the exact timings still depend on the phasing of the APB interface clock versus the LSI clock, so that there is always a full RC period of uncertainty.

| Prescaler divider   | PR[2:0] bits   |   Min timeout RL[11:0] = 0x000 |   Max timeout RL[11:0] = 0xFFF | Unit   |
|---------------------|----------------|--------------------------------|--------------------------------|--------|
| /4                  | 0              |                          0.125 |                            512 |        |
| /8                  | 1              |                          0.250 |                           1024 |        |
| /16                 | 2              |                          0.500 |                           2048 |        |
| /32                 | 3              |                            1.0 |                           4096 | ms     |
| /64                 | 4              |                            2.0 |                           8192 |        |
| /128                | 5              |                            4.0 |                          16384 |        |
| /256                | 6 or 7         |                            8.0 |                          32768 |        |

Table 63. WWDG min/max timeout value at 144 MHz (PCLK)

|   Prescaler |   WDGTB |   Min timeout values |   Max timeout value | Unit   |
|-------------|---------|----------------------|---------------------|--------|
|           1 |       0 |               0.0284 |               1.820 | ms     |
|           2 |       1 |               0.0569 |               3.641 | ms     |
|           4 |       2 |               0.1138 |               7.282 | ms     |
|           8 |       3 |               0.2276 |              14.564 | ms     |
|          16 |       4 |               0.4551 |              29.127 | ms     |
|          32 |       5 |               0.9102 |              58.254 | ms     |
|          64 |       6 |                1.820 |             116.508 | ms     |
|         128 |       7 |                3.641 |             233.017 | ms     |

## 5.3.22 I3C interface characteristics

The I3C interface meets the timing requirements of the MIPI ® I3C specification v1.1.

The I3C peripheral supports:

- I3C SDR-only as controller
- I3C SDR-only as target
- I3C SCL bus clock frequency up to 12.5 MHz

The parameters given in Table 64 below are obtained with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- I/O Compensation cell activated
- Voltage scaling range 1

The I3C timings are in line with the MIPI specification, except for the ones given in Table 64, I3C open-drain measured timing. For tSU\_OD, this can be mitigated by increasing the corresponding SCL low duration in the I3C\_TIMINGR0 register. For further details refer to AN5879.

Table 64. Open drain timing measurements

Evaluated by characterization - Not tested in production.

| Symbol   | Parameter                              | Conditions                        | Min    | Unit   |
|----------|----------------------------------------|-----------------------------------|--------|--------|
| tSU_OD   | SDA data setup time in open drain mode | Controller 2.7 V ≤ VDDIOX ≤ 3.6 V | 22 (1) | ns     |

1. The minimum SDA data setup time during open-drain-mode is 3 ns, as specified in the MIPI Alliance specification for I3C.

![Image](DS_stm32c562ke_artifacts/image_000126_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.23 I²C interface characteristics

The I²C interface meets the timing requirements of the I2C-bus specification and user manual rev. 03 for:

- Standard mode (Sm): Bit rate up to 100 kbit/s.
- Fast mode (Fm): Bit rate up to 400 kbit/s.
- Fast mode plus (Fm+): Bit rate up to 1 Mbit/s.

The I²C timing requirements are specified by design, not tested in production, when the I²C peripheral is properly configured (refer to the product reference manual).

The SDA and SCL I/O requirements are met with the following restrictions:

- The SDA and SCL I/O pins are not true open-drain. When configured as open-drain, the PMOS connected between the I/O pin and VDDIOx is disabled but remains present.
- Only FT\_f I/O pins support Fm+ low level output current maximum requirement. Refer to Section 5.3.14: I/O port characteristics for the I²C I/Os characteristics.

Al I²C SDA and SCL I/Os embed an analog filter. Refer to the table below for the analog filter characteristics.

Table 65. I²C analog filter characteristics

Evaluated by characterization - Not tested in production.

Measurement points are taken at 50% VDD.

| Symbol   | Parameter                                                          | Min    | Max     | Unit   |
|----------|--------------------------------------------------------------------|--------|---------|--------|
| tAF      | Maximum pulse width of spikes that are suppressed by analog filter | 50 (1) | 160 (2) | ns     |

1. Spikes with widths below tAF(min) are filtered.

2. Spikes with widths above tAF(max) are not filtered.

## 5.3.24 USART characteristics

Unless otherwise specified, the parameters given in Table 66 are derived from tests performed under the ambient temperature, fPCLKx frequency, and VDD supply voltage conditions summarized in not found, with the following configuration:

- Output speed set to OSPEEDRy[1:0] = 10
- Capacitive load CL = 30 pF
- Measurement points done at 0.5 × VDD level
- I/O compensation cell activated

Refer to I/O port characteristics for more details on the input/output alternate function characteristics (NSS, CK, TX, RX for USART).

Table 66. USART (SPI mode) characteristics

Evaluated by characterization - Not tested in production.

| Symbol          | Parameter             | Conditions                                   | Min          | Typ       | Max         | Unit   |
|-----------------|-----------------------|----------------------------------------------|--------------|-----------|-------------|--------|
| fCK             | USART clock frequency | Master transmitter mode, 2.7 V ≤ VDD ≤ 3.6 V | -            | -         | 18          |        |
| fCK             | USART clock frequency | Slave receiver mode, 2.7 V ≤ VDD ≤ 3.6 V     | -            | -         | 48          |        |
| fCK             | USART clock frequency | Slave transmitter mode, 2.7 V ≤ VDD ≤ 3.6 V  | -            | -         | 27          |        |
| tsu(NSS)        | NSS setup time        | Slave mode                                   | tker (1) + 2 | -         | -           |        |
| th(NSS)         | NSS hold time         | Slave mode                                   | 2            | -         | -           |        |
| tw(CKH) tw(CKL) | CK high and low time  | Master mode                                  | 1/ fCK /2-1  | 1/ fCK /2 | 1/ fCK /2+1 | ns     |
| tsu(RX)         | Data input setup time | Master mode                                  | 18           | -         | -           |        |

![Image](DS_stm32c562ke_artifacts/image_000127_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

| Symbol   | Parameter              | Conditions   | Conditions          | Min   | Typ   | Max   | Unit   |
|----------|------------------------|--------------|---------------------|-------|-------|-------|--------|
| tsu(RX)  | Data input setup time  | Slave mode   | Slave mode          | 2.5   | -     | -     |        |
| th(RX)   | Data input hold time   | Master mode  | Master mode         | 0.5   | -     | -     |        |
| th(RX)   | Data input hold time   | Slave mode   | Slave mode          | 1     | -     | -     |        |
| tv(TX)   | Data output valid time | Slave mode   | 2.7 V ≤ VDD ≤ 3.6 V | -     | 13.5  | 18    | ns     |
| tv(TX)   | Data output valid time | Master mode  | 2.7 V ≤ VDD ≤ 3.6 V | -     | 2     | 2.5   |        |
| th(TX)   | Data output hold time  | Slave mode   | Slave mode          | 9     | -     | -     |        |
| th(TX)   | Data output hold time  | Master mode  | Master mode         | 0.5   | -     | -     |        |

1. Tker is the usart\_ker\_ck\_pres clock period.

Figure 30. USART timing diagram in SPI master mode

![Image](DS_stm32c562ke_artifacts/image_000128_6961960ea8d405c0f37d1f011ac699b95bf2ae8d75dd8469e64b3d32a0f4a2d7.png)

Figure 31. USART timing diagram in SPI slave mode

![Image](DS_stm32c562ke_artifacts/image_000129_1e4f4c1e3e617ea1f01133de05743c115fd3292dc6ea4bf743f56d5ba115a14a.png)

![Image](DS_stm32c562ke_artifacts/image_000130_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 5.3.25 SPI characteristics

Unless otherwise specified, the parameters given in Table 67 are derived from tests performed under the ambient temperature, fPCLKx frequency and supply voltage conditions summarized in Table 18.

- Output speed set to OSPEEDRy[1:0] = 11
- Capacitive load CL = 30 pF
- Measurement points done at 0.5 × VDD level
- I/O compensation cell activated

Refer to Table 48. I/O static characteristics for more details on the input/output alternate function characteristics (NSS, SCK, MOSI, MISO for SPI).

Table 67. SPI characteristics

Evaluated by characterization - Not tested in production.

| Symbol             | Parameter                | Conditions                         |          | Min        | Typ   | Max       | Unit   |
|--------------------|--------------------------|------------------------------------|----------|------------|-------|-----------|--------|
| fSCK               | SPI clock frequency      | Master mode                        |          | -          | -     | 72        | MHz    |
|                    |                          | Slave receiver mode                |          |            |       | 100       |        |
|                    |                          | Slave mode transmitter/full duplex |          |            |       | 32        |        |
| tsu(NSS)           | NSS setup time           | Slave mode                         |          | 3          | -     | -         |        |
| th(NSS)            | NSS hold time            |                                    |          | 1          | -     | -         |        |
| tw(SCKH), tw(SCKL) | SCK high and low time    | Master mode                        |          | TPLCK - 1  | TPLCK | TPLCK + 1 |        |
| tsu(MI)            | Data input setup time    | Master mode                        | DDRS = 0 | 2.5        |       |           |        |
|                    |                          |                                    | DDRS = 1 | 10-TSCK/2  | -     | -         |        |
| tsu(SI)            |                          | Slave mode                         |          | 2          | -     | -         |        |
| th(MI)             | Data input hold time     | Master mode                        | DDRS = 0 | 1          | -     | -         |        |
|                    |                          |                                    | DDRS = 1 | (TSCK/2)-7 | -     | -         | ns     |
| th(SI)             |                          | Slave mode                         |          | 1.5        | -     | -         |        |
| ta(SO)             | Data output access time  | Slave mode                         |          | 12         | 13.5  | 15.5      |        |
| tdis(SO)           | Data output disable time | Slave mode                         |          | 6.5        | 8.5   | 10.5      |        |
| tv(SO)             | Data output valid time   | Slave mode                         |          | -          | 12    | 15.5      |        |
|                    |                          | Master mode                        |          | -          | 2     | 2.5       |        |
| th(SO)             | Data output hold time    | Slave mode,                        |          | 8          | -     | -         |        |
| th(MO)             |                          | Master mode                        |          | 0          | -     | -         |        |

![Image](DS_stm32c562ke_artifacts/image_000131_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

Note:

Figure 32. SPI timing diagram - slave mode and CPHA = 0

![Image](DS_stm32c562ke_artifacts/image_000132_12c9dc5ae1a21e16bcde55a7920c6ae839d18f8670fea390d45a817159034120.png)

Figure 33. SPI timing diagram - slave mode and CPHA = 1

![Image](DS_stm32c562ke_artifacts/image_000133_28c4348216d7983c6ec8a2dbc0f0dccb5da20492fdf6cc6f5c7c7136ba5ed780.png)

Measurement points are done at 0.3 VDD and 0.7 VDD levels.

![Image](DS_stm32c562ke_artifacts/image_000134_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Figure 34. SPI timing diagram - master mode

![Image](DS_stm32c562ke_artifacts/image_000135_c2d79be4ff4cbd41019486ac6f6e387a197fadd387a3551beb7d2b9e44dc4c36.png)

Note: Measurement points are done at 0.3 VDD and 0.7 VDD levels.

## 5.3.26 I2S interface characteristics

Unless otherwise specified, the parameters given in Table xx for I2S are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 68. I2S characteristics, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5 × VDD
- IO Compensation cell activated

DT14136V4

![Image](DS_stm32c562ke_artifacts/image_000136_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Refer to Section 5.3.14: I/O port characteristics: I/O port characteristics for more details on the input/output alternate function characteristics (CK, SDO, SDI, WS).

Table 68. I2S characteristics

Evaluated by characterization - Not tested in production.

| Symbol     | Parameter              | Conditions                             | Min   | Max   | Unit   |
|------------|------------------------|----------------------------------------|-------|-------|--------|
| fMCK       | I2S main clock output  | -                                      | -     | 50    | MHz    |
| fCK        | I2S clock frequency    | Master Tx or RX, slave Rx              | -     | 50    | MHz    |
| fCK        | I2S clock frequency    | Slave Tx                               | -     | 19    | MHz    |
| tv(WS)     | WS valid time          | Master mode                            | -     | 3     | ns     |
| th(WS)     | WS hold time           | Master mode                            | 1     | -     | ns     |
| tsu(WS)    | WS setup time          | Slave mode                             | 2     | -     | ns     |
| th(WS)     | WS hold time           | Slave mode                             | 0.5   | -     | ns     |
| tsu(SD_MR) | Data input setup time  | Master receiver                        | 2.5   | -     | ns     |
| tsu(SD_SR) | Data input setup time  | Slave receiver                         | 1     | -     | ns     |
| th(SD_MR)  | Data input hold time   | Master receiver                        | 1.5   | -     | ns     |
| th(SD_SR)  | Data input hold time   | Slave receiver                         | 2.5   | -     | ns     |
| tv(SD_ST)  | Data output valid time | Slave transmitter (after enable edge)  | -     | 15.5  | ns     |
| th(SD_ST)  | Data output hold time  | Slave transmitter (after enable edge)  | 8     | -     | ns     |
| tv(SD_MT)  | Data output valid time | Master transmitter (after enable edge) | -     | 2     | ns     |
| th(SD_MT)  | Data output hold time  | Master transmitter (after enable edge) | 0.5   | -     | ns     |

## 5.3.27 USB\_FS characteristics

Table 69. USB\_FS characteristics

| Symbol   | Parameter                                     | Conditions          | Min     | Typ   |   Max | Unit   |
|----------|-----------------------------------------------|---------------------|---------|-------|-------|--------|
| VDDUSB   | USB transceiver operating supply voltage      | -                   | 3.0 (1) | -     |   3.6 | V      |
| RPUI     | Embedded USB_DP pullup value during idle      | -                   | 900     | -     |  1575 |        |
| RPUR     | Embedded USB_DP pullup value during reception | -                   | 1425    | -     |  3090 | Ω      |
| ZDRV     | Output driver impedance (2)                   | High and low driver | 28      | 36    |    44 |        |

1. USB functionality is ensured down to 2.7 V, but some USB electrical characteristics are degraded in 2.7 to 3.0 V range.

2. No external termination series resistors are required on USB\_DP (D+) and USB\_DM (D-). The matching impedance is already included in the embedded driver.

## 5.3.28 JTAG/SWD interface characteristics

Unless otherwise specified, the parameters given in Table 70 and Table 71 are derived from tests performed under the ambient temperature, fHCLKx frequency and VDD supply voltage conditions summarized in Table 18, with the following configuration:

- Output speed set to OSPEEDRy[1:0] = 10
- Capacitive load CL = 30 pF
- Measurement points done at 0.5 × VDD level

Refer to Table 48. I/O static characteristics for more details on the input/output characteristics.

Table 70. JTAG characteristics

![Image](DS_stm32c562ke_artifacts/image_000137_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

Evaluated by characterization - Not tested in production.

Figure 35. JTAG timing diagram

| Symbol    | Parameter             | Min   | Typ   | Max   | Unit   |
|-----------|-----------------------|-------|-------|-------|--------|
| FTCK      | TCK clock frequency   | -     | -     | 34    | MHz    |
| tisu(TMS) | TMS input setup time  | 2     | -     | -     | ns     |
| tih(TMS)  | TMS input hold time   | 0.5   | -     | -     | ns     |
| tisu(TDI) | TDI input setup time  | 1.5   | -     | -     | ns     |
| tih(TDI)  | TDI input hold time   | 0.5   | -     | -     | ns     |
| tov(TDO)  | TDO output valid time | -     | 11    | 14.5  | ns     |
| toh(TDO)  | TDO output hold time  | 7.5   | -     | -     | ns     |

Table 71. SWD characteristics

![Image](DS_stm32c562ke_artifacts/image_000138_66b8cd304f3d8bfc5b9e7ff95d0f1f3fb9d1e23336f7ec987a52637a6e151d51.png)

## Evaluated by characterization - Not tested in production.

| Symbol      | Parameter               | Min   | Typ   | Max   | Unit   |
|-------------|-------------------------|-------|-------|-------|--------|
| FSWCLK      | SWCLK clock frequency   | -     | -     | 71    | MHz    |
| tisu(SWDIO) | SWDIO input setup time  | 3     | -     | -     | ns     |
| tih(SWDIO)  | SWDIO input hold time   | 0.5   | -     | -     | ns     |
| tov(SWDIO)  | SWDIO output valid time | -     | 11.5  | 14    | ns     |
| toh(SWDIO)  | SWDIO output hold time  | 9.5   | -     | -     | ns     |

![Image](DS_stm32c562ke_artifacts/image_000139_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

Figure 36. SWD timing diagram

![Image](DS_stm32c562ke_artifacts/image_000140_3a9a9a1ec2c04fbea0c1907fcc9012ba2b884e46e6300b424ce35ff6c471d775.png)

![Image](DS_stm32c562ke_artifacts/image_000141_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 6 Package information

To meet environmental requirements, ST offers these devices in different grades of ECOPACK packages, depending on their level of environmental compliance. ECOPACK specifications, grade definitions and product status are available at: www.st.com. ECOPACK is an ST trademark.

## 6.1 Device marking

Refer to technical note "Reference device marking schematics for STM32 microcontrollers and microprocessors" (TN1433) available on www.st.com, for the location of pin 1 / ball A1 as well as the location and orientation of the marking areas versus pin 1 / ball A1.

Parts marked as "ES", "E" or accompanied by an engineering sample notification letter, are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

A WLCSP simplified marking example (if any) is provided in the corresponding package information subsection.

![Image](DS_stm32c562ke_artifacts/image_000142_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 6.2 LQFP32 package information (5V)

This LQFP is a 32-pin, 7 x 7 mm, low-profile quad flat package.

Note:

Figure 37 is not to scale.

Refer to the notes section for the list of notes on Figure 37 and Table 72.

Figure 37. LQFP32- Outline

![Image](DS_stm32c562ke_artifacts/image_000143_0542a1f53281f6635ed86aafc5a2e6aaa54ea08d8173b60feecc69b9128545af.png)

TOP VIEW

![Image](DS_stm32c562ke_artifacts/image_000144_3560367d9dd3d391bcf7887f0dcc9fb475d57cfa779ca984845620b9fc94ba46.png)

SECTION A-A

![Image](DS_stm32c562ke_artifacts/image_000145_99e94f3123256c6051d731f9de5338e6e68084c859e006b36e90a0bad357192e.png)

![Image](DS_stm32c562ke_artifacts/image_000146_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

Table 72. LQFP32 - Mechanical data

| Symbol            | Millimeters - Min   | Millimeters - Typ   | Millimeters - Max   | Inches (14.) - Min   | Inches (14.) - Typ   | Inches (14.) - Max   |
|-------------------|---------------------|---------------------|---------------------|----------------------|----------------------|----------------------|
| θ                 | 0°                  | 3.5°                | 7°                  | 0°                   | 3.5°                 | 7°                   |
| θ1                | 0°                  | -                   | -                   | 0°                   | -                    | -                    |
| θ2                | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| θ3                | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| A                 | -                   | -                   | 1.60                | -                    | -                    | 0.0630               |
| A1 (12.)          | 0.05                | -                   | 0.15                | 0.0020               | -                    | 0.0059               |
| A2                | 1.35                | 1.40                | 1.45                | 0.0531               | 0.0551               | 0.0571               |
| b( 9.)(11.)       | 0.30                | 0.37                | 0.45                | 0.0118               | 0.0146               | 0.0177               |
| b1 (11.)          | 0.30                | 0.35                | 0.40                | 0.0118               | 0.0128               | 0.0157               |
| c (11.)           | 0.09                | -                   | 0.20                | 0.0035               | -                    | 0.0079               |
| c1 (11.)          | 0.09                | -                   | 0.16                | 0.0035               | -                    | 0.0063               |
| D (4.)            | 9.00 BSC            | 9.00 BSC            | 9.00 BSC            | 0.3543 BSC           | 0.3543 BSC           | 0.3543 BSC           |
| D1 (2.)(5.)       | 7.00 BSC            | 7.00 BSC            | 7.00 BSC            | 0.2756 BSC           | 0.2756 BSC           | 0.2756 BSC           |
| e                 | 0.80 BSC            | 0.80 BSC            | 0.80 BSC            | 0.0315 BSC           | 0.0315 BSC           | 0.0315 BSC           |
| E (4.)            | 9.00 BSC            | 9.00 BSC            | 9.00 BSC            | 0.3543 BSC           | 0.3543 BSC           | 0.3543 BSC           |
| E1 (2.)(5.)       | 7.00 BSC            | 7.00 BSC            | 7.00 BSC            | 0.2756 BSC           | 0.2756 BSC           | 0.2756 BSC           |
| L                 | 0.45                | 0.60                | 0.75                | 0.0177               | 0.0236               | 0.0295               |
| L1                | 1.00 REF            | 1.00 REF            | 1.00 REF            | 0.0394 REF           | 0.0394 REF           | 0.0394 REF           |
| N (13.)           | 32                  | 32                  | 32                  | 32                   | 32                   | 32                   |
| R1                | 0.08                | -                   | -                   | 0.0031               | -                    | -                    |
| R2                | 0.08                | -                   | 0.20                | 0.0031               | -                    | 0.0079               |
| S                 | 0.20                | -                   | -                   | 0.0079               | -                    | -                    |
| aaa (1.)(7.)(15.) | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| bbb (1.)(7.)(15.) | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| ccc (1.)(7.)(15.) | 0.10                | 0.10                | 0.10                | 0.0039               | 0.0039               | 0.0039               |
| ddd (1.)(7.)(15.) | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |

![Image](DS_stm32c562ke_artifacts/image_000147_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Notes:

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.
2. The top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at the seating datum plane C.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is "0.25 mm" per side. D1 and E1 are maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
7. All dimensions are in millimeters.
8. No intrusion is allowed inwards the leads.
9. Dimension b does not include a dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum "b" dimension by more than 0.08 mm. Dambar cannot be located on the lower radius or the foot. The minimum space between the protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.
10. The exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. N is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to four decimal digits.
15. Recommended values and tolerances.
1. Dimensions are expressed in millimeters.

Figure 38. LQFP32 - Footprint example

![Image](DS_stm32c562ke_artifacts/image_000148_fbd5d3ef072533732ca79400edad115c036a66642aa2061eff7310a9207b82c3.png)

![Image](DS_stm32c562ke_artifacts/image_000149_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 6.3 UFQFPN32 package information (A0B8)

This UFQFPN is a 32-pin, 5 x 5 mm, 0.5 mm pitch ultra-thin fine pitch quad flat package.

Figure 39. UFQFPN32 - Outline

![Image](DS_stm32c562ke_artifacts/image_000150_4c9fd860a7bd2c6960857891aba27c5f86ba2a8e0f5547bc1ae164cbee9a005a.png)

1. Drawing is not to scale.
2. All leads/pads should also be soldered to the PCB to improve the lead/pad solder joint life.
3. There is an exposed die pad on the underside of the UFQFPN package. It is recommended to connect and solder this backside pad to PCB ground.

![Image](DS_stm32c562ke_artifacts/image_000151_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

Table 73. UFQFPN32 - Mechanical data

| Symbol   | Millimeters (1) - Min   | Millimeters (1) - Typ   | Millimeters (1) - Max   | Inches (2) - Min   | Inches (2) - Typ   | Inches (2) - Max   |
|----------|-------------------------|-------------------------|-------------------------|--------------------|--------------------|--------------------|
| A (3)(4) | 0.50                    | 0.55                    | 0.60                    | 0.0197             | 0.0217             | 0.0236             |
| A1 (5)   | 0.00                    | -                       | 0.05                    | 0.000              | -                  | 0.0020             |
| A3 (6)   | -                       | 0.15                    | -                       | -                  | 0.0060             | -                  |
| b (7)    | 0.18                    | 0.25                    | 0.30                    | 0.0071             | 0.010              | 0.0118             |
| D (8)(9) | 5.00 BSC                | 5.00 BSC                | 5.00 BSC                | 0.1969 BSC         | 0.1969 BSC         | 0.1969 BSC         |
| D2       | 3.50                    | 3.60                    | 3.70                    | 0.139              | 0.143              | 0.147              |
| E (8)(9) | 5.00 BSC                | 5.00 BSC                | 5.00 BSC                | 0.1969 BSC         | 0.1969 BSC         | 0.1969 BSC         |
| E2       | 3.50                    | 3.60                    | 3.70                    | 0.139              | 0.143              | 0.147              |
| e (9)    | -                       | 0.50                    | -                       | -                  | 0.02               | -                  |
| N (10)   | 32                      | 32                      | 32                      | 32                 | 32                 | 32                 |
| K        | 0.15                    | -                       | -                       | 0.006              | -                  | -                  |
| L        | 0.30                    | -                       | 0.50                    | 0.0119             | -                  | 0.0199             |
| R        | 0.09                    | -                       | -                       | 0.004              | -                  | -                  |

1. All dimensions are in millimeters. Dimensioning and tolerancing schemes are conform to ASME Y14.5M-2018 except European .
2. Values in inches are converted from mm and rounded to 4 decimal digits.
3. UFQFPN stands for Ultra thin Fine pitch Quad Flat Package No lead: A ≤ 0.60mm / Fine pitch e ≤ 1.00mm.
4. The profile height, A, is the distance from the seating plane to the highest point on the package. It is measured perpendicular to the seating plane.
5. A1 is the vertical distance from the bottom surface of the plastic body to the nearest metallized package feature.
6. A3 is the distance from the seating plane to the upper surface of the terminals.
7. Dimension b applies to metallized terminal. If the terminal has the optional radius on the other end of the terminal, the dimension b must not be measured in that radius area.
8. Dimensions D and E do not include mold protrusion, not to exceed 0,15mm.
9. BSC stands for BASIC dimensions. It corresponds to the nominal value and has no tolerance. For tolerances refer to Table 74
10. N represents the total number of terminals.
1. For the tolerance of form and position definitions see Table 75.
2. All dimensions are in millimetres. Dimensioning and tolerancing schemes are conform to ASME Y14.5M-2018 except European .
3. Values in inches are converted from mm and rounded to 4 decimal digits.

Table 74. Tolerance of form and position

| Symbol (1)   |   Tolerance of form and position (2) In millimeters |   Tolerance of form and position (3) In inches |
|--------------|-----------------------------------------------------|------------------------------------------------|
| aaa          |                                                0.15 |                                          0.006 |
| bbb          |                                                0.10 |                                          0.004 |
| ccc          |                                                0.10 |                                          0.004 |
| ddd          |                                                0.05 |                                          0.002 |
| eee          |                                                0.10 |                                          0.004 |
| fff          |                                                0.10 |                                          0.004 |

![Image](DS_stm32c562ke_artifacts/image_000152_895cba4f009f96183b6e0923455ddd6fce58fc339f78bb62abac106affc4154a.png)

Table 75. Tolerance of form and position symbol definition

| Symbol   | Definition                                                                                                                                                                                                 |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| aaa      | The bilateral profile tolerance that controls the position of the plastic body sides. The centres of the profile zones are defined by the basic dimensions D and E.                                        |
| bbb      | The tolerance that controls the position of the terminals with respect to Datums A and B. The centre of the tolerance zone for each terminal is defined by basic dimension e as related to datums A and B. |
| ccc      | The tolerance located parallel to the seating plane in which the top surface of the package must be located.                                                                                               |
| ddd      | The tolerance that controls the position of the terminals to each other. The centres of the profile zones are defined by basic dimension e.                                                                |
| eee      | The unilateral tolerance located above the seating plane wherein the bottom surface of all terminals must be located = coplanarity                                                                         |
| fff      | The tolerance that controls the position of the exposed metal heat feature. The centre of the tolerance zone is the data defined by the centrelines of the package body                                    |

Figure 40. UFQFPN32 - Footprint example

![Image](DS_stm32c562ke_artifacts/image_000153_e8236f789ea58e4cdd9b7834e0028a540badd3e2c812acf8cd5b795727a445a1.png)

1. Dimensions are expressed in millimeters.

A0B8\_FP\_V2

![Image](DS_stm32c562ke_artifacts/image_000154_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 6.4 LQFP48 package information (5B)

This LQFP is a 48-pins, 7 x 7 mm, low-profile quad flat package.

Note:

Figure 41. LQFP48- Outline (15.)

Package LQFP48 (package code 5B)

![Image](DS_stm32c562ke_artifacts/image_000155_c14364ee48fd1d1fcd8fea6104f35e6cc40bc46999cd54cb5bcc2ad3b8d98674.png)

SECTION A-A

![Image](DS_stm32c562ke_artifacts/image_000156_83054b6455b98ca6b7dd71fe0ea9adf3821782fad816518f1bee997085d9ac76.png)

SECTION B-B

![Image](DS_stm32c562ke_artifacts/image_000157_712e202e3fb7ea0f96f7b5fcbe7a6457a2dd92fcda356840421c0e5083a3ae57.png)

TOP VIEW

See list of notes in the notes section.

![Image](DS_stm32c562ke_artifacts/image_000158_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

Table 76. LQFP48 - Mechanical data

| Symbol       | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14.) - Min   | inches (14.) - Typ   | inches (14.) - Max   |
|--------------|---------------------|---------------------|---------------------|----------------------|----------------------|----------------------|
| A            | -                   | -                   | 1.60                | -                    | -                    | 0.0630               |
| A1 (12.)     | 0.05                | -                   | 0.15                | 0.0020               | -                    | 0.0059               |
| A2           | 1.35                | 1.40                | 1.45                | 0.0531               | 0.0551               | 0.0571               |
| b (9.)(11.)  | 0.17                | 0.22                | 0.27                | 0.0067               | 0.0087               | 0.0106               |
| b1 (11.)     | 0.17                | 0.20                | 0.23                | 0.0067               | 0.0079               | 0.0090               |
| c (11.)      | 0.09                | -                   | 0.20                | 0.0035               | -                    | 0.0079               |
| c1 (11.)     | 0.09                | -                   | 0.16                | 0.0035               | -                    | 0.0063               |
| D (4.)       | 9.00 BSC            | 9.00 BSC            | 9.00 BSC            | 0.3543 BSC           | 0.3543 BSC           | 0.3543 BSC           |
| D1 (4.)(5.)  | 7.00 BSC            | 7.00 BSC            | 7.00 BSC            | 0.2756 BSC           | 0.2756 BSC           | 0.2756 BSC           |
| E (4.)       | 9.00 BSC            | 9.00 BSC            | 9.00 BSC            | 0.3543 BSC           | 0.3543 BSC           | 0.3543 BSC           |
| E1 (4.)(5.)  | 7.00 BSC            | 7.00 BSC            | 7.00 BSC            | 0.2756 BSC           | 0.2756 BSC           | 0.2756 BSC           |
| e            | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.1970 BSC           | 0.1970 BSC           | 0.1970 BSC           |
| L            | 0.45                | 0.60                | 0.75                | 0.0177               | 0.0236               | 0.0295               |
| L1           | 1.00 REF            | 1.00 REF            | 1.00 REF            | 0.0394 REF           | 0.0394 REF           | 0.0394 REF           |
| N (13.)      |                     |                     |                     | 48                   | 48                   | 48                   |
| θ            | 0°                  | 3.5°                | 7°                  | 0°                   | 3.5°                 | 7°                   |
| θ1           | 0°                  | -                   | -                   | 0°                   | -                    | -                    |
| θ2           | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| θ3           | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| R1           | 0.08                | -                   | -                   | 0.0031               | -                    | -                    |
| R2           | 0.08                | -                   | 0.20                | 0.0031               | -                    | 0.0079               |
| S            | 0.20                | -                   | -                   | 0.0079               | -                    | -                    |
| aaa (1.)(7.) | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| bbb (1.)(7.) | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| ccc (1.)(7.) | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |
| ddd (1.)(7.) | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |

## Notes:

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.
2. The Top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at seating datum plane C.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is "0.25 mm" per side. D1 and E1 are Maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
7. All Dimensions are in millimeters.
8. No intrusion allowed inwards the leads.
9. Dimension "b" does not include dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum "b" dimension by more than 0.08 mm. Dambar cannot be located on the lower radius or the foot. Minimum space between protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.

![Image](DS_stm32c562ke_artifacts/image_000159_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

10. Exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. "N" is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to 4 decimal digits
15. Drawing is not to scale.
1. Dimensions are expressed in millimeters.

Figure 42. LQFP48 - Footprint example

![Image](DS_stm32c562ke_artifacts/image_000160_427db6d0a5bc92ba369aa9926be412f05c64c9018aa464bc629c12d05d99d23f.png)

5B\_LQFP48\_FP\_V1

![Image](DS_stm32c562ke_artifacts/image_000161_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 6.5 UFQFPN48 package information (A0B9)

This UFQFPN is a 48-lead, 7 x 7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package.

Figure 43. UFQFPN48 - Outline

![Image](DS_stm32c562ke_artifacts/image_000162_b54bd4ad2354b7662aba82737903a41aa833d96fdb151becb3c13279a00e986a.png)

1. Drawing is not to scale.
2. All leads/pads should also be soldered to the PCB to improve the lead/pad solder joint life.
3. There is an exposed die pad on the under side of the UFQFPN48 package. It is recommended to connect and solder this back-side pad to PCB ground.

DT\_A0B9\_UFQFPN48\_ME\_V5

![Image](DS_stm32c562ke_artifacts/image_000163_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

Table 77. UFQFPN48 - Mechanical data

| Symbol   | Millimeters - Min   | Millimeters - Typ   | Millimeters - Max   | Inches (1) - Min   | Inches (1) - Typ   | Inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | 0.50                | 0.55                | 0.60                | 0.0197             | 0.0217             | 0.0236             |
| A1       | 0.00                | -                   | 0.05                | 0.0000             | -                  | 0.0020             |
| b        | 0.18                | 0.25                | 0.30                | 0.0071             | 0.0098             | 0.0118             |
| D (2)    | 7.00 BSC            | 7.00 BSC            | 7.00 BSC            | 0.2756 BSC         | 0.2756 BSC         | 0.2756 BSC         |
| D2 (3)   | 5.50                | 5.60                | 5.70                | 0.2165             | 0.2205             | 0.2244             |
| E (2)    | 7.00 BSC            | 7.00 BSC            | 7.00 BSC            | 0.2756 BSC         | 0.2756 BSC         | 0.2756 BSC         |
| E2 (3)   | 5.50                | 5.60                | 5.70                | 0.2165             | 0.2205             | 0.2244             |
| e        | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.0197 BSC         | 0.0197 BSC         | 0.0197 BSC         |
| N        | 48                  | 48                  | 48                  | 48                 | 48                 | 48                 |
| L        | 0.30                | -                   | 0.50                | 0.0118             | -                  | 0.0197             |
| R        | 0.10                | -                   | -                   | 0.0039             | -                  | -                  |
| aaa      | 0.15                | 0.15                | 0.15                | 0.0059             | 0.0059             | 0.0059             |
| bbb      | 0.10                | 0.10                | 0.10                | 0.0039             | 0.0039             | 0.0039             |
| ccc      | 0.10                | 0.10                | 0.10                | 0.0039             | 0.0039             | 0.0039             |
| ddd      | 0.05                | 0.05                | 0.05                | 0.0020             | 0.0020             | 0.0020             |
| eee      | 0.08                | 0.08                | 0.08                | 0.0031             | 0.0031             | 0.0031             |
| fff      | 0.10                | 0.10                | 0.10                | 0.0039             | 0.0039             | 0.0039             |

1. Values in inches are converted from mm and rounded to four decimal digits.
2. Dimensions D and E do not include mold protrusion, not exceed 0.15 mm.
3. Dimensions D2 and E2 are not in accordance with JEDEC.
1. Dimensions are expressed in millimeters.

Figure 44. UFQFPN48 - Footprint example

![Image](DS_stm32c562ke_artifacts/image_000164_1e41ea8725825fc6d626e1dac13a9f608d51de256e1c46a61917842e0dd60ee5.png)

![Image](DS_stm32c562ke_artifacts/image_000165_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 6.6 LQFP64 package information (5W)

This is a 64-pin, 10 x 10 mm low-profile quad flat package.

Figure 45. LQFP64 - Outline (15.)

![Image](DS_stm32c562ke_artifacts/image_000166_648330e7f843f28311af22361550492458d0b2a3c0098f4501984784d9b11023.png)

![Image](DS_stm32c562ke_artifacts/image_000167_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

Table 78. LQFP64 - Mechanical data

| Symbol      | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14.) - Min   | inches (14.) - Typ   | inches (14.) - Max   |
|-------------|---------------------|---------------------|---------------------|----------------------|----------------------|----------------------|
| A           | -                   | -                   | 1.60                | -                    | -                    | 0.0630               |
| A1 (12.)    | 0.05                | -                   | 0.15                | 0.0020               | -                    | 0.0059               |
| A2          | 1.35                | 1.40                | 1.45                | 0.0531               | 0.0551               | 0.0571               |
| b (9.)(11.) | 0.17                | 0.22                | 0.27                | 0.0067               | 0.0087               | 0.0106               |
| b1 (11.)    | 0.17                | 0.20                | 0.23                | 00067                | 0.0079               | 0.0091               |
| c (11.)     | 0.09                | -                   | 0.20                | 0.0035               | -                    | 0.0079               |
| c1 (11.)    | 0.09                | -                   | 0.16                | 0.0035               | -                    | 0.0063               |
| D (4.)      | 12.00 BSC           | 12.00 BSC           | 12.00 BSC           | 0.4724 BSC           | 0.4724 BSC           | 0.4724 BSC           |
| D1 (2.)(5.) | 10.00 BSC           | 10.00 BSC           | 10.00 BSC           | 0.3937 BSC           | 0.3937 BSC           | 0.3937 BSC           |
| E (4.)      | 12.00 BSC           | 12.00 BSC           | 12.00 BSC           | 0.4724 BSC           | 0.4724 BSC           | 0.4724 BSC           |
| E1 (2.)(5.) | 10.00 BSC           | 10.00 BSC           | 10.00 BSC           | 0.3937 BSC           | 0.3937 BSC           | 0.3937 BSC           |
| e           | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.0197 BSC           | 0.0197 BSC           | 0.0197 BSC           |
| L           | 0.45                | 0.60                | 0.75                | 0.0177               | 0.0236               | 0.0295               |
| L1          | 1.00 REF            | 1.00 REF            | 1.00 REF            | 0.0394 REF           | 0.0394 REF           | 0.0394 REF           |
| N (13.)     | 64                  | 64                  | 64                  | 64                   | 64                   | 64                   |
| Θ           | 0°                  | 3.5°                | 7°                  | 0°                   | 3.5°                 | 7°                   |
| Θ1          | 0°                  | -                   | -                   | 0°                   | -                    | -                    |
| Θ2          | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| Θ3          | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| R1          | 0.08                | -                   | -                   | 0.0031               | -                    | -                    |
| R2          | 0.08                | -                   | 0.20                | 0.0031               | -                    | 0.0079               |
| S           | 0.20                | -                   | -                   | 0.0079               | -                    | -                    |
| aaa (1.)    | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| bbb (1.)    | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| ccc (1.)    | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |
| ddd (1.)    | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |

![Image](DS_stm32c562ke_artifacts/image_000168_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Notes

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.
2. The top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at seating datum plane C.
5. Dimensions D1and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is "0.25 mm" per side. D1 and E1 are Maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
7. All dimensions are in millimeters.
8. No intrusion allowed inwards the leads.
9. Dimension "b" does not include dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum "b" dimension by more than 0.08 mm. Dambar cannot be located on the lower radius or the foot. Minimum space between protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.
10. Exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. N is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to 4 decimal digits.
15. Drawing is not to scale.

![Image](DS_stm32c562ke_artifacts/image_000169_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 6.7 LQFP80 package information (9X)

This is a 80-pins, 12 x 12 mm, low-profile quad flat package.

Note:

Figure 46. LQFP80 - Outline (15.)

![Image](DS_stm32c562ke_artifacts/image_000170_d8571a59b443ff34cc9568899f353eeacdf26bbe32b28a696acc59bebadad2eb.png)

See list of notes in the notes section.

![Image](DS_stm32c562ke_artifacts/image_000171_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

Table 79. LQFP80 - Mechanical data

| Symbol      | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14.) - Min   | inches (14.) - Typ   | inches (14.) - Max   |
|-------------|---------------------|---------------------|---------------------|----------------------|----------------------|----------------------|
| A           | -                   | -                   | 1.60                | -                    | -                    | 0.0630               |
| A1 (12.)    | 0.05                | -                   | 0.15                | 0.0020               | -                    | 0.0059               |
| A2          | 1.35                | 1.40                | 1.45                | 0.0531               | 0.0551               | 0.0571               |
| b (9.)(11.) | 0.17                | 0.22                | 0.27                | 0.0067               | 0.0087               | 0.0106               |
| b1 (11.)    | 0.17                | 0.20                | 0.23                | 00067                | 0.0079               | 0.0091               |
| c (11.)     | 0.09                | -                   | 0.20                | 0.0035               | -                    | 0.0079               |
| c1 (11.)    | 0.09                | -                   | 0.16                | 0.0035               | -                    | 0.0063               |
| D (4.)      | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC           | 0.5512 BSC           | 0.5512 BSC           |
| D1 (2.)(5.) | 12.00 BSC           | 12.00 BSC           | 12.00 BSC           | 0.4724 BSC           | 0.4724 BSC           | 0.4724 BSC           |
| E (4.)      | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC           | 0.5512 BSC           | 0.5512 BSC           |
| E1 (2.)(5.) | 12.00 BSC           | 12.00 BSC           | 12.00 BSC           | 0.4724 BSC           | 0.4724 BSC           | 0.4724 BSC           |
| e           | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.0197 BSC           | 0.0197 BSC           | 0.0197 BSC           |
| L           | 0.45                | 0.60                | 0.75                | 0.0177               | 0.0236               | 0.0295               |
| L1          | -                   | 1.00                | -                   | -                    | 0.0394               | -                    |
| N (13.)     | 80                  | 80                  | 80                  | 80                   | 80                   | 80                   |
| Θ           | 0°                  | 3.5°                | 7°                  | 0°                   | 3.5°                 | 7°                   |
| Θ1          | 0°                  | -                   | -                   | 0°                   | -                    | -                    |
| Θ2          | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| Θ3          | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| R1          | 0.08                | -                   | -                   | 0.0031               | -                    | -                    |
| R2          | 0.08                | -                   | 0.20                | 0.0031               | -                    | 0.0079               |
| S           | 0.20                | -                   | -                   | 0.0079               | -                    | -                    |
| aaa (1.)    | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| bbb (1.)    | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| ccc (1.)    | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |
| ddd (1.)    | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |

![Image](DS_stm32c562ke_artifacts/image_000172_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Notes

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.
2. The top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at seating datum plane C.
5. Dimensions D1and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is "0.25 mm" per side. D1 and E1 are Maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
7. All dimensions are in millimeters.
8. No intrusion allowed inwards the leads.
9. Dimension "b" does not include dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum "b" dimension by more than 0.08 mm. Dambar cannot be located on the lower radius or the foot. Minimum space between protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.
10. Exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. "N" is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to 4 decimal digits.
15. Drawing is not to scale.
1. Dimensions are expressed in millimeters.

Figure 47. LQFP80 - Footprint example

![Image](DS_stm32c562ke_artifacts/image_000173_6f0aaaa6373b232d4ecd66e241559fe7181cb798ce55f99aff66ca5a2417d1f1.png)

![Image](DS_stm32c562ke_artifacts/image_000174_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 6.8 LQFP100 package information (1L)

This LQFP is a 100-pin, 14 x 14 mm, low-profile quad flat package.

Note:

Figure 48. LQFP100 - Outline (15.)

Package LQFP100 (Package code 1L)

![Image](DS_stm32c562ke_artifacts/image_000175_90d7c3fa1551e4a9c5a57e1f626bdf33e34579c37f43b8de605ac9e244cc4453.png)

![Image](DS_stm32c562ke_artifacts/image_000176_a26103a5911eabd1b612dcf29eef86d5472c442f948a72dd4590312e3a6940cb.png)

BOTTOM VIEW

![Image](DS_stm32c562ke_artifacts/image_000177_98e3bdcd13f330267cc294c871eb6119f2bdd15a9722b84c97ea14b15da4ffb8.png)

![Image](DS_stm32c562ke_artifacts/image_000178_860e6d86cce7a0d9bbaefe7e31e3bd4eca4f5f29b9661e51309c2b607495f1bd.png)

TOP VIEW

SECTION A-A

![Image](DS_stm32c562ke_artifacts/image_000179_f22fa394e599aecd9fad28b0499e3499a747667f37be0fdecaa0f626b2ba2adc.png)

See list of notes in the notes section.

![Image](DS_stm32c562ke_artifacts/image_000180_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

Table 80. LQFP100 - Mechanical data

| Symbol       | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14.) - Min   | inches (14.) - Typ   | inches (14.) - Max   |
|--------------|---------------------|---------------------|---------------------|----------------------|----------------------|----------------------|
| A            | -                   | 1.50                | 1.60                | -                    | 0.0590               | 0.0630               |
| A1 (12.)     | 0.05                | -                   | 0.15                | 0.0020               | -                    | 0.0059               |
| A2           | 1.35                | 1.40                | 1.45                | 0.0531               | 0.0551               | 0.0571               |
| b (9.)(11.)  | 0.17                | 0.22                | 0.27                | 0.0067               | 0.0087               | 0.0106               |
| b1 (11.)     | 0.17                | 0.20                | 0.23                | 0.0067               | 0.0079               | 0.0090               |
| c (11.)      | 0.09                | -                   | 0.20                | 0.0035               | -                    | 0.0079               |
| c1 (11.)     | 0.09                | -                   | 0.16                | 0.0035               | -                    | 0.0063               |
| D (4.)       | 16.00 BSC           | 16.00 BSC           | 16.00 BSC           | 0.6299 BSC           | 0.6299 BSC           | 0.6299 BSC           |
| D1 (2.)(5.)  | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC           | 0.5512 BSC           | 0.5512 BSC           |
| E (4.)       | 16.00 BSC           | 16.00 BSC           | 16.00 BSC           | 0.6299 BSC           | 0.6299 BSC           | 0.6299 BSC           |
| E1 (2.)(5.)  | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC           | 0.5512 BSC           | 0.5512 BSC           |
| e            | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.0197 BSC           | 0.0197 BSC           | 0.0197 BSC           |
| L            | 0.45                | 0.60                | 0.75                | 0.0177               | 0.0236               | 0.0295               |
| L1 (1.)(11.) | -                   | 1.00                | -                   | -                    | 0.0394               | -                    |
| N (13.)      | 100                 | 100                 | 100                 | 100                  | 100                  | 100                  |
| Θ            | 0°                  | 3.5°                | 7°                  | 0°                   | 3.5°                 | 7°                   |
| Θ1           | 0°                  | -                   | -                   | 0°                   | -                    | -                    |
| Θ2           | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| Θ3           | 10°                 | 12°                 | 14°                 | 10°                  | 12°                  | 14°                  |
| R1           | 0.08                | -                   | -                   | 0.0031               | -                    | -                    |
| R2           | 0.08                | -                   | 0.20                | 0.0031               | -                    | 0.0079               |
| S            | 0.20                | -                   | -                   | 0.0079               | -                    | -                    |
| aaa (1.)     | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| bbb (1.)     | 0.20                | 0.20                | 0.20                | 0.0079               | 0.0079               | 0.0079               |
| ccc (1.)     | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |
| ddd (1.)     | 0.08                | 0.08                | 0.08                | 0.0031               | 0.0031               | 0.0031               |

![Image](DS_stm32c562ke_artifacts/image_000181_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Notes

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.
2. The top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at seating datum plane C.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is "0.25 mm" per side. D1 and E1 are maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
7. All dimensions are in millimeters.
8. No intrusion is allowed inwards the leads.
9. Dimension "b" does not include a dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum "b" dimension by more than 0.08 mm. Dambar cannot be located on the lower radius or the foot. The minimum space between the protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.
10. The exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. "N" is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to 4 decimal digits.
15. Drawing is not to scale.
1. Dimensions are expressed in millimeters.

Figure 49. LQFP100 - Footprint example

![Image](DS_stm32c562ke_artifacts/image_000182_889ce175e7b18d16128d304afe76294582d38812657fc6247867273b5f9c0c60.png)

![Image](DS_stm32c562ke_artifacts/image_000183_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 6.9 Package thermal characteristics

The maximum chip-junction temperature, TJ max, in degrees Celsius, can be calculated using the following equation: TJ max = TA max + PD max × ΘJA

## Where:

- TA max is the maximum ambient temperature in °C.
- ΘJA is the package junction-to-ambient thermal resistance in °C/W.
- PD max is the sum of PINT max and PI/O max:
- PINT max is the product of IDD and VDD, expressed in Watts. This is the maximum chip internal power.

<!-- formula-not-decoded -->

PI/O max represents the maximum power dissipation on output pins:

<!-- formula-not-decoded -->

taking into account the actual VOL/IOL and VOH/IOH of the I/Os at low and high level in the application.

Table 81. Package thermal characteristics

|    |                    | Parameter   |   Value - Junction-ambient ΘJA |   Value - Junction-board ΘJB |   Value - Junction-case ΘJC | Unit   |
|----|--------------------|-------------|--------------------------------|------------------------------|-----------------------------|--------|
| Θ  | Thermal Resistance | LQFP100     |                           39.2 |                         25.1 |                        11.4 |        |
| Θ  | Thermal Resistance | LQFP80      |                           42.8 |                         27.1 |                        13.1 |        |
| Θ  | Thermal Resistance | LQFP64      |                           44.3 |                         26.6 |                        13.5 |        |
| Θ  | Thermal Resistance | LQFP48      |                           51.4 |                         28.7 |                        16.1 | °C/W   |
| Θ  | Thermal Resistance | LQFP32      |                           51.4 |                         28.7 |                        16.1 | °C/W   |
| Θ  | Thermal Resistance | UFQFPN48    |                           29.9 |                         14.2 |                          12 | °C/W   |
| Θ  | Thermal Resistance | UFQFPN32    |                           40.4 |                         22.3 |                        20.5 | °C/W   |

## 6.9.1 Reference documents

- JESD51-2 Integrated Circuits Thermal Test Method Environment Conditions - Natural Convection (Still Air) available on www.jedec.org.
- For information on thermal management, refer to application note "Guidelines for thermal management on STM32 applications" (AN5036) available on www.st.com.

![Image](DS_stm32c562ke_artifacts/image_000184_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 7 Ordering information

Note:

![Image](DS_stm32c562ke_artifacts/image_000185_4848ea898f57c1a8afc4ae3d910b80fb3a85cf96dda0b0e2172059ba3c3f0334.png)

TR = Tape and reel

xxx = Programmed parts

For a list of available options (such as speed and package) or for further information on any aspect of this device, contact your nearest ST sales office.

![Image](DS_stm32c562ke_artifacts/image_000186_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Important security notice

The STMicroelectronics group of companies (ST) places a high value on product security, which is why the ST product(s) identified in this documentation may be certified by various security certification bodies and/or may implement our own security measures as set forth herein. However, no level of security certification and/or built-in security measures can guarantee that ST products are resistant to all forms of attacks. As such, it is the responsibility of each of ST's customers to determine if the level of security provided in an ST product meets the customer needs both in relation to the ST product alone, as well as when combined with other components and/or software for the customer end product or application. In particular, take note that:

- ST products may have been certified by one or more security certification bodies, such as Platform Security Architecture (www.psacertified.org) and/or Security Evaluation standard for IoT Platforms (www.trustcb.com). For details concerning whether the ST product(s) referenced herein have received security certification along with the level and current status of such certification, either visit the relevant certification standards website or go to the relevant product page on www.st.com for the most up to date information. As the status and/or level of security certification for an ST product can change from time to time, customers should re-check security certification status/level as needed. If an ST product is not shown to be certified under a particular security standard, customers should not assume it is certified.
- Certification bodies have the right to evaluate, grant and revoke security certification in relation to ST products. These certification bodies are therefore independently responsible for granting or revoking security certification for an ST product, and ST does not take any responsibility for mistakes, evaluations, assessments, testing, or other activity carried out by the certification body with respect to any ST product.
- Industry-based cryptographic algorithms (such as AES, DES, or MD5) and other open standard technologies which may be used in conjunction with an ST product are based on standards which were not developed by ST. ST does not take responsibility for any flaws in such cryptographic algorithms or open technologies or for any methods which have been or may be developed to bypass, decrypt or crack such algorithms or technologies.
- While robust security testing may be done, no level of certification can absolutely guarantee protections against all attacks, including, for example, against advanced attacks which have not been tested for, against new or unidentified forms of attack, or against any form of attack when using an ST product outside of its specification or intended use, or in conjunction with other components or software which are used by customer to create their end product or application. ST is not responsible for resistance against such attacks. As such, regardless of the incorporated security features and/or any information or support that may be provided by ST, each customer is solely responsible for determining if the level of attacks tested for meets their needs, both in relation to the ST product alone and when incorporated into a customer end product or application.
- All security features of ST products (inclusive of any hardware, software, documentation, and the like), including but not limited to any enhanced security features added by ST, are provided on an "AS IS" BASIS. AS SUCH, TO THE EXTENT PERMITTED BY APPLICABLE LAW, ST DISCLAIMS ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE, unless the applicable written and signed contract terms specifically provide otherwise.

![Image](DS_stm32c562ke_artifacts/image_000187_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Revision history

Table 82. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 18-Feb-2026 |          1 | Initial release.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 19-Jun-2026 |          2 | Updated: · Table 1. Device features and peripheral counts · Figure 1. STM32C562xx block diagram · Figure 8. LQFP64 alternative pinout · Table 24. Typical and maximum current consumption in Run mode · Table 45. ESD absolute maximum ratings · Table 49. Output voltage characteristics (all I/Os except PC14 and PC15) · Table 50. Output voltage characteristics for PC14 and PC15 · Table 66. USART (SPI mode) characteristics · Section 7: Ordering information Added: · Figure 8. LQFP64 alternative pinout · Table 56. Temperature sensor characteristics |

![Image](DS_stm32c562ke_artifacts/image_000188_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## Contents

| 1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | 1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | 1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . .3                                                    |
|------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| 2 Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | 2 Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | 2 Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | . . . . . . . . .4                                      |
| 3 Functional overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | 3 Functional overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | 3 Functional overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . . . . . . . . . . . . . . . . . . . . . .7          |
| 3.1                                                                                                                                                        | Arm ® Cortex ® -M33 with FPU. . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . .                                                                                                                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . . 7 |
| 3.2                                                                                                                                                        | Instruction cache (ICACHE). . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . .                                                                                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 |
| 3.3                                                                                                                                                        | Memory protection unit . . . . . . . . .                                                                                                                   | . . . . . . . . . . . . . . . . . . . . . .                                                                                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 |
| 3.4                                                                                                                                                        | Memories . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                     | Memories . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                     | . . . . . . . . . . . . . . . . . . . . . . 9           |
|                                                                                                                                                            | 3.4.1                                                                                                                                                      | Embedded flash memory . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . 9 |
|                                                                                                                                                            | 3.4.2                                                                                                                                                      | Embedded SRAMs . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . 9 |
| 3.5                                                                                                                                                        | Boot modes . . . . . .                                                                                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . 9 |
| 3.6                                                                                                                                                        | Power supply management . . . .                                                                                                                            | . . . . . . . . . . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . . . . . . . . . . . . . . . . . . . 10  |
|                                                                                                                                                            | 3.6.1                                                                                                                                                      | Power supply schemes . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . . 10  |
|                                                                                                                                                            | 3.6.2                                                                                                                                                      | Power supply supervisor . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . . . . . . . . . . . . . . . . . . . . . . . . . 11  |
|                                                                                                                                                            | 3.6.3                                                                                                                                                      | Low-power modes. . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . . 11  |
|                                                                                                                                                            | 3.6.4                                                                                                                                                      | Reset mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . 12  |
| 3.7                                                                                                                                                        | Peripheral                                                                                                                                                 | interconnect matrix. . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . . . . . . . . . . . . . . . . . . 12  |
| 3.8                                                                                                                                                        | Reset and clock controller (RCC) . . . . . . . . . . .                                                                                                     | . . . . . . . . . . .                                                                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . 13  |
| 3.9                                                                                                                                                        | Clock                                                                                                                                                      | recovery system (CRS) . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . . . . . . . . . . . . . . . . . . . . . . . . . 13  |
| 3.10                                                                                                                                                       | General-purpose inputs/outputs (GPIOs). . . . . . .                                                                                                        | . . . . . . . . .                                                                                                                                          | . . . . . . . . . . . . . . . . . . . . . . . . . . 13  |
| 3.11                                                                                                                                                       | Multi-AHB bus matrix .                                                                                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                              | . . . . . . . . . . . . . . . . . . . . . . . . . .13   |
| 3.12                                                                                                                                                       | Low-power direct memory access controller (LPDMA). . . . . .                                                                                               | Low-power direct memory access controller (LPDMA). . . . . .                                                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . 14    |
| 3.13                                                                                                                                                       | Interrupts and events . .                                                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . 15  |
|                                                                                                                                                            | 3.13.1 Nested vectored interrupt controller (NVIC). . . . .                                                                                                | . . . . .                                                                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . 15  |
|                                                                                                                                                            | 3.13.2                                                                                                                                                     | Extended interrupt and event controller (EXTI) . . . . . . .                                                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . 15  |
| 3.14                                                                                                                                                       | Cyclic                                                                                                                                                     | redundancy check calculation unit (CRC). . . . . . . . . .                                                                                                 | . . . . . . . . . . . . . . . . . . . . . . . . . . 16  |
| 3.15                                                                                                                                                       | Analog-to-digital converter (ADC) .                                                                                                                        | . . . . . . . . . . . . . . . . . . . . .                                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . 16  |
|                                                                                                                                                            | Analog temperature sensor . . . .                                                                                                                          | . . . . . . . . . . . . . . . . . .                                                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . 18  |
|                                                                                                                                                            | 3.15.1 3.15.2                                                                                                                                              | Internal voltage reference (VREFINT) . . . . . . . . . . . . . . .                                                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . 18  |
| 3.16                                                                                                                                                       | Digital                                                                                                                                                    | to analog converter (DAC) . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . 18  |
| 3.17                                                                                                                                                       | Low-power comparator (COMP) . .                                                                                                                            | . . . . . . . . . . . . . . . . . . . . .                                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . 19  |
| 3.18                                                                                                                                                       | True random number generator (RNG) . . . . . .                                                                                                             | . . . . . . . . . . .                                                                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . 19  |
| 3.19                                                                                                                                                       | AES hardware accelerator (AES) . . . . .                                                                                                                   | . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . . . . . . . . . . . . . . . . . . 20  |
| 3.20                                                                                                                                                       | HASH processor (HASH) . . . . . . .                                                                                                                        | . . . . . . . . . . . . . . . . . . . . . .                                                                                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . 21  |
| 3.21                                                                                                                                                       | Timers and watchdogs . . . .                                                                                                                               | . . . . . . . . . . . .                                                                                                                                    | . . . . . . . . . . . . . . . . . . . . . . . . . . 22  |
| . . . . . . . . . . . . . . . 3.21.1 Advanced-control timers (TIM1/TIM8) . .                                                                               | . . . . . . . . . . . . . . . 3.21.1 Advanced-control timers (TIM1/TIM8) . .                                                                               | . . . . . . . . . . . .                                                                                                                                    | . . . . . . . . . . . . . . . . . . . . . . . . . . 22  |

![Image](DS_stm32c562ke_artifacts/image_000189_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## STM32C562xx

|                                                                                                       | 3.21.2                                                                                                                                                                            | General-purpose timers (TIM2/TIM5/TIM12/TIM15/TIM16/TIM17) . . . . . .                                                                                                            | . . . . . . . . . . . . 23                           |
|-------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
|                                                                                                       | 3.21.3                                                                                                                                                                            | Basic timers (TIM6/TIM7) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . . . 23                           |
|                                                                                                       | 3.21.4                                                                                                                                                                            | Low-power timers (LPTIM1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . . . 23                           |
|                                                                                                       | 3.21.5                                                                                                                                                                            | Independent watchdog (IWDG). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . . . . . . . . . . . . 24                           |
|                                                                                                       | 3.21.6                                                                                                                                                                            | Window watchdog (WWDG) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . . . . . . . . . . . . 24                           |
|                                                                                                       | 3.21.7                                                                                                                                                                            | SysTick timer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                         | . . . . . . . . . . . . 25                           |
| 3.22                                                                                                  | Real-time clock (RTC), tamper and backup registers . . . . . . .                                                                                                                  | . . . . . . . . . . . . .                                                                                                                                                         | . . . . . . . . . . . . 25                           |
|                                                                                                       | 3.22.1                                                                                                                                                                            | Real-time clock (RTC). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                              | . . . . . . . . . . . . 25                           |
|                                                                                                       | 3.22.2                                                                                                                                                                            | Tamper and backup registers (TAMP) . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . . . 25                           |
| 3.23                                                                                                  | Inter-integrated circuit interface (I2C) . .                                                                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                     | . . . . . . . . . . . . 26                           |
| 3.24                                                                                                  | Improved inter-integrated circuit interface (I3C) . . . . . . . . .                                                                                                               | . . . . . . . . . . . . . . .                                                                                                                                                     | . . . . . . . . . . . . 27                           |
| 3.25                                                                                                  | Universal synchronous/asynchronous receiver transmitter (USART/UART) and low- power universal asynchronous receiver transmitter (LPUART). . . . . . . . . . . . . . . . . . . . . | Universal synchronous/asynchronous receiver transmitter (USART/UART) and low- power universal asynchronous receiver transmitter (LPUART). . . . . . . . . . . . . . . . . . . . . | . . . 30                                             |
|                                                                                                       | 3.25.1                                                                                                                                                                            | Universal synchronous/asynchronous receiver transmitter (USART/UART)                                                                                                              | . . . . . . . . . . . 30                             |
|                                                                                                       | 3.25.2                                                                                                                                                                            | Low-power universal asynchronous receiver transmitter (LPUART) . . . . .                                                                                                          | . . . . . . . . . . . . 31                           |
| 3.26                                                                                                  | Serial peripheral interface (SPI)/Inter-integrated sound interfaces (I2S) . . . . . . . .                                                                                         | Serial peripheral interface (SPI)/Inter-integrated sound interfaces (I2S) . . . . . . . .                                                                                         | . . . . . . . . 32                                   |
| 3.27                                                                                                  | Controller area network (FDCAN) . . . . . . . .                                                                                                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . . . . 34                           |
| 3.28                                                                                                  | Universal serial bus full-speed host/device interface (USB) . . . . . . . . . . .                                                                                                 | . . .                                                                                                                                                                             | . . . . . . . . . . . . 34                           |
| 3.29                                                                                                  | Development support . . . . . . . . . . .                                                                                                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                             | . . . . . . . . . . . . 35                           |
|                                                                                                       | 3.29.1                                                                                                                                                                            | Serial-wire/JTAG debug port (SWJ-DP) . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . . . . . . . . . . . 35                           |
| 4                                                                                                     | 3.29.2 Embedded Trace Macrocell ™ . . . . . . . . . . . . . . .                                                                                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                     | . . . . . . . . . . . . 35 . . . . . . . . . . . .36 |
| 4.1                                                                                                   | Pinouts/ballouts, pin description, and alternate functions .                                                                                                                      | Pinouts/ballouts, pin description, and alternate functions .                                                                                                                      | .                                                    |
|                                                                                                       | Pinout/ballout schematics . . . . . . . . . . . . . . . . . . .                                                                                                                   | . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                     | . . . . . . . . . . . 36                             |
| 4.2                                                                                                   | Pin description. . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . .41                            |
| 4.3                                                                                                   | Alternate functions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . . . . . .                                                                                                                                                       | . . . . . . . . . . . .51                            |
| 5 Electrical characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 5 Electrical characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . .                                                                                                                                                                 | . . . . . . . . . . . .54                            |
| 5.1                                                                                                   | Parameter conditions . . .                                                                                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | . . . . . . . . . . . . 54                           |
|                                                                                                       | 5.1.1                                                                                                                                                                             | Minimum and maximum values. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . . . . 54                           |
|                                                                                                       | 5.1.2                                                                                                                                                                             | Typical values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                        | . . . . . . . . . . . . 54                           |
|                                                                                                       | 5.1.3                                                                                                                                                                             | Typical curves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                        | . . . . . . . . . . . . 54                           |
|                                                                                                       | 5.1.4                                                                                                                                                                             | Loading capacitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | . . . . . . . . . . . . 54                           |
|                                                                                                       | 5.1.5                                                                                                                                                                             | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                         | . . . . . . . . . . . . 54                           |
|                                                                                                       | 5.1.6                                                                                                                                                                             | Power supply scheme. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . . . 55                           |
| 5.2                                                                                                   | Absolute maximum ratings. . . . . . . . . .                                                                                                                                       | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                   | . . . . . . . . . . . . 56                           |
| 5.3                                                                                                   | Operating conditions. . . . . .                                                                                                                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | . . . . . . . . . . . . 57                           |
|                                                                                                       | 5.3.1                                                                                                                                                                             | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . . . . . . . . . . . 57                           |
|                                                                                                       | 5.3.2                                                                                                                                                                             | Operating conditions at power-up/power-down . . . . . . . . . . . . . . . . . . . . .                                                                                             | . . . . . . . . . . . . 58                           |

![Image](DS_stm32c562ke_artifacts/image_000190_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## STM32C562xx

Contents

|                                                                                              | 5.3.3 Embedded reset and power control block characteristics                                 | . . . . . . . . . . . . .                                                                           | . . . . . . . . . . . . 58   |
|----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|------------------------------|
|                                                                                              | 5.3.4                                                                                        | Inrush current and inrush electric charge characteristics. . . . . . . . . . . . . .                | . . . . . . . . . . . . 58   |
|                                                                                              | 5.3.5                                                                                        | Embedded voltage reference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . 59   |
|                                                                                              | 5.3.6                                                                                        | Supply current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . 59   |
|                                                                                              | 5.3.7                                                                                        | Wake-up time from low-power modes and voltage scaling transition times                              | . . . . . . . . . . . . 64   |
|                                                                                              | 5.3.8                                                                                        | External clock timing characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . 65   |
|                                                                                              | 5.3.9                                                                                        | Internal clock timing characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . 69   |
|                                                                                              | 5.3.10                                                                                       | Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . 73   |
|                                                                                              | 5.3.11 . . . . . . .                                                                         | EMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . . . . . . . . . . . . 74   |
|                                                                                              | 5.3.12                                                                                       | Electrical sensitivity characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . 75   |
|                                                                                              | 5.3.13                                                                                       | I/O current injection characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . 76   |
|                                                                                              | 5.3.14 . . . .                                                                               | I/O port characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . 77   |
|                                                                                              | 5.3.15 . .                                                                                   | NRST pin characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . 81   |
|                                                                                              | 5.3.16                                                                                       | Extended interrupt and event controller input (EXTI) characteristics . . . . .                      | . . . . . . . . . . . . 82   |
|                                                                                              | 5.3.17                                                                                       | 12-bit analog-to-digital converter ADC characteristics. . . . . . . . . . . . . . . .               | . . . . . . . . . . . . 82   |
|                                                                                              | 5.3.18                                                                                       | Temperature sensor characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . 87   |
|                                                                                              | 5.3.19                                                                                       | Digital-to-analog converter characteristics (DAC) . . . . . . . . . . . . . . . . . . .             | . . . . . . . . . . . . 87   |
|                                                                                              | 5.3.20                                                                                       | Comparator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . 90   |
|                                                                                              | 5.3.21 . . . . . . .                                                                         | Timer characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . 91   |
|                                                                                              | 5.3.22                                                                                       | I3C interface characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . 92   |
|                                                                                              | 5.3.23 .                                                                                     | I²C interface characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . 93   |
|                                                                                              | 5.3.24 . . . .                                                                               | USART characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . 93   |
|                                                                                              | 5.3.25 . . . . . . . .                                                                       | SPI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . . . . . . . . . . . . 95   |
|                                                                                              | 5.3.26 .                                                                                     | I2S interface characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . 97   |
|                                                                                              | 5.3.27 . . . .                                                                               | USB_FS characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . 98   |
|                                                                                              | 5.3.28                                                                                       | JTAG/SWD interface characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . 98   |
| Package information. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Package information. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . .                                                                           | . . . . . . . . . . 101      |
| 6.1                                                                                          | Device marking . . . . . . . . . . . . . . . . . . . . . . .                                 | . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                             | . . . . . . . . . . .101     |
| 6.2                                                                                          | LQFP32 package information (5V) . . . . . . .                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                             | . . . . . . . . . . .102     |
| 6.3                                                                                          | UFQFPN32 package information (A0B8) . . . . . . . . . . . . . . . . .                        | . . . . . . . . . . . . .                                                                           | . . . . . . . . . . .105     |
| 6.4                                                                                          | LQFP48 package information (5B) . . . .                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . .108     |
| 6.5                                                                                          | UFQFPN48 package information (A0B9) . . . .                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . .                                                 | . . . . . . . . . . . 111    |
| 6.6                                                                                          | LQFP64 package information (5W). . . . . . . . . . . . . . . . . . . . .                     | . . . . . . . . . . . . . .                                                                         | . . . . . . . . . . . 113    |
| 6.7                                                                                          | LQFP80 package information (9X) . . . . .                                                    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                         | . . . . . . . . . . . 116    |
| 6.8                                                                                          | LQFP100 package information (1L) . . . .                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                         | . . . . . . . . . . . 119    |
| 6.9                                                                                          | Package thermal characteristics . . .                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                 | . . . . . . . . . . .122     |
| 6.9.1 Reference documents                                                                    | . . . . . .                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                 | . . . . . . . . . . . 122    |

![Image](DS_stm32c562ke_artifacts/image_000191_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

| 7 Ordering information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   |   123 |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|
| Important security notice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              |   124 |
| Revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     |   125 |
| List of tables . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |   130 |
| List of figures. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |   132 |

![Image](DS_stm32c562ke_artifacts/image_000192_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## List of tables

| Table 1.            | Device features and peripheral counts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . . . . 4                           |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| Table 2.            | LPDMA1 channels implementation and usage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                      | . . . . . . . . . . . . 14                            |
| Table 3.            | LPDMA2 channels implementation and usage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                      | . . . . . . . . . . . . 15                            |
| Table 4.            | LPDMA1 and LPDMA2 autonomous mode and wake-up in low-power modes . . . . . . . . . . . . .                                                                                                                                          | . . . . . . . . . . . . 15                            |
| Table 5.            | ADC features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | . . . . . . . . . . . . 18                            |
| Table 6.            | AES features. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                     | . . . . . . . . . . . . 21                            |
| Table 7.            | Timer feature comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                          | . . . . . . . . . . . . 22                            |
| Table 8.            | I2C implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                        | . . . . . . . . . . . . 27                            |
| Table 9.            | I3C peripheral controller/target features versus MIPI ® v1.1 . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                    | . . . . . . . . . . . . 29                            |
| Table 10.           | USART, UART, and LPUART features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                    | . . . . . . . . . . . . 30                            |
| Table 11.           | SPI features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                    | . . . . . . . . . . . . 32                            |
| Table 12.           | Legend/abbreviations used in the pinout table . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . . 41                            |
| Table 13.           | STM32C562xx pin/ball definition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                             | . . . . . . . . . . . . 42                            |
| Table 14.           | Alternate functions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                     | . . . . . . . . . . . . 51                            |
| Table 15.           | Voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . 56                            |
| Table 16.           | Current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . 56                            |
| Table 17.           | Thermal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                        | . . . . . . . . . . . . 57                            |
| Table 18.           | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . . . 57                            |
| Table 19.           | Operating conditions at power-up/power-down. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                    | . . . . . . . . . . . . 58                            |
| Table 20.           | Embedded reset and power control block characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                       | . . . . . . . . . . . . 58                            |
| Table 21.           | Embedded internal voltage reference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . . . 58                            |
| Table 22.           | Embedded internal voltage reference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . . . 59                            |
| Table 23.           | Internal reference voltage calibration values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . . . 59                            |
| Table 24.           | Typical and maximum current consumption in Run mode . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . . . . 60                            |
| Table 25.           | Typical current consumption in Run mode with CoreMark running from flash memory and SRAM.                                                                                                                                           | . . . . . . . . . . . 60                              |
| Table 26.           | Typical and maximum current consumption in Sleep mode . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . . . . 60                            |
| Table 27.           | Typical and maximum current consumption in Stop mode . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . . . . 61                            |
| Table 28.           | Typical and maximum HSIKERON current consumption in Stop mode . . . . . . . . . . . . . . . . . .                                                                                                                                   | . . . . . . . . . . . . 61                            |
| Table 29.           | Typical and maximum current consumption in Standby mode . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                             | . . . . . . . . . . . . 61                            |
| Table 30.           | Peripheral current consumption measured in Sleep mode . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                         | . . . . . . . . . . . . 62                            |
| Table 31.           | Wake-up time from low-power modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . . 64                            |
| Table 32.           | Wake-up time using USART/LPUART. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                    | . . . . . . . . . . . . 64                            |
| Table 33.           | High-speed external user clock characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . . 65                            |
| Table 34.           | Low-speed external user clock characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . . 66                            |
| Table 35.           | 4-50 MHz HSE oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . . . 67                            |
| Table 36.           | LSE oscillator characteristics (fLSE = 32.768 kHz). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . . 68                            |
| Table 37.           | HSI144 oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                           | . . . . . . . . . . . . 69                            |
| Table 38.           | PSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                        | . . . . . . . . . . . . 71                            |
| Table 39.           | LSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                        | . . . . . . . . . . . . 73                            |
| Table 40.           | Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . . . 73                            |
| Table 41.           | Flash memory programming . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . . . . . 73                            |
| Table 42.           | Flash memory user and EDATA endurance and data retention. . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                             | . . . . . . . . . . . . 73                            |
| Table 43.           | EMS characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . 74                            |
| Table 44.           | EMI characteristics for fHSE = 16 MHz and fHCLK = 144 MHz . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                         | . . . . . . . . . . . . 75                            |
| Table 45.           | ESD absolute maximum ratings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . . . . . 75                            |
| Table 46.           | Electrical sensitivities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                    | . . . . . . . . . . . . 76                            |
| Table 47.           | I/O current injection susceptibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                        | . . . . . . . . . . . . 76                            |
| Table 48.           | I/O static characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | . . . . . . . . . . . . 77                            |
| Table 49.           | Output voltage characteristics (all I/Os except PC14 and PC15). . . . . . . . . . . . . . . . . . . . . . .                                                                                                                         | . . . . . . . . . . . . 79                            |
| Table 50. Table 51. | Output voltage characteristics for PC14 and PC15 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . Output AC characteristics (all I/Os except PC13) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . 79 . . . . . . . . . . . . 80 |
| Table 52.           | NRST pin characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                         | . . . . . . . . . . . . 81                            |

![Image](DS_stm32c562ke_artifacts/image_000193_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## STM32C562xx

## List of tables

| Table 53.   | EXTI input characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82   |
|-------------|---------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| Table 54.   | 12-bit ADC characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82   |
| Table 55.   | 12-bit ADC accuracy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 83   |
| Table 56.   | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87   |
| Table 57.   | Temperature sensor calibration values . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87   |
| Table 58.   | DAC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87   |
| Table 59.   | DAC accuracy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90   |
| Table 60.   | COMP characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90   |
| Table 61.   | TIMx characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 91   |
| Table 62.   | IWDG min/max timeout period at 32 kHz (LSI) . . . . . . . . . . . . . . . . .               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 92   |
| Table 63.   | WWDG min/max timeout value at 144 MHz (PCLK) . . . . . . . . . . . . .                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 92   |
| Table 64.   | Open drain timing measurements. . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 92   |
| Table 65.   | I²C analog filter characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93   |
| Table 66.   | USART (SPI mode) characteristics. . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93   |
| Table 67.   | SPI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 95   |
| Table 68.   | I2S characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 98   |
| Table 69.   | USB_FS characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 98   |
| Table 70.   | JTAG characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 99   |
| Table 71.   | SWD characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 99   |
| Table 72.   | LQFP32 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 103    |
| Table 73.   | UFQFPN32 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106    |
| Table 74.   | Tolerance of form and position . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106    |
| Table 75.   | Tolerance of form and position symbol definition . . . . . . . . . . . . . . .              | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107    |
| Table 76.   | LQFP48 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109    |
| Table 77.   | UFQFPN48 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .112   |
| Table 78.   | LQFP64 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .114   |
| Table 79.   | LQFP80 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .117   |
| Table 80.   | LQFP100 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120    |
| Table 81.   | Package thermal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 122    |
| Table 82.   | Document revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125    |

![Image](DS_stm32c562ke_artifacts/image_000194_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## List of figures

| Figure 1.             | STM32C562xx block diagram. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                    | . . . . . . . . . . . 6   |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| Figure 2.             | STM32C562xx power supply overview. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                      | . . . . . . . . . 11      |
| Figure 3.             | LQFP32 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . . 36    |
| Figure 4.             | UFQFPN32 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . . . . . . . 36    |
| Figure 5.             | LQFP48 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . . 37    |
| Figure 6.             | UFQFPN48 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . . . . . . . 37    |
| Figure 7.             | LQFP64 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . . 38    |
| Figure 8.             | LQFP64 alternative pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . . . . . . . 38    |
| Figure 9.             | LQFP80 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . . 39    |
| Figure 10.            | LQFP100 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                            | . . . . . . . . . . 40    |
| Figure 11.            | Pin loading conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                            | . . . . . . . . . . 54    |
| Figure 12.            | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                         | . . . . . . . . . . 54    |
| Figure 13.            | STM32C562xx power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                       | . . . . . . . . . 55      |
| Figure 14.            | AC timing diagram for high-speed external clock source (digital mode) . . . . . . . . . . . . . . . . . . .                                                                                                                                               | . . . . . . . . . 65      |
| Figure 15.            | AC timing diagram for high-speed external clock source (analog mode) . . . . . . . . . . . . . . . . . . .                                                                                                                                                | . . . . . . . . . 65      |
| Figure 16.            | Low-speed external clock source AC timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                         | . . . . . . . . . 66      |
| Figure 17.            | Typical application with a 8 MHz crystal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                | . . . . . . . . . 67      |
| Figure 18.            | Typical application with a 32.768 kHz crystal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                   | . . . . . . . . . 68      |
| Figure 19.            | HSI frequency versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                  | . . . . . . . . . 70      |
| Figure 20.            | I/O input characteristics (all I/Os) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . . . . . 78    |
| Figure 21.            | Output AC characteristics definition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . . . . . . 81      |
| Figure 22.            | Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                     | . . . . . . . . . 81      |
| Figure 23.            | Minimum sampling time versus RAIN for 12 bits resolution . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                          | . . . . . . . . . 84      |
| Figure 24.            | Minimum sampling time versus RAIN for 10 bits resolution . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                          | . . . . . . . . . 84      |
| Figure 25. Figure 26. | Minimum sampling time versus RAIN for 8 bits resolution. . . . . . . . . . . . . . . . . . . . . . . . . . . . . Minimum sampling time versus RAIN for 6 bits resolution. . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . 85 . 85 |
| Figure 27.            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                                               | . . . . . . . . . . 86    |
|                       | ADC accuracy characteristics . . . . . . . . .                                                                                                                                                                                                            |                           |
| Figure 28.            | Typical connection diagram when using the ADC with FT/TT pins featuring analog switch function                                                                                                                                                            | . . . . . . . . . 86      |
| Figure 29.            | 12-bit buffered/non-buffered DAC . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                | . . . . . . . . . 89      |
| Figure 30.            | USART timing diagram in SPI master mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                       | . . . . . . . . . 94      |
| Figure 31.            | USART timing diagram in SPI slave mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                      | . . . . . . . . . 94      |
| Figure 32.            | SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                        | . . . . . . . . . 96      |
| Figure 33.            | SPI timing diagram - slave mode and CPHA = 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                        | . . . . . . . . . 96      |
| Figure 34.            | SPI timing diagram - master mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                  | . . . . . . . . . 97      |
| Figure 35.            | JTAG timing diagram. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . . . . . 99    |
| Figure 36.            | SWD timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . . . . 100     |
| Figure 37.            | LQFP32- Outline. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                            | . . . . . . . . . 102     |
| Figure 38.            | LQFP32 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . . . . 104     |
| Figure 39.            | UFQFPN32 - Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                  | . . . . . . . . . 105     |
| Figure 40.            | UFQFPN32 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                    | . . . . . . . . . 107     |
| Figure 41.            | LQFP48- Outline (15.) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . 108     |
| Figure 42.            | LQFP48 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                  | . . . . . . . . . .110    |
| Figure 43.            | UFQFPN48 - Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . . . . .111    |
| Figure 44. Figure 45. | UFQFPN48 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . LQFP64 - Outline (15.) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . .112 .113 |
| Figure 46.            | LQFP80 - Outline (15.) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . .116    |
| Figure 47.            | LQFP80 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                  | . . . . . . . . . .118    |
| Figure 48.            | LQFP100 - Outline (15.) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | . . . . . . . . . .119    |
| Figure 49.            | LQFP100 - Footprint example. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                  | . . . . . . . . . 121     |

![Image](DS_stm32c562ke_artifacts/image_000195_21bca5e68c3f83859d47d38215a1739ffcacd85880e0e41ac1453c48b601f4f7.png)

## IMPORTANT NOTICE - READ CAREFULLY

STMicroelectronics NV and its subsidiaries ("ST") reserve the right to make changes, corrections, enhancements, modifications, and improvements to ST products and/or to this document at any time without notice.

In the event of any conflict between the provisions of this document and the provisions of any contractual arrangement in force between the purchasers and ST, the provisions of such contractual arrangement shall prevail.

The purchasers should obtain the latest relevant information on ST products before placing orders. ST products are sold pursuant to ST's terms and conditions of sale in place at the time of order acknowledgment.

The purchasers are solely responsible for the choice, selection, and use of ST products and ST assumes no liability for application assistance or the design of the purchasers' products.

No license, express or implied, to any intellectual property right is granted by ST herein.

Resale of ST products with provisions different from the information set forth herein shall void any warranty granted by ST for such product.

If the purchasers identify an ST product that meets their functional and performance requirements but that is not designated for the purchasers' market segment, the purchasers shall contact ST for more information.

ST and the ST logo are trademarks of ST. For additional information about ST trademarks, refer to www.st.com/trademarks. All other product or service names are the property of their respective owners.

Information in this document supersedes and replaces information previously supplied in any prior versions of this document.

© 2026 STMicroelectronics - All rights reserved
---

## Source notes
- Source: `ST/DS_stm32c562ke.pdf`
- Main text: Docling standard pipeline (layout, tables); figures in `DS_stm32c562ke_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
DS14927 - Rev 2 - June 2026
~~~~

### Supplement page 2

~~~~text
DS14927 - Rev 2 page 2/133
~~~~

### Supplement page 3

~~~~text
DS14927 - Rev 2 page 3/133
~~~~

### Supplement page 4

~~~~text
DS14927 - Rev 2 page 4/133
~~~~

### Supplement page 5

~~~~text
DS14927 - Rev 2 page 5/133
~~~~

### Supplement page 6

~~~~text
DT76077V2
EXT IT. WKP
19xIN
smcard
VDD, VSS, NRSTReset
FCLK
@VRTC
XTAL 32k
TAMPTAMP_IN[1:3]
VRTC power
DAC1ITF DAC1_OUT1
AHB3 144 MHz
ADC1ITF
smcard
irDAUSART3
smcard
irDAUSART2
 interface WKUPx (x=1 to 7)
XTAL OSC
INPx, INMx, OUTx
DS14927 - Rev 2 page 6/133
~~~~

### Supplement page 7

~~~~text
DS14927 - Rev 2 page 7/133
~~~~

### Supplement page 8

~~~~text
DS14927 - Rev 2 page 8/133
~~~~

### Supplement page 9

~~~~text
DS14927 - Rev 2 page 9/133
~~~~

### Supplement page 10

~~~~text
DS14927 - Rev 2 page 10/133
~~~~

### Supplement page 11

~~~~text
DT74255V2
RTC domain (VRTC)
DS14927 - Rev 2 page 11/133
~~~~

### Supplement page 12

~~~~text
DS14927 - Rev 2 page 12/133
~~~~

### Supplement page 13

~~~~text
DS14927 - Rev 2 page 13/133
~~~~

### Supplement page 14

~~~~text
DS14927 - Rev 2 page 14/133
~~~~

### Supplement page 15

~~~~text
Featuresdma_fifo_size[
DS14927 - Rev 2 page 15/133
~~~~

### Supplement page 16

~~~~text
DS14927 - Rev 2 page 16/133
~~~~

### Supplement page 17

~~~~text
DS14927 - Rev 2 page 17/133
~~~~

### Supplement page 18

~~~~text
DS14927 - Rev 2 page 18/133
~~~~

### Supplement page 19

~~~~text
DS14927 - Rev 2 page 19/133
~~~~

### Supplement page 20

~~~~text
DS14927 - Rev 2 page 20/133
~~~~

### Supplement page 21

~~~~text
DS14927 - Rev 2 page 21/133
~~~~

### Supplement page 22

~~~~text
DS14927 - Rev 2 page 22/133
~~~~

### Supplement page 23

~~~~text
DS14927 - Rev 2 page 23/133
~~~~

### Supplement page 24

~~~~text
DS14927 - Rev 2 page 24/133
~~~~

### Supplement page 25

~~~~text
DS14927 - Rev 2 page 25/133
~~~~

### Supplement page 26

~~~~text
DS14927 - Rev 2 page 26/133
~~~~

### Supplement page 27

~~~~text
DS14927 - Rev 2 page 27/133
~~~~

### Supplement page 28

~~~~text
DS14927 - Rev 2 page 28/133
~~~~

### Supplement page 29

~~~~text
DS14927 - Rev 2 page 29/133
~~~~

### Supplement page 30

~~~~text
DS14927 - Rev 2 page 30/133
~~~~

### Supplement page 31

~~~~text
DS14927 - Rev 2 page 31/133
~~~~

### Supplement page 32

~~~~text
DS14927 - Rev 2 page 32/133
~~~~

### Supplement page 33

~~~~text
DS14927 - Rev 2 page 33/133
~~~~

### Supplement page 34

~~~~text
DS14927 - Rev 2 page 34/133
~~~~

### Supplement page 35

~~~~text
DS14927 - Rev 2 page 35/133
~~~~

### Supplement page 36

~~~~text
DT74257V2
DS14927 - Rev 2 page 36/133
~~~~

### Supplement page 37

~~~~text
DT74258V1
DS14927 - Rev 2 page 37/133
~~~~

### Supplement page 38

~~~~text
DT74260V1
DS14927 - Rev 2 page 38/133
~~~~

### Supplement page 39

~~~~text
DT74261V1
DS14927 - Rev 2 page 39/133
~~~~

### Supplement page 40

~~~~text
DT74262V1
DS14927 - Rev 2 page 40/133
~~~~

### Supplement page 41

~~~~text
DS14927 - Rev 2page 41/133
~~~~

### Supplement page 42

~~~~text
DS14927 - Rev 2page 42/133
~~~~

### Supplement page 43

~~~~text
DS14927 - Rev 2page 43/133
~~~~

### Supplement page 44

~~~~text
DS14927 - Rev 2page 44/133
~~~~

### Supplement page 45

~~~~text
DS14927 - Rev 2page 45/133
~~~~

### Supplement page 46

~~~~text
DS14927 - Rev 2page 46/133
~~~~

### Supplement page 47

~~~~text
DS14927 - Rev 2page 47/133
~~~~

### Supplement page 48

~~~~text
DS14927 - Rev 2page 48/133
~~~~

### Supplement page 49

~~~~text
DS14927 - Rev 2page 49/133
~~~~

### Supplement page 50

~~~~text
DS14927 - Rev 2page 50/133
~~~~

### Supplement page 51

~~~~text
DS14927 - Rev 2page 51/133
~~~~

### Supplement page 52

~~~~text
DS14927 - Rev 2page 52/133
~~~~

### Supplement page 53

~~~~text
DS14927 - Rev 2page 53/133
~~~~

### Supplement page 54

~~~~text
DT47493V2
DT47494V2
DS14927 - Rev 2 page 54/133
~~~~

### Supplement page 55

~~~~text
DT76076V2
Level shifter
VDDIO1
4.7 μF + n x 100 nF
DS14927 - Rev 2 page 55/133
~~~~

### Supplement page 56

~~~~text
DS14927 - Rev 2 page 56/133
~~~~

### Supplement page 57

~~~~text
DS14927 - Rev 2 page 57/133
~~~~

### Supplement page 58

~~~~text
DS14927 - Rev 2 page 58/133
~~~~

### Supplement page 59

~~~~text
DS14927 - Rev 2 page 59/133
~~~~

### Supplement page 60

~~~~text
UnitTJ =
DS14927 - Rev 2 page 60/133
~~~~

### Supplement page 61

~~~~text
DS14927 - Rev 2 page 61/133
~~~~

### Supplement page 62

~~~~text
DS14927 - Rev 2 page 62/133
~~~~

### Supplement page 63

~~~~text
DS14927 - Rev 2 page 63/133
~~~~

### Supplement page 64

~~~~text
DS14927 - Rev 2 page 64/133
~~~~

### Supplement page 65

~~~~text
THSE
DT71538V1
tHSE_ext = 1/fHSE_ext
DS14927 - Rev 2 page 65/133
~~~~

### Supplement page 66

~~~~text
DT17529V1
OSC32 _INExternal
DS14927 - Rev 2 page 66/133
~~~~

### Supplement page 67

~~~~text
Bias
controlled
DS14927 - Rev 2 page 67/133
~~~~

### Supplement page 68

~~~~text
DS14927 - Rev 2 page 68/133
~~~~

### Supplement page 69

~~~~text
DS14927 - Rev 2 page 69/133
~~~~

### Supplement page 70

~~~~text
DT76154V2
DS14927 - Rev 2 page 70/133
~~~~

### Supplement page 71

~~~~text
DS14927 - Rev 2 page 71/133
~~~~

### Supplement page 72

~~~~text
DS14927 - Rev 2 page 72/133
~~~~

### Supplement page 73

~~~~text
mAPage erase - 0.8 -
DS14927 - Rev 2 page 73/133
~~~~

### Supplement page 74

~~~~text
DS14927 - Rev 2 page 74/133
~~~~

### Supplement page 75

~~~~text
DS14927 - Rev 2 page 75/133
~~~~

### Supplement page 76

~~~~text
mAInjected current on PB13, PB14, PB15, PD8, PD9, PD10, PD11, PD12, PD13, PE0, and PE1 pins 0 N/A
DS14927 - Rev 2 page 76/133
~~~~

### Supplement page 77

~~~~text
DS14927 - Rev 2 page 77/133
~~~~

### Supplement page 78

~~~~text
DS14927 - Rev 2 page 78/133
~~~~

### Supplement page 79

~~~~text
DS14927 - Rev 2 page 79/133
~~~~

### Supplement page 80

~~~~text
DS14927 - Rev 2 page 80/133
~~~~

### Supplement page 81

~~~~text
DS14927 - Rev 2 page 81/133
~~~~

### Supplement page 82

~~~~text
DS14927 - Rev 2 page 82/133
~~~~

### Supplement page 83

~~~~text
DS14927 - Rev 2 page 83/133
~~~~

### Supplement page 84

~~~~text
50 100 200 300 400 500 1k 2k 3k 4k 5k 10k 20k 30k 40k
2Msps (Ts= 125 ns, SMP = 4.5 cycles)
1.714Msps (Ts= 208 ns, SMP = 7.5 cycles)
1.385Msps (Ts= 347 ns, SMP = 12.5 cycles)
0.947Msps (Ts= 681 ns, SMP = 24.5 cycles)
0.59Msps (Ts= 1319ns, SMP = 47.5 cycles)
0.237Msps (Ts= 3847 ns, SMP = 138.5 cycles)
0.119Msps (Ts= 8014 ns, SMP = 288.5 cycles)
Resolution = 12 bits FADC = 36 MHz CAIN = 22 pF Tj = 140°C VDD = VDDA = 2.7 V
50 100 200 300 400 500 1k 2k 3k 4k 5k 10k 20k 30k 40k
2.571Msps (Ts= 69 ns, SMP = 2.5 cycles)
1.895Msps (Ts = 208 ns, SMP = 7.5 cycles)
1.5Msps (Ts = 347 ns, SMP = 12.5 cycles)
1Msps (Ts = 681 ns, SMP = 24.5 cycles)
0.61Msps (Ts = 1319 ns, SMP = 47.5 cycles)
0.24Msps (Ts = 3847 ns, SMP = 138.5 cycles)
Resolution = 10 bits FADC = 36 MHz CAIN = 22 pF Tj = 140°C VDD = VDDA = 2.7 V
DS14927 - Rev 2 page 84/133
~~~~

### Supplement page 85

~~~~text
DT76170V1
50 100 200 300 400 500 1k 2k 3k 4k 5k 10k 20k 30k 40k
2.571Msps (Ts= 125 ns, SMP = 4.5 cycles)
2.118Msps (Ts= 208 ns, SMP = 7.5 cycles)
1.636Msps (Ts= 347 ns, SMP = 12.5 cycles)
1.059Msps (Ts= 681 ns, SMP = 24.5 cycles)
0.632Msps (Ts= 1319 ns, SMP = 47.5 cycles)
0.243Msps (Ts=3847ns, SMP=138.5 cycles)
Resolution = 8 bits FADC = 36 MHz CAIN = 22 pF Tj = 140°C VDD = VDDA = 2.7 V
50 100 200 300 400 500 1k 2k 3k 4k 5k 10k 20k 30k 40k
3.6Msps (Ts= 69 ns, SMP = 2.5 cycles)
2.4Msps (Ts= 208 ns, SMP = 7.5 cycles)
1.8Msps (Ts= 347 ns, SMP = 12.5 cycles)
1.125Msps (Ts= 681 ns, SMP = 24.5 cycles)
Resolution = 6 bits FADC = 36 MHz CAIN = 22 pF Tj = 140°C VDD = VDDA = 2.7 V
DS14927 - Rev 2 page 85/133
~~~~

### Supplement page 86

~~~~text
(3) End-point correlation line
any actual transition and the end point correlation line
multiplexing
VSSVSS
DS14927 - Rev 2 page 86/133
~~~~

### Supplement page 87

~~~~text
DS14927 - Rev 2 page 87/133
~~~~

### Supplement page 88

~~~~text
DS14927 - Rev 2 page 88/133
~~~~

### Supplement page 89

~~~~text
RLOAD
CLOAD
DS14927 - Rev 2 page 89/133
~~~~

### Supplement page 90

~~~~text
DS14927 - Rev 2 page 90/133
~~~~

### Supplement page 91

~~~~text
DS14927 - Rev 2 page 91/133
~~~~

### Supplement page 92

~~~~text
DS14927 - Rev 2 page 92/133
~~~~

### Supplement page 93

~~~~text
DS14927 - Rev 2 page 93/133
~~~~

### Supplement page 94

~~~~text
DT65386V2
MSB OUT LSB OUTBIT1 OUT
MSB IN LSB INBIT6 IN
DT65387V5
CK inputCPHA=0
DS14927 - Rev 2 page 94/133
~~~~

### Supplement page 95

~~~~text
DS14927 - Rev 2 page 95/133
~~~~

### Supplement page 96

~~~~text
DT40458V2
SCK inputCPHA=0
DT40459V2
First bit IN Last bit INNext bits IN
DS14927 - Rev 2 page 96/133
~~~~

### Supplement page 97

~~~~text
First bit OUT Last bit OUTNext bits OUT
First bit IN Last bit INNext bits IN
DS14927 - Rev 2 page 97/133
~~~~

### Supplement page 98

~~~~text
DS14927 - Rev 2 page 98/133
~~~~

### Supplement page 99

~~~~text
DT40458V2
SCK inputCPHA=0
DS14927 - Rev 2 page 99/133
~~~~

### Supplement page 100

~~~~text
DT40459V2
First bit IN Last bit INNext bits IN
DS14927 - Rev 2 page 100/133
~~~~

### Supplement page 101

~~~~text
DS14927 - Rev 2 page 101/133
~~~~

### Supplement page 102

~~~~text
GAUGE PLANE
WITH PLATING
4x N/4 TIPS
DS14927 - Rev 2 page 102/133
~~~~

### Supplement page 103

~~~~text
DS14927 - Rev 2 page 103/133
~~~~

### Supplement page 104

~~~~text
7.4
9.8
7.4
9.8
Solder resist opening
DS14927 - Rev 2 page 104/133
~~~~

### Supplement page 105

~~~~text
Chamfer or
FRONT VIEW
Cddd
LASER MARKING AREA
DS14927 - Rev 2 page 105/133
~~~~

### Supplement page 106

~~~~text
DS14927 - Rev 2 page 106/133
~~~~

### Supplement page 107

~~~~text
A0B8_UFQFPN32_FP_V1A0B8_FP_V2
0.503.60
DS14927 - Rev 2 page 107/133
~~~~

### Supplement page 108

~~~~text
GAUGE PLANE
WITH PLATING
4x N/4 TIPS
DS14927 - Rev 2 page 108/133
~~~~

### Supplement page 109

~~~~text
DS14927 - Rev 2 page 109/133
~~~~

### Supplement page 110

~~~~text
5.80
0.3025
1348
9.70 7.30
9.70
DS14927 - Rev 2 page 110/133
~~~~

### Supplement page 111

~~~~text
FRONT VIEW
SEATING PLANECeee
Index area
BACfff M
BACfff M
BACfff M
Cccc
Caaa
DS14927 - Rev 2 page 111/133
~~~~

### Supplement page 112

~~~~text
7.30
7.30
5.80
5.80
DS14927 - Rev 2 page 112/133
~~~~

### Supplement page 113

~~~~text
4x N/4 TIPS
GAUGE PLANE
WITH PLATING
DS14927 - Rev 2 page 113/133
~~~~

### Supplement page 114

~~~~text
DS14927 - Rev 2 page 114/133
~~~~

### Supplement page 115

~~~~text
DS14927 - Rev 2 page 115/133
~~~~

### Supplement page 116

~~~~text
GAUGE PLANE
PLATING
4xbbb H A-B Daaa C A-B D
4x N/4 TIPS
DS14927 - Rev 2 page 116/133
~~~~

### Supplement page 117

~~~~text
DS14927 - Rev 2 page 117/133
~~~~

### Supplement page 118

~~~~text
14.70
1.25
14.70
12.30
DS14927 - Rev 2 page 118/133
~~~~

### Supplement page 119

~~~~text
4x N/4 TIPS
GAUGE PLANE
WITH PLATING
DS14927 - Rev 2 page 119/133
~~~~

### Supplement page 120

~~~~text
DS14927 - Rev 2 page 120/133
~~~~

### Supplement page 121

~~~~text
5076 0.5
16.7 14.3
12.3
16.7
DS14927 - Rev 2 page 121/133
~~~~

### Supplement page 122

~~~~text
DS14927 - Rev 2 page 122/133
~~~~

### Supplement page 123

~~~~text
Device subfamily
DS14927 - Rev 2 page 123/133
~~~~

### Supplement page 124

~~~~text
DS14927 - Rev 2 page 124/133
~~~~

### Supplement page 125

~~~~text
DS14927 - Rev 2 page 125/133
~~~~

### Supplement page 126

~~~~text
DS14927 - Rev 2 page 126/133
~~~~

### Supplement page 127

~~~~text
DS14927 - Rev 2 page 127/133
~~~~

### Supplement page 128

~~~~text
DS14927 - Rev 2 page 128/133
~~~~

### Supplement page 129

~~~~text
DS14927 - Rev 2 page 129/133
~~~~

### Supplement page 130

~~~~text
DS14927 - Rev 2 page 130/133
~~~~

### Supplement page 131

~~~~text
DS14927 - Rev 2 page 131/133
~~~~

### Supplement page 132

~~~~text
DS14927 - Rev 2 page 132/133
~~~~

### Supplement page 133

~~~~text
DS14927 - Rev 2 page 133/133
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
Includes ST state-of-the-art patented technology.
Core
• 32-bit Arm® Cortex®-M33 CPU with FPU, frequency up to 144 MHz, MPU, and
• 593 CoreMark® (4.12 CoreMark®/MHz)
the CPU's maximum speed
• 4.5-Kbyte OTP (one-time programmable)
Clock, reset, and supply management
• 2.7 V to 3.6 V application supply and I/O
• POR, PDR, and PVD
• Embedded regulator (LDO)
• Internal oscillators:
144 MHz HSI (with +/- 1% accuracy over temperature range [-20 °C : 130°C]),
32 kHz LSI
4 to 50 MHz HSE,
32.768 kHz LSE
DMA controller to offload the CPU
• 2 x LPDMA with 12 channels (8 + 4)
• 2 × 12-bit ADC (19 external channels and 2 internal), up to 2.25 MSPS, or up
to 4.5 MSPS in dual interleaved mode
• 1 × 12-bit DAC (with output buffer)
• 1 × comparator (with configurable set of inputs)
Up to 15 timers
• 9 × 16-bit (including 2 × 16-bit advanced motor control, 1 × low-power 16-bit
timer available in Stop mode) and 2 × 32-bit timers
UFQFPN32
(5 x 5 mm)
UFQFPN48
 (7 x 7 mm)
LQFP32 (7 x 7 mm)
LQFP48 (7 x 7 mm)
LQFP64 (10 x 10 mm)
LQFP80 (12 x 12 mm)
Product summary
Arm®  Cortex®-M33 32-bit MCU with FPU, 144 MHz, 593 CoreMark®,
For further information, contact your local STMicroelectronics sales office.
www.st.com
~~~~

### Count supplement page 2

~~~~text
• 1 × SysTick timer
• RTC with hardware calendar, alarms, and calibration
• Up to 2 × I2C FM + interfaces (SMBus/PMBus)
• 1 × I3C
• Up to 3 × USARTs (ISO7816 interface, LIN, IrDA, modem control, SPI mode), 2 × UARTs, and 1 × LPUART
• 1 × FDCAN
• 1 × USB 2.0 full-speed host and device
Up to 86 I/O ports with interrupt capability
HASH (SHA-1, SHA-224, SHA-256), HMAC
• 128-bit and 256-bit key length
• CORDIC for trigonometric functions acceleration
1 × True random number generator
Bootloader support on USART, FDCAN, USB, and SPI interfaces
96-bit unique ID
~~~~

### Count supplement page 3

~~~~text
1 Introduction
This document provides information on STM32C562xx devices, such as description, functional overview, pin
assignment and definition, electrical characteristics, packaging and ordering information.
For information on the Arm® Cortex®-M33 core, refer to the Arm® Cortex®-M33 Processor Technical Reference
Note: Arm and Cortex are registered trademarks of Arm Limited (or its subsidiaries or affiliates) in the US and/or
~~~~

### Count supplement page 4

~~~~text
2 Description
The STM32C562xx devices are general purpose microcontrollers family (STM32C5 Series) based on the
high‑performance Arm® Cortex®-M33 32-bit RISC core. They operate at a frequency of up to 144 MHz.
The Cortex®-M33 core features a single‑precision floating‑point unit (FPU), that supports all the Arm®
The Cortex®-M33 core also implements a full set of digital signal processing (DSP) instructions and a memory
The devices embed high‑speed memories (512‑Kbyte flash memory and 128‑Kbyte SRAM), and an extensive
range of enhanced I/Os, peripherals connected to three APB buses, three AHB buses, and a 32‑bit multi‑AHB bus
matrix.
The devices offer two 12‑bit ADCs, one DAC channel, one comparator, a low‑power RTC, two 32‑bit
general‑purpose timers, two 16‑bit PWM timers dedicated to motor control, four 16‑bit general‑purpose timers,
The devices also feature standard and advanced communication interfaces such as:
• Two I2Cs
• One I3C shared with I2C
The devices operate in the –40 to +125 °C (+140 °C junction) temperature ranges from a 2.7 to 3.6 V power
The devices offer multiple packages from 32 to 100 pins.
See Table 1 for the list of peripherals available for each part number.
One-time-programmable (Kbytes) 4.5
Description
~~~~

### Count supplement page 5

~~~~text
I2C 2
RTC Yes (without LSE) Yes
Tamper pins 2 3
GPIOs 25 27 38 52 66 86
Wake-up pins 3 4 6 6 7
12-bit ADC
channels
External 9 10 11 17 18 19
12-bit DAC channels 1
Operating temperature Junction temperature range: -40°C to +140°C
Packages LQFP32 UFQFPN32 LQFP48 UFQFPN48 LQFP64 LQFP80 LQFP100
Description
~~~~

### Count supplement page 6

~~~~text
Figure 1 shows the general block diagram of the device family.
NJTRST, JTDI, JTCK/SWCLK,
JTMS/SWDIO, JTDO
TRACECLK,
TRACED[3:0]
JTAG/ SW MPU
ETM NVIC
C-BUS
S-BUS
LPDMA1
LPDMA2
GPIO port A
GPIO port B
GPIO port C
GPIO port D
GPIO port E
GPIO port H
EXT IT. WKP
PA[15:0]
PB[15:0]
PC[15:0]
PD[15:0]
PE[15:0]
PH[15:0]
16 AF
4 complementary channels
(TIM1_CH[1:4]N),
7 channels (TIM1_CH[1:4]),
ETR, BKIN, BKIN2 as AF
TIM1/PWM      16b
4 complementary channels
(TIM8_CH[1:4]N),
7 channels (TIM8_CH[1:4]),
 ETR, BKIN, BKIN2 as AF
TIM8/PWM     16b
1 compl. channel, BKIN as AF
TIM15         16b
1 channel,
1 compl. channel, BKIN as AF
TIM16         16b
1 compl. channel, BKIN as AF
TIM17         16b
RX, TX, CK,CTS, RTS as AF
MOSI, MISO, SCK,
NSS as AF
SPI1/I2S1
  irDA                                                        USART1
AHB/APB2 AHB/APB1
CRC
SRAM2 (64 Kbytes)
PHY
DP
DM
@VDD
Voltage regulator LDO  VDD = 2.7 to 3.6 V VSS
VDD
@VDD
Supply supervision
VDD, VSS, NRSTReset
Int
OSC_IN
OSC_OUT
@VDD
Reset and clock control
HCLKx
PCLKx
APB1 144 MHz (max)WWDG
CRS
TIM6  16b
TIM7  16b
monitoring
RTC
RTC_OUT1, RTC_OUT2,
RTC_REFIN, RTC_TS
LPTIM1IN1, IN2, CH1, CH2, ETR as AF
SBS
LPUART1
VDD power domain
VDDUSB power
domain
domain
domain
RX, TX, CTS, RTS_DE as AF
FIFO
@VDDUSB
RAMCFG
EXTI
IWDG
ADC2
I3C1 SCL, SDA
TIM12    16b 2 channels, ETR as AF
FDCAN1
TX, RX as AF
I2C1/SMBUS SCL, SDA, SMBA as AF
SPI3/I2S3 MOSI, MISO, SCK, NSS as AF
UART5 RX, TX, CTS, RTS as AF
UART4 RX, TX, CTS, RTS as AF
RX, TX, CK, CTS,
RTS as AF
RX, TX, CK, CTS,
RTS as AF
TIM5    32b 4 channels, ETR as AF
TIM2    32b 4 channels, ETR as AF
I2C2/SMBUS SCL, SDA, SMBA as AF
SPI2/I2S2 MOSI, MISO, SCK, NSS as AF
IWDG
XTAL OSC
4- 50 MHz
INPx, INMx, OUTx
ITF COMP1
OSC32_IN
OSC32_OUT
Description
~~~~

### Count supplement page 7

~~~~text
The system AHB (S-AHB) bus interface is used for any instruction fetch and data access to the
memory‑mapped SRAM, peripheral, or Vendor_SYS regions of the Armv8‑M memory map.
of the Armv8‑M memory map.
~~~~

### Count supplement page 8

~~~~text
hit‑under‑miss and critical-word‑first refill policy, allow close to zero‑wait‑state performance in most use cases.
– One 32-bit AHB slave port, the execution port (input from Cortex®‑M33 C‑AHB code interface)
– One 32-bit AHB slave port for control (input from AHB peripherals interconnect, for ICACHE registers
– n-way set-associative default configuration with the possibility to configure as 1‑way, meaning
– Possibility to remap input addresses falling into up to four memory regions (used to remap aliased
– pLRU-t replacement policy (pseudo-least-recently-used, based on binary tree), algorithm with the
– Critical-word-first refill policy, minimizing processor stalls
– Possibility to configure burst type of AHB memory transaction for remapped regions: INCRw or
• Error management:
– Possibility to detect an unexpected cacheable write access, to flag an error, and optionally to raise an
In an RTOS environment, the kernel can dynamically update the MPU area setting based on the process to be
~~~~

### Count supplement page 9

~~~~text
3.4 Memories
3.4.1 Embedded flash memory
The flash memory embeds 4.5-Kbyte OTP (one-time programmable) for user data.
3.4.1.1 User data flash memory
3.4.2 Embedded SRAMs
At startup, the BOOT0 pin allows the system to boot either from the user Flash or from the bootloader.
Refer to the application note STM32 microcontroller system memory boot mode (AN2606) for more details.
~~~~

### Count supplement page 10

~~~~text
– Core domain (VCORE)
– VDD domain
– Voltage regulator (LDO)
The devices require a 2.7 V to 3.6 V operating voltage supply VDD.
• VDD = 2.7 V to 3.6 V
VDD is the external power supply for the I/Os, the internal regulator, and the system analog such as reset,
power management, and internal clocks. It is provided externally through the VDD pins.
• VDDA = VDD
• VREF-, VREF+
VREF+ is the input reference voltage for ADCs and DAC.
VREF+ can be grounded when ADCs and DAC are not active.
VREF- and VREF+ pins are not available on all packages. When not available, they are bonded to VSSA
The STM32C562xx devices embed a LDO regulator to provide the VCORE supply for digital peripherals, SRAM1,
SRAM2, and embedded flash memory. The LDO generates this voltage on VCAP pin connected to an external
capacitor of 2.2 μF typical.
~~~~

### Count supplement page 11

~~~~text
Digital
  Backup registers
  RCC_RTC register
  TAMP
Standby circuitry
(Wake-up logic, IWDG)
Core domainReset block
Internal RC oscillators
VDDIO
VDD domain
VCORE
VSS
VDD
VCAP
A/D converters
D/A converter
I/O ring
USB transceiver
The devices have an integrated power‑on reset (POR) / power‑down reset (PDR) circuitry:
The POR supervisor monitors the VDD power supply and compares it to a fixed threshold. The devices
remain in reset mode when VDD is below this threshold.
The PDR supervisor monitors the VDD power supply. A reset is generated when VDD drops below a fixed
The PVD monitors the VDD power supply by comparing it with a threshold fixed by hardware.
An interrupt can be generated when VDD drops below the VPVD threshold and/or when VDD is higher than
~~~~

### Count supplement page 12

~~~~text
The state of each I/O during Standby mode can be retained.
After entering Standby mode, SRAMs and register contents are lost except for registers in the RTC domain
– An external reset with NRST pin
3.6.4 Reset mode
Several peripherals have direct connections between them. These connections allow autonomous communication
between them and support the saving of CPU resources (thus power supply consumption). In addition, these
~~~~

### Count supplement page 13

~~~~text
• System clock source: four different clock sources can be used to drive the master clock SYSCLK:
– 4 to 50 MHz high-speed external crystal or ceramic resonator (HSE). The HSE can also be
• Clock-out capability:
pull‑up or pull‑down) or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog
alternate functions.
The I/Os alternate function configuration can be locked if needed following a specific sequence in order to avoid
3.11 Multi-AHB bus matrix
~~~~

### Count supplement page 14

~~~~text
• Transfers arbitration based on a 4-grade programmed priority at the channel level:
• Per channel event generation on any of the following events: transfer complete, half transfer complete,
data transfer error, user setting error, link transfer error, completed suspension, and trigger overrun
• 12 concurrent LPDMA channels (8‑channel LPDMA1, 4‑channel LPDMA2):
– Intrachannel LPDMA transfers chaining via programmable linked‑list into memory, supporting two
– Pointer to the next linked-list item and its data structure in memory, with automatic update of the
~~~~

### Count supplement page 15

~~~~text
Table 4. LPDMA1 and LPDMA2 autonomous mode and wake-up in low-power modes
3.13 Interrupts and events
3.13.1 Nested vectored interrupt controller (NVIC)
• 16 programmable priority levels (4 bits of interrupt priority used)
3.13.2 Extended interrupt and event controller (EXTI)
• 35 input events are supported.
~~~~

### Count supplement page 16

~~~~text
3.15 Analog-to-digital converter (ADC)
Each ADC consists of one 12-bit successive approximation analog-to-digital converter. Each ADC has up to 14
multiplexed channels. A/D conversion of the various channels can be performed in single, continuous, scan, or
~~~~

### Count supplement page 17

~~~~text
– Channel-wise programmable sampling time
– Flexible sampling time control
– Fixed latency for a trigger to start of sampling
• Interrupt generation at ADC ready, the end of sampling, the end of conversion (regular or injected), end of
• ADC input range: VSSA ≤ VIN ≤ VREF+
~~~~

### Count supplement page 18

~~~~text
Maximum sampling-speed 2.25 Msps
3.15.1 Analog temperature sensor
3.15.2 Internal voltage reference (VREFINT)
3.16 Digital to analog converter (DAC)
An input reference pin, VREF+ (shared with others analog peripherals) is available for better resolution.
from the output pad and connected to the on chip peripheral. The DAC output buffer can be optionally enabled to
~~~~

### Count supplement page 19

~~~~text
• Voltage reference input from VREF+ pin
3.17 Low-power comparator (COMP)
The device embeds a low-power comparator (COMP). It can be used for a variety of functions including:
– Internal reference voltage and three submultiple values (1/4, 1/2, 3/4) provided by the scaler
3.18 True random number generator (RNG)
AIS-31 (T0 to T8).
~~~~

### Count supplement page 20

~~~~text
• In the default configuration, it produces four 32-bit random samples every 412 AHB clock cycles if
fAHB < fthreshold (256 RNG clock cycles otherwise).
3.19 AES hardware accelerator (AES)
– 51 or 75 clock cycle latency in ECB mode for processing one 128‑bit block with, respectively, 128‑bit
• Integrated key scheduler to compute the last round key for ECB/CBC decryption
• Data-swapping logic to support 1-, 8-, 16-, or 32-bit data
~~~~

### Count supplement page 21

~~~~text
AES 128-bit ECB encryption in cycles 51
Resistant to side-channel attacks -
The hash processor computes FIPS (Federal Information Processing Standards) approved digests of lengths of
– Federal Information Processing Standards Publication FIPS PUB 180‑4, Secure Hash Standard
– Federal Information Processing Standards Publication FIPS PUB 186-4, Digital Signature Standard
for Message Authentication and Federal Information Processing Standards Publication FIPS PUB
– 82 (respectively 66) clock cycles for processing one 512-bit block of data using SHA‑1 (respectively
• Automatic padding to complete the input bit string to fit the digest minimum block size
~~~~

### Count supplement page 22

~~~~text
3.21 Timers and watchdogs
TIM8 16 bits Up, down, Up/ down Any integer between 1 and 65536 Yes 4 4
Yes 4 No
3.21.1 Advanced-control timers (TIM1/TIM8)
• Synchronization circuit to control the timer with external signals and to interconnect several timers together
• ADC synchronization for jitter-free sampling points
~~~~

### Count supplement page 23

~~~~text
3.21.2 General-purpose timers (TIM2/TIM5/TIM12/TIM15/TIM16/TIM17)
• ADC synchronization for jitter-free sampling points
3.21.3 Basic timers (TIM6/TIM7)
They can be used as generic timers for time-base generation.
• ADC synchronization for jitter-free sampling points
3.21.4 Low-power timers (LPTIM1)
to realize timeout functions with extremely low-power consumption.
~~~~

### Count supplement page 24

~~~~text
• 3-bit prescaler with eight possible dividing factors (1, 2, 4, 8, 16, 32, 64, 128)
• Programmable digital glitch filter
Additionally, the watchdog function is performed in the VDD voltage domain, allowing the IWDG to remain
the contents of the down-counter before the T6 bit is cleared. A reset is also generated if the 7‑bit down‑counter
~~~~

### Count supplement page 25

~~~~text
• A 24-bit down counter
3.22 Real-time clock (RTC), tamper and backup registers
3.22.1 Real-time clock (RTC)
• Calendar with subsecond, seconds, minutes, hours (12 or 24 format), weekday, date, month, year, in BCD
• Automatic correction for 28, 29 (leap year), 30, and 31 days of the month
• Reference clock detection: a more precise second source clock (50 or 60 Hz) can be used to enhance the
• 17-bit auto-reload wake-up timer (WUT) for periodic events with programmable resolution and period
– Alarm A, alarm B, wake-up timer, and timestamp individual privileged protection
3.22.2 Tamper and backup registers (TAMP)
~~~~

### Count supplement page 26

~~~~text
3.23 Inter-integrated circuit interface (I2C)
The device embeds two I2C interfaces. Refer to Table 8 for feature implementation.
The I2C bus interface handles communications between the microcontroller and the serial I2C bus. It controls all
I2C bus‑specific sequencing, protocol, arbitration, and timing.
The I2C peripheral is also system management bus (SMBus) and power management bus (PMBus®) compatible.
The I²C peripheral supports:
• I²C-bus specification rev03 compatibility:
~~~~

### Count supplement page 27

~~~~text
Table 8. I2C implementation
3.24 Improved inter-integrated circuit interface (I3C)
~~~~

### Count supplement page 28

~~~~text
– Transmit FIFO (TX-FIFO) for data bytes/words to be transmitted on the I3C bus
– Receive FIFO (RX-FIFO) for received data bytes/words on the I3C bus
– I3C SDR broadcast CCC messages
– I3C SDR read/write direct CCC messages
– Optional C-FIFO and TX-FIFO preload
– Bus free (minimum) time
– Bus control switch error and recovery
~~~~

### Count supplement page 29

~~~~text
– Minimum operating frequency for the kernel clock and the APB clock vs. the application-driven SCL
~~~~

### Count supplement page 30

~~~~text
Tx/Rx FIFO X X X
Tx/Rx FIFO size 8 bytes
~~~~

### Count supplement page 31

~~~~text
• Programmable data order with MSB-first or LSB-first shifting
• Swappable Tx/Rx pin configuration
– 13-bit break generation and 10/11-bit break detection when USART is hardware configured for LIN
– Supports the T = 0 and T = 1 asynchronous protocols for smartcards as defined in the ISO/
asynchronous serial communications possible with minimum power consumption.
~~~~

### Count supplement page 32

~~~~text
• Programmable data order with MSB‑first or LSB‑first shifting
• Swappable Tx/Rx pin configuration
3.26 Serial peripheral interface (SPI)/Inter-integrated sound interfaces (I2S)
Table 11. SPI features
Data size Configurable from 4 to 32-bit
~~~~

### Count supplement page 33

~~~~text
multimaster or multislave configurations. The device configured as master provides a communication clock (SCK)
• From 4-bit up to 32-bit data size selection
• Configurable SS signal polarity and timing, MISO × MOSI swap capability
• Programmable data order with MSB-first or LSB-first shifting
– Automatic CRC error checking for Rx mode
• Configurable FIFO thresholds (data packing)
• Configurable behavior at slave underrun condition (support of cascaded circular buffers)
~~~~

### Count supplement page 34

~~~~text
• Data length can be 16, 24, or 32 bits
• Data ordering programmable (LSB or MSB first)
3.27 Controller area network (FDCAN)
The modules (FDCAN) are compliant with ISO 11898-1: 2015 (CAN protocol specification version 2.0 part A, B)
• Conform with CAN protocol version 2.0 part A, B, and ISO 11898-1: 2015, -4
3.28 Universal serial bus full-speed host/device interface (USB)
~~~~

### Count supplement page 35

~~~~text
3.29 Development support
3.29.1 Serial-wire/JTAG debug port (SWJ-DP)
with alternate function): the JTAG TMS and TCK pins are shared with SWDIO and SWCLK, respectively, and a
specific sequence on the TMS pin is used to switch between JTAG‑DP and SW‑DP.
3.29.2 Embedded Trace Macrocell™
The Arm® Embedded Trace Macrocell™ (ETM) provides a greater visibility of the instruction and data flow inside
~~~~

### Count supplement page 36

~~~~text
4 Pinouts/ballouts, pin description, and alternate functions
4.1 Pinout/ballout schematics
Figure 3. LQFP32 pinout
Package top view
4
VDD
PH0-OSC_IN/PC14
PH1-OSC_OUT
NRST
VREF+
PA0
PA1
PA2
24
23
19
18
17
29
27
31
30
28
26
11
13
15
PA3
PA4
PA7
VSS
PA5
PA6
PB0
VCAP
PA14
PA13
PA12
PA11
PA9
PA8
PB15
VDD
VSS
PB8-BOOT0
PB5
PA15
PB7
PB6
PB4
PB3
Figure 4. UFQFPN32 pinout
Package top view
24
23
19
18
17
29
27
31
30
28
26
11
13
PA3
PA4
PA7
VCAP
PA5
PA6
PB0
PB1
PA14
PA13
PA12
PA11
PA9
PA8
PB15
VDD
PB8
PH2-BOOT0
PB5
PA15
PB7
PB6
PB4
PB3
4
VDD
PH0-OSC_IN/PC14
PH1-OSC_OUT
NRST
VREF+
PA0
PA1
PA2
VSS
Note: There is an exposed die pad on the underside of the UFQFPN package. This backside pad must
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 37

~~~~text
Package top view
4
11
PE2
PC13
PC14-OSC32_IN
PC15-OSC32_OUT
PH0-OSC_IN
PH1-OSC_OUT
NRST
VREF-
VREF+
PA0
PA1
PA2
36
35
34
33
31
30
28
27
26
39
37
40
38
45
43
41
47
46
44
42
24
23
18
13
17
19
PA3
PA4
PA7
PB2
VDD
PA5
PA6
PB10
PB0
PB1
VCAP
VSS
VDD
VSS
PA13
PA12
PA11
PA10
PA9
PA8
PB15
PB14
PB13
PB12
VDD
VSS
PH2-BOOT0
PB5
PA14
PB9
PB8
PB4
PB7
PB6
PB3
PA15
Package top view
1PE2 36
35
34
33
31
30
28
27
26
39
37
38
45
43
41
47
46
44
42
24
23
18
13
17
PA3
PA4
PA7
PB2
VDD
PA5
PA6
PB10
PB0
PB1
VCAP
VSS
VDD
VSS
PA13
PA12
PA11
PA10
PA9
PA8
PB15
PB14
PB13
PB12
VDD
VSS
PH2-BOOT0
PB5
PA14
PB9
PB8
PB4
PB7
PB6
PB3
PA15
4
11
PC13
PC14-OSC32_IN
PC15-OSC32_OUT
PH0-OSC_IN
PH1-OSC_OUT
NRST
VREF-
VREF+
PA0
PA1
PA2
VSS
Note: There is an exposed die pad on the underside of the UFQFPN package. This backside pad must
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 38

~~~~text
Figure 7. LQFP64 pinout
Package top view
LQFP64
4
11
13
PE2 48
46
45
44
43
42
41
39
38
37
36
35
34
33
55
53
52
51
49
56
54
61
59
57
63
62
60
58
26
30
24
23
PC13
PC15-OSC32_OUT
PH1-OSC_OUT
PC0
PC2
VREF-
PA0
PA1
PC14-OSC32_IN
PH0-OSC_IN
NRST
PC1
PC3
VREF+
PA2
VDD
VSS
PA12
PA10
PA8
PC8
PC6
PB14
PB13
PA13
PA11
PA9
PC9
PC7
PB15
PB12
PA3
VSS
PA4
PA6
PC4
PB0
PB2
VCAP
VSS
VDD
PA5
PA7
PC5
PB1
PB10
VSS
PB8
PB7
PB5
PB3
PC12
PC10
PA15
PB9
PH2-BOOT0
PB6
PB4
PD2
PC11
PA14
Figure 8. LQFP64 alternative pinout
Package top view
11
13
PE2 48
46
45
44
43
42
41
39
37
34
33
55
53
52
51
49
56
54
61
59
57
63
62
60
58
26
30
PE3
PE5
PH1-OSC_OUT
PC0
PC2
VREF-
PA0
PA1
PE4
PH0-OSC_IN
NRST
PC1
PC3
VREF+
PA2
VSS
PA12
PA10
PA8
PC8
PC6
PB14
PB13
PA13
PA11
PA9
PC9
PC7
PB15
PB12
PA3
VSS
PA4
PA6
PC4
PB0
PB2
VCAP
VSS
PA5
PA7
PC5
PB1
PB10
VSS
PB8
PB7
PB5
PB3
PC12
PC10
PA15
PB9
PH2-BOOT0
PB6
PB4
PD2
PC11
PA14
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 39

~~~~text
Figure 9. LQFP80 pinout
Package top view
49
46
45
44
43
42
41
53
65
69
75
70
37
11
13
30
55
60
PA14
PE0
PB8
PH2-BOOT0
PB6
PB4
PD2
VSS
PE1
PB9
PB7
PB5
PB3
PD1
PD0
PC12
PC11
PC10
PA15
PB12
PA12
PA10
PA9
PC9
PC7
PD15
VSS
PA13
PA11
PA8
PC8
PC6
PD14
PD13
PD12
PB15
PB14
PB13
PE2
PA2
PC14-OSC32_IN
VSS
PH1-OSC_OUT
PC0
PC2
PE3
PC13
PC15-OSC32_OUT
PH0-OSC_IN
NRST
PC1
PC3
VREF-
VREF+
PH5
PA0
PA1
PA3
PA4
PA6
PA7
PC5
PB1
PE7
VSS
PA5
PC4
PB0
PB2
PE8
PE9
PE10
PB10
VCAP
VSS
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 40

~~~~text
Package top view
13
11
60
75
69
90
37
45
PE2
PE3
PE4
PE6
PC13
PC15-OSC32_OUT
NRST
PC2
PE5
PH15
PC14-OSC32_IN
VSS
PH1-OSC_OUT
PC1
PH4
PH5
PA1
PH0-OSC_IN
PC0
PC3
VREF-
PA0
PA2
VREF+
VSS
PH3
PA12
PA10
PA8
PC8
PD15
PA13
PA11
PA9
PC9
PC6
PC7
PD14
PB12
PA3
VSS
PA5
PA7
PC5
PB1
PE8
PE11
PA4
PA6
PC4
PB0
PE7
PE10
PE13
PB10
VSS
PB2
PE9
PE12
PE14
PE15
VSS
PB9
PH2-BOOT0
PB6
PB4
PD6
PD3
PB8
PB7
PB5
PD7
PD4
PD1
PC11
PA15
PB3
PD5
PD2
PD0
PC10
PA14
PC12
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 41

~~~~text
4.2 Pin description
Pin name Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name.
_t Tamper I/O
_f I/O fm+ capable
_u I/O with USB function
Pin functions
Alternate functions Functions selected through GPIOx_AFR registers
Additional functions Functions directly selected/enabled through peripheral registers
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 42

~~~~text
Pin type I/O structure Notes Alternate functions Additional functions
- - 1 1 1 1 1 1 PE2 I/O FT - TRACECLK, LPTIM1_IN2, SPI3_SCK/I2S3_CK, EVENTOUT -
SPI3_NSS/I2S3_WS,
SPI3_MISO/I2S3_SDI,
USART1_CK, EVENTOUT
TIM15_CH2, SPI3_MOSI/
USART1_NSS, EVENTOUT
- - 2 2 2 - 3 7 PC13 I/O FT_t (2)(3) FDCAN1_TX, EVENTOUT
RTC_TS, WKUP4
2 2 3 3 3 - 4 8 PC14-OSC32_IN (OSC32_IN) I/O FT (2) TIM12_CH1, FDCAN1_RX, EVENTOUT OSC32_IN
OSC32_OUT
(OSC32_OUT)
I/O FT (2) TIM12_CH2, EVENTOUT OSC32_OUT
- - - - - - 7 11 VDD S - - - -
2 2 5 5 5 5 8 12 PH0-OSC_IN (PH0) I/O FT_f - I2C1_SDA, EVENTOUT OSC_IN
3 3 6 6 6 6 9 13 PH1-OSC_OUT (PH1) I/O FT_f - I2C1_SCL, EVENTOUT OSC_OUT
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 43

~~~~text
Pin type I/O structure Notes Alternate functions Additional functions
- - - - 8 8 11 15 PC0 I/O FT_a - SPI2_RDY, TIM16_BKIN, EVENTOUT ADC1_IN8
- - - - 9 9 12 16 PC1 I/O FT_ta - TRACED0, SPI2_MOSI/ I2S2_SDO, EVENTOUT
SPI2_MISO/I2S2_SDI,
- - - - 11 11 14 18 PC3 I/O FT_a -
SPI2_MOSI/I2S2_SDO,
- - 8 8 12 12 15 20 VREF- S - - - -
5 5 9 9 13 13 16 21 VREF+ S - - - -
USART2_CTS/USART2_NSS,
UART4_TX, SPI2_NSS/I2S2_WS,
7 7 11 11 15 15 19 24 PA1 I/O FT_ta -
SPI2_NSS/I2S2_WS, SPI3_MOSI/
COMP1_OUT, EVENTOUT
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 44

~~~~text
Pin type I/O structure Notes Alternate functions Additional functions
I2S3_SDO, SPI1_NSS/I2S1_WS,
SPI3_NSS/I2S3_WS,
11 11 15 15 21 21 25 30 PA5 I/O FT_a -
TIM8_CH1N, SPI1_SCK/
I2S1_CK, SPI2_SCK/I2S2_CK,
USART1_CTS/USART1_NSS,
TIM8_BKIN, SPI1_MISO/
SPI2_MISO/I2S2_SDI,
TIM16_CH1N, COMP1_OUT,
TIM8_CH3N, SPI3_SCK/
I2S3_CK, SPI2_NSS/I2S2_WS,
USART3_RX, COMP1_OUT,
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 45

~~~~text
SPI2_SCK/I2S2_CK, SPI3_MOSI/
- - - - - - - 43 PE12 I/O FT - TIM1_CH3N, COMP1_OUT, EVENTOUT -
SPI2_SCK/I2S2_CK,
I2C2_SDA, SPI2_NSS/I2S2_WS,
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 46

~~~~text
SPI2_SCK/I2S2_CK,
USART3_CTS/USART3_NSS,
USART3_NSS, UART4_RX,
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 47

~~~~text
SPI2_SCK/I2S2_CK,
USART2_TX, SPI2_NSS/
USART1_CTS/USART1_NSS,
23 23 34 34 46 46 58 72 PA13 (JTMS/ SWDIO) I/O FT (4) JTMS/SWDIO, COMP1_OUT, EVENTOUT -
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 48

~~~~text
- - 36 36 48 48 60 75 VDD S - - - -
SPI1_NSS/I2S1_WS, SPI3_NSS/
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 49

~~~~text
27 27 40 40 56 56 70 90 PB4 (NJTRST) I/O FT_f (4)
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 50

~~~~text
- 32 45 45 61 61 75 95 PB8 I/O FT_f -
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 51

~~~~text
PA3 - TIM2_CH4 TIM5_CH4 LPUART1_TX TIM15_CH2 SPI2_NSS/ I2S2_WS SPI3_MOSI/ I2S3_SDO USART2_RX - - - - - - COMP1_OUT EVENTOUT
PA13 JTMS/SWDIO - - - - - - - - - - - - - COMP1_OUT EVENTOUT
Port B
PB1 - TIM1_CH3N TIM5_CH4 TIM8_CH3N SPI3_SCK/ I2S3_CK SPI2_NSS/ I2S2_WS - USART3_RX - - - - - - COMP1_OUT EVENTOUT
Pinouts/ballouts, pin description, and alternate functions
~~~~

### Count supplement page 52

~~~~text
Port B
PC5 - TIM1_CH4N - TIM8_BKIN2 - - - - - - TIM16_CH1N - - - COMP1_OUT EVENTOUT
Port D
~~~~

### Count supplement page 53

~~~~text
Port D
Port E
PE12 - TIM1_CH3N - - - - - - - - - - - - COMP1_OUT EVENTOUT
Port H
~~~~

### Count supplement page 54

~~~~text
represent the mean value plus or minus three times the standard deviation (mean ± 3σ).
5.1.3 Typical curves
The loading conditions used for pin parameter measurement are shown in Figure 11.
Figure 11. Pin loading conditions
~~~~

### Count supplement page 55

~~~~text
Each power supply pair must be decoupled with filtering ceramic capacitors as shown in the following figures.
logic
n x VSS
n x VDD
VREF+
VREF-
VREF
100 nF
4.7 μF + n x 100 nF
~~~~

### Count supplement page 56

~~~~text
VDDX - VSS External main supply voltage (including VDD, VDDA and VREF+) −0.3 4.0 V
~~~~

### Count supplement page 57

~~~~text
See Section 6.9: Package thermal characteristics for application
appropriate thermal resistance and package. Power dissipation
3. If TA is lower, higher PD values are allowed as long as TJ does not exceed TJmax (see Section 6.9: Package thermal characteristics).
~~~~

### Count supplement page 59

~~~~text
under the ambient temperature and supply voltage conditions summarized in Section 5.3.1.
tS_vrefint(1)(2) ADC sampling time when reading the internal reference voltage - 4.3 - - µs
supply voltage conditions summarized in Section 5.3.1: General operating conditions. If not specified otherwise,
~~~~

### Count supplement page 60

~~~~text
90°C
144 11.5 12.00 13.50 14.50 17.00 18.50
48 4.1 4.35 5.75 7.15 9.45 11.00
144 9.4 10.00 11.50 12.50 15.00 16.50
48 4.0 4.35 5.70 7.05 9.35 11.00
144 9.3 9.80 11.00 12.50 15.00 16.50
48 3.4 3.60 5.05 6.40 8.70 10.50
Code in SRAM2, ICACHE 2-WAY 11.50 78.00
144 2.05 2.35 3.95 5.50 8.05 10.00
48 5.30 5.60 7.00 8.40 11.00 12.50
~~~~

### Count supplement page 64

~~~~text
5.3.7 Wake-up time from low-power modes and voltage scaling transition times
The wake-up times given in the table below are the latency between the event and the execution of the first user
~~~~

### Count supplement page 65

~~~~text
fHSE_ext User external clock source frequency
VHSEH OSC_IN input pin high-level voltage Digital mode (HSEYBYP = 1, HSEEXT = 1) 0.7 ×  VDD - VDD
VHSEL OSC_IN input pin low-level voltage Digital mode (HSEYBYP = 1, HSEEXT = 1) VSS - 0.3 ×  VDD
tw(HSEH)(1)
tw(HSEL)(1) OSC_IN high or low time Digital mode (HSEYBYP = 1, HSEEXT = 1) 7 - - ns
VHSE_ext_PP(2) OSC_IN peak-to-peak amplitude
VHSE_ext OSC_IN input range 0 - VDD
tw(HSEH)
tw(HSEL)
VHSE
~~~~

### Count supplement page 66

~~~~text
fLSE_ext User external clock source frequency External digital/analog clock - 32.768 1000 kHz
VLSEH Digital OSC_IN input high level External digital clock 0.7 VDD - VDD
VLSEL OSC32_IN input pin low level voltage External digital clock VSS - 0.3 VDD
tw(LSEH)/tw(LSEL) OSC32_IN high or low time External digital clock 250 - - ns
Vlsw_H Analog low swing OSC_IN high level External analog low swing clock 0.6 1.225
VVlsw_L Analog low swing OSC_IN low level External analog low swing clock 0.35 0.8
STM32
tf(LSE) tW(LSE)
IL
TLSE
ttr(LSE) tW(LSE)
fLSE_ext
~~~~

### Count supplement page 67

~~~~text
5.3.8.3 High-speed external clock generated from a crystal/ceramic resonator
The high-speed external (HSE) clock can be supplied with a 4 to 48 MHz crystal/ceramic resonator oscillator. All
the information given in this paragraph are based on design simulation results obtained with typical external
manufacturer for more details on the resonator characteristics (frequency, package, accuracy).
RF Feedback resistor - - 200 - kΩ
tSU(3) Start-up time VDD is stabilized - 2 - ms
2. This consumption level occurs during the first 2/3 of the tSU(HSE) startup time.
3. tSU(HSE) is the startup time measured from the moment it is enabled (by software) to a stabilized 8 MHz oscillation is reached. This value is
Note: For information on selecting the crystal, refer to the application note 'Oscillator design guide for STM8AF/AL/S,
STM32 MCUs and MPUs' (AN2867).
REXT
CL1
CL2
~~~~

### Count supplement page 68

~~~~text
information given in this paragraph are based on design simulation results obtained with typical external
tSU(2) Startup time VDD is stabilized - 2 - s
2. tSU is the startup time measured from the moment it is enabled (by software) to a stabilized 32.768k Hz oscillation is reached. This value is
Note: For information on selecting the crystal, refer to the application note 'Oscillator design guide for STM8AF/AL/S,
amplifier
CL1
CL2
~~~~

### Count supplement page 69

~~~~text
USER TRIMMING Coverage positive 80 steps 5.2% 8% -
tsu(HSI)(3)
NT jitter(2) Next transition jitter(7).
Per jitter(2) Period Jitter standard deviation On HSIS 15
7. Jitter measurements are performed without clock source activated in parallel. Typical value is standard deviation, Maximum
8. Jitter measurements are performed without clock source activated in parallel. Typical value is standard deviation, Maximum
~~~~

### Count supplement page 71

~~~~text
tsu(PSI)(4)
µAPSI oscillator power consumption 100 MHz - 95 -
NT jitter(3) Next transition jitter(6)
~~~~

### Count supplement page 73

~~~~text
kHzTJ = -40 to 130°C 29.4(2) 33.6(2)
tsu(LSI)(3) LSI oscillator startup time - - 80 130
Year1 Kcycle at TJ = 85 °C 30
~~~~

### Count supplement page 75

~~~~text
1. Refer to the EMI radiated test section of the application note EMC design guide for STM8, STM32 and Legacy MCUs (AN1709).
2. Refer to the EMI level classification section of the application note EMC design guide for STM8, STM32 and Legacy MCUs (AN1709).
(3 parts × (n+1) supply pins). This test conforms to the ANSI/JEDEC standard.
~~~~

### Count supplement page 76

~~~~text
or other functional failure (for example reset occurrence or oscillator frequency deviation).
mAInjected current on PB13, PB14, PB15, PD8, PD9, PD10, PD11, PD12, PD13, PE0, and PE1 pins 0 N/A
Injected current on all other pins 5 N/A
~~~~

### Count supplement page 77

~~~~text
Note: For information on GPIO configuration, refer to the application note STM32 GPIO configuration for hardware
RPU Weak pull-up equivalent resistor(7) VIN = VSS 30 40 50
ITotal_Ileak_max = 10 μA + [number of I/Os where VIN is applied on the pad] × Ilkg max.
~~~~

### Count supplement page 78

~~~~text
relaxed VOL/VOH). PC14, PC15 are limited in source capability: +3 mA shared between the I/Os.
maximum rating specified in Section 5.2: Absolute maximum ratings:
~~~~

### Count supplement page 80

~~~~text
MHzC = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V - 4
nsC = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V - 46
MHzC = 30 pF, 2.7 V≤ VDD ≤ 3.6 V - 12
nsC = 30 pF, 2.7 V≤ VDD ≤ 3.6 V - 17
MHzC = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V - 50
nsC = 30 pF, 2.7 V≤ VDD ≤ 3.6 V - 6
MHzC = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V - 96
nsC = 30 pF, 2.7 V ≤ VDD ≤ 3.6 V - 4
~~~~

### Count supplement page 81

~~~~text
r(IO)outt f(IO)outt
~~~~

### Count supplement page 82

~~~~text
VVREF+
SMP =
VAIN Conversion voltage range - 0 - VREF+ V
~~~~

### Count supplement page 83

~~~~text
CADC
N-bits resolution tS + 1.5 + N
ET Total unadjusted error - 4 5.7
EO Offset error - ±2.5 ±5
EG Gain error - 2.6 6
ED Differential linearity error -1 - 1.3
EL Integral linearity error -3 ±2.5 3
~~~~

### Count supplement page 84

~~~~text
2.25Msps (Ts= 69 ns, SMP = 2.5 cycles)
2Msps (Ts= 125 ns, SMP = 4.5 cycles)
1.714Msps (Ts= 208 ns, SMP = 7.5 cycles)
Valid sampling time (ns)
2.25Msps (Ts = 125 ns, SMP = 4.5 cycles)
Valid sampling time (ns)
~~~~

### Count supplement page 85

~~~~text
3Msps (Ts= 69 ns, SMP = 2.5 cycles)
Valid sampling time (ns)
3Msps (Ts= 125 ns, SMP = 4.5 cycles)
~~~~

### Count supplement page 86

~~~~text
(1) Example of an actual transfer curve
(2) Ideal transfer curve
n = ADC resolution
ET = total unadjusted error: maximum deviation
between the actual and ideal transfer curves
EO = offset error: maximum deviation between the first
actual transition and the first ideal one
EG = gain error: deviation between the last ideal
transition and the last actual one
ED = differential linearity error: maximum deviation
between actual steps and the ideal one
EL = integral linearity error: maximum deviation between
2n-1
(1/2n)*VREF+
2n-2
2n-3
1 LSB ideal
(or                 )][1LSB =
2n
2n
(2/2n)*VREF+
(3/2n)*VREF+
(4/2n)*VREF+
(5/2n)*VREF+
(6/2n)*VREF+
(7/2n)*VREF+
(2n-3/2n)*VREF+
(2n-2/2n)*VREF+
(2n-1/2n)*VREF+
(2n/2n)*VREF+
Cparasitic(2) Ilkg(3) CADC
RADC
(2): Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the
pad capacitance (refer to Section 5.3.14: I/O port characteristics for the value of the pad capacitance). A high
(3): Refer to Section 5.3.14: I/O port characteristics for the values of Ilkg.
(4): Refer to Section 5.1.6: Power supply scheme.
~~~~

### Count supplement page 87

~~~~text
VVREF+ Positive reference voltage - 2.5 - VDDA
~~~~

### Count supplement page 90

~~~~text
2. Difference between the value measured at Code i and the value measured at Code i on a line drawn between Code 0 and last Code 4095.
VVIN Comparator input voltage range - 0 - VDDA
~~~~

### Count supplement page 91

~~~~text
1. Refer to Section 5.3.5: Embedded voltage reference.
The parameters given in Section 5.3.21, Table 62, and Section 5.3.21 are specified by design, not tested in
~~~~

### Count supplement page 92

~~~~text
Note: For the values in this table, the exact timings still depend on the phasing of the APB interface clock versus the LSI clock, so that there is
measured timing. For tSU_OD, this can be mitigated by increasing the corresponding SCL low duration in the
tSU_OD SDA data setup time in open drain mode Controller 2.7 V ≤ VDDIOX ≤ 3.6 V 22(1) ns
~~~~

### Count supplement page 93

~~~~text
Section 5.3.14: I/O port characteristics for the I²C I/Os characteristics.
th(NSS) NSS hold time Slave mode 2 - -
tw(CKH)
tw(CKL)
~~~~

### Count supplement page 94

~~~~text
th(RX)
th(RX) Slave mode 1 - -
tv(TX) Data output valid time
th(TX) Data output hold time Slave mode 9 - -
th(TX) Data output hold time Master mode 0.5 - -
tw(CKH)
tw(CKL)
CPHA=0
CPOL=0
CPHA=0
CPOL=1
CPHA=1
CPOL=0
CPHA=1
CPOL=1
tv(TX) th(TX)
th(RX)
CPHA=0
CPOL=0
CPOL=1
th(RX)
tw(CKL)
tw(CKH)
1/fCK th(NSS)
tv(TX)
Next bits IN
Last bit OUT
First bit OUT Next bits OUT
th(TX)
Last bit IN
~~~~

### Count supplement page 95

~~~~text
MHzSlave receiver mode 100
th(NSS) NSS hold time 1 - -
tw(SCKH), tw(SCKL) SCK high and low time Master mode TPLCK - 1 TPLCK TPLCK + 1
tsu(MI)
tsu(SI) Slave mode 2 - -
th(MI)
th(SI) Slave mode 1.5 - -
ta(SO) Data output access time Slave mode 12 13.5 15.5
tdis(SO) Data output disable time Slave mode 6.5 8.5 10.5
tv(SO) Data output valid time
th(SO)
th(MO) Master mode 0 - -
~~~~

### Count supplement page 96

~~~~text
Figure 32. SPI timing diagram - slave mode and CPHA = 0
CPHA=0
CPOL=0
CPOL=1
tsu(SI) th(SI)
tw(SCKL)
tw(SCKH)
tc(SCK) th(NSS)
tdis(SO)
ta(SO) tv(SO)
Next bits IN
Last bit OUT
First bit OUT Next bits OUT
th(SO)
Last bit IN
Figure 33. SPI timing diagram - slave mode and CPHA = 1
th(SI)
tc(SCK)
tw(SCKH)
tw(SCKL)
ta(SO) tv(SO)
tdis(SO)
tsu(SI)
CPHA=1
CPOL=0
CPHA=1
CPOL=1
First bit OUT Next bits OUT Last bit OUT
First bit IN Last bit INNext bits IN
th(SO)
~~~~

### Count supplement page 97

~~~~text
tc(SCK)
tw(SCKH)
tw(SCKL)
CPHA=0
CPOL=0
CPHA=0
CPOL=1
CPHA=1
CPOL=0
CPHA=1
CPOL=1
tv(MO) th(MO)
~~~~

### Count supplement page 98

~~~~text
Refer to Section 5.3.14: I/O port characteristics: I/O port characteristics for more details on the input/output
2. No external termination series resistors are required on USB_DP (D+) and USB_DM (D-). The matching impedance is already included in
~~~~

### Count supplement page 99

~~~~text
CPHA=0
CPOL=0
CPOL=1
tsu(SI) th(SI)
tw(SCKL)
tw(SCKH)
tc(SCK) th(NSS)
tdis(SO)
ta(SO) tv(SO)
~~~~

### Count supplement page 100

~~~~text
tc(SCK)
CPOL=0
CPOL=1
~~~~

### Count supplement page 101

~~~~text
6 Package information
(TN1433) available on www.st.com, for the location of pin 1 / ball A1 as well as the location and orientation of the
marking areas versus pin 1 / ball A1.
Parts marked as "ES", "E" or accompanied by an engineering sample notification letter, are not yet qualified and
A WLCSP simplified marking example (if any) is provided in the corresponding package information subsection.
Package information
~~~~

### Count supplement page 102

~~~~text
6.2 LQFP32 package information (5V)
This LQFP is a 32-pin, 7 x 7 mm, low-profile quad flat package.
5V_LQFP32_ME_V1
GAUGE PLANE
B
B SECTION B-B
H
L
R1
R2
SECTION B-B
b
b1
c c1
BASE METAL
E1
BOTTOM VIEW
TOP VIEW
aaa C A-B D
4x N/4 TIPS
bbb H A-B D 4x
D 1/4
E 1/4
ddd C A-B D
A2
(13)(N – 4)x e
0.05 ccc C
A1
b
D 1/4
(2)(5) D1
D
D (3)
E
AA
B
E 1/4
E 1/4
(L1)
Package information
~~~~

### Count supplement page 103

~~~~text
A1(12.) 0.05 - 0.15 0.0020 - 0.0059
A2 1.35 1.40 1.45 0.0531 0.0551 0.0571
b(9.)(11.) 0.30 0.37 0.45 0.0118 0.0146 0.0177
b1(11.) 0.30 0.35 0.40 0.0118 0.0128 0.0157
c1(11.) 0.09 - 0.16 0.0035 - 0.0063
D(4.) 9.00 BSC 0.3543 BSC
D1(2.)(5.) 7.00 BSC 0.2756 BSC
e 0.80 BSC 0.0315 BSC
E(4.) 9.00 BSC 0.3543 BSC
E1(2.)(5.) 7.00 BSC 0.2756 BSC
L 0.45 0.60 0.75 0.0177 0.0236 0.0295
L1 1.00 REF 0.0394 REF
R1 0.08 - - 0.0031 - -
R2 0.08 - 0.20 0.0031 - 0.0079
aaa(1.)(7.)(15.) 0.20 0.0079
bbb(1.)(7.)(15.) 0.20 0.0079
ccc(1.)(7.)(15.) 0.10 0.0039
ddd(1.)(7.)(15.) 0.20 0.0079
Package information
~~~~

### Count supplement page 104

~~~~text
2. The top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at the seating datum plane C.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is “0.25
mm” per side. D1 and E1 are maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
9. Dimension b does not include a dambar protrusion. Allowable dambar protrusion shall not cause the lead
width to exceed the maximum “b” dimension by more than 0.08 mm. Dambar cannot be located on the lower
10. The exact shape of each corner is optional.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. N is the number of terminal positions for the specified body size.
5V_LQFP32_FP_V4
Package information
~~~~

### Count supplement page 105

~~~~text
6.3 UFQFPN32 package information (A0B8)
D2
e
E2
Le
BOTTOM VIEW
PIN 1 identifier
Circular arc shape
SEATING PLANE
DETAIL A
DETAIL A
PIN 1 IDENTIFIER
E
D
A0B8_UFQFPN32_ME_V4
fff C A B
fff C A B
b
bbb C A B
ddd C
R0.20
eee C
A1
A3
ccc C
A1
A3
B
Package information
~~~~

### Count supplement page 106

~~~~text
A1(5) 0.00 - 0.05 0.000 - 0.0020
A3(6) - 0.15 - - 0.0060 -
b(7) 0.18 0.25 0.30 0.0071 0.010 0.0118
D(8)(9) 5.00 BSC 0.1969 BSC
D2 3.50 3.60 3.70 0.139 0.143 0.147
E(8)(9) 5.00 BSC 0.1969 BSC
E2 3.50 3.60 3.70 0.139 0.143 0.147
e(9) - 0.50 - - 0.02 -
L 0.30 - 0.50 0.0119 - 0.0199
R 0.09 - - 0.004 - -
3. UFQFPN stands for Ultra thin Fine pitch Quad Flat Package No lead: A ≤ 0.60mm / Fine pitch e ≤ 1.00mm.
5. A1 is the vertical distance from the bottom surface of the plastic body to the nearest metallized package feature.
7. Dimension b applies to metallized terminal. If the terminal has the optional radius on the other end of the terminal, the
dimension b must not be measured in that radius area.
8. Dimensions D and E do not include mold protrusion, not to exceed 0,15mm.
aaa 0.15 0.006
bbb 0.10 0.004
ccc 0.10 0.004
ddd 0.05 0.002
Package information
~~~~

### Count supplement page 107

~~~~text
aaa The bilateral profile tolerance that controls the position of the plastic body sides. The centres of the profile zones are defined by the basic dimensions D and E.
bbb The tolerance that controls the position of the terminals with respect to Datums A and B. The centre of the tolerance zone for each terminal is defined by basic dimension e as related to datums A and B.
ddd The tolerance that controls the position of the terminals to each other. The centres of the profile zones are defined by basic dimension e.
eee The unilateral tolerance located above the seating plane wherein the bottom surface of all terminals must be located = coplanarity
fff The tolerance that controls the position of the exposed metal heat feature. The centre of the tolerance zone is the data defined by the centrelines of the package body
A0B8_UFQFPN32_FP_V1A0B8_FP_V2
Package information
~~~~

### Count supplement page 108

~~~~text
B
B SECTION B-B
H
L
R1
R2
SECTION B-B
b
b1
c c1
BASE METAL
aaa C A-B D
4x N/4 TIPS
bbb H A-B D 4x
ddd C A-B D(12)
(13)(N – 4)x e
E 1/4
A2
b
E1
D1
E
B
AA
BOTTOM VIEW
(L1)
~~~~

### Count supplement page 109

~~~~text
A2 1.35 1.40 1.45 0.0531 0.0551 0.0571
b(9.)(11.) 0.17 0.22 0.27 0.0067 0.0087 0.0106
b1(11.) 0.17 0.20 0.23 0.0067 0.0079 0.0090
c1(11.) 0.09 - 0.16 0.0035 - 0.0063
D1(4.)(5.) 7.00 BSC 0.2756 BSC
E1(4.)(5.) 7.00 BSC 0.2756 BSC
L1 1.00 REF 0.0394 REF
R1 0.08 - - 0.0031 - -
R2 0.08 - 0.20 0.0031 - 0.0079
3. Datums A-B and D to be determined at datum plane H.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is “0.25
9. Dimension “b” does not include dambar protrusion. Allowable dambar protrusion shall not cause the lead width
to exceed the maximum “b” dimension by more than 0.08 mm. Dambar cannot be located on the lower radius
~~~~

### Count supplement page 111

~~~~text
6.5 UFQFPN48 package information (A0B9)
DT_A0B9_UFQFPN48_ME_V5
(see FIG.2)
D BA
(see FIG.2)
x4
2 x R
DETAIL C
~~~~

### Count supplement page 112

~~~~text
b 0.18 0.25 0.30 0.0071 0.0098 0.0118
DT_A0B9_UFQFPN48_FP_V3
~~~~

### Count supplement page 113

~~~~text
6.6 LQFP64 package information (5W)
5W_LQFP64_ME_V1
aaa C A-B D
bbb H A-B D 4x
A2 A1 (12) b ddd C A-B D ccc
(3) A B (3) (5)
AA
R1
R2
b1
c c1
BASE METAL
(L1)
~~~~

### Count supplement page 116

~~~~text
6.7 LQFP80 package information (9X)
9X_LQFP80_ME_V2
BASE METAL
ddd C A-B D0.05 b
~~~~

### Count supplement page 119

~~~~text
6.8 LQFP100 package information (1L)
1L_LQFP100_ME_DT_V5
aaa C A-BD bbb H A-B D
A2 A1 b aaa C A-BD ccc C
EE1
~~~~

### Count supplement page 122

~~~~text
• PD max is the sum of PINT max and PI/O max:
PD max = PINT max + PI/O max
PI/O max = VOL × IOL + VDDIOx − VOH × IOH
~~~~

### Count supplement page 123

~~~~text
Example: STM32 C 562 K E T 6 J TR
562 = STM32C562xx with FDCAN
Blank = Standard pinout
J = Alternative pinout for LQFP64
~~~~

### Count supplement page 126

~~~~text
Contents
~~~~

### Count supplement page 127

~~~~text
3.29.2 Embedded Trace Macrocell™ ..............................................35
~~~~
