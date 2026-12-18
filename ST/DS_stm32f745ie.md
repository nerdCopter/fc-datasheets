![Image](DS_stm32f745ie_artifacts/image_000000_03c4d3e47f83a524b7fc07232946b578b0435737e2ed284e93a983330007948a.png)

## STM32F745xx STM32F746xx

ARM ® -based Cortex ® -M7 32b MCU+FPU, 462DMIPS, up to 1MB Flash/320+16+ 4KB RAM, USB OTG HS/FS, ethernet, 18 TIMs, 3 ADCs, 25 com itf, cam &amp; LCD

## Datasheet - production data

LQFP100 (14x14 mm)

LQFP144 (20x20 mm)

LQFP176 (24x24 mm)

LQFP208 (28x28 mm)

UFBGA176 (10x10 mm) TFBGA216 (13x13 mm) TFBGA100 (8x8 mm)

![Image](DS_stm32f745ie_artifacts/image_000001_07e0b3e426385d6c73a3c918c149e3b2b59040082aae5a0b51712b8e505fd64f.png)

WLCSP143 (4.5x5.8 mm)

- General-purpose DMA: 16-stream DMA controller with FIFOs and burst support
- Debug mode
- Cortex ® -M7 Trace Macrocell™
- SWD &amp; JTAG interfaces
- Up to 168 I/O ports with interrupt capability - Up to 164 fast I/Os up to 108 MHz
- Up to 25 communication interfaces
- Up to 166 5 V-tolerant I/Os
- Up to 4× I 2 C interfaces (SMBus/PMBus)
- Up to 4x USARTs/4 UARTs (27 Mbit/s, ISO7816 interface, LIN, IrDA, modem control)
- Up to 6 SPIs (up to 50 Mbit/s), 3x with muxed simplex I 2 S for audio class accuracy via internal audio PLL or external clock
- 2 x SAIs (serial audio interface)
- 2 × CANs (2.0B active) and SDMMC interface
- SPDIFRX interface
- HDMI-CEC
- USB 2.0 full-speed device/host/OTG controller with on-chip PHY
- Advanced connectivity
- USB 2.0 high-speed/full-speed device/host/OTG controller with dedicated DMA, on-chip full-speed PHY and ULPI
- 10/100 Ethernet MAC with dedicated DMA:
- 8- to 14-bit parallel camera interface up to 54 Mbyte/s
- supports IEEE 1588v2 hardware, MII/RMII
- True random number generator
- CRC calculation unit
- RTC: subsecond accuracy, hardware calendar
- 96-bit unique ID

## Table 1. Device summary

| Reference   | Part number                                                                                                                      |
|-------------|----------------------------------------------------------------------------------------------------------------------------------|
| STM32F745xx | STM32F745IE, STM32F745VE, STM32F745VG, STM32F745ZE, STM32F745ZG, STM32F745IG                                                     |
| STM32F746xx | STM32F746BE, STM32F746BG, STM32F746IE, STM32F746IG, STM32F746NE, STM32F746NG, STM32F746VE, STM32F746VG, STM32F746ZE, STM32F746ZG |

## Features

- Includes ST state-of-the-art patented technology
- 462 DMIPS/2.14 DMIPS/MHz (Dhrystone 2.1), and DSP instructions.
- Core: Arm ® 32-bit Cortex ® -M7 CPU with FPU, adaptive real-time accelerator (ART Accelerator™) and L1-cache: 4-Kbyte data cache and 4-Kbyte instruction cache, allowing 0-wait state execution from embedded flash memory and external memories, frequency up to 216 MHz, MPU,
- Memories
- Up to 1 Mbyte of flash memory
- 1024 bytes of OTP memory
- SRAM: 320 Kbytes (including 64 Kbytes of data TCM RAM for critical real-time data) + 16 Kbytes of instruction TCM RAM (for critical real-time routines) + 4 Kbytes of backup SRAM (available in the lowest power modes)
- Flexible external memory controller with up to 32-bit data bus: SRAM, PSRAM, SDRAM/LPSDR SDRAM, NOR/NAND memories
- Dual mode Quad-SPI
- LCD parallel interface, 8080/6800 modes
- LCD-TFT controller up to XGA resolution with dedicated Chrom-ART Accelerator™ for enhanced graphic content creation (DMA2D)
- Clock, reset and supply management
- 1.7 V to 3.6 V application supply and I/Os
- POR, PDR, PVD and BOR
- Dedicated USB power
- 4-to-26 MHz crystal oscillator
- Internal 16 MHz factory-trimmed RC (1% accuracy)
- 32 kHz oscillator for RTC with calibration
- Internal 32 kHz RC with calibration
- Sleep, Stop and Standby modes
- Low-power
- VBAT supply for RTC, 32×32-bit backup registers + 4 Kbytes of backup SRAM
- 3×12-bit, 2.4 MSPS ADC: up to 24 channels and 7.2 MSPS in triple interleaved mode
- 2×12-bit D/A converters
- Up to 18 timers: up to thirteen 16-bit (1x lowpower 16-bit timer available in Stop mode) and two 32-bit timers, each with up to 4 IC/OC/PWM or pulse counter and quadrature (incremental) encoder input. All 15 timers running up to 216 MHz. 2x watchdogs, SysTick timer

DS10916 Rev 5

## Contents

|   1 | Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                  | . . . . . .                                                                                                                                                     | . . . . . . . . . 12                              |
|-----|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
|   2 | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . . . . 13                                  |
|     | 2.1                                                                                           | Full compatibility throughout the family . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . 15                            |
|   3 | Functional overview . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | . . . .                                                                                                                                                         | . . . . . . . . . 19                              |
|     | 3.1                                                                                           | Arm ® Cortex ® -M7 with FPU . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . 19                            |
|     | 3.2                                                                                           | Memory protection unit . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . 19                            |
|     | 3.3                                                                                           | Embedded flash memory . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . . . . . . . . . . 20                            |
|     | 3.4                                                                                           | CRC (cyclic redundancy check) calculation unit . . . . . . . . .                                                                                                | . . . . . . . . . . 20                            |
|     | 3.5                                                                                           | Embedded SRAM . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . . . . . . . . . . 20                            |
|     | 3.6                                                                                           | AXI-AHB bus matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . 20                            |
|     | 3.7                                                                                           | DMA controller (DMA) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . . . . . . . . . 21                            |
|     | 3.8                                                                                           | Flexible memory controller (FMC) . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . 22                            |
|     | 3.9                                                                                           | Quad-SPI memory interface (QUADSPI) . . . . . . . . . . . . . . .                                                                                               | . . . . . . . . . . 23                            |
|     | 3.10                                                                                          | LCD-TFT controller . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                              | . . . . . . . . . . 23                            |
|     | 3.11                                                                                          | Chrom-ART Accelerator™ (DMA2D) . . . . . . . . . . . . . . . . . .                                                                                              | . . . . . . . . . . 23                            |
|     | 3.12                                                                                          | Nested vectored interrupt controller (NVIC) . . . . . . . . . . . . .                                                                                           | . . . . . . . . . . 24                            |
|     | 3.13                                                                                          | External interrupt/event controller (EXTI) . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . 24                            |
|     | 3.14                                                                                          | Clocks and startup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                              | . . . . . . . . . . 24                            |
|     | 3.15                                                                                          | Boot modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                            | . . . . . . . . . . 25                            |
|     | 3.16                                                                                          | Power supply schemes . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . . . . . . . . . 25                            |
|     | 3.17                                                                                          | Power supply supervisor . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . 26                            |
|     |                                                                                               | 3.17.1 Internal reset ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                            | . . . . . . . . . . . . 26                        |
|     |                                                                                               | 3.17.2 Internal reset OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . . . 27                        |
|     | 3.18                                                                                          | Voltage regulator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . 28                            |
|     |                                                                                               | 3.18.1 Regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | . . . . . . . . . . . . 28                        |
|     |                                                                                               | 3.18.2 Regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3.18.3 Regulator ON/OFF and internal reset ON/OFF availability             | . . . . . . . . . . . . 29 . . . . . . . . . . 32 |
|     | 3.19                                                                                          | Real-time backup SRAM and backup registers                                                                                                                      |                                                   |
|     |                                                                                               | clock (RTC),                                                                                                                                                    | . . . . . . . . . . 32                            |
|     | 3.20 3.21                                                                                     | Low-power modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . operation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 33 . . . . . . . . . . 34                       |

3.21 VBAT operation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34

![Image](DS_stm32f745ie_artifacts/image_000002_c802102eab9954c442d13bd005f686fdf236d09ce3985709a169325090ad237b.png)

|     | 3.22                                                                                                   | Timers and watchdogs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . - 3.22.1                                                      | Timers and watchdogs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . - Advanced-control timers (TIM1, TIM8) . . . . .              | 34 - . . . . . . . . . . . . . . . . . . . . 36   |
|-----|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
|     | 3.22                                                                                                   | 3.22.2                                                                                                                                           | General-purpose timers (TIMx) . . . . . . . . . . .                                                                                              | . . . . . . . . . . . . . . . . . . . . 36        |
|     | 3.22                                                                                                   | 3.22.3                                                                                                                                           | Basic timers TIM6 and TIM7 . . . . . . . . . . . . .                                                                                             | . . . . . . . . . . . . . . . . . . . . 37        |
|     | 3.22                                                                                                   | 3.22.4                                                                                                                                           | Low-power timer (LPTIM1) . . . . . . . . . . . . . .                                                                                             | . . . . . . . . . . . . . . . . . . . . 37        |
|     | 3.22                                                                                                   | 3.22.5                                                                                                                                           | Independent watchdog . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . . . . . . . . . . . . 37        |
|     | 3.22                                                                                                   | 3.22.6                                                                                                                                           | Window watchdog . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . . . . . . . . . . . 37        |
|     | 3.22                                                                                                   | 3.22.7                                                                                                                                           | SysTick timer . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . . . . . . . . . . . . . . . . . . . 37        |
|     | 3.23                                                                                                   | Inter-integrated circuit interface (I 2 C) . . . . . . . . . . . . . . . . . . . . . .                                                           | Inter-integrated circuit interface (I 2 C) . . . . . . . . . . . . . . . . . . . . . .                                                           | . . . . . . 38                                    |
|     | 3.24                                                                                                   | Universal synchronous/asynchronous receiver transmitters (USART) . .                                                                             | Universal synchronous/asynchronous receiver transmitters (USART) . .                                                                             | 39                                                |
|     | 3.25                                                                                                   | Serial peripheral interface (SPI)/inter-integrated sound interfaces (I2S)                                                                        | Serial peripheral interface (SPI)/inter-integrated sound interfaces (I2S)                                                                        | . 40                                              |
|     | 3.26                                                                                                   | Serial audio interface (SAI) . . . . . . . . . .                                                                                                 | . . . . . . .                                                                                                                                    | . . . . . . . . . . . . . . . . . . 40            |
|     | 3.27                                                                                                   | SPDIFRX Receiver Interface (SPDIFRX) . . . . . . . . . . . . . . . . . . . . . .                                                                 | SPDIFRX Receiver Interface (SPDIFRX) . . . . . . . . . . . . . . . . . . . . . .                                                                 | . . . 41                                          |
|     | 3.28                                                                                                   | Audio PLL (PLLI2S) . . . . . . . . . . . . . . . . .                                                                                             | . . . . . .                                                                                                                                      | . . . . . . . . . . . . . . . . . . 41            |
|     | 3.29                                                                                                   | Audio and LCD PLL(PLLSAI) . . . . . . . . . .                                                                                                    | . . . . . .                                                                                                                                      | . . . . . . . . . . . . . . . . . . 42            |
|     | 3.30                                                                                                   | SD/SDIO/MMC card host interface (SDMMC) . . . . . . . . . .                                                                                      | SD/SDIO/MMC card host interface (SDMMC) . . . . . . . . . .                                                                                      | . . . . . . . . . . . 42                          |
|     | 3.31                                                                                                   | Ethernet MAC interface with dedicated DMA and IEEE 1588 support . .                                                                              | Ethernet MAC interface with dedicated DMA and IEEE 1588 support . .                                                                              | . 42                                              |
|     | 3.32                                                                                                   | Controller area network (bxCAN) . . . . . . . .                                                                                                  | . . . . .                                                                                                                                        | . . . . . . . . . . . . . . . . . . 43            |
|     | 3.33                                                                                                   | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . .                                                                       | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . .                                                                       | . . . . 43                                        |
|     | 3.34                                                                                                   | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . .                                                                           | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . .                                                                           | . . . . . 43                                      |
|     | 3.35                                                                                                   | High-definition multimedia interface (HDMI) - consumer electronics control (CEC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | High-definition multimedia interface (HDMI) - consumer electronics control (CEC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . 44                                        |
|     | 3.36                                                                                                   | Digital camera interface (DCMI) . . . . . . . . . . . . .                                                                                        | .                                                                                                                                                | . . . . . . . . . . . . . . . . . . 44            |
|     | 3.37                                                                                                   | True Random number generator (RNG) . . . . . . . . . . . . . . . . .                                                                             | True Random number generator (RNG) . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . 44                                |
|     | 3.38                                                                                                   | General-purpose input/outputs (GPIOs) . . . . . . . . . . .                                                                                      | General-purpose input/outputs (GPIOs) . . . . . . . . . . .                                                                                      | . . . . . . . . . . . . . . . 45                  |
|     | 3.39                                                                                                   | Analog-to-digital converters (ADCs) . . . .                                                                                                      | . . . . . . .                                                                                                                                    | . . . . . . . . . . . . . . . . . . 45            |
|     | 3.40                                                                                                   | Temperature sensor . . . . .                                                                                                                     | . . . . . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . . . . . . . . . . . 45            |
|     | 3.41                                                                                                   | Digital-to-analog converter (DAC) . . .                                                                                                          | . . . . . . . . .                                                                                                                                | . . . . . . . . . . . . . . . . . . 45            |
|     | 3.42                                                                                                   | Serial wire JTAG debug port (SWJ-DP) . . . . . . . . . . . . . . .                                                                               | Serial wire JTAG debug port (SWJ-DP) . . . . . . . . . . . . . . .                                                                               | . . . . . . . . . . . 46                          |
|     | 3.43                                                                                                   | Embedded Trace Macrocell™ . .                                                                                                                    | . . . . . . . . . . . . .                                                                                                                        | . . . . . . . . . . . . . . . . . . 46            |
| 4 5 | Pinouts and pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . Memory | mapping                                                                                                                                          | . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                  | 47 109                                            |

![Image](DS_stm32f745ie_artifacts/image_000003_3da71873cdbd598e486b31580f1dd9aa855c40fda56dfc1601212554d0b3a9a2.png)

5

| 6   |   Electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . .                                                                                          | . . . 118   |
|-----|------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|-------------|
|     |                                                                                      6.1 | Parameter conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . .                                                                                    | . . . .118  |
|     |                                                                                          | 6.1.1                                                                                    | Minimum and maximum values . . . . . . . . . . . . . . . . . . . . . . . . . .               | . . . . 118 |
|     |                                                                                          | 6.1.2                                                                                    | Typical values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . 118 |
|     |                                                                                          | 6.1.3                                                                                    | Typical curves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . 118 |
|     |                                                                                          | 6.1.4                                                                                    | Loading capacitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . 118 |
|     |                                                                                          | 6.1.5                                                                                    | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . 118 |
|     |                                                                                          | 6.1.6                                                                                    | Power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . 119 |
|     |                                                                                          | 6.1.7                                                                                    | Current consumption measurement . . . . . . . . . . . . . . . . . . . . . .                  | . . . . 120 |
|     |                                                                                      6.2 | Absolute maximum ratings . . . . . . . . .                                               | . . . . . . . . . . . . . . . . . . . . . . .                                                | . . . 120   |
|     |                                                                                      6.3 | Operating conditions . . . . . . . . . . . . .                                           | . . . . . . . . . . . . . . . . . . . . . . .                                                | . . . 122   |
|     |                                                                                          | 6.3.1                                                                                    | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . 122 |
|     |                                                                                          | 6.3.2                                                                                    | VCAP1/VCAP2 external capacitor . . . . . . . . . . . . . . . . . . . . . . . .               | . . . . 124 |
|     |                                                                                          | 6.3.3                                                                                    | Operating conditions at power-up / power-down (regulator ON) .                               | . . . . 125 |
|     |                                                                                          | 6.3.4                                                                                    | Operating conditions at power-up / power-down (regulator OFF)                                | . . . . 125 |
|     |                                                                                          | 6.3.5                                                                                    | Reset and power control block characteristics . . . . . . . . . . . . . .                    | . . . . 125 |
|     |                                                                                          | 6.3.6                                                                                    | Over-drive switching characteristics . . . . . . . . . . . . . . . . . . . . . .             | . . . . 127 |
|     |                                                                                          | 6.3.7                                                                                    | Supply current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . 127 |
|     |                                                                                          | 6.3.8                                                                                    | Wake-up time from low-power modes . . . . . . . . . . . . . . . . . . . . .                  | . . . . 145 |
|     |                                                                                          | 6.3.9                                                                                    | External clock source characteristics . . . . . . . . . . . . . . . . . . . . . .            | . . . . 146 |
|     |                                                                                          | 6.3.10                                                                                   | Internal clock source characteristics . . . . . . . . . . . . . . . . . . . . . .            | . . . . 151 |
|     |                                                                                          | 6.3.11                                                                                   | PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . 152 |
|     |                                                                                          | 6.3.12                                                                                   | PLL spread spectrum clock generation (SSCG) characteristics .                                | . . . . 155 |
|     |                                                                                          | 6.3.13                                                                                   | Memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . 157 |
|     |                                                                                          | 6.3.14                                                                                   | EMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . 159 |
|     |                                                                                          | 6.3.15                                                                                   | Absolute maximum ratings (electrical sensitivity) . . . . . . . . . . . .                    | . . . . 160 |
|     |                                                                                          | 6.3.16                                                                                   | I/O current injection characteristics . . . . . . . . . . . . . . . . . . . . . . .          | . . . . 161 |
|     |                                                                                          | 6.3.17                                                                                   | I/O port characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . 162 |
|     |                                                                                          | 6.3.18                                                                                   | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . 168 |
|     |                                                                                          | 6.3.19                                                                                   | TIM timer characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . 169 |
|     |                                                                                          | 6.3.20                                                                                   | RTC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . 169 |
|     |                                                                                          | 6.3.21                                                                                   | 12-bit ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . 169 |
|     |                                                                                          | 6.3.22                                                                                   | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . .             | . . . . 175 |
|     |                                                                                          | 6.3.23                                                                                   | VBAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . 175 |
|     |                                                                                          | 6.3.24                                                                                   | Reference voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . 175 |
|     |                                                                                          | 6.3.25                                                                                   | DAC electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . 176 |
|     |                                                                                          | 6.3.26                                                                                   | Communications interfaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . 178 |

![Image](DS_stm32f745ie_artifacts/image_000004_a1c7a23db0b25de4e8fa2c3c25807abf26bccc7bf8c0aac1e03313c150e2c1fa.png)

|          |                                                                                                | 6.3.27                                                                                                                                           | FMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . 193   |
|----------|------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
|          |                                                                                                | 6.3.28                                                                                                                                           | Quad-SPI interface characteristics . . . . . . . . . . . . . . . . . . . . .                                                                     | . . . . . . 214   |
|          |                                                                                                | 6.3.29                                                                                                                                           | Camera interface (DCMI) timing specifications . . . . . . . . . . . .                                                                            | . . . . . . 216   |
|          |                                                                                                | 6.3.30                                                                                                                                           | LCD-TFT controller (LTDC) characteristics . . . . . . . . . . . . . . .                                                                          | . . . . . . 217   |
|          |                                                                                                | 6.3.31                                                                                                                                           | SD/SDIO MMC card host interface (SDMMC) characteristics .                                                                                        | . . . . . . 219   |
| 7        | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | . . . . . 221     |
|          | 7.1                                                                                            | Device marking . . . .                                                                                                                           | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                            | . . . . . 221     |
|          | 7.2                                                                                            | LQFP100, 14 x 14 mm low-profile quad flat package information                                                                                    | LQFP100, 14 x 14 mm low-profile quad flat package information                                                                                    | . . . . . 222     |
|          | 7.3                                                                                            | TFBGA100, 8 x 8 x 0.8 mm thin fine-pitch ball grid array package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | .                                                                                                                                                | . . . . . 224     |
|          | 7.4                                                                                            | WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package information . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . .                                                                                                                                              | . . . . . 227     |
|          | 7.5                                                                                            | LQFP144, 20 x 20 mm low-profile quad flat package information                                                                                    | LQFP144, 20 x 20 mm low-profile quad flat package information                                                                                    | . . . . . 230     |
|          | 7.6                                                                                            | LQFP176, 24 x 24 mm low-profile quad flat package information                                                                                    | LQFP176, 24 x 24 mm low-profile quad flat package information                                                                                    | . . . . . 232     |
|          | 7.7                                                                                            | LQFP208, 28 x 28 mm low-profile quad flat package information .                                                                                  | LQFP208, 28 x 28 mm low-profile quad flat package information .                                                                                  | . . . . 235       |
|          | 7.8                                                                                            | UFBGA 176+25, 10 x 10 x 0.65 mm ultra thin-pitch ball grid array package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | UFBGA 176+25, 10 x 10 x 0.65 mm ultra thin-pitch ball grid array package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . 238     |
|          | 7.9                                                                                            | TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . .                                                                                                                                          | . . . . . 240     |
|          | 7.10                                                                                           | Thermal characteristics .                                                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . . . . 242     |
| 8        | Ordering information . . . . . . . . . . . . .                                                 | Ordering information . . . . . . . . . . . . .                                                                                                   | . . . . . . . . . . . . . . . . . . . .                                                                                                          | . . . . . 243     |
| Appendix | A                                                                                              | Recommendations when using internal reset OFF . . .                                                                                              | . . .                                                                                                                                            | . . . . . 244     |
|          | A.1 Operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | A.1 Operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                   | A.1 Operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                   | . . . . . 244     |
| 9        | Important security notice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | Important security notice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | Important security notice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . 245     |
| Revision | history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | . . . . . .                                                                                                                                      | . . . . . 246     |

![Image](DS_stm32f745ie_artifacts/image_000005_d406b36c0447c7a6e70728ad56533091dbcc30898f4324203ee58ec63a65735b.png)

5

## List of tables

| Table 1.   | Device summary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . 1   |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| Table 2.   | STM32F745xx and STM32F746xx features and peripheral counts . . . . . . . . . . . . .                                                                                                                                                                | . . . . . 15 .  |
| Table 3.   | Voltage regulator configuration mode versus device operating mode . . . . . . . . . . .                                                                                                                                                             | . . . . 29      |
| Table 4.   | Regulator ON/OFF and internal reset ON/OFF availability . . . . . . . . . . . . . . . . . . . .                                                                                                                                                     | . . . . . 32    |
| Table 5.   | Voltage regulator modes in Stop mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                            | . . . . . 33    |
| Table 6.   | Timer feature comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                  | . . . . . 35    |
| Table 7.   | I2C implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . 38    |
| Table 8.   | USART implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                    | . . . . . 39    |
| Table 9.   | Legend/abbreviations used in the pinout table . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                             | . . . . . 55    |
| Table 10.  | STM32F745xx and STM32F746xx pin and ball definition . . . . . . . . . . . . . . . . . . . .                                                                                                                                                         | . . . . . 55    |
| Table 11.  | FMC pin definition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                            | . . . . . 75    |
| Table 12.  | STM32F745xx and STM32F746xx alternate function mapping . . . . . . . . . . . . . . . .                                                                                                                                                              | . . . . . 78    |
| Table 13.  | STM32F745xx and STM32F746xx register boundary addresses . . . . . . . . . . . . . . .                                                                                                                                                               | . . . . 110     |
| Table 14.  | STM32F745xx and STM32F746xx register boundary addresses . . . . . . . . . . . . . . .                                                                                                                                                               | . . . . 114     |
| Table 15.  | Voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . 120     |
| Table 16.  | Current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . 121     |
| Table 17.  | Thermal characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . 121     |
| Table 18.  | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                    | . . . . 122     |
| Table 19.  | Limitations depending on the operating power supply range . . . . . . . . . . . . . . . . . .                                                                                                                                                       | . . . . 124     |
| Table 20.  | VCAP1/VCAP2 operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                            | . . . . 125     |
| Table 21.  | Operating conditions at power-up / power-down (regulator ON) . . . . . . . . . . . . . . .                                                                                                                                                          | . . . . 125     |
| Table 22.  | Operating conditions at power-up / power-down (regulator OFF) . . . . . . . . . . . . . . .                                                                                                                                                         | . . . . 125     |
| Table 23.  | Reset and power control block characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                               | . . . . 126     |
| Table 24.  | Over-drive switching characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                      | . . . . 127     |
| Table 25.  | Typical and maximum current consumption in Run mode, code with data processing running from ITCM RAM, regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . . . . 128     |
| Table 26.  | Typical and maximum current consumption in Run mode, code with data processing running from flash memory (ART ON except prefetch / L1-cache ON) or SRAM on AXI (L1-cache ON), regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . 129     |
| Table 27.  | Typical and maximum current consumption in Run mode, code with data processing running from flash memory or SRAM on AXI (L1-cache disabled), regulator ON . .                                                                                       | . . . . 130     |
| Table 28.  | Typical and maximum current consumption in Run mode, code with data processing running from flash memory on ITCM interface (ART disabled), regulator ON . . . . .                                                                                   | . . . . 131     |
| Table 29.  | Typical and maximum current consumption in Run mode, code with data processing running from flash memory (ART ON except prefetch / L1-cache ON) or SRAM on AXI (L1-cache ON), regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . 132     |
| Table 30.  | Typical and maximum current consumption in Sleep mode, regulator ON . . . . . . . .                                                                                                                                                                 | . . . . 133     |
| Table 31.  | Typical and maximum current consumption in Sleep mode, regulator OFF . . . . . . .                                                                                                                                                                  | . . . . 133     |
| Table 32.  | Typical and maximum current consumptions in Stop mode . . . . . . . . . . . . . . . . . . .                                                                                                                                                         | . . . . 134     |
| Table 33.  | Typical and maximum current consumptions in Standby mode . . . . . . . . . . . . . . . .                                                                                                                                                            | . . . . 135     |
| Table 34.  | Typical and maximum current consumptions in VBAT mode . . . . . . . . . . . . . . . . . . .                                                                                                                                                         | . . . . 136     |
| Table 35.  | Switching output I/O current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                            | . . . . 140     |
| Table 36.  | Peripheral current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                      | . . . . 142     |
| Table 37.  | Low-power mode wake-up timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                          | . . . . 145     |
| Table 38.  | High-speed external user clock characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                            | . . . . 146     |
| Table 39.  | Low-speed external user clock characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                             | . . . . 147     |
| Table 40.  | HSE 4-26 MHz oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                         | . . . . 148     |
| Table 41.  | LSE oscillator characteristics (fLSE = 32.768 kHz) . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                              | . . . . 149     |

![Image](DS_stm32f745ie_artifacts/image_000006_a1c7a23db0b25de4e8fa2c3c25807abf26bccc7bf8c0aac1e03313c150e2c1fa.png)

| Table 42.           | HSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . . . . . . . . . . . . . . . . 151                                 |
|---------------------|-----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| Table 43.           | LSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . . . . . . . . . . . . . . . . 152                                 |
| Table 44.           | Main PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . . . . . . . . . . . . . . . . 152                                 |
| Table 45.           | PLLI2S characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . . . . . . . . . . . . . . . . 153                                 |
| Table 46.           | PLLISAI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . . . . . . . . 154                                 |
| Table 47.           | SSCG parameters constraint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                | . . . . . . . . . . . . . . . . 155                                 |
| Table 48.           | Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                              | . . . . . . . . . . . . . . . . 157                                 |
| Table 49.           | Flash memory programming . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                | . . . . . . . . . . . . . . . . 157                                 |
| Table 50.           | Flash memory programming with VPP . . . . . . . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . . . . . . . 158                                 |
| Table 51.           | Flash memory endurance and data retention . . . . . . . . . . . . . . . . . .                                         | . . . . . . . . . . . . . . . . 159                                 |
| Table 52.           | EMS characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . . . . . . . . 159                                 |
| Table 53.           | EMI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                       | . . . . . . . . . . . . . . . . 160                                 |
| Table 54.           | ESD absolute maximum ratings . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . . . 161                                 |
| Table 55.           | Electrical sensitivities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                      | . . . . . . . . . . . . . . . . 161                                 |
| Table 56.           | I/O current injection susceptibility . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . . . . . . . . . . . . . . . . 162                                 |
| Table 57.           | I/O static characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . . . . . . . . . . . . . . . . 162                                 |
| Table 58.           | Output voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                              | . . . . . . . . . . . . . . . . 165                                 |
| Table 59.           | I/O AC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . . . . . . . . . . . . . . . . 166                                 |
| Table 60.           | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . . . . . . . . . . . . . . . . 168                                 |
| Table 61.           | TIMx characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . . . . . . . . . . . . . . . . 169                                 |
| Table 62.           | RTC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . . . . . . . . 169                                 |
| Table 63.           | ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . . . . . . . . 169                                 |
| Table 64.           | ADC static accuracy at fADC = 18 MHz . . . . . . . . . . . . . . . . . . . . . . .                                    | . . . . . . . . . . . . . . . . 171                                 |
| Table 65.           | ADC static accuracy at fADC = 30 MHz . . . . . . . . . . . . . . . . . . . . . . .                                    | . . . . . . . . . . . . . . . . 171                                 |
| Table 66.           | ADC static accuracy at fADC = 36 MHz . . . . . . . . . . . . . . . . . . . . . . .                                    | . . . . . . . . . . . . . . . . 172                                 |
| Table 67.           | ADC dynamic accuracy at fADC = 18 MHz - limited test conditions .                                                     | . . . . . . . . . . . . . . . . 172                                 |
| Table 68.           | ADC dynamic accuracy at fADC = 36 MHz - limited test conditions . . . . . . . . . . . . . .                           | . . . . . . . . . . . . . . . . 172                                 |
| Table 69.           | Temperature sensor characteristics . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . 175                                 |
| Table 70.           | Temperature sensor calibration values . . . . . . . . . . . . . . . . . . . . . . .                                   | . . . . . . . . . . . . . . . . 175                                 |
| Table 71.           | VBAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . .                               | . . . . . . . . . . . . . . . . 175                                 |
| Table 72.           | internal reference voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . . . . . . . . . . . . . . . . 175                                 |
| Table 73.           | Internal reference voltage calibration values . . . . . . . . . . . . . . . . . .                                     | . . . . . . . . . . . . . . . . 176                                 |
| Table 74.           | DAC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . . . . . . . . 176                                 |
| Table 75.           | Minimum I2CCLK frequency in all I2C modes . . . . . . . . . . . . . . . . .                                           | . . . . . . . . . . . . . . . . 178                                 |
| Table 76.           | I2C analog filter characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . . . . . . . . . . . . . . . . 179                                 |
| Table 77.           | SPI dynamic characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                             | . . . . . . . . . . . . . . . . 180                                 |
| Table 78.           | I 2 S dynamic characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . . . . . . . . . . . . . . . . 183                                 |
| Table 79.           | SAI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                       | . . . . . . . . . . . . . . . . 185                                 |
| Table 80.           | USB OTG full speed startup time . . . . . . . . . . . . . . . . . . . . . . . . . . .                                 | . . . . . . . . . . . . . . . . 187                                 |
| Table 81.           | USB OTG full speed DC electrical characteristics . . . . . . . . . . . . . .                                          | . . . . . . . . . . . . . . . . 187                                 |
| Table 82.           | USB OTG full speed electrical characteristics . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . . . . . . . 188                                 |
| Table 83.           | USB HS DC electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . . . 188 189                             |
| Table 85.           | USB HS clock timing parameters . . . . . . . . . . . . . . . . . . . . . . . . . .                                    | . . . . . . . . . . . . . . . .                                     |
| Table 84.           | . Dynamic characteristics: USB ULPI . . . . . . . . . . . . . . . . . . . . . . . . .                                 | . . . . . . . . . . . . . . . . 190                                 |
| Table 86.           | Dynamics characteristics: Ethernet MAC signals for SMI . . . . . . . . .                                              | . . . . . . . . . . . . . . . . 191                                 |
| Table 87.           | Dynamics characteristics: Ethernet MAC signals for RMII . . . . . . . .                                               | . . . . . . . . . . . . . . . . 191                                 |
| Table 88.           | Dynamics characteristics: Ethernet MAC signals for MII . . . . . . . . .                                              | . . . . . . . . . . . . . . . . 192                                 |
| Table 89.           | Asynchronous non-multiplexed SRAM/PSRAM/NOR read timings .                                                            | . . . . . . . . . . . . . . . . 195 timings . . . . . . . . . . 195 |
| Table 90.           | Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT                                                              | 196                                                                 |
| Table 91. Table 92. | Asynchronous non-multiplexed SRAM/PSRAM/NOR write timings . Asynchronous non-multiplexed SRAM/PSRAM/NOR write - NWAIT | . . . . . . . . . . . . . . . . timings . . . . . . . . . . 197     |
| Table 93.           | Asynchronous multiplexed PSRAM/NOR read timings . . . . . . . . . . .                                                 | . . . . . . . . . . . . . . . . 198                                 |

![Image](DS_stm32f745ie_artifacts/image_000007_3da71873cdbd598e486b31580f1dd9aa855c40fda56dfc1601212554d0b3a9a2.png)

8

| Table 94.   | Asynchronous multiplexed PSRAM/NOR read-NWAIT timings . . . . . . . . . .                                                                                                   | . . . . . . . . . . 198   |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| Table 95.   | Asynchronous multiplexed PSRAM/NOR write timings . . . . . . . . . . . . . . . .                                                                                            | . . . . . . . . . . 199   |
| Table 96.   | Asynchronous multiplexed PSRAM/NOR write-NWAIT timings . . . . . . . . . .                                                                                                  | . . . . . . . . . . 200   |
| Table 97.   | Synchronous multiplexed NOR/PSRAM read timings . . . . . . . . . . . . . . . . .                                                                                            | . . . . . . . . . . 202   |
| Table 98.   | Synchronous multiplexed PSRAM write timings . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . . . . . . . . . . 204   |
| Table 99.   | Synchronous non-multiplexed NOR/PSRAM read timings . . . . . . . . . . . . . .                                                                                              | . . . . . . . . . . 205   |
| Table 100.  | Synchronous non-multiplexed PSRAM write timings . . . . . . . . . . . . . . . . . .                                                                                         | . . . . . . . . . . 207   |
| Table 101.  | Switching characteristics for NAND flash read cycles . . . . . . . . . . . . . . . . .                                                                                      | . . . . . . . . . . 209   |
| Table 102.  | Switching characteristics for NAND flash write cycles . . . . . . . . . . . . . . . . .                                                                                     | . . . . . . . . . . 210   |
| Table 103.  | SDRAM read timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . . . . . . . . . . 212   |
| Table 104.  | LPSDR SDRAM read timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                            | . . . . . . . . . . 212   |
| Table 105.  | SDRAM write timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . . . . . . . . . . 213   |
| Table 106.  | LPSDR SDRAM write timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | . . . . . . . . . . 214   |
| Table 107.  | Quad-SPI characteristics in SDR mode . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . 214   |
| Table 108.  | Quad-SPI characteristics in DDR mode . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . 215   |
| Table 109.  | DCMI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . . . . . . . . . . 216   |
| Table 110.  | LTDC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | . . . . . . . . . . 217   |
| Table 111.  | Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V . . .                                                                                                   | . . . . . . . . . . 220   |
| Table 112.  | Dynamic characteristics: eMMC characteristics, VDD=1.71V to 1.9V . . . . .                                                                                                  | . . . . . . . . . . 220   |
| Table 113.  | LQPF100, 14 x 14 mm 100-pin low-profile quad flat package mechanical data                                                                                                   | . . . . . . . . 222       |
| Table 114.  | TFBGA100, 8 x 8 × 0.8 mm thin fine-pitch ball grid array package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              | . . . . . . . . . . 224   |
| Table 115.  | TFBGA100 recommended PCB design rules (0.8 mm pitch BGA) . . . . . . . .                                                                                                    | . . . . . . . . . . 226   |
| Table 116.  | WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . 227   |
| Table 117.  | WLCSP143 recommended PCB design rules . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . . . . . . . . . . 229   |
| Table 118.  | LQFP144, 20 x 20 mm, 144-pin low-profile quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . 230   |
| Table 119.  | LQFP176, 24 x 24 mm, 176-pin low-profile quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . 232   |
| Table 120.  | LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . 235   |
| Table 121.  | UFBGA 176+25, 10 × 10 × 0.65 mm ultra thin fine-pitch ball grid array package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . 238   |
| Table 122.  | UFBGA176+25 recommended PCB design rules (0.65 mm pitch BGA) . . .                                                                                                          | . . . . . . . . . . 239   |
| Table 123.  | TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . 240   |
| Table 124.  | TFBGA216 recommended PCB design rules (0.8 mm pitch BGA) . . . . . . . .                                                                                                    | . . . . . . . . . . 241   |
| Table 125.  | Package thermal characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                         | . . . . . . . . . . 242   |
| Table 126.  | Ordering information scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                         | . . . . . . . . . . 243   |
| Table 127.  | Limitations depending on the operating power supply range . . . . . . . . . . . .                                                                                           | . . . . . . . . . . 244   |
| Table 128.  | Document revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . 246   |

![Image](DS_stm32f745ie_artifacts/image_000008_348ff834b9d09dbdad243bfccbb8a78e0220be7a379b328f79ffd47954ffe692.png)

## List of figures

| Figure 1.   | Compatible board design for LQFP100 package . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . . . . . . . . 17    |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| Figure 2.   | STM32F745xx and STM32F746xx block diagram . . . . . . . . . . . . . .                                                                                  | . . . . . . . . . . . . . . . . . 18    |
| Figure 3.   | STM32F745xx and STM32F746xx AXI-AHB bus matrix architecture                                                                                            | . . . . . . . . . . . . . . . 21        |
| Figure 4.   | VDDUSB connected to VDD power supply . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . . . . . . . . 26    |
| Figure 5.   | VDDUSB connected to external power supply . . . . . . . . . . . . . . . . .                                                                            | . . . . . . . . . . . . . . . . . 26    |
| Figure 6.   | Power supply supervisor interconnection with internal reset OFF . . . . . . . . . . . . . . . . . . . .                                                | . . . . . . . . . . . . . . . . . 27 .  |
| Figure 7.   | PDR_ON control with internal reset OFF . . .                                                                                                           | . . . . . . . . . . . . . . . . 28      |
| Figure 8.   | Regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                        | . . . . . . . . . . . . . . . . . 30    |
| Figure 9.   | Startup in regulator OFF: slow VDD slope - power-down reset risen after VCAP_1/VCAP_2 stabilization . . . . . . .                                      | . . . . . . . . . . . . . . . . . 31    |
| Figure 10.  | Startup in regulator OFF mode: fast VDD slope - power-down reset risen before VCAP_1/VCAP_2 stabilization . . . . .                                    | . . . . . . . . . . . . . . . . . 31    |
| Figure 11.  | STM32F74xVx LQFP100 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . . . . . . . . . . . . . . . . . 47 .  |
| Figure 12.  | STM32F74xVx TFBGA100 ballout . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . . 48      |
| Figure 13.  | STM32F74xZx WLCSP143 ballout . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . . . 49 50 |
| Figure 14.  | STM32F74xZx LQFP144 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . . . . . . . . . . . . . . . . .       |
| Figure 15.  | STM32F74xIx LQFP176 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . . . . . . . . . . . . . . . . . 51    |
| Figure 16.  | STM32F74xBx LQFP208 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . . . 52    |
| Figure 17.  | STM32F74xIx UFBGA176 ballout . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . . . 53    |
| Figure 18.  | STM32F74xNx TFBGA216 ballout . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . . . 54    |
| Figure 19.  | Memory map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . . . . . . . . . . . . . . . 109     |
| Figure 20.  | Pin loading conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . . . . . . . . . . . . . . . 118     |
| Figure 21.  | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . . . . . . . . . . . . . . . 118     |
| Figure 22.  | Power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . 119     |
| Figure 23.  | Current consumption measurement scheme . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . . . . . . . 120     |
| Figure 24.  | External capacitor CEXT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . 124     |
| Figure 25.  | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in low drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . .         |
| Figure 26.  | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in medium low drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | 137 . . . . . . . . . . . . . . . . 137 |
| Figure 27.  | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in medium high drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . . . . . 138     |
| Figure 28.  | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in high drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . . . . . 138     |
| Figure 29.  | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in high medium drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . . . . . 139     |
| Figure 30.  | High-speed external clock source AC timing diagram . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . . 147     |
| Figure 31.  | Low-speed external clock source AC timing diagram . . . . . . . . . . . .                                                                              | . . . . . . . . . . . . . . . . 148     |
| Figure 32.  | Typical application with an 8 MHz crystal . . . . . . . . . . . . . . . . . . . . .                                                                    | . . . . . . . . . . . . . . . . 149     |
| Figure 33.  | Typical application with a 32.768 kHz crystal . . . . . . . . . . . . . . . . . .                                                                      | . . . . . . . . . . . . . . . . 150     |
| Figure 34.  | HSI deviation versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . . . . . . . . . . . . . 151     |
| Figure 35.  | LSI deviation versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . . . . . . . . . . . . . . . . 152     |
| Figure 36.  | PLL output clock waveforms in center spread mode . . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . . 156     |
| Figure 37.  | PLL output clock waveforms in down spread mode . . . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . . 157     |
| Figure 38.  | FT I/O input characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . . . . . . . . . . . . . . . . 164     |
| Figure 39.  | I/O AC characteristics definition . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . . . . . . . . . . . . . . . . 167     |
| Figure 40.  | Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . .                                                                        | . . . . . . . . . . . . . . . . 168     |
| Figure 41.  | ADC accuracy characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . . . . . . . . . . . . . . . . 173     |

![Image](DS_stm32f745ie_artifacts/image_000009_64424687b6f43a297227981cedfe9d59f4e80b49ff4032284f9e22a154109a77.png)

11

| Figure 42.            | Typical connection diagram using the ADC . . . . . . . . . . . . . . . . . . . . .                                                                                                                      | . . . . . . . . . . . . . . 173                                 |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Figure 43.            | Power supply and reference decoupling (VREF+ not connected to                                                                                                                                           | . . . . . . . . . . . . . 174                                   |
| Figure 44.            | VDDA) Power supply and reference decoupling (VREF+ connected to VDDA) . .                                                                                                                               | . . . . . . . . . . . . . . 174                                 |
| Figure 45.            | 12-bit buffered /non-buffered DAC . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . . . . . 178                                 |
| Figure 46.            | SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . . . . . . 181                                 |
| Figure 47.            | SPI timing diagram - slave mode and CPHA = 1 . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . . . . . . 182                                 |
| Figure 48.            | SPI timing diagram - master mode . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                | . . . . . . . . . . . . . . 182                                 |
| Figure 49.            | I 2 S target timing diagram (Philips protocol) (1) . . . . . . . . . . . . . . . . . . .                                                                                                                | . . . . . . . . . . . . . . 184                                 |
| Figure 50.            | I 2 S controller timing diagram (Philips protocol) (1) . . . . . . . . . . . . . . . . .                                                                                                                | . . . . . . . . . . . . . . 184                                 |
| Figure 51.            | SAI master timing waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                             | . . . . . . . . . . . . . . 186                                 |
| Figure 52.            | SAI slave timing waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . . . . . 186                                 |
| Figure 53.            | USB OTG full speed timings: definition of data signal rise and fall time                                                                                                                                | . . . . . . . . . . . . . . 188                                 |
| Figure 54.            | ULPI timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . . . 189                                 |
| Figure 55.            | Ethernet SMI timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                             | . . . . . . . . . . . . . . 190                                 |
| Figure 56.            | Ethernet RMII timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . . . . . 191                                 |
| Figure 57.            | Ethernet MII timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                           | . . . . . . . . . . . . . . 192                                 |
| Figure 58.            | Asynchronous non-multiplexed SRAM/PSRAM/NOR read waveforms                                                                                                                                              | . . . . . . . . . . . . . . 194                                 |
| Figure 59.            | Asynchronous non-multiplexed SRAM/PSRAM/NOR write waveforms                                                                                                                                             | . . . . . . . . . . . . . . 196                                 |
| Figure 60.            | Asynchronous multiplexed PSRAM/NOR read waveforms . . . . . . . . . .                                                                                                                                   | . . . . . . . . . . . . . . 197                                 |
| Figure 61.            | Asynchronous multiplexed PSRAM/NOR write waveforms . . . . . . . . .                                                                                                                                    | . . . . . . . . . . . . . . 199                                 |
| Figure 62.            | Synchronous multiplexed NOR/PSRAM read timings . . . . . . . . . . . . .                                                                                                                                | . . . . . . . . . . . . . . 201                                 |
| Figure 63.            | Synchronous multiplexed PSRAM write timings . . . . . . . . . . . . . . . . . .                                                                                                                         | . . . . . . . . . . . . . . 203                                 |
| Figure 64.            | Synchronous non-multiplexed NOR/PSRAM read timings . . . . . . . . . .                                                                                                                                  | . . . . . . . . . . . . . . 205                                 |
| Figure 65.            | Synchronous non-multiplexed PSRAM write timings . . . . . . . . . . . . . .                                                                                                                             | . . . . . . . . . . . . . . 206                                 |
| Figure 66.            | NAND controller waveforms for read access . . . . . . . . . . . . . . . . . . . .                                                                                                                       | . . . . . . . . . . . . . . 208                                 |
| Figure 67.            | NAND controller waveforms for write access . . . . . . . . . . . . . . . . . . . .                                                                                                                      | . . . . . . . . . . . . . . 208                                 |
| Figure 68.            | NAND controller waveforms for common memory read access . . . . . .                                                                                                                                     | . . . . . . . . . . . . . . 209                                 |
| Figure 69.            | NAND controller waveforms for common memory write access . . . . . .                                                                                                                                    | . . . . . . . . . . . . . . 209                                 |
| Figure 70.            | SDRAM read access waveforms (CL = 1) . . . . . . . . . . . . . . . . . . . . . .                                                                                                                        | . . . . . . . . . . . . . . 211                                 |
| Figure 71.            | SDRAM write access waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                  | . . . . . . . . . . . . . . 213                                 |
| Figure 72.            | Quad-SPI timing diagram - SDR mode . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                    | . . . . . . . . . . . . . . 216                                 |
| Figure 73.            | Quad-SPI timing diagram - DDR mode . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                      | . . . . . . . . . . . . . . 216                                 |
| Figure 74.            | DCMI timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                         | . . . . . . . . . . . . . . 217                                 |
| Figure 75.            | LCD-TFT horizontal timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . . . . 218                                 |
| Figure 76.            | LCD-TFT vertical timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . . . . . 218                                 |
| Figure 77.            | SDIO high-speed mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . . . . . . . . . . . . . . 219 . . . . . . . . . . . . . . 219 |
| Figure 78.            | SD default mode . LQFP100, 14 x 14 .                                                                                                                                                                    | . . . . . . . . . . . . . . 222                                 |
| Figure 79. Figure 80. | mm 100-pin low-profile quad flat package outline LQFP100, 14 x 14 mm, 100-pin low-profile quad flat package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 223                                                             |
| Figure 81.            | . . TFBGA100, 8 × 8 × 0.8 mm thin fine-pitch ball grid array . .                                                                                                                                        | . . . . . . . . . . . . . .                                     |
| Figure 82.            | package outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . TFBGA100, 8 x 8 x 0.8 mm thin fine-pitch ball grid array                                              | . . . . . . . . . . . . . . 224                                 |
|                       | package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . . . . . 225                                 |
| Figure 83.            | WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                      | . . . . . . . . . . . . . . 227                                 |
| Figure 84.            | WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                  | . . . . . . . . . . . . . . 228                                 |
| Figure 85.            | WLCSP143, 0.4 mm pitch wafer level chip scale package top view example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | . . . . . . . . . . . . . . 229                                 |
| Figure 86. Figure     | LQFP144, 20 x 20 mm, 144-pin low-profile quad flat package outline . 20 x 20 mm, 144-pin low-profile quad flat package                                                                                  | . . . . . . . . . . . . . 230                                   |
| 87.                   | LQFP144,                                                                                                                                                                                                | .                                                               |

![Image](DS_stm32f745ie_artifacts/image_000010_a1c7a23db0b25de4e8fa2c3c25807abf26bccc7bf8c0aac1e03313c150e2c1fa.png)

|            | recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . . . . . 231   |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| Figure 88. | LQFP176, 24 x 24 mm, 176-pin low-profile quad flat package outline .                                                                                                        | . . . . . . . . . . . . . . 232   |
| Figure 89. | LQFP176, 24 x 24 mm, 176-pin low-profile quad flat package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                  | . . . . . . . . . . . . . . 234   |
| Figure 90. | LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package outline .                                                                                                        | . . . . . . . . . . . . . . 235   |
| Figure 91. | LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                  | . . . . . . . . . . . . . . 237   |
| Figure 92. | UFBGA 176+25, 10 × 10 × 0.65 mm ultra thin fine-pitch ball grid array package outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . 238   |
| Figure 93. | UFBGA176+25, 10 x 10 x 0.65 mm, ultra fine-pitch ball grid array package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . . . . . . . . . . . . . . 239   |
| Figure 94. | TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array package outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . . . . . 240   |
| Figure 95. | TFBGA216, 13 x 13 x 0.8 mm thin fine-pitch ball grid array package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . . . . . . . . . . . . . . 241   |

![Image](DS_stm32f745ie_artifacts/image_000011_659a41867ecc2a5d86cb66b29f247e1c44a871b546354bb0653d0370c53d0810.png)

11

## 1 Introduction

This datasheet provides the ordering information and mechanical device characteristics of the STM32F750x8 microcontrollers.

This document should be ready in conjunction with the STM32F75xxx and STM32F74xxx advanced Arm ® -based 32-bit MCUs reference manual (RM0385). The reference manual is available from the STMicroelectronics website www.st.com.

For information on the Arm ®(a) Cortex ® -M7 core, refer to the Cortex ® -M7 technical reference manual available from the http://www.arm.com website.

For information on the device errata with respect to the datasheet and reference manual, refer to the STM32xxx errata sheet (ES334), available on the STMicroelectronics website www.st.com.

![Image](DS_stm32f745ie_artifacts/image_000012_951a5f934cf69be791a5d87d913892fff3010651061dd3f44526bcdeb93d9493.png)

a. Arm is a registered trademark of Arm Limited (or its subsidiaries) in the US and/or elsewhere.

![Image](DS_stm32f745ie_artifacts/image_000013_4d1ca0cd3fddf1ffbf7a3e144126461e491c3b529f95acba4773cf58df13623e.png)

![Image](DS_stm32f745ie_artifacts/image_000014_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 2 Description

The STM32F745xx and STM32F746xx devices are based on the high-performance Arm ® Cortex ® -M7 32-bit RISC core operating at up to 216 MHz frequency. The Cortex ® -M7 core features a single floating point unit (SFPU) precision which supports all Arm ® singleprecision data-processing instructions and data types. It also implements a full set of DSP instructions and a memory protection unit (MPU) which enhances the application security.

The STM32F745xx and STM32F746xx devices incorporate high-speed embedded memories with a flash memory up to 1 Mbytes, 320 Kbytes of SRAM (including 64 Kbytes of Data TCM RAM for critical real-time data), 16 Kbytes of instruction TCM RAM (for critical real-time routines), 4 Kbytes of backup SRAM available in the lowest power modes, and an extensive range of enhanced I/Os and peripherals connected to two APB buses, two AHB buses, a 32-bit multi-AHB bus matrix and a multi layer AXI interconnect supporting internal and external memories access.

All the devices offer three 12-bit ADCs, two DACs, a low-power RTC, thirteen generalpurpose 16-bit timers including two PWM timers for motor control and one low-power timer available in Stop mode, two general-purpose 32-bit timers, a true random number generator (RNG). They also feature standard and advanced communication interfaces.

- Up to four I 2 Cs
- Six SPIs, three I 2 Ss in duplex mode. To achieve the audio class accuracy, the I 2 S peripherals can be clocked via a dedicated internal audio PLL or via an external clock to allow synchronization.
- Four USARTs plus four UARTs
- An USB OTG full-speed and a USB OTG high-speed with full-speed capability (with the ULPI),
- Two CANs
- Two SAI serial audio interfaces
- An SDMMC host interface
- Ethernet and camera interfaces
- LCD-TFT display controller
- Chrom-ART Accelerator™
- SPDIFRX interface
- HDMI-CEC

Advanced peripherals include an SDMMC interface, a flexible memory control (FMC) interface, a Quad-SPI flash memory interface, a camera interface for CMOS sensors.

The STM32F745xx and STM32F746xx devices operate in the -40 to +105 °C temperature range from a 1.7 to 3.6 V power supply. A dedicated supply input for USB (OTG\_FS and OTG\_HS) is available on all the packages except LQFP100 for a greater power supply choice.

The supply voltage can drop to 1.7 V with the use of an external power supply supervisor. A comprehensive set of power-saving mode allows the design of low-power applications.

The STM32F745xx and STM32F746xx devices offer devices in 8 packages ranging from 100 pins to 216 pins. The set of included peripherals changes with the device chosen.

![Image](DS_stm32f745ie_artifacts/image_000015_a7f5c615c809fbdb91c67d4f7a770bef5a22b95c41ca902b1e4e6b2270f7efc3.png)

46

These features make the STM32F745xx and STM32F746xx microcontrollers suitable for a wide range of applications.

- Motor drive and application control,
- Medical equipment,
- Industrial applications: PLC, inverters, circuit breakers,
- Printers, and scanners,
- Alarm systems, video intercom, and HVAC,
- Home audio appliances,
- Mobile applications, Internet of Things,
- Wearable devices: smartwatches.

![Image](DS_stm32f745ie_artifacts/image_000016_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

![Image](DS_stm32f745ie_artifacts/image_000017_a338bb15f411f8b25bb424b44b0e58834532027150e9343148e3e2e466a70180.png)

## 2.1 Full compatibility throughout the family

## Table 2. STM32F745xx and STM32F746xx features and peripheral counts

| Peripherals - Flash memory in Kbytes   | Peripherals - Flash memory in Kbytes   | STM32F745Vx - 512   | STM32F745Vx - 1024   | STM32F746Vx - 512   | STM32F746Vx - 1024   | STM32F745Zx - 512   | STM32F745Zx - 1024   | STM32F746Zx - 512   | STM32F745Ix - 1024 512   | STM32F745Ix - 1024   | 512               |                   | STM32F746Ix - 1024   | STM32F746Ix - 512   | STM32F745Bx - 1024   | STM32F745Bx       | STM32F746Bx - 512   | STM32F746Bx - 1024   | STM32F745Nx - 512   | STM32F745Nx - 1024   | STM32F746Nx - 512   | STM32F746Nx       | 1024              |
|----------------------------------------|----------------------------------------|---------------------|----------------------|---------------------|----------------------|---------------------|----------------------|---------------------|--------------------------|----------------------|-------------------|-------------------|----------------------|---------------------|----------------------|-------------------|---------------------|----------------------|---------------------|----------------------|---------------------|-------------------|-------------------|
|                                        | System                                 |                     |                      |                     |                      |                     |                      |                     |                          |                      | 320(240+16+64)    | 320(240+16+64)    | 320(240+16+64)       | 320(240+16+64)      | 320(240+16+64)       | 320(240+16+64)    | 320(240+16+64)      | 320(240+16+64)       | 320(240+16+64)      | 320(240+16+64)       | 320(240+16+64)      | 320(240+16+64)    | 320(240+16+64)    |
|                                        | SRAM in Kbytes Instruction             |                     |                      |                     |                      |                     |                      |                     |                          |                      | 16                | 16                | 16                   | 16                  | 16                   | 16                | 16                  | 16                   | 16                  | 16                   | 16                  | 16                | 16                |
|                                        | Backup                                 |                     |                      |                     |                      |                     |                      |                     |                          |                      | 4                 | 4                 | 4                    | 4                   | 4                    | 4                 | 4                   | 4                    | 4                   | 4                    | 4                   | 4                 | 4                 |
| FMC memory controller                  | FMC memory controller                  |                     |                      |                     |                      |                     |                      |                     |                          |                      | Yes (1)           | Yes (1)           | Yes (1)              | Yes (1)             | Yes (1)              | Yes (1)           | Yes (1)             | Yes (1)              | Yes (1)             | Yes (1)              | Yes (1)             | Yes (1)           | Yes (1)           |
| Ethernet                               | Ethernet                               |                     |                      |                     |                      |                     |                      |                     |                          |                      | Yes               | Yes               | Yes                  | Yes                 | Yes                  | Yes               | Yes                 | Yes                  | Yes                 | Yes                  | Yes                 | Yes               | Yes               |
|                                        | General- purpose                       |                     |                      |                     |                      |                     |                      |                     |                          |                      | 10                | 10                | 10                   | 10                  | 10                   | 10                | 10                  | 10                   | 10                  | 10                   | 10                  | 10                | 10                |
|                                        | Timers Advanced- control               |                     |                      |                     |                      |                     |                      |                     |                          |                      | 2                 | 2                 | 2                    | 2                   | 2                    | 2                 | 2                   | 2                    | 2                   | 2                    | 2                   | 2                 | 2                 |
|                                        | Basic                                  |                     |                      |                     |                      |                     |                      |                     |                          |                      | 2                 | 2                 | 2                    | 2                   | 2                    | 2                 | 2                   | 2                    | 2                   | 2                    | 2                   | 2                 | 2                 |
|                                        | Low-power                              |                     |                      |                     |                      |                     |                      |                     |                          |                      | 1                 | 1                 | 1                    | 1                   | 1                    | 1                 | 1                   | 1                    | 1                   | 1                    | 1                   | 1                 | 1                 |
| Random number generator                | Random number generator                |                     |                      |                     |                      |                     |                      |                     |                          |                      | Yes               | Yes               | Yes                  | Yes                 | Yes                  | Yes               | Yes                 | Yes                  | Yes                 | Yes                  | Yes                 | Yes               | Yes               |
|                                        | SPI / I 2 S                            | 4/3 (simplex) (2)   | 4/3 (simplex) (2)    | 4/3 (simplex) (2)   | 4/3 (simplex) (2)    |                     |                      |                     |                          |                      | 6/3 (simplex) (2) | 6/3 (simplex) (2) | 6/3 (simplex) (2)    | 6/3 (simplex) (2)   | 6/3 (simplex) (2)    | 6/3 (simplex) (2) | 6/3 (simplex) (2)   | 6/3 (simplex) (2)    | 6/3 (simplex) (2)   | 6/3 (simplex) (2)    | 6/3 (simplex) (2)   | 6/3 (simplex) (2) | 6/3 (simplex) (2) |
|                                        | I 2 C                                  |                     |                      |                     |                      |                     |                      |                     |                          |                      | 4                 | 4                 | 4                    | 4                   | 4                    | 4                 | 4                   | 4                    | 4                   | 4                    | 4                   | 4                 | 4                 |
|                                        | USART/ UART                            |                     |                      |                     |                      |                     |                      |                     |                          |                      | 4/4               | 4/4               | 4/4                  | 4/4                 | 4/4                  | 4/4               | 4/4                 | 4/4                  | 4/4                 | 4/4                  | 4/4                 | 4/4               | 4/4               |
|                                        | Communication USB OTG FS               |                     |                      |                     |                      |                     |                      |                     |                          |                      | Yes               | Yes               | Yes                  | Yes                 | Yes                  | Yes               | Yes                 | Yes                  | Yes                 | Yes                  | Yes                 | Yes               | Yes               |
|                                        | interfaces USB OTG HS                  |                     |                      |                     |                      |                     |                      |                     |                          |                      | Yes               | Yes               | Yes                  | Yes                 | Yes                  | Yes               | Yes                 | Yes                  | Yes                 | Yes                  | Yes                 | Yes               | Yes               |
|                                        | CAN                                    |                     |                      |                     |                      |                     |                      |                     |                          |                      | 2                 | 2                 | 2                    | 2                   | 2                    | 2                 | 2                   | 2                    | 2                   | 2                    | 2                   | 2                 | 2                 |
|                                        | SAI                                    |                     |                      |                     |                      |                     |                      |                     |                          |                      | 2                 | 2                 | 2                    | 2                   | 2                    | 2                 | 2                   | 2                    | 2                   | 2                    | 2                   | 2                 | 2                 |
|                                        | SPDIFRX                                |                     |                      |                     |                      |                     |                      |                     |                          |                      | 4 inputs          | 4 inputs          | 4 inputs             | 4 inputs            | 4 inputs             | 4 inputs          | 4 inputs            | 4 inputs             | 4 inputs            | 4 inputs             | 4 inputs            | 4 inputs          | 4 inputs          |
|                                        | SDMMC                                  |                     |                      |                     |                      |                     |                      |                     |                          |                      | Yes               | Yes               | Yes                  | Yes                 | Yes                  | Yes               | Yes                 | Yes                  | Yes                 | Yes                  | Yes                 | Yes               | Yes               |
| Camera interface                       | Camera interface                       | Yes                 |                      |                     |                      |                     |                      |                     |                          |                      |                   |                   |                      |                     |                      |                   |                     |                      |                     |                      |                     |                   |                   |
| LCD-TFT                                | LCD-TFT                                | No                  | Yes                  |                     | No                   |                     | Yes                  | Yes                 |                          | No                   | No                | Yes               | Yes                  | No                  | No                   | Yes               | Yes                 |                      |                     | No                   | No                  | Yes               |                   |
| Chrom-ART Accelerator™ (DMA2D)         | Chrom-ART Accelerator™ (DMA2D)         | Yes                 |                      |                     |                      |                     |                      |                     |                          |                      |                   |                   |                      |                     |                      |                   |                     |                      |                     |                      |                     |                   |                   |

![Image](DS_stm32f745ie_artifacts/image_000018_03b4c14ece403c877ccd2b52e0f81f4b6640f1b0bac15673c76aa0e94a5f5ebf.png)

Table 2. STM32F745xx and STM32F746xx features and peripheral counts (continued)

| Peripherals                   | STM32F745Vx                                             | STM32F746Vx                                             | STM32F745Zx                                             | STM32F746Zx                                             | STM32F745Ix                                             | STM32F746Ix                                             | STM32F745Bx                                             | STM32F746Bx                                             | STM32F745Nx                                             | STM32F746Nx                                             |
|-------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| GPIOs                         | 82                                                      | 82                                                      | 114                                                     | 114                                                     | 140                                                     | 140                                                     | 168                                                     | 168                                                     | 168                                                     | 168                                                     |
| 12-bit ADC                    | 3                                                       | 3                                                       | 3                                                       | 3                                                       | 3                                                       | 3                                                       | 3                                                       | 3                                                       | 3                                                       | 3                                                       |
| Number of channels            | 16                                                      | 24                                                      | 24                                                      | 24                                                      | 24                                                      | 24                                                      | 24                                                      | 24                                                      | 24                                                      | 24                                                      |
| 12-bit DAC Number of channels | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   |
| Maximum CPU frequency         | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             | 216 MHz (3)                                             |
| Operating voltage             | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        | 1.7 to 3.6 V (4)                                        |
| Operating temperatures        | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (5) |
| Operating temperatures        | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   |
| Package                       | LQFP100 TFBGA100                                        | LQFP100 TFBGA100                                        | WLCSP143 LQFP144                                        | WLCSP143 LQFP144                                        | UFBGA176 LQFP176                                        | UFBGA176 LQFP176                                        | LQFP208                                                 | LQFP208                                                 | TFBGA216                                                | TFBGA216                                                |

1. For the LQFP100 package, only FMC Bank1 is available. Bank1 can only support a multiplexed NOR/PSRAM memory using the NE1 Chip Select.

2. The SPI1, SPI2 and SPI3 interfaces give the flexibility to work in an exclusive way in either the SPI mode or the I2S audio mode.

3. 216 MHz maximum frequency for -40°C to + 85°C ambient temperature range (200 MHz maximum frequency for -40°C to + 105°C ambient temperature range).

4. VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to Section 3.17.2: Internal reset OFF).

5. Not available for WLCSP packages.

![Image](DS_stm32f745ie_artifacts/image_000019_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

The STM32F745xx and STM32F746xx devices are fully pin-to-pin, compatible with the STM32F4xxxx devices, allowing the user to try different peripherals, and reaching higher performances (higher frequency) for a greater degree of freedom during the development cycle.

Figure 1 give compatible board designs between the STM32F4xx families.

Figure 1. Compatible board design for LQFP100 package

![Image](DS_stm32f745ie_artifacts/image_000020_708d6124d297bb14b213ade3311a9fe3eae4f97bbda1fb39d70dbf177d448f46.png)

The STM32F745xx and STM32F746xx LQFP144, LQFP176, LQFP208, TFBGA216, UFBGA176, WLCSP143 packages are fully pin to pin compatible with STM32F4xxxx devices.

46

Figure 2. STM32F745xx and STM32F746xx block diagram

![Image](DS_stm32f745ie_artifacts/image_000021_2e323ee049ddcecbff239aeb6b97b657070574f40482e4a85a79df01509b25db.png)

1. The timers connected to APB2 are clocked from TIMxCLK up to 216 MHz, while the timers connected to APB1 are clocked from TIMxCLK either up to 108 MHz or 216 MHz depending on TIMPRE bit configuration in the RCC\_DCKCFGR register.

![Image](DS_stm32f745ie_artifacts/image_000022_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

## 3 Functional overview

## 3.1 Arm ® Cortex ® -M7 with FPU

The Arm ® Cortex ® -M7 with FPU processor is the latest generation of Arm processors for embedded systems. It was developed to provide a low-cost platform that meets the needs of MCU implementation, with a reduced pin count and a low-power consumption, while delivering an outstanding computational performance and low interrupt latency.

The Cortex ® -M7 processor is a highly efficient high-performance featuring:

- Six-stage dual-issue pipeline
- Dynamic branch prediction
- Harvard caches (4 Kbytes of I-cache and 4 Kbytes of D-cache)
- 64-bit AXI4 interface
- 64-bit ITCM interface
- 2x32-bit DTCM interfaces

The processor supports the following memory interfaces:

- Tightly Coupled Memory (TCM) interface.
- Harvard instruction and data caches and AXI master (AXIM) interface.
- Dedicated low-latency AHB-Lite peripheral (AHBP) interface.

The processor supports a set of DSP instructions which allow efficient signal processing and complex algorithm execution.

Its single precision FPU (floating point unit) speeds up the software development by using metalanguage development tools, while avoiding saturation.

Figure 2 shows the general block diagram of the STM32F745xx and STM32F746xx devices.

Note: Cortex ® -M7 with FPU core is binary compatible with the Cortex ® -M4 core.

## 3.2 Memory protection unit

The memory protection unit (MPU) is used to manage the CPU accesses to memory to prevent one task to accidentally corrupt the memory or resources used by any other active task. This memory area is organized into up to 8 protected areas that can in turn be divided up into 8 subareas. The protection area sizes are between 32 bytes and the whole 4 gigabytes of addressable memory.

The MPU is especially helpful for applications where some critical or certified code has to be protected against the misbehavior of other tasks. It is usually managed by an RTOS (realtime operating system). If a program accesses a memory location that is prohibited by the MPU, the RTOS can detect it and take action. In an RTOS environment, the kernel can dynamically update the MPU area setting, based on the process to be executed.

The MPU is optional and can be bypassed for applications that do not need it.

![Image](DS_stm32f745ie_artifacts/image_000023_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

46

## 3.3 Embedded flash memory

The STM32F745xx and STM32F746xx devices embed a flash memory of up to 1 Mbyte available for storing programs and data.

## 3.4 CRC (cyclic redundancy check) calculation unit

The CRC (cyclic redundancy check) calculation unit is used to get a CRC code using a configurable generator polynomial value and size.

Among other applications, CRC-based techniques are used to verify the data transmission or storage integrity. In the scope of the EN/IEC 60335-1 standard, they offer a mean of verifying the flash memory integrity. The CRC calculation unit helps to compute a signature of the software during runtime, to be compared with a reference signature generated at linktime and stored at a given memory location.

## 3.5 Embedded SRAM

All the devices features:

- System SRAM up to 320 Kbytes:
- SRAM1 on AHB bus Matrix: 240 Kbytes
- SRAM2 on AHB bus Matrix: 16 Kbytes
- DTCM-RAM on TCM interface (Tighly Coupled Memory interface): 64 Kbytes for critical real-time data.
- Instruction RAM (ITCM-RAM) 16 Kbytes:
- It is mapped on TCM interface and reserved only for CPU Execution/Instruction useful for critical real-time routines.

The Data TCM RAM is accessible by the GP-DMAs and peripherals DMAs through specific AHB slave of the CPU.The TCM RAM instruction is reserved only for CPU. It is accessed at CPU clock speed with 0-wait states.

- 4 Kbytes of backup SRAM

This area is accessible only from the CPU. Its content is protected against possible unwanted write accesses, and is retained in Standby or VBAT mode.

## 3.6 AXI-AHB bus matrix

The STM32F745xx and STM32F746xx system architecture is based on 2 sub-systems:

- An AXI to multi AHB bridge converting AXI4 protocol to AHB-Lite protocol:
- 3x AXI to 32-bit AHB bridges connected to AHB bus matrix
- 1x AXI to 64-bit AHB bridge connected to the embedded flash
- A multi-AHB Bus-Matrix:
- The 32-bit multi-AHB bus matrix interconnects all the masters (CPU, DMAs, Ethernet, USB HS, LCD-TFT, and DMA2D) and the slaves (flash memory, RAM, FMC, Quad-SPI, AHB and APB peripherals) and ensures a seamless and an efficient operation even when several high-speed peripherals work simultaneously.

![Image](DS_stm32f745ie_artifacts/image_000024_8051785a7ef840635e43593e9d8f182093a369fe87223e91ad88e33b44c36900.png)

Figure 3. STM32F745xx and STM32F746xx AXI-AHB bus matrix architecture

![Image](DS_stm32f745ie_artifacts/image_000025_5d050af71b0574afd7fd6d76938ae8665afdf1ae701e708d9c51d146c4f9f247.png)

1. The above figure has large wires for 64-bits bus and thin wires for 32-bits bus.

## 3.7 DMA controller (DMA)

The devices feature two general-purpose dual-port DMAs (DMA1 and DMA2) with 8 streams each. They are able to manage memory-to-memory, peripheral-to-memory and memory-to-peripheral transfers. They feature dedicated FIFOs for APB/AHB peripherals, support burst transfer and are designed to provide the maximum peripheral bandwidth (AHB/APB).

The two DMA controllers support circular buffer management, so that no specific code is needed when the controller reaches the end of the buffer. The two DMA controllers also have a double buffering feature, which automates the use and switching of two memory buffers without requiring any special code.

![Image](DS_stm32f745ie_artifacts/image_000026_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

46

Each stream is connected to dedicated hardware DMA requests, with support for software trigger on each stream. Configuration is made by software and transfer sizes between source and destination are independent.

The DMA can be used with the main peripherals:

- SPI and I 2 S
- I 2 C
- USART
- General-purpose, basic and advanced-control timers TIMx
- DAC
- SDMMC
- Camera interface (DCMI)
- ADC
- SAI
- SPDIFRX
- Quad-SPI
- HDMI-CEC

## 3.8 Flexible memory controller (FMC)

The Flexible memory controller (FMC) includes three memory controllers:

- The NOR/PSRAM memory controller
- The NAND/memory controller
- The Synchronous DRAM (SDRAM/Mobile LPSDR SDRAM) controller

The main features of the FMC controller are the following:

- Interface with static-memory mapped devices including:
- Static random access memory (SRAM)
- NOR flash memory/OneNAND flash memory
- PSRAM (4 memory banks)
- NAND flash memory with ECC hardware to check up to 8 Kbytes of data
- Interface with synchronous DRAM (SDRAM/Mobile LPSDR SDRAM) memories
- 8-,16-,32-bit data bus width
- Independent Chip Select control for each memory bank
- Independent configuration for each memory bank
- Write FIFO
- Read FIFO for SDRAM controller
- The Maximum FMC\_CLK/FMC\_SDCLK frequency for synchronous accesses is HCLK/2.

## LCD parallel interface

The FMC can be configured to interface seamlessly with most graphic LCD controllers. It supports the Intel 8080 and Motorola 6800 modes, and is flexible enough to adapt to specific LCD interfaces. This LCD parallel interface capability makes it easy to build costeffective graphic applications using LCD modules with embedded controllers or high performance solutions using external controllers with dedicated acceleration.

![Image](DS_stm32f745ie_artifacts/image_000027_ac22dd3145899399db4fc6ee80a4ff473c2b2d903785ee371a48406a55bace3b.png)

## 3.9 Quad-SPI memory interface (QUADSPI)

All devices embed a Quad-SPI memory interface, which is a specialized communication interface targetting Single, Dual or Quad-SPI flash memories. It can work in:

- Direct mode through registers.
- External flash status register polling mode.
- Memory mapped mode.

Up to 256 Mbytes external flash are memory mapped, supporting 8, 16 and 32-bit access. Code execution is supported.

The opcode and the frame format are fully programmable. Communication can be either in Single Data Rate or Dual Data Rate.

## 3.10 LCD-TFT controller

The LCD-TFT display controller provides a 24-bit parallel digital RGB (Red, Green, Blue) and delivers all signals to interface directly to a broad range of LCD and TFT panels up to XGA (1024x768) resolution with the following features:

- 2 displays layers with dedicated FIFO (64x32-bit)
- Color Look-Up table (CLUT) up to 256 colors (256x24-bit) per layer
- Up to 8 Input color formats selectable per layer
- Flexible blending between two layers using alpha value (per pixel or constant)
- Flexible programmable parameters for each layer
- Color keying (transparency color)
- Up to 4 programmable interrupt events.

## 3.11 Chrom-ART Accelerator™ (DMA2D)

The Chrom-Art Accelerator™ (DMA2D) is a graphic accelerator which offers advanced bit blitting, row data copy and pixel format conversion. It supports the following functions:

- Rectangle filling with a fixed color
- Rectangle copy
- Rectangle copy with pixel format conversion
- Rectangle composition with blending and pixel format conversion.

Various image format coding are supported, from indirect 4bpp color mode up to 32bpp direct color. It embeds dedicated memory to store color lookup tables.

An interrupt can be generated when an operation is complete or at a programmed watermark.

All the operations are fully automatized and are running independently from the CPU or the DMAs.

![Image](DS_stm32f745ie_artifacts/image_000028_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

46

## 3.12 Nested vectored interrupt controller (NVIC)

The devices embed a nested vectored interrupt controller able to manage 16 priority levels, and handle up to 97 maskable interrupt channels plus the 16 interrupt lines of the Cortex ® - M7 with FPU core.

- Closely coupled NVIC gives low-latency interrupt processing
- Interrupt entry vector table address passed directly to the core
- Allows early processing of interrupts
- Processing of late arriving, higher-priority interrupts
- Support tail chaining
- Processor state automatically saved
- Interrupt entry restored on interrupt exit with no instruction overhead

This hardware block provides flexible interrupt management features with minimum interrupt latency.

## 3.13 External interrupt/event controller (EXTI)

The external interrupt/event controller consists of 24 edge-detector lines used to generate interrupt/event requests. Each line can be independently configured to select the trigger event (rising edge, falling edge, both) and can be masked independently. A pending register maintains the status of the interrupt requests. The EXTI can detect an external line with a pulse width shorter than the Internal APB2 clock period. Up to 168 GPIOs can be connected to the 16 external interrupt lines.

## 3.14 Clocks and startup

On reset the 16 MHz internal HSI RC oscillator is selected as the default CPU clock. The 16 MHz internal RC oscillator is factory-trimmed to offer 1% accuracy. The application can then select as system clock either the RC oscillator or an external 4-26 MHz clock source. This clock can be monitored for failure. If a failure is detected, the system automatically switches back to the internal RC oscillator and a software interrupt is generated (if enabled). This clock source is input to a PLL thus allowing to increase the frequency up to 216 MHz. Similarly, full interrupt management of the PLL clock entry is available when necessary (for example if an indirectly used external oscillator fails).

Several prescalers allow the configuration of the two AHB buses, the high-speed APB (APB2) and the low-speed APB (APB1) domains. The maximum frequency of the two AHB buses is 216 MHz while the maximum frequency of the high-speed APB domains is 108 MHz. The maximum allowed frequency of the low-speed APB domain is 54 MHz.

The devices embed two dedicated PLL (PLLI2S and PLLSAI) which allow to achieve audio class performance. In this case, the I 2 S and SAI master clock can generate all standard sampling frequencies from 8 kHz to 192 kHz.

![Image](DS_stm32f745ie_artifacts/image_000029_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 3.15 Boot modes

At startup, the boot memory space is selected by the BOOT pin and BOOT\_ADDx option bytes, allowing to program any boot memory address from 0x0000 0000 to 0x3FFF FFFF which includes:

- All flash address space mapped on ITCM or AXIM interface
- All RAM address space: ITCM, DTCM RAMs and SRAMs mapped on AXIM interface
- The System memory bootloader

The boot loader is located in system memory. It is used to reprogram the flash memory through a serial interface.

## 3.16 Power supply schemes

- VBAT = 1.65 to 3.6 V: power supply for RTC, external clock 32 kHz oscillator and backup registers (through power switch) when VDD is not present.
- VDD = 1.7 to 3.6 Vexternal power supply for I/Os and the internal regulator (when enabled), provided externally through VDD pins.
- VSSA, VDDA = 1.7 to 3.6 V: external analog power supplies for ADC, DAC, reset blocks, RCs and PLL. VDDA and VSSA must be connected to VDD and VSS, respectively.

Note: VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to Section 3.17.2: Internal reset OFF). Refer to Table 3: Voltage regulator configuration mode versus device operating mode to identify the packages supporting this option.

- VDDUSB can be connected either to VDD or an external independent power supply (3.0 to 3.6V) for USB transceivers (refer to Figure 4 and Figure 5). For example, when device is powered at 1.8V, an independent power supply 3.3V can be connected to VDDUSB. When the VDDUSB is connected to a separated power supply, it is independent from VDD or VDDA but it must be the last supply to be provided and the first to disappear. The following conditions VDDUSB must be respected:
- During power-on phase (VDD &lt; VDD\_MIN), VDDUSB should be always lower than VDD
- During power-down phase (VDD &lt; VDD\_MIN), VDDUSB should be always lower than VDD
- VDDSUB rising and falling time rate specifications must be respected (see Table 21 and Table 22)
- In operating mode phase, VDDUSB could be lower or higher than VDD: - If USB (USB OTG\_HS/OTG\_FS) is used, the associated GPIOs powered by

VDDUSB are operating between VDDUSB\_MIN and VDDUSB\_MAX.

- The VDDUSB supply both USB transceiver (USB OTG\_HS and USB OTG\_FS). If only one USB transceiver is used in the application, the GPIOs associated to the other USB transceiver are still supplied by VDDUSB.

- If USB (USB OTG\_HS/OTG\_FS) is not used, the associated GPIOs powered by VDDUSB are operating between VDD\_MIN and VDD\_MAX.

![Image](DS_stm32f745ie_artifacts/image_000030_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

46

Figure 4. VDDUSB connected to VDD power supply

![Image](DS_stm32f745ie_artifacts/image_000031_5b2c3c4b46c7e127de9e124a6bc0683e3232cc939a6898d7897ae330506422db.png)

Figure 5. VDDUSB connected to external power supply

![Image](DS_stm32f745ie_artifacts/image_000032_87aac1f3e2bcaa7008209e9bc42300e5dc97f818c8709dfce35c1eab9cb56ed6.png)

## 3.17 Power supply supervisor

## 3.17.1 Internal reset ON

On packages embedding the PDR\_ON pin, the power supply supervisor is enabled by holding PDR\_ON high. On the other packages, the power supply supervisor is always enabled.

The device has an integrated power-on reset (POR)/ power-down reset (PDR) circuitry coupled with a Brownout reset (BOR) circuitry. At power-on, POR/PDR is always active and ensures proper operation starting from 1.8 V. After the 1.8 V POR threshold level is reached, the option byte loading process starts, either to confirm or modify default BOR thresholds, or to disable BOR permanently. Three BOR thresholds are available through option bytes. The device remains in reset mode when VDD is below a specified threshold, VPOR/PDR or VBOR, without the need for an external reset circuit.

![Image](DS_stm32f745ie_artifacts/image_000033_7351b99ce96774940a328c38a8656143ef304d6b1bc0b555973ed9f2a5459021.png)

The device also features an embedded programmable voltage detector (PVD) that monitors the VDD/VDDA power supply and compares it to the VPVD threshold. An interrupt can be generated when VDD/VDDA drops below the VPVD threshold and/or when VDD/VDDA is higher than the VPVD threshold. The interrupt service routine can then generate a warning message and/or put the MCU into a safe state. The PVD is enabled by software.

## 3.17.2 Internal reset OFF

This feature is available only on packages featuring the PDR\_ON pin. The internal power-on reset (POR) / power-down reset (PDR) circuitry is disabled through the PDR\_ON pin.

An external power supply supervisor should monitor VDD and should maintain the device in reset mode as long as VDD is below a specified threshold. PDR\_ON should be connected to VSS. Refer to Figure 6: Power supply supervisor interconnection with internal reset OFF.

Figure 6. Power supply supervisor interconnection with internal reset OFF

![Image](DS_stm32f745ie_artifacts/image_000034_d4e8ab3850b33a4a435f78e888c19e8e3b2cf3779fbbec30fb05b373ff950eb0.png)

The VDD specified threshold, below which the device must be maintained under reset, is 1.7 V (see Figure 7).

A comprehensive set of power-saving mode allows to design low-power applications.

When the internal reset is OFF, the following integrated features are no more supported:

- The integrated power-on reset (POR) / power-down reset (PDR) circuitry is disabled
- The brownout reset (BOR) circuitry must be disabled
- The embedded programmable voltage detector (PVD) is disabled
- VBAT functionality is no more available and VBAT pin should be connected to VDD.

All the packages, except for the LQFP100, allow to disable the internal reset through the PDR\_ON signal when connected to VSS.

![Image](DS_stm32f745ie_artifacts/image_000035_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

46

Figure 7. PDR\_ON control with internal reset OFF

![Image](DS_stm32f745ie_artifacts/image_000036_a869985276de293e53d10952cce76a4b86f85dca5505afdad1d208439cfbf7b9.png)

## 3.18 Voltage regulator

The regulator has four operating modes:

- Regulator ON
- Main regulator mode (MR)
- Low-power regulator (LPR)
- Power-down
- Regulator OFF

## 3.18.1 Regulator ON

On packages embedding the BYPASS\_REG pin, the regulator is enabled by holding BYPASS\_REG low. On all other packages, the regulator is always enabled.

There are three power modes configured by software when the regulator is ON:

- MR mode used in Run/sleep modes or in Stop modes
- In Run/Sleep mode

The MR mode is used either in the normal mode (default mode) or the over-drive mode (enabled by software). Different voltages scaling are provided to reach the best compromise between the maximum frequency and dynamic power consumption. The over-drive mode allows operating at a higher frequency than the normal mode for a given voltage scaling.

![Image](DS_stm32f745ie_artifacts/image_000037_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

- In Stop modes

The MR can be configured in two ways during Stop mode:

MR operates in normal mode (default mode of MR in Stop mode)

MR operates in under-drive mode (reduced leakage mode).

- LPR is used in the Stop modes:

The LP regulator mode is configured by software when entering Stop mode.

Like the MR mode, the LPR can be configured in two ways during Stop mode:

- LPR operates in normal mode (default mode when LPR is ON)
- LPR operates in under-drive mode (reduced leakage mode).
- Power-down is used in Standby mode.

The Power-down mode is activated only when entering in Standby mode. The regulator output is in high impedance and the kernel circuitry is powered down, inducing zero consumption. The contents of the registers and SRAM are lost.

Refer to Table 3 for a summary of voltage regulator modes versus device operating modes.

Two external ceramic capacitors should be connected on VCAP\_1 and VCAP\_2 pin.

All packages have the regulator ON feature.

Table 3. Voltage regulator configuration mode versus device operating mode (1)

| Voltage regulator configuration   | Run mode   | Sleep mode   | Stop mode   | Standby mode   |
|-----------------------------------|------------|--------------|-------------|----------------|
| Normal mode                       | MR         | MR           | MR or LPR   | -              |
| Over-drive mode (2)               | MR         | MR           | -           | -              |
| Under-drive mode                  | -          | -            | MR or LPR   | -              |
| Power-down mode                   | -          | -            | -           | Yes            |

1. '-' means that the corresponding configuration is not available.

2. The over-drive mode is not available when VDD = 1.7 to 2.1 V.

## 3.18.2 Regulator OFF

This feature is available only on packages featuring the BYPASS\_REG pin. The regulator is disabled by holding BYPASS\_REG high. The regulator OFF mode allows to supply externally a V12 voltage source through VCAP\_1 and VCAP\_2 pins.

Since the internal voltage scaling is not managed internally, the external voltage value must be aligned with the targeted maximum frequency.The two 2.2 µF ceramic capacitors should be replaced by two 100 nF decoupling capacitors.

When the regulator is OFF, there is no more internal monitoring on V12. An external power supply supervisor should be used to monitor the V12 of the logic power domain. PA0 pin should be used for this purpose, and act as power-on reset on V12 power domain.

![Image](DS_stm32f745ie_artifacts/image_000038_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

46

In regulator OFF mode, the following features are no more supported:

- PA0 cannot be used as a GPIO pin since it allows to reset a part of the V12 logic power domain which is not reset by the NRST pin.
- As long as PA0 is kept low, the debug mode cannot be used under power-on reset. As a consequence, PA0 and NRST pins must be managed separately if the debug connection under reset or pre-reset is required.
- The over-drive and under-drive modes are not available.
- The Standby mode is not available.

Figure 8. Regulator OFF

![Image](DS_stm32f745ie_artifacts/image_000039_b2a59d26e9437589f27dff286372e9d7d98361dcbaf4e663429ed09f5fabc84d.png)

The following conditions must be respected:

- VDD should always be higher than VCAP\_1 and VCAP\_2 to avoid current injection between power domains.
- If the time for VCAP\_1 and VCAP\_2 to reach V12 minimum value is faster than the time for VDD to reach 1.7 V, then PA0 should be kept low to cover both conditions: until VCAP\_1 and VCAP\_2 reach V12 minimum value and until VDD reaches 1.7 V (see Figure 9).
- Otherwise, if the time for VCAP\_1 and VCAP\_2 to reach V12 minimum value is slower than the time for VDD to reach 1.7 V, then PA0 could be asserted low externally (see Figure 10).
- If VCAP\_1 and VCAP\_2 go below V12 minimum value and VDD is higher than 1.7 V, then a reset must be asserted on PA0 pin.

Note: The minimum value of V12 depends on the maximum frequency targeted in the application.

![Image](DS_stm32f745ie_artifacts/image_000040_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000041_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Figure 9. Startup in regulator OFF: slow VDD slope - power-down reset risen after VCAP\_1/VCAP\_2 stabilization

![Image](DS_stm32f745ie_artifacts/image_000042_7c92f6eedd27ee922ad4ec708d442bf44848235e84bd92bec867bbbd40ab2da8.png)

1. This figure is valid whatever the internal reset mode (ON or OFF).
1. This figure is valid whatever the internal reset mode (ON or OFF).

Figure 10. Startup in regulator OFF mode: fast VDD slope - power-down reset risen before VCAP\_1/VCAP\_2 stabilization

![Image](DS_stm32f745ie_artifacts/image_000043_7c02636c399e3918bf32e87d0f8af644647d8ff605b642adab702351fa519a15.png)

46

## 3.18.3 Regulator ON/OFF and internal reset ON/OFF availability

Table 4. Regulator ON/OFF and internal reset ON/OFF availability

| Package                                         | Regulator ON              | Regulator OFF             | Internal reset ON     | Internal reset OFF   |
|-------------------------------------------------|---------------------------|---------------------------|-----------------------|----------------------|
| LQFP100                                         | Yes                       | No                        | Yes                   | No                   |
| LQFP144, LQFP208                                | Yes                       | No                        | Yes PDR_ON set to VDD | Yes PDR_ON set VSS   |
| TFBGA100, LQFP176, WLCSP143, UFBGA176, TFBGA216 | Yes BYPASS_REG set to VSS | Yes BYPASS_REG set to VDD | Yes PDR_ON set to VDD | to                   |

## 3.19 Real-time clock (RTC), backup SRAM and backup registers

The RTC is an independent BCD timer/counter. It supports the following features:

- Calendar with subsecond, seconds, minutes, hours (12 or 24 format), week day, date, month, year, in BCD (binary-coded decimal) format.
- Automatic correction for 28, 29 (leap year), 30, and 31 days of the month.
- Two programmable alarms.
- On-the-fly correction from 1 to 32767 RTC clock pulses. This can be used to synchronize it with a master clock.
- Reference clock detection: a more precise second source clock (50 or 60 Hz) can be used to enhance the calendar precision.
- Digital calibration circuit with 0.95 ppm resolution, to compensate for quartz crystal inaccuracy.
- Three anti-tamper detection pins with programmable filter.
- Timestamp feature which can be used to save the calendar content. This function can be triggered by an event on the timestamp pin, or by a tamper event, or by a switch to VBAT mode.
- 17-bit auto-reload wake-up timer (WUT) for periodic events with programmable resolution and period.

The RTC and the 32 backup registers are supplied through a switch that takes power either from the VDD supply when present or from the VBAT pin.

The backup registers are 32-bit registers used to store 128 bytes of user application data when VDD power is not present. They are not reset by a system or power reset, or when the device wakes up from Standby mode.

The RTC clock sources can be:

- A 32.768 kHz external crystal (LSE)
- An external resonator or oscillator(LSE)
- The internal low-power RC oscillator (LSI, with typical frequency of 32 kHz)
- The high-speed external clock (HSE) divided by 32.

![Image](DS_stm32f745ie_artifacts/image_000044_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

The RTC is functional in VBAT mode and in all low-power modes when it is clocked by the LSE. When clocked by the LSI, the RTC is not functional in VBAT mode, but is functional in all low-power modes.

All RTC events (Alarm, Wake-Up Timer, Timestamp or Tamper) can generate an interrupt and wake-up the device from the low-power modes.

## 3.20 Low-power modes

The devices support three low-power modes to achieve the best compromise between lowpower consumption, short startup time and available wake-up sources:

## · Sleep mode

In Sleep mode, only the CPU is stopped. All peripherals continue to operate and can wake up the CPU when an interrupt/event occurs.

## · Stop mode

The Stop mode achieves the lowest power consumption while retaining the contents of SRAM and registers. All clocks in the 1.2 V domain are stopped, the PLL, the HSI RC and the HSE crystal oscillators are disabled.

The voltage regulator can be put either in main regulator mode (MR) or in low-power mode (LPR). Both modes can be configured as follows (see Table 5: Voltage regulator modes in Stop mode):

- Normal mode (default mode when MR or LPR is enabled)
- Under-drive mode.

The device can be woken up from the Stop mode by any of the EXTI line (the EXTI line source can be one of the 16 external lines, the PVD output, the RTC alarm / wake-up / tamper / time stamp events, the USB OTG FS/HS wake-up or the Ethernet wake-up and LPTIM1 asynchronous interrupt).

Table 5. Voltage regulator modes in Stop mode

| Voltage regulator configuration   | Main regulator (MR)    | Low-power regulator (LPR)   |
|-----------------------------------|------------------------|-----------------------------|
| Normal mode                       | MR ON                  | LPR ON                      |
| Under-drive mode                  | MR in under-drive mode | LPR in under-drive mode     |

## · Standby mode

The Standby mode is used to achieve the lowest power consumption. The internal voltage regulator is switched off so that the entire 1.2 V domain is powered off. The PLL, the HSI RC and the HSE crystal oscillators are also switched off. After entering Standby mode, the SRAM and register contents are lost except for registers in the backup domain and the backup SRAM when selected.

The device exits the Standby mode when an external reset (NRST pin), an IWDG reset, a rising or falling edge on one of the 6 WKUP pins (PA0, PA2, PC1, PC13, PI8, PI11), or an RTC alarm / wake-up / tamper /time stamp event occurs.

The Standby mode is not supported when the embedded voltage regulator is bypassed and the 1.2 V domain is controlled by an external power.

![Image](DS_stm32f745ie_artifacts/image_000045_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

46

## 3.21 VBAT operation

The VBAT pin allows to power the device VBAT domain from an external battery, an external supercapacitor, or from VDD when no external battery and an external supercapacitor are present.

VBAT operation is activated when VDD is not present.

The VBAT pin supplies the RTC, the backup registers and the backup SRAM.

Note: When the microcontroller is supplied from VBAT, external interrupts and RTC alarm/events do not exit it from VBAT operation.

When PDR\_ON pin is connected to VSS (Internal Reset OFF), the VBAT functionality is no more available and VBAT pin should be connected to VDD.

## 3.22 Timers and watchdogs

The devices include two advanced-control timers, eight general-purpose timers, two basic timers and two watchdog timers.

All timer counters can be frozen in debug mode.

Table 6 compares the features of the advanced-control, general-purpose and basic timers.

![Image](DS_stm32f745ie_artifacts/image_000046_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

Table 6. Timer feature comparison

| Timer type        | Timer        | Counter resolution   | Counter type      | Prescaler factor                | DMA request generation   |   Capture/ compare channels | Complem entary output   |   Max interfac e clock (MHz) | Max timer clock (MHz) (1)   |
|-------------------|--------------|----------------------|-------------------|---------------------------------|--------------------------|-----------------------------|-------------------------|------------------------------|-----------------------------|
| Advance d-control | TIM1, TIM8   | 16-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | Yes                     |                          108 | 216                         |
| General purpose   | TIM2, TIM5   | 32-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | No                      |                           54 | 108/216                     |
| General purpose   | TIM3, TIM4   | 16-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | No                      |                           54 | 108/216                     |
| General purpose   | TIM9         | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           2 | No                      |                          108 | 216                         |
| General purpose   | TIM10, TIM11 | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           1 | No                      |                          108 | 216                         |
| General purpose   | TIM12        | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           2 | No                      |                           54 | 108/216                     |
| General purpose   | TIM13, TIM14 | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           1 | No                      |                           54 | 108/216                     |
| Basic             | TIM6, TIM7   | 16-bit               | Up                | Any integer between 1 and 65536 | Yes                      |                           0 | No                      |                           54 | 108/216                     |

1. The maximum timer clock is either 108 or 216 MHz depending on TIMPRE bit configuration in the RCC\_DCKCFGR register.

![Image](DS_stm32f745ie_artifacts/image_000047_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

46

## 3.22.1 Advanced-control timers (TIM1, TIM8)

The advanced-control timers (TIM1, TIM8) can be seen as three-phase PWM generators multiplexed on 6 channels. They have complementary PWM outputs with programmable inserted dead times. They can also be considered as complete general-purpose timers. Their 4 independent channels can be used for:

- Input capture
- Output compare
- PWM generation (edge- or center-aligned modes)
- One-pulse mode output

If configured as standard 16-bit timers, they have the same features as the general-purpose TIMx timers. If configured as 16-bit PWM generators, they have full modulation capability (0-100%).

The advanced-control timer can work together with the TIMx timers via the Timer Link feature for synchronization or event chaining.

TIM1 and TIM8 support independent DMA request generation.

## 3.22.2 General-purpose timers (TIMx)

There are ten synchronizable general-purpose timers embedded in the STM32F74xxx devices (see Table 6 for differences).

## · TIM2, TIM3, TIM4, TIM5

The STM32F74xxx include 4 full-featured general-purpose timers: TIM2, TIM5, TIM3, and TIM4.The TIM2 and TIM5 timers are based on a 32-bit auto-reload up/downcounter and a 16-bit prescaler. The TIM3 and TIM4 timers are based on a 16bit auto-reload up/downcounter and a 16-bit prescaler. They all feature 4 independent channels for input capture/output compare, PWM or one-pulse mode output. This gives up to 16 input capture/output compare/PWMs on the largest packages.

The TIM2, TIM3, TIM4, TIM5 general-purpose timers can work together, or with the other general-purpose timers and the advanced-control timers TIM1 and TIM8 via the Timer Link feature for synchronization or event chaining.

Any of these general-purpose timers can be used to generate PWM outputs.

TIM2, TIM3, TIM4, TIM5 all have independent DMA request generation. They are capable of handling quadrature (incremental) encoder signals and the digital outputs from 1 to 4 hall-effect sensors.

## · TIM9, TIM10, TIM11, TIM12, TIM13, and TIM14

These timers are based on a 16-bit auto-reload upcounter and a 16-bit prescaler. TIM10, TIM11, TIM13, and TIM14 feature one independent channel, whereas TIM9 and TIM12 have two independent channels for input capture/output compare, PWM or one-pulse mode output. They can be synchronized with the TIM2, TIM3, TIM4, TIM5 full-featured general-purpose timers. They can also be used as simple time bases.

![Image](DS_stm32f745ie_artifacts/image_000048_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

## 3.22.3 Basic timers TIM6 and TIM7

These timers are mainly used for DAC trigger and waveform generation. They can also be used as a generic 16-bit time base.

TIM6 and TIM7 support independent DMA request generation.

## 3.22.4 Low-power timer (LPTIM1)

The low-power timer has an independent clock and is running also in Stop mode if it is clocked by LSE, LSI or an external clock. It is able to wake-up the devices from Stop mode.

This low-power timer supports the following features:

- 16-bit up counter with 16-bit autoreload register
- 16-bit compare register
- Configurable output: pulse, PWM
- Continuous / one-shot mode
- Selectable software / hardware input trigger
- Selectable clock source:
- Internal clock source: LSE, LSI, HSI or APB clock
- External clock source over LPTIM input (working even with no internal clock source running, used by the Pulse Counter Application)
- Programmable digital glitch filter
- Encoder mode

## 3.22.5 Independent watchdog

The independent watchdog is based on a 12-bit downcounter and 8-bit prescaler. It is clocked from an independent 32 kHz internal RC and as it operates independently from the main clock, it can operate in Stop and Standby modes. It can be used either as a watchdog to reset the device when a problem occurs, or as a free-running timer for application timeout management. It is hardware- or software-configurable through the option bytes.

## 3.22.6 Window watchdog

The window watchdog is based on a 7-bit downcounter that can be set as free-running. It can be used as a watchdog to reset the device when a problem occurs. It is clocked from the main clock. It has an early warning interrupt capability and the counter can be frozen in debug mode.

## 3.22.7 SysTick timer

This timer is dedicated to real-time operating systems, but could also be used as a standard downcounter. It features:

- A 24-bit downcounter
- Autoreload capability
- Maskable system interrupt generation when the counter reaches 0
- Programmable clock source.

![Image](DS_stm32f745ie_artifacts/image_000049_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

46

## 3.23 Inter-integrated circuit interface (I 2 C)

The devices embed four I2C. Refer to Table 7: I2C implementation for the features implementation.

The I 2 C bus interface handles communication between the microcontroller and the serial I 2 C bus. It controls all I 2 C bus-specific sequencing, protocol, arbitration and timing.

The I2C peripheral supports:

- I 2 C-bus specification and user manual rev. 5 compatibility:
- Target and controller modes, multicontroller capability
- Standard-mode (Sm), with a bitrate up to 100 kbit/s
- Fast-mode (Fm), with a bitrate up to 400 kbit/s
- 7-bit and 10-bit addressing mode, multiple 7-bit target addresses
- Programmable setup and hold times
- Optional clock stretching
- System Management Bus (SMBus) specification rev 2.0 compatibility:
- Hardware PEC (Packet Error Checking) generation and verification with ACK control
- Address resolution protocol (ARP) support
- SMBus alert
- Power System Management Protocol (PMBus TM ) specification rev 1.1 compatibility
- Independent clock: a choice of independent clock sources allowing the I2C communication speed to be independent from the PCLK reprogramming.
- Programmable analog and digital noise filters
- 1-byte buffer with DMA capability

Table 7. I2C implementation

| I2C features (1)                              | I2C1   | I2C2   | I2C3   | I2C4   |
|-----------------------------------------------|--------|--------|--------|--------|
| Standard-mode (up to 100 kbit/s)              | X      | X      | X      | X      |
| Fast-mode (up to 400 kbit/s)                  | X      | X      | X      | X      |
| Programmable analog and digital noise filters | X      | X      | X      | X      |
| SMBus/PMBus hardware support                  | X      | X      | X      | X      |
| Independent clock                             | X      | X      | X      | X      |

1. X: supported

![Image](DS_stm32f745ie_artifacts/image_000050_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 3.24 Universal synchronous/asynchronous receiver transmitters (USART)

The devices embed USART. Refer to Table 8: USART implementation for the features implementation.

The universal synchronous asynchronous receiver transmitter (USART) offers a flexible means of full-duplex data exchange with external equipment requiring an industry standard NRZ asynchronous serial data format.

The USART peripheral supports:

- Full-duplex asynchronous communications
- Configurable oversampling method by 16 or 8 to give flexibility between speed and clock tolerance
- Dual clock domain allowing convenient baud rate programming independent from the PCLK reprogramming
- A common programmable transmit and receive baud rate of up to 27 Mbit/s when USART clock source is system clock frequency (Max is 216 MHz) and oversampling by 8 is used.
- Auto baud rate detection
- Programmable data word length (7 or 8 or 9 bits) word length
- Programmable data order with MSB-first or LSB-first shifting
- Programmable parity (odd, even, no parity)
- Configurable stop bits (1 or 1.5 or 2 stop bits)
- Synchronous mode and clock output for synchronous communications
- Single-wire half-duplex communications
- Separate signal polarity control for transmission and reception
- Swappable Tx/Rx pin configuration
- Hardware flow control for modem and RS-485 transceiver
- Multiprocessor communications
- LIN master synchronous break send capability and LIN slave break detection capability
- IrDA SIR encoder decoder supporting 3/16 bit duration for normal mode
- Smartcard mode ( T=0 and T=1 asynchronous protocols for Smartcards as defined in the ISO/IEC 7816-3 standard )
- Support for Modbus communication

The table below summarizes the implementation of all U(S)ARTs instances

Table 8. USART implementation

| features (1)                       | USART1/2/3/6    | UART4/5/7/8     |
|------------------------------------|-----------------|-----------------|
| Data Length                        | 7, 8 and 9 bits | 7, 8 and 9 bits |
| Hardware flow control for modem    | X               | X               |
| Continuous communication using DMA | X               | X               |
| Multiprocessor communication       | X               | X               |
| Synchronous mode                   | X               | -               |

![Image](DS_stm32f745ie_artifacts/image_000051_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

46

Table 8. USART implementation (continued)

| features (1)                          | USART1/2/3/6   | UART4/5/7/8   |
|---------------------------------------|----------------|---------------|
| Smartcard mode                        | X              | -             |
| Single-wire half-duplex communication | X              | X             |
| IrDA SIR ENDEC block                  | X              | X             |
| LIN mode                              | X              | X             |
| Dual clock domain                     | X              | X             |
| Receiver timeout interrupt            | X              | X             |
| Modbus communication                  | X              | X             |
| Auto baud rate detection              | X              | X             |
| Driver Enable                         | X              | X             |

1. X: supported.

## 3.25 Serial peripheral interface (SPI)/inter-integrated sound interfaces (I2S)

The devices feature up to six SPIs in slave and master modes in full-duplex and simplex communication modes. SPI1, SPI4, SPI5, and SPI6 can communicate at up to 54 Mbits/s, SPI2 and SPI3 can communicate at up to 27 Mbit/s. The 3-bit prescaler gives 8 master mode frequencies and the frame is configurable from 4 to 16 bits. The SPI interfaces support NSS pulse mode, TI mode and Hardware CRC calculation. All SPIs can be served by the DMA controller.

Three standard I 2 S interfaces (multiplexed with SPI1, SPI2 and SPI3) are available. They can be operated in master or slave mode, in simplex communication modes, and can be configured to operate with a 16-/32-bit resolution as an input or output channel. Audio sampling frequencies from 8 kHz up to 192 kHz are supported. When either or both of the I 2 S interfaces is/are configured in master mode, the master clock can be output to the external DAC/CODEC at 256 times the sampling frequency.

All I2Sx can be served by the DMA controller.

## 3.26 Serial audio interface (SAI)

The devices embed two serial audio interfaces.

The serial audio interface is based on two independent audio subblocks which can operate as transmitter or receiver with their FIFO. Many audio protocols are supported by each block: I2S standards, LSB or MSB-justified, PCM/DSP, TDM, AC'97 and SPDIF output, supporting audio sampling frequencies from 8 kHz up to 192 kHz. Both subblocks can be

configured in master or in slave mode.

In master mode, the master clock can be output to the external DAC/CODEC at 256 times of the sampling frequency.

The two sub-blocks can be configured in synchronous mode when full-duplex mode is required.

![Image](DS_stm32f745ie_artifacts/image_000052_8051785a7ef840635e43593e9d8f182093a369fe87223e91ad88e33b44c36900.png)

SAI1 and SAI2 can be served by the DMA controller

## 3.27 SPDIFRX Receiver Interface (SPDIFRX)

The SPDIFRX peripheral, is designed to receive an S/PDIF flow compliant with IEC-60958 and IEC-61937. These standards support simple stereo streams up to high sample rate, and compressed multi-channel surround sound, such as those defined by Dolby or DTS (up to 5.1).

The main features of the SPDIFRX are the following:

- Up to 4 inputs available
- Automatic symbol rate detection
- Maximum symbol rate: 12.288 MHz
- Stereo stream from 32 to 192 kHz supported
- Supports Audio IEC-60958 and IEC-61937, consumer applications
- Parity bit management
- Communication using DMA for audio samples
- Communication using DMA for control and user channel information
- Interrupt capabilities

The SPDIFRX receiver provides all the necessary features to detect the symbol rate, and decode the incoming data stream. The user can select the wanted SPDIF input, and when a valid signal will be available, the SPDIFRX will re-sample the incoming signal, decode the manchester stream, recognize frames, sub-frames and blocks elements. It delivers to the CPU decoded data, and associated status flags.

The SPDIFRX also offers a signal named spdif\_frame\_sync, which toggles at the S/PDIF sub-frame rate that will be used to compute the exact sample rate for clock drift algorithms.

## 3.28 Audio PLL (PLLI2S)

The devices feature an additional dedicated PLL for audio I 2 S and SAI applications. It allows to achieve error-free I 2 S sampling clock accuracy without compromising on the CPU performance, while using USB peripherals.

The PLLI2S configuration can be modified to manage an I 2 S/SAI sample rate change without disabling the main PLL (PLL) used for CPU, USB and Ethernet interfaces.

The audio PLL can be programmed with very low error to obtain sampling rates ranging from 8 KHz to 192 KHz.

In addition to the audio PLL, a master clock input pin can be used to synchronize the I 2 S/SAI flow with an external PLL (or Codec output).

![Image](DS_stm32f745ie_artifacts/image_000053_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

46

## 3.29 Audio and LCD PLL(PLLSAI)

An additional PLL dedicated to audio and LCD-TFT is used for SAI1 peripheral in case the PLLI2S is programmed to achieve another audio sampling frequency (49.152 MHz or 11.2896 MHz) and the audio application requires both sampling frequencies simultaneously.

The PLLSAI is also used to generate the LCD-TFT clock.

## 3.30 SD/SDIO/MMC card host interface (SDMMC)

An SDMMC host interface is available, that supports MultiMediaCard System Specification Version 4.2 in three different databus modes: 1-bit (default), 4-bit and 8-bit.

The interface allows data transfer at up to 50 MHz, and is compliant with the SD Memory card specification version 2.0.

The SDMMC card specification version 2.0 is also supported with two different databus modes: 1-bit (default) and 4-bit.

The current version supports only one SD/SDMMC/MMC4.2 card at any one time and a stack of MMC4.1 or previous.

The SDMMC can be served by the DMA controller

## 3.31 Ethernet MAC interface with dedicated DMA and IEEE 1588 support

The devices provide an IEEE-802.3-2002-compliant media access controller (MAC) for ethernet LAN communications through an industry-standard medium-independent interface (MII) or a reduced medium-independent interface (RMII). The microcontroller requires an external physical interface device (PHY) to connect to the physical LAN bus (twisted-pair, fiber, etc.). The PHY is connected to the device MII port using 17 signals for MII or 9 signals for RMII, and can be clocked using the 25 MHz (MII) from the microcontroller.

The devices include the following features:

- Support of 10 and 100 Mbit/s rates
- Dedicated DMA controller allowing high-speed transfers between the dedicated SRAM and the descriptors
- Tagged MAC frame support (VLAN support)
- Half-duplex (CSMA/CD) and full-duplex operation
- MAC control sublayer (control frames) support
- 32-bit CRC generation and removal
- Several address filtering modes for physical and multicast address (multicast and group addresses)
- 32-bit status code for each transmitted or received frame
- Internal FIFOs to buffer transmit and receive frames. The transmit FIFO and the receive FIFO are both 2 Kbytes.
- Supports hardware PTP (precision time protocol) in accordance with IEEE 1588 2008 (PTP V2) with the time stamp comparator connected to the TIM2 input
- Triggers interrupt when system time becomes greater than target time

![Image](DS_stm32f745ie_artifacts/image_000054_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 3.32 Controller area network (bxCAN)

The two CANs are compliant with the 2.0A and B (active) specifications with a bitrate up to 1 Mbit/s. They can receive and transmit standard frames with 11-bit identifiers as well as extended frames with 29-bit identifiers. Each CAN has three transmit mailboxes, two receive FIFOS with 3 stages and 28 shared scalable filter banks (all of them can be used even if one CAN is used). 256 bytes of SRAM are allocated for each CAN.

## 3.33 Universal serial bus on-the-go full-speed (OTG\_FS)

The devices embed an USB OTG full-speed device/host/OTG peripheral with integrated transceivers. The USB OTG FS peripheral is compliant with the USB 2.0 specification and with the OTG 2.0 specification. It has software-configurable endpoint setting and supports suspend/resume. The USB OTG controller requires a dedicated 48 MHz clock that is generated by a PLL connected to the HSE oscillator.

The major features are:

- Combined Rx and Tx FIFO size of 1.28 Kbytes with dynamic FIFO sizing
- Support of the session request protocol (SRP) and host negotiation protocol (HNP)
- 1 bidirectional control endpoint + 5 IN endpoints + 5 OUT endpoints
- 12 host channels with periodic OUT support
- Software configurable to OTG1.3 and OTG2.0 modes of operation
- USB 2.0 LPM (Link Power Management) support
- Internal FS OTG PHY support
- HNP/SNP/IP inside (no need for any external resistor)

For OTG/Host modes, a power switch is needed in case bus-powered devices are connected

## 3.34 Universal serial bus on-the-go high-speed (OTG\_HS)

The devices embed a USB OTG high-speed (up to 480 Mb/s) device/host/OTG peripheral. The USB OTG HS supports both full-speed and high-speed operations. It integrates the transceivers for full-speed operation (12 MB/s) and features a UTMI low-pin interface (ULPI) for high-speed operation (480 MB/s). When using the USB OTG HS in HS mode, an external PHY device connected to the ULPI is required.

The USB OTG HS peripheral is compliant with the USB 2.0 specification and with the OTG 2.0 specification. It has software-configurable endpoint setting and supports suspend/resume. The USB OTG controller requires a dedicated 48 MHz clock that is generated by a PLL connected to the HSE oscillator.

![Image](DS_stm32f745ie_artifacts/image_000055_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

46

The major features are:

- Combined Rx and Tx FIFO size of 4 Kbytes with dynamic FIFO sizing
- Support of the session request protocol (SRP) and host negotiation protocol (HNP)
- 8 bidirectional endpoints
- 16 host channels with periodic OUT support
- Software configurable to OTG1.3 and OTG2.0 modes of operation
- USB 2.0 LPM (Link Power Management) support
- Internal FS OTG PHY support
- External HS or HS OTG operation supporting ULPI in SDR mode. The OTG PHY is connected to the microcontroller ULPI port through 12 signals. It can be clocked using the 60 MHz output.
- Internal USB DMA
- HNP/SNP/IP inside (no need for any external resistor)
- for OTG/Host modes, a power switch is needed in case bus-powered devices are connected

## 3.35 High-definition multimedia interface (HDMI) - consumer electronics control (CEC)

The devices embed a HDMI-CEC controller that provides hardware support for the Consumer Electronics Control (CEC) protocol (Supplement 1 to the HDMI standard).

This protocol provides high-level control functions between all audiovisual products in an environment. It is specified to operate at low speeds with minimum processing and memory overhead. It has a clock domain independent from the CPU clock, allowing the HDMI-CEC controller to wake-up the MCU from Stop mode on data reception.

## 3.36 Digital camera interface (DCMI)

The devices embed a camera interface that can connect with camera modules and CMOS sensors through an 8-bit to 14-bit parallel interface, to receive video data. The camera interface can sustain a data transfer rate up to 54 Mbyte/s at 54 MHz. It features:

- Programmable polarity for the input pixel clock and synchronization signals
- Parallel data communication can be 8-, 10-, 12- or 14-bit
- Supports 8-bit progressive video monochrome or raw bayer format, YCbCr 4:2:2 progressive video, RGB 565 progressive video or compressed data (like JPEG)
- Supports continuous mode or snapshot (a single frame) mode
- Capability to automatically crop the image

## 3.37 True Random number generator (RNG)

The RNG is a true random number generator that provides full entropy outputs to the application as 32-bit samples. It is composed of a live entropy source (analog) and an internal conditioning component.

![Image](DS_stm32f745ie_artifacts/image_000056_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

All devices embed an RNG that delivers 32-bit random numbers generated by an integrated analog circuit.

## 3.38 General-purpose input/outputs (GPIOs)

Each of the GPIO pins can be configured by software as output (push-pull or open-drain, with or without pull-up or pull-down), as input (floating, with or without pull-up or pull-down) or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog alternate functions. All GPIOs are high-current-capable and have speed selection to better manage internal noise, power consumption and electromagnetic emission.

The I/O configuration can be locked if needed by following a specific sequence in order to avoid spurious writing to the I/Os registers.

Fast I/O handling allowing maximum I/O toggling up to 108 MHz.

## 3.39 Analog-to-digital converters (ADCs)

Three 12-bit analog-to-digital converters are embedded and each ADC shares up to 16 external channels, performing conversions in the single-shot or scan mode. In scan mode, automatic conversion is performed on a selected group of analog inputs.

Additional logic functions embedded in the ADC interface allow:

- Simultaneous sample and hold
- Interleaved sample and hold

The ADC can be served by the DMA controller. An analog watchdog feature allows very precise monitoring of the converted voltage of one, some or all selected channels. An interrupt is generated when the converted voltage is outside the programmed thresholds.

To synchronize A/D conversion and timers, the ADCs could be triggered by any of TIM1, TIM2, TIM3, TIM4, TIM5, or TIM8 timer.

## 3.40 Temperature sensor

The temperature sensor has to generate a voltage that varies linearly with temperature. The conversion range is between 1.7 V and 3.6 V. The temperature sensor is internally connected to the same input channel as VBAT, ADC1\_IN18, which is used to convert the sensor output voltage into a digital value. When the temperature sensor and VBAT conversion are enabled at the same time, only VBAT conversion is performed.

As the offset of the temperature sensor varies from chip to chip due to process variation, the internal temperature sensor is mainly suitable for applications that detect temperature changes instead of absolute temperatures. If an accurate temperature reading is needed, then an external temperature sensor part should be used.

## 3.41 Digital-to-analog converter (DAC)

The two 12-bit buffered DAC channels can be used to convert two digital signals into two analog voltage signal outputs.

![Image](DS_stm32f745ie_artifacts/image_000057_e1e9a7a725748c5ce93f76ac1407add76004a1bb6975b676b204689d7f4bc50d.png)

46

This dual digital Interface supports the following features:

- two DAC converters: one for each output channel
- 8-bit or 12-bit monotonic output
- left or right data alignment in 12-bit mode
- synchronized update capability
- noise-wave generation
- triangular-wave generation
- dual DAC channel independent or simultaneous conversions
- DMA capability for each channel
- external triggers for conversion
- input voltage reference VREF+

Eight DAC trigger inputs are used in the device. The DAC channels are triggered through the timer update outputs that are also connected to different DMA streams.

## 3.42 Serial wire JTAG debug port (SWJ-DP)

The Arm SWJ-DP interface is embedded, and is a combined JTAG and serial wire debug port that enables either a serial wire debug or a JTAG probe to be connected to the target.

Debug is performed using 2 pins only instead of 5 required by the JTAG (JTAG pins could be re-use as GPIO with alternate function): the JTAG TMS and TCK pins are shared with SWDIO and SWCLK, respectively, and a specific sequence on the TMS pin is used to switch between JTAG-DP and SW-DP.

## 3.43 Embedded Trace Macrocell™

The Arm Embedded Trace Macrocell provides a greater visibility of the instruction and data flow inside the CPU core by streaming compressed data at a very high rate from the STM32F74xxx through a small number of ETM pins to an external hardware trace port analyzer (TPA) device. The TPA is connected to a host computer using USB, Ethernet, or any other high-speed channel. Real-time instruction and data flow activity can be recorded and then formatted for display on the host computer that runs the debugger software. TPA hardware is commercially available from common development tool vendors.

The Embedded Trace Macrocell operates with third party debugger software tools.

![Image](DS_stm32f745ie_artifacts/image_000058_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 4 Pinouts and pin description

Figure 11. STM32F74xVx LQFP100 pinout

![Image](DS_stm32f745ie_artifacts/image_000059_bd34ea939ad94a4b8810425f5fcb893c77905bb6aa442ed57a5c132854ac97a1.png)

2. The above figure shows the package top view.

![Image](DS_stm32f745ie_artifacts/image_000060_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

90

Figure 12. STM32F74xVx TFBGA100 ballout

![Image](DS_stm32f745ie_artifacts/image_000061_df2ea442ce3b83a22f360f45120700bfe14f0f4ba0f1d802aa243461dcbaf10b.png)

1. The above figure shows the package top view.

![Image](DS_stm32f745ie_artifacts/image_000062_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

![Image](DS_stm32f745ie_artifacts/image_000063_17148e3455ee76caafcdb2c57dbb8d453b1775fec5bd508bde5591dd92e46b73.png)

Figure 13. STM32F74xZx WLCSP143 ballout

![Image](DS_stm32f745ie_artifacts/image_000064_4f967bdb7986d45223d8cade6554ccc2831a165f5eec8ae36d7289daa8e55885.png)

1. The above figure shows the package top view.

90

Figure 14. STM32F74xZx LQFP144 pinout

![Image](DS_stm32f745ie_artifacts/image_000065_08b3029ec9188c96f512eb25247eba21b8e6c4620799ea7986919443501a839c.png)

1. The above figure shows the package top view.

![Image](DS_stm32f745ie_artifacts/image_000066_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

Figure 15. STM32F74xIx LQFP176 pinout

![Image](DS_stm32f745ie_artifacts/image_000067_b579a4a0510aeabd54e6aa33131fe05456706e4cc3ee0854936b07714f2758ef.png)

1. The above figure shows the package top view.

![Image](DS_stm32f745ie_artifacts/image_000068_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

90

Figure 16. STM32F74xBx LQFP208 pinout

![Image](DS_stm32f745ie_artifacts/image_000069_dbb15e650b4ea75346ec9f83b642bbb3131123c0aa64076b069d5a5d43a13c37.png)

1. The above figure shows the package top view.

![Image](DS_stm32f745ie_artifacts/image_000070_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

Figure 17. STM32F74xIx UFBGA176 ballout

![Image](DS_stm32f745ie_artifacts/image_000071_752cb049af29a47658f0c606b535f05a6280bf4dedf35d82578d2b8eeca5693f.png)

1. The above figure shows the package top view.

![Image](DS_stm32f745ie_artifacts/image_000072_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

90

Figure 18. STM32F74xNx TFBGA216 ballout

![Image](DS_stm32f745ie_artifacts/image_000073_eb31310dc36dcd885cef4948682812b6af61dd48de50c4c5ce12a925ed0c8aa0.png)

1. The above figure shows the package top view.

![Image](DS_stm32f745ie_artifacts/image_000074_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

Table 9. Legend/abbreviations used in the pinout table

| Name                 | Abbreviation                                                                                                                          | Definition                                                                                                                            |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Pin name             | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name |
| Pin type             | S                                                                                                                                     | Supply pin                                                                                                                            |
| Pin type             | I                                                                                                                                     | Input only pin                                                                                                                        |
| Pin type             | I/O                                                                                                                                   | Input / output pin                                                                                                                    |
| I/O structure        | FT                                                                                                                                    | 5 V tolerant I/O                                                                                                                      |
| I/O structure        | TTa                                                                                                                                   | 3.3 V tolerant I/O directly connected to ADC                                                                                          |
| I/O structure        | B                                                                                                                                     | Dedicated BOOT pin                                                                                                                    |
| I/O structure        | RST                                                                                                                                   | Bidirectional reset pin with weak pull-up resistor                                                                                    |
| Notes                | Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset                                      | Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset                                      |
| Alternate functions  | Functions selected through GPIOx_AFR registers                                                                                        | Functions selected through GPIOx_AFR registers                                                                                        |
| Additional functions | Functions directly selected/enabled through peripheral registers                                                                      | Functions directly selected/enabled through peripheral registers                                                                      |

Table 10. STM32F745xx and STM32F746xx pin and ball definition

|   Pin Number - LQFP100 | Pin Number - TFBGA100   | Pin Number - WLCSP143   |   Pin Number - LQFP144 | Pin Number - UFBGA176   |   Pin Number - LQFP176 |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                               | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-----------------------------------------------------------------------------------|------------------------|
|                      1 | A3                      | D8                      |                      1 | A2                      |                      1 |                      1 | A3                      | PE2                                   | I/O        | FT              | -       | TRACECLK, SPI4_SCK, SAI1_MCLK_A, QUADSPI_BK1_IO2, ETH_MII_TXD3, FMC_A23, EVENTOUT | -                      |
|                      2 | B3                      | C10                     |                      2 | A1                      |                      2 |                      2 | A2                      | PE3                                   | I/O        | FT              | -       | TRACED0, SAI1_SD_B, FMC_A19, EVENTOUT                                             | -                      |
|                      3 | C3                      | B11                     |                      3 | B1                      |                      3 |                      3 | A1                      | PE4                                   | I/O        | FT              | -       | TRACED1, SPI4_NSS, SAI1_FS_A, FMC_A20, DCMI_D4, LCD_B0, EVENTOUT                  | -                      |

![Image](DS_stm32f745ie_artifacts/image_000075_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   | Pin Number - LQFP208   | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                 | Additional functions              |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-----------------------------------------------------------------------------------------------------|-----------------------------------|
| 4                      | D3                      | D9                      | 4                      | B2                      | 4                      | 4                      | B1                      | PE5                                   | I/O        | FT              | -       | TRACED2, TIM9_CH1, SPI4_MISO, SAI1_SCK_A, FMC_A21, DCMI_D6, LCD_G0, EVENTOUT                        | -                                 |
| 5                      | E3                      | E8                      | 5                      | B3                      | 5                      | 5                      | B2                      | PE6                                   | I/O        | FT              | -       | TRACED3, TIM1_BKIN2, TIM9_CH2, SPI4_MOSI, SAI1_SD_A, SAI2_MCK_B, FMC_A22, DCMI_D7, LCD_G1, EVENTOUT | -                                 |
| -                      | -                       | -                       | -                      | -                       | -                      | -                      | G6                      | VSS                                   | S          | -               | -       | -                                                                                                   | -                                 |
| -                      | -                       | -                       | -                      | -                       | -                      | -                      | F5                      | VDD                                   | S          | -               | -       | -                                                                                                   | -                                 |
| 6                      | B2                      | C11                     | 6                      | C1                      | 6                      | 6                      | C1                      | VBAT                                  | S          | -               | -       | -                                                                                                   | -                                 |
| -                      | -                       | -                       | -                      | D2                      | 7                      | 7                      | C2                      | PI8                                   | I/O        | FT              | (2) (3) | EVENTOUT                                                                                            | RTC_TAMP2/ RTC_TS,WK UP5          |
| 7                      | A2                      | D10                     | 7                      | D1                      | 8                      | 8                      | D1                      | PC13                                  | I/O        | FT              | (2) (3) | EVENTOUT                                                                                            | RTC_TAMP1/ RTC_TS/RTC _OUT,WKUP 4 |
| 8                      | A1                      | D11                     | 8                      | E1                      | 9                      | 9                      | E1                      | PC14- OSC32_I N(PC14)                 | I/O        | FT              | (2) (3) | EVENTOUT                                                                                            | OSC32_IN                          |
| 9                      | B1                      | E11                     | 9                      | F1                      | 10                     | 10                     | F1                      | PC15- OSC32_ OUT(PC 15)               | I/O        | FT              | (2) (3) | EVENTOUT                                                                                            | OSC32_OUT                         |
| -                      | -                       | -                       | -                      | -                       | -                      | -                      | G5                      | VDD                                   | S          | -               | -       | -                                                                                                   | -                                 |
| -                      | -                       | -                       | -                      | D3                      | 11                     | 11                     | E4                      | PI9                                   | I/O        | FT              | -       | CAN1_RX, FMC_D30, LCD_VSYNC, EVENTOUT                                                               | -                                 |
| -                      | -                       | -                       | -                      | E3                      | 12                     | 12                     | D5                      | PI10                                  | I/O        | FT              | -       | ETH_MII_RX_ER, FMC_D31, LCD_HSYNC, EVENTOUT                                                         | -                                 |

![Image](DS_stm32f745ie_artifacts/image_000076_0b49a4ea0d4b6cbda48db255c287e0d2cc0ee0379787dee84c7ea4f5d4d8f488.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                   | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-----------------------------------------------------------------------|------------------------|
| -                      | -                       | -                       | -                      | E4                      | 13                     |                     13 | F3                      | PI11                                  | I/O        | FT              | -       | OTG_HS_ULPI_DIR, EVENTOUT                                             | WKUP6                  |
| -                      | -                       | E7                      | -                      | F2                      | 14                     |                     14 | F2                      | VSS                                   | S          | -               | -       | -                                                                     | -                      |
| -                      | -                       | E10                     | -                      | F3                      | 15                     |                     15 | F4                      | VDD                                   | S          | -               | -       | -                                                                     | -                      |
| -                      | -                       | F11                     | 10                     | E2                      | 16                     |                     16 | D2                      | PF0                                   | I/O        | FT              | -       | I2C2_SDA, FMC_A0, EVENTOUT                                            | -                      |
| -                      | -                       | E9                      | 11                     | H3                      | 17                     |                     17 | E2                      | PF1                                   | I/O        | FT              | -       | I2C2_SCL, FMC_A1, EVENTOUT                                            | -                      |
| -                      | -                       | F10                     | 12                     | H2                      | 18                     |                     18 | G2                      | PF2                                   | I/O        | FT              | -       | I2C2_SMBA, FMC_A2, EVENTOUT                                           | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     19 | E3                      | PI12                                  | I/O        | FT              | -       | LCD_HSYNC, EVENTOUT                                                   | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     20 | G3                      | PI13                                  | I/O        | FT              | -       | LCD_VSYNC, EVENTOUT                                                   | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     21 | H3                      | PI14                                  | I/O        | FT              | -       | LCD_CLK, EVENTOUT                                                     | -                      |
| -                      | -                       | G11                     | 13                     | J2                      | 19                     |                     22 | H2                      | PF3                                   | I/O        | FT              | -       | FMC_A3, EVENTOUT                                                      | ADC3_IN9               |
| -                      | -                       | F9                      | 14                     | J3                      | 20                     |                     23 | J2                      | PF4                                   | I/O        | FT              | -       | FMC_A4, EVENTOUT                                                      | ADC3_IN14              |
| -                      | -                       | F8                      | 15                     | K3                      | 21                     |                     24 | K3                      | PF5                                   | I/O        | FT              | -       | FMC_A5, EVENTOUT                                                      | ADC3_IN15              |
| 10                     | C2                      | H7                      | 16                     | G2                      | 22                     |                     25 | H6                      | VSS                                   | S          | -               | -       | -                                                                     | -                      |
| 11                     | D2                      | -                       | 17                     | G3                      | 23                     |                     26 | H5                      | VDD                                   | S          | -               | -       | -                                                                     | -                      |
| -                      | -                       | G10                     | 18                     | K2                      | 24                     |                     27 | K2                      | PF6                                   | I/O        | FT              | -       | TIM10_CH1, SPI5_NSS, SAI1_SD_B, UART7_Rx, QUADSPI_BK1_IO3, EVENTOUT   | ADC3_IN4               |
| -                      | -                       | F7                      | 19                     | K1                      | 25                     |                     28 | K1                      | PF7                                   | I/O        | FT              | -       | TIM11_CH1, SPI5_SCK, SAI1_MCLK_B, UART7_Tx, QUADSPI_BK1_IO2, EVENTOUT | ADC3_IN5               |

![Image](DS_stm32f745ie_artifacts/image_000077_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   |   Pin Number - LQFP144 | Pin Number - UFBGA176   |   Pin Number - LQFP176 |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                    | Additional functions           |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|------------------------------------------------------------------------|--------------------------------|
| -                      | -                       | H11                     |                     20 | L3                      |                     26 |                     29 | L3                      | PF8                                   | I/O        | FT              | -       | SPI5_MISO, SAI1_SCK_B, UART7_RTS, TIM13_CH1, QUADSPI_BK1_IO0, EVENTOUT | ADC3_IN6                       |
| -                      | -                       | G8                      |                     21 | L2                      |                     27 |                     30 | L2                      | PF9                                   | I/O        | FT              | -       | SPI5_MOSI, SAI1_FS_B, UART7_CTS, TIM14_CH1, QUADSPI_BK1_IO1, EVENTOUT  | ADC3_IN7                       |
| -                      | -                       | G9                      |                     22 | L1                      |                     28 |                     31 | L1                      | PF10                                  | I/O        | FT              | -       | DCMI_D11, LCD_DE, EVENTOUT                                             | ADC3_IN8                       |
| 12                     | C1                      | J11                     |                     23 | G1                      |                     29 |                     32 | G1                      | PH0- OSC_IN( PH0)                     | I/O        | FT              | -       | EVENTOUT                                                               | OSC_IN (4)                     |
| 13                     | D1                      | H10                     |                     24 | H1                      |                     30 |                     33 | H1                      | PH1- OSC_OU T(PH1)                    | I/O        | FT              | -       | EVENTOUT                                                               | OSC_OUT (4)                    |
| 14                     | E1                      | H9                      |                     25 | J1                      |                     31 |                     34 | J1                      | NRST                                  | I/O        | RS T            | -       | -                                                                      | -                              |
| 15                     | F1                      | H8                      |                     26 | M2                      |                     32 |                     35 | M2                      | PC0                                   | I/O        | FT              | (4)     | SAI2_FS_B, OTG_HS_ULPI_STP, FMC_SDNWE, LCD_R5, EVENTOUT                | ADC123_IN1 0                   |
| 16                     | F2                      | K11                     |                     27 | M3                      |                     33 |                     36 | M3                      | PC1                                   | I/O        | FT              | (4)     | TRACED0, SPI2_MOSI/I2S2_SD, SAI1_SD_A, ETH_MDC, EVENTOUT               | ADC123_IN1 1, RTC_TAMP3, WKUP3 |
| 17                     | E2                      | J10                     |                     28 | M4                      |                     34 |                     37 | M4                      | PC2                                   | I/O        | FT              | (4)     | SPI2_MISO, OTG_HS_ULPI_DIR, ETH_MII_TXD2, FMC_SDNE0, EVENTOUT          | ADC123_IN1 2                   |

![Image](DS_stm32f745ie_artifacts/image_000078_0b49a4ea0d4b6cbda48db255c287e0d2cc0ee0379787dee84c7ea4f5d4d8f488.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   | Pin Number - LQFP208   | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                       | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|---------------------------------------------------------------------------------------------------------------------------|------------------------|
| 18                     | F3                      | J9                      | 29                     | M5                      | 35                     | 38                     | L4                      | PC3                                   | I/O        | FT              | (4)     | SPI2_MOSI/I2S2_SD, OTG_HS_ULPI_NXT, ETH_MII_TX_CLK, FMC_SDCKE0, EVENTOUT                                                  | ADC123_IN1 3           |
| -                      | -                       | G7                      | 30                     | G3                      | 36                     | 39                     | J5                      | VDD                                   | S          | -               | -       | -                                                                                                                         | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      | -                      | J6                      | VSS                                   | S          | -               | -       | -                                                                                                                         | -                      |
| 19                     | G1                      | K10                     | 31                     | M1                      | 37                     | 40                     | M1                      | VSSA                                  | S          | -               | -       | -                                                                                                                         | -                      |
| -                      | -                       | -                       | -                      | N1                      | -                      | -                      | N1                      | VREF-                                 | S          | -               | -       | -                                                                                                                         | -                      |
| 20                     | -                       | L11                     | 32                     | P1                      | 38                     | 41                     | P1                      | VREF+                                 | S          | -               | -       | -                                                                                                                         | -                      |
| 21                     | H1                      | L10                     | 33                     | R1                      | 39                     | 42                     | R1                      | VDDA                                  | S          | -               | -       | -                                                                                                                         | -                      |
| 22                     | G2                      | K9                      | 34                     | N3                      | 40                     | 43                     | N3                      | PA0- WKUP(P A0)                       | I/O        | FT              | (5)     | TIM2_CH1/TIM2_ETR, TIM5_CH1, TIM8_ETR, USART2_CTS, UART4_TX, SAI2_SD_B, ETH_MII_CRS, EVENTOUT                             | ADC123_IN0, WKUP1 (4)  |
| 23                     | H2                      | K8                      | 35                     | N2                      | 41                     | 44                     | N2                      | PA1                                   | I/O        | FT              | (4)     | TIM2_CH2, TIM5_CH2, USART2_RTS, UART4_RX, QUADSPI_BK1_IO3, SAI2_MCK_B, ETH_MII_RX_CLK/ETH_ RMII_REF_CLK, LCD_R2, EVENTOUT | ADC123_IN1             |
| 24                     | J2                      | L9                      | 36                     | P2                      | 42                     | 45                     | P2                      | PA2                                   | I/O        | FT              | (4)     | TIM2_CH3, TIM5_CH3, TIM9_CH1, USART2_TX, SAI2_SCK_B, ETH_MDIO, LCD_R1, EVENTOUT                                           | ADC123_IN2, WKUP2      |
| -                      | -                       | -                       | -                      | F4                      | 43                     | 46                     | K4                      | PH2                                   | I/O        | FT              |         | LPTIM1_IN2, QUADSPI_BK2_IO0, SAI2_SCK_B, ETH_MII_CRS, FMC_SDCKE0, LCD_R0, EVENTOUT                                        | -                      |

![Image](DS_stm32f745ie_artifacts/image_000079_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   | Pin Number - LQFP208   | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                        | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------------------|------------------------|
| -                      | -                       | -                       | -                      | G4                      | 44                     | 47                     | J4                      | PH3                                   | I/O        | FT              | -       | QUADSPI_BK2_IO1, SAI2_MCK_B, ETH_MII_COL, FMC_SDNE0, LCD_R1, EVENTOUT                      | -                      |
| -                      | -                       | -                       | -                      | H4                      | 45                     | 48                     | H4                      | PH4                                   | I/O        | FT              | -       | I2C2_SCL, OTG_HS_ULPI_NXT, EVENTOUT                                                        | -                      |
| -                      | -                       | -                       | -                      | J4                      | 46                     | 49                     | J3                      | PH5                                   | I/O        | FT              | -       | I2C2_SDA, SPI5_NSS, FMC_SDNWE, EVENTOUT                                                    | -                      |
| 25                     | K2                      | M11                     | 37                     | R2                      | 47                     | 50                     | R2                      | PA3                                   | I/O        | FT              | (4)     | TIM2_CH4, TIM5_CH4, TIM9_CH2, USART2_RX, OTG_HS_ULPI_D0, ETH_MII_COL, LCD_B5, EVENTOUT     | ADC123_IN3             |
| 26                     | J1                      | -                       | 38                     | -                       | -                      | 51                     | K6                      | VSS                                   | S          | -               | -       | -                                                                                          | -                      |
| -                      | E6                      | N11                     | -                      | L4                      | 48                     | -                      | L5                      | BYPASS _REG                           | I          | FT              | -       | -                                                                                          | -                      |
| 27                     | K1                      | J8                      | 39                     | K4                      | 49                     | 52                     | K5                      | VDD                                   | S          | -               | -       | -                                                                                          | -                      |
| 28                     | G3                      | M10                     | 40                     | N4                      | 50                     | 53                     | N4                      | PA4                                   | I/O        | TT a            | (4)     | SPI1_NSS/I2S1_WS, SPI3_NSS/I2S3_WS, USART2_CK, OTG_HS_SOF, DCMI_HSYNC, LCD_VSYNC, EVENTOUT | ADC12_IN4, DAC_OUT1    |
| 29                     | H3                      | M9                      | 41                     | P4                      | 51                     | 54                     | P4                      | PA5                                   | I/O        | TT a            | (4)     | TIM2_CH1/TIM2_ETR, TIM8_CH1N, SPI1_SCK/I2S1_CK, OTG_HS_ULPI_CK, LCD_R4, EVENTOUT           | ADC12_IN5, DAC_OUT2    |
| 30                     | J3                      | N10                     | 42                     | P3                      | 52                     | 55                     | P3                      | PA6                                   | I/O        | FT              | (4)     | TIM1_BKIN, TIM3_CH1, TIM8_BKIN, SPI1_MISO, TIM13_CH1, DCMI_PIXCLK, LCD_G2, EVENTOUT        | ADC12_IN6              |

![Image](DS_stm32f745ie_artifacts/image_000080_0b49a4ea0d4b6cbda48db255c287e0d2cc0ee0379787dee84c7ea4f5d4d8f488.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                               | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-------------------------------------------------------------------------------------------------------------------|------------------------|
| 31                     | K3                      | L8                      | 43                     | R3                      | 53                     |                     56 | R3                      | PA7                                   | I/O        | FT              | (4)     | TIM1_CH1N, TIM3_CH2, TIM8_CH1N, SPI1_MOSI/I2S1_SD, TIM14_CH1, ETH_MII_RX_DV/ETH_R MII_CRS_DV, FMC_SDNWE, EVENTOUT | ADC12_IN7              |
| 32                     | G4                      | M8                      | 44                     | N5                      | 54                     |                     57 | N5                      | PC4                                   | I/O        | FT              | (4)     | I2S1_MCK, SPDIFRX_IN2, ETH_MII_RXD0/ETH_RM II_RXD0, FMC_SDNE0, EVENTOUT                                           | ADC12_IN14             |
| 33                     | H4                      | N9                      | 45                     | P5                      | 55                     |                     58 | P5                      | PC5                                   | I/O        | FT              | (4)     | SPDIFRX_IN3, ETH_MII_RXD1/ETH_RM II_RXD1, FMC_SDCKE0, EVENTOUT                                                    | ADC12_IN15             |
| -                      | -                       | J7                      | -                      | -                       | -                      |                     59 | L7                      | VDD                                   | S          | -               | -       | -                                                                                                                 | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     60 | L6                      | VSS                                   | S          | -               | -       | -                                                                                                                 | -                      |
| 34                     | J4                      | N8                      | 46                     | R5                      | 56                     |                     61 | R5                      | PB0                                   | I/O        | FT              | (4)     | TIM1_CH2N, TIM3_CH3, TIM8_CH2N, UART4_CTS, LCD_R3, OTG_HS_ULPI_D1, ETH_MII_RXD2, EVENTOUT                         | ADC12_IN8              |
| 35                     | K4                      | K7                      | 47                     | R4                      | 57                     |                     62 | R4                      | PB1                                   | I/O        | FT              | (4)     | TIM1_CH3N, TIM3_CH4, TIM8_CH3N, LCD_R6, OTG_HS_ULPI_D2, ETH_MII_RXD3, EVENTOUT                                    | ADC12_IN9              |
| 36                     | G5                      | L7                      | 48                     | M6                      | 58                     |                     63 | M5                      | PB2                                   | I/O        | FT              | -       | SAI1_SD_A, SPI3_MOSI/I2S3_SD, QUADSPI_CLK, EVENTOUT                                                               | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     64 | G4                      | PI15                                  | I/O        | FT              | -       | LCD_R0, EVENTOUT                                                                                                  | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     65 | R6                      | PJ0                                   | I/O        | FT              | -       | LCD_R1, EVENTOUT                                                                                                  | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     66 | R7                      | PJ1                                   | I/O        | FT              | -       | LCD_R2, EVENTOUT                                                                                                  | -                      |

![Image](DS_stm32f745ie_artifacts/image_000081_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                     | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|---------------------------------------------------------|------------------------|
| -                      | -                       | -                       | -                      | -                       | -                      |                     67 | P7                      | PJ2                                   | I/O        | FT              | -       | LCD_R3, EVENTOUT                                        | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     68 | N8                      | PJ3                                   | I/O        | FT              | -       | LCD_R4, EVENTOUT                                        | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     69 | M9                      | PJ4                                   | I/O        | FT              | -       | LCD_R5, EVENTOUT                                        | -                      |
| -                      | -                       | M7                      | 49                     | R6                      | 59                     |                     70 | P8                      | PF11                                  | I/O        | FT              | -       | SPI5_MOSI, SAI2_SD_B, FMC_SDNRAS, DCMI_D12, EVENTOUT    | -                      |
| -                      | -                       | N7                      | 50                     | P6                      | 60                     |                     71 | M6                      | PF12                                  | I/O        | FT              | -       | FMC_A6, EVENTOUT                                        | -                      |
| -                      | -                       | -                       | 51                     | M8                      | 61                     |                     72 | K7                      | VSS                                   | S          | -               | -       | -                                                       | -                      |
| -                      | -                       | -                       | 52                     | N8                      | 62                     |                     73 | L8                      | VDD                                   | S          | -               | -       | -                                                       | -                      |
| -                      | -                       | K6                      | 53                     | N6                      | 63                     |                     74 | N6                      | PF13                                  | I/O        | FT              | -       | I2C4_SMBA, FMC_A7, EVENTOUT                             | -                      |
| -                      | -                       | L6                      | 54                     | R7                      | 64                     |                     75 | P6                      | PF14                                  | I/O        | FT              | -       | I2C4_SCL, FMC_A8, EVENTOUT                              | -                      |
| -                      | -                       | M6                      | 55                     | P7                      | 65                     |                     76 | M8                      | PF15                                  | I/O        | FT              | -       | I2C4_SDA, FMC_A9, EVENTOUT                              | -                      |
| -                      | -                       | N6                      | 56                     | N7                      | 66                     |                     77 | N7                      | PG0                                   | I/O        | FT              | -       | FMC_A10, EVENTOUT                                       | -                      |
| -                      | -                       | K5                      | 57                     | M7                      | 67                     |                     78 | M7                      | PG1                                   | I/O        | FT              | -       | FMC_A11, EVENTOUT                                       | -                      |
| 37                     | H5                      | L5                      | 58                     | R8                      | 68                     |                     79 | R8                      | PE7                                   | I/O        | FT              | -       | TIM1_ETR, UART7_Rx, QUADSPI_BK2_IO0, FMC_D4, EVENTOUT   | -                      |
| 38                     | J5                      | M5                      | 59                     | P8                      | 69                     |                     80 | N9                      | PE8                                   | I/O        | FT              | -       | TIM1_CH1N, UART7_Tx, QUADSPI_BK2_IO1, FMC_D5, EVENTOUT  | -                      |
| 39                     | K5                      | N5                      | 60                     | P9                      | 70                     |                     81 | P9                      | PE9                                   | I/O        | FT              | -       | TIM1_CH1, UART7_RTS, QUADSPI_BK2_IO2, FMC_D6, EVENTOUT  | -                      |
| -                      | -                       | H3                      | 61                     | M9                      | 71                     |                     82 | K8                      | VSS                                   | S          | -               | -       | -                                                       | -                      |
| -                      | -                       | J5                      | 62                     | N9                      | 72                     |                     83 | L9                      | VDD                                   | S          | -               | -       | -                                                       | -                      |
| 40                     | G6                      | J4                      | 63                     | R9                      | 73                     |                     84 | R9                      | PE10                                  | I/O        | FT              | -       | TIM1_CH2N, UART7_CTS, QUADSPI_BK2_IO3, FMC_D7, EVENTOUT | -                      |

![Image](DS_stm32f745ie_artifacts/image_000082_0b49a4ea0d4b6cbda48db255c287e0d2cc0ee0379787dee84c7ea4f5d4d8f488.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                              | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------------------------|------------------------|
| 41                     | H6                      | K4                      | 64                     | P10                     | 74                     |                     85 | P10                     | PE11                                  | I/O        | FT              | -       | TIM1_CH2, SPI4_NSS, SAI2_SD_B, FMC_D8, LCD_G3, EVENTOUT                                          | -                      |
| 42                     | J6                      | L4                      | 65                     | R10                     | 75                     |                     86 | R10                     | PE12                                  | I/O        | FT              | -       | TIM1_CH3N, SPI4_SCK, SAI2_SCK_B, FMC_D9, LCD_B4, EVENTOUT                                        | -                      |
| 43                     | K6                      | N4                      | 66                     | N11                     | 76                     |                     87 | R12                     | PE13                                  | I/O        | FT              | -       | TIM1_CH3, SPI4_MISO, SAI2_FS_B, FMC_D10, LCD_DE, EVENTOUT                                        | -                      |
| 44                     | G7                      | M4                      | 67                     | P11                     | 77                     |                     88 | P11                     | PE14                                  | I/O        | FT              | -       | TIM1_CH4, SPI4_MOSI, SAI2_MCK_B, FMC_D11, LCD_CLK, EVENTOUT                                      | -                      |
| 45                     | H7                      | L3                      | 68                     | R11                     | 78                     |                     89 | R11                     | PE15                                  | I/O        | FT              | -       | TIM1_BKIN, FMC_D12, LCD_R7, EVENTOUT                                                             | -                      |
| 46                     | J7                      | M3                      | 69                     | R12                     | 79                     |                     90 | P12                     | PB10                                  | I/O        | FT              | -       | TIM2_CH3, I2C2_SCL, SPI2_SCK/I2S2_CK, USART3_TX, OTG_HS_ULPI_D3, ETH_MII_RX_ER, LCD_G4, EVENTOUT | -                      |
| 47                     | K7                      | N3                      | 70                     | R13                     | 80                     |                     91 | R13                     | PB11                                  | I/O        | FT              | -       | TIM2_CH4, I2C2_SDA, USART3_RX, OTG_HS_ULPI_D4, ETH_MII_TX_EN/ETH_R MII_TX_EN, LCD_G5, EVENTOUT   | -                      |
| 48                     | F8                      | N2                      | 71                     | M10                     | 81                     |                     92 | L11                     | VCAP_1                                | S          | -               | -       | -                                                                                                | -                      |
| 49                     | -                       | H2                      | -                      | -                       | -                      |                     93 | K9                      | VSS                                   | S          | -               | -       | -                                                                                                | -                      |
| 50                     | -                       | J6                      | 72                     | N10                     | 82                     |                     94 | L10                     | VDD                                   | S          | -               | -       | -                                                                                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                     95 | M14                     | PJ5                                   | I/O        | FT              | -       | LCD_R6, EVENTOUT                                                                                 | -                      |
| -                      | -                       | -                       | -                      | M11                     | 83                     |                     96 | P13                     | PH6                                   | I/O        | FT              | -       | I2C2_SMBA, SPI5_SCK, TIM12_CH1, ETH_MII_RXD2, FMC_SDNE1, DCMI_D8, EVENTOUT                       | -                      |

![Image](DS_stm32f745ie_artifacts/image_000083_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   |   Pin Number - LQFP176 | Pin Number - LQFP208   | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                          | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|------------------------------------------------------------------------------------------------------------------------------|------------------------|
| -                      | -                       | -                       | -                      | N12                     |                     84 | 97                     | N13                     | PH7                                   | I/O        | FT              | -       | I2C3_SCL, SPI5_MISO, ETH_MII_RXD3, FMC_SDCKE1, DCMI_D9, EVENTOUT                                                             | -                      |
| -                      | -                       | -                       | -                      | M12                     |                     85 | 98                     | P14                     | PH8                                   | I/O        | FT              | -       | I2C3_SDA, FMC_D16, DCMI_HSYNC, LCD_R2, EVENTOUT                                                                              | -                      |
| -                      | -                       | -                       | -                      | M13                     |                     86 | 99                     | N14                     | PH9                                   | I/O        | FT              | -       | I2C3_SMBA, TIM12_CH2, FMC_D17, DCMI_D0, LCD_R3, EVENTOUT                                                                     | -                      |
| -                      | -                       | -                       | -                      | L13                     |                     87 | 100                    | P15                     | PH10                                  | I/O        | FT              | -       | TIM5_CH1, I2C4_SMBA, FMC_D18, DCMI_D1, LCD_R4, EVENTOUT                                                                      | -                      |
| -                      | -                       | -                       | -                      | L12                     |                     88 | 101                    | N15                     | PH11                                  | I/O        | FT              | -       | TIM5_CH2, I2C4_SCL, FMC_D19, DCMI_D2, LCD_R5, EVENTOUT                                                                       | -                      |
| -                      | -                       | -                       | -                      | K12                     |                     89 | 102                    | M15                     | PH12                                  | I/O        | FT              | -       | TIM5_CH3, I2C4_SDA, FMC_D20, DCMI_D3, LCD_R6, EVENTOUT                                                                       | -                      |
| -                      | -                       | -                       | -                      | H12                     |                     90 | -                      | K10                     | VSS                                   | S          | -               | -       | -                                                                                                                            | -                      |
| -                      | -                       | -                       | -                      | J12                     |                     91 | 103                    | K11                     | VDD                                   | S          | -               | -       | -                                                                                                                            | -                      |
| 51                     | K8                      | M2                      | 73                     | P12                     |                     92 | 104                    | L13                     | PB12                                  | I/O        | FT              | -       | TIM1_BKIN, I2C2_SMBA, SPI2_NSS/I2S2_WS, USART3_CK, CAN2_RX, OTG_HS_ULPI_D5, ETH_MII_TXD0/ETH_RM II_TXD0, OTG_HS_ID, EVENTOUT | -                      |
| 52                     | J8                      | N1                      | 74                     | P13                     |                     93 | 105                    | K14                     | PB13                                  | I/O        | FT              | -       | TIM1_CH1N, SPI2_SCK/I2S2_CK, USART3_CTS, CAN2_TX, OTG_HS_ULPI_D6, ETH_MII_TXD1/ETH_RM II_TXD1, EVENTOUT                      | OTG_HS_VB US           |

![Image](DS_stm32f745ie_artifacts/image_000084_0b49a4ea0d4b6cbda48db255c287e0d2cc0ee0379787dee84c7ea4f5d4d8f488.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

|   Pin Number - LQFP100 | Pin Number - TFBGA100   | Pin Number - WLCSP143   |   Pin Number - LQFP144 | Pin Number - UFBGA176   |   Pin Number - LQFP176 |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                               | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|---------------------------------------------------------------------------------------------------|------------------------|
|                     53 | H10                     | K3                      |                     75 | R14                     |                     94 |                    106 | R14                     | PB14                                  | I/O        | FT              | -       | TIM1_CH2N, TIM8_CH2N, SPI2_MISO, USART3_RTS, TIM12_CH1, OTG_HS_DM, EVENTOUT                       | -                      |
|                     54 | G10                     | J3                      |                     76 | R15                     |                     95 |                    107 | R15                     | PB15                                  | I/O        | FT              | -       | RTC_REFIN, TIM1_CH3N, TIM8_CH3N, SPI2_MOSI/I2S2_SD, TIM12_CH2, OTG_HS_DP, EVENTOUT                | -                      |
|                     55 | K9                      | L2                      |                     77 | P15                     |                     96 |                    108 | L15                     | PD8                                   | I/O        | FT              | -       | USART3_TX, SPDIFRX_IN11, FMC_D13, EVENTOUT                                                        | -                      |
|                     56 | J9                      | M1                      |                     78 | P14                     |                     97 |                    109 | L14                     | PD9                                   | I/O        | FT              | -       | USART3_RX, FMC_D14, EVENTOUT                                                                      | -                      |
|                     57 | H9                      | H4                      |                     79 | N15                     |                     98 |                    110 | K15                     | PD10                                  | I/O        | FT              | -       | USART3_CK, FMC_D15, LCD_B3, EVENTOUT                                                              | -                      |
|                     58 | G9                      | K2                      |                     80 | N14                     |                     99 |                    111 | N10                     | PD11                                  | I/O        | FT              | -       | I2C4_SMBA, USART3_CTS, QUADSPI_BK1_IO0, SAI2_SD_A, FMC_A16/FMC_CLE, EVENTOUT                      | -                      |
|                     59 | K10                     | H6                      |                     81 | N13                     |                    100 |                    112 | M10                     | PD12                                  | I/O        | FT              | -       | TIM4_CH1, LPTIM1_IN1, I2C4_SCL, USART3_RTS, QUADSPI_BK1_IO1, SAI2_FS_A, FMC_A17/FMC_ALE, EVENTOUT | -                      |
|                     60 | J10                     | H5                      |                     82 | M15                     |                    101 |                    113 | M11                     | PD13                                  | I/O        | FT              | -       | TIM4_CH2, LPTIM1_OUT, I2C4_SDA, QUADSPI_BK1_IO3, SAI2_SCK_A, FMC_A18, EVENTOUT                    | -                      |

![Image](DS_stm32f745ie_artifacts/image_000085_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                             | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-------------------------------------------------|------------------------|
| -                      | -                       | -                       | 83                     | -                       | 102                    |                    114 | J10                     | VSS                                   | S          | -               | -       | -                                               | -                      |
| -                      | -                       | L1                      | 84                     | J13                     | 103                    |                    115 | J11                     | VDD                                   | S          | -               | -       | -                                               | -                      |
| 61                     | H8                      | J2                      | 85                     | M14                     | 104                    |                    116 | L12                     | PD14                                  | I/O        | FT              | -       | TIM4_CH3, UART8_CTS, FMC_D0, EVENTOUT           | -                      |
| 62                     | G8                      | K1                      | 86                     | L14                     | 105                    |                    117 | K13                     | PD15                                  | I/O        | FT              | -       | TIM4_CH4, UART8_RTS, FMC_D1, EVENTOUT           | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    118 | K12                     | PJ6                                   | I/O        | FT              | -       | LCD_R7, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    119 | J12                     | PJ7                                   | I/O        | FT              | -       | LCD_G0, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    120 | H12                     | PJ8                                   | I/O        | FT              | -       | LCD_G1, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    121 | J13                     | PJ9                                   | I/O        | FT              | -       | LCD_G2, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    122 | H13                     | PJ10                                  | I/O        | FT              | -       | LCD_G3, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    123 | G12                     | PJ11                                  | I/O        | FT              | -       | LCD_G4, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    124 | H11                     | VDD                                   | S          | -               | -       | -                                               | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    125 | H10                     | VSS                                   | S          | -               | -       | -                                               | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    126 | G13                     | PK0                                   | I/O        | FT              | -       | LCD_G5, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    127 | F12                     | PK1                                   | I/O        | FT              | -       | LCD_G6, EVENTOUT                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    128 | F13                     | PK2                                   | I/O        | FT              | -       | LCD_G7, EVENTOUT                                | -                      |
| -                      | -                       | J1                      | 87                     | L15                     | 106                    |                    129 | M13                     | PG2                                   | I/O        | FT              | -       | FMC_A12, EVENTOUT                               | -                      |
| -                      | -                       | G3                      | 88                     | K15                     | 107                    |                    130 | M12                     | PG3                                   | I/O        | FT              | -       | FMC_A13, EVENTOUT                               | -                      |
| -                      | -                       | G5                      | 89                     | K14                     | 108                    |                    131 | N12                     | PG4                                   | I/O        | FT              | -       | FMC_A14/FMC_BA0, EVENTOUT                       | -                      |
| -                      | -                       | G6                      | 90                     | K13                     | 109                    |                    132 | N11                     | PG5                                   | I/O        | FT              | -       | FMC_A15/FMC_BA1, EVENTOUT                       | -                      |
| -                      | -                       | G4                      | 91                     | J15                     | 110                    |                    133 | J15                     | PG6                                   | I/O        | FT              | -       | DCMI_D12, LCD_R7, EVENTOUT                      | -                      |
| -                      | -                       | H1                      | 92                     | J14                     | 111                    |                    134 | J14                     | PG7                                   | I/O        | FT              | -       | USART6_CK, FMC_INT, DCMI_D13, LCD_CLK, EVENTOUT | -                      |

![Image](DS_stm32f745ie_artifacts/image_000086_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   |   Pin Number - LQFP144 | Pin Number - UFBGA176   |   Pin Number - LQFP176 |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                    | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------------------------------|------------------------|
| -                      | -                       | G2                      |                     93 | H14                     |                    112 |                    135 | H14                     | PG8                                   | I/O        | FT              | -       | SPI6_NSS, SPDIFRX_IN2, USART6_RTS, ETH_PPS_OUT, FMC_SDCLK, EVENTOUT                                    | -                      |
| -                      | -                       | D2                      |                     94 | G12                     |                    113 |                    136 | G10                     | VSS                                   | S          | -               | -       | -                                                                                                      | -                      |
| -                      | F6                      | G1                      |                     95 | H13                     |                    114 |                    137 | G11                     | VDDUSB                                | S          | -               | -       | -                                                                                                      | -                      |
| 63                     | F10                     | F2                      |                     96 | H15                     |                    115 |                    138 | H15                     | PC6                                   | I/O        | FT              | -       | TIM3_CH1, TIM8_CH1, I2S2_MCK, USART6_TX, SDMMC1_D6, DCMI_D0, LCD_HSYNC, EVENTOUT                       | -                      |
| 64                     | E10                     | F3                      |                     97 | G15                     |                    116 |                    139 | G15                     | PC7                                   | I/O        | FT              | -       | TIM3_CH2, TIM8_CH2, I2S3_MCK, USART6_RX, SDMMC1_D7, DCMI_D1, LCD_G6, EVENTOUT                          | -                      |
| 65                     | F9                      | E4                      |                     98 | G14                     |                    117 |                    140 | G14                     | PC8                                   | I/O        | FT              | -       | TRACED1, TIM3_CH3, TIM8_CH3, UART5_RTS, USART6_CK, SDMMC1_D0, DCMI_D2, EVENTOUT                        | -                      |
| 66                     | E9                      | E3                      |                     99 | F14                     |                    118 |                    141 | F14                     | PC9                                   | I/O        | FT              | -       | MCO2, TIM3_CH4, TIM8_CH4, I2C3_SDA, I2S_CKIN, UART5_CTS, QUADSPI_BK1_IO0, SDMMC1_D1, DCMI_D3, EVENTOUT | -                      |
| 67                     | D9                      | F1                      |                    100 | F15                     |                    119 |                    142 | F15                     | PA8                                   | I/O        | FT              | -       | MCO1, TIM1_CH1, TIM8_BKIN2, I2C3_SCL, USART1_CK, OTG_FS_SOF, LCD_R6, EVENTOUT                          | -                      |
| 68                     | C9                      | E2                      |                    101 | E15                     |                    120 |                    143 | E15                     | PA9                                   | I/O        | FT              | -       | TIM1_CH2, I2C3_SMBA, SPI2_SCK/I2S2_CK, USART1_TX, DCMI_D0, EVENTOUT                                    | OTG_FS_VB US           |

![Image](DS_stm32f745ie_artifacts/image_000087_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   |   Pin Number - LQFP176 |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                   | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-----------------------------------------------------------------------|------------------------|
| 69                     | D10                     | D5                      | 102                    | D15                     |                    121 |                    144 | D15                     | PA10                                  | I/O        | FT              | -       | TIM1_CH3, USART1_RX, OTG_FS_ID, DCMI_D1, EVENTOUT                     | -                      |
| 70                     | C10                     | D4                      | 103                    | C15                     |                    122 |                    145 | C15                     | PA11                                  | I/O        | FT              | -       | TIM1_CH4, USART1_CTS, CAN1_RX, OTG_FS_DM, LCD_R4, EVENTOUT            | -                      |
| 71                     | B10                     | E1                      | 104                    | B15                     |                    123 |                    146 | B15                     | PA12                                  | I/O        | FT              | -       | TIM1_ETR, USART1_RTS, SAI2_FS_B, CAN1_TX, OTG_FS_DP, LCD_R5, EVENTOUT | -                      |
| 72                     | A10                     | D3                      | 105                    | A15                     |                    124 |                    147 | A15                     | PA13(JT MS- SWDIO)                    | I/O        | FT              | -       | JTMS-SWDIO, EVENTOUT                                                  | -                      |
| 73                     | E7                      | D1                      | 106                    | F13                     |                    125 |                    148 | E11                     | VCAP_2                                | S          | -               | -       | -                                                                     | -                      |
| 74                     | E5                      | D2                      | 107                    | F12                     |                    126 |                    149 | F10                     | VSS                                   | S          | -               | -       | -                                                                     | -                      |
| 75                     | F5                      | C1                      | 108                    | G13                     |                    127 |                    150 | F11                     | VDD                                   | S          | -               | -       | -                                                                     | -                      |
| -                      | -                       | -                       | -                      | E12                     |                    128 |                    151 | E12                     | PH13                                  | I/O        | FT              | -       | TIM8_CH1N, CAN1_TX, FMC_D21, LCD_G2, EVENTOUT                         | -                      |
| -                      | -                       | -                       | -                      | E13                     |                    129 |                    152 | E13                     | PH14                                  | I/O        | FT              | -       | TIM8_CH2N, FMC_D22, DCMI_D4, LCD_G3, EVENTOUT                         | -                      |
| -                      | -                       | -                       | -                      | D13                     |                    130 |                    153 | D13                     | PH15                                  | I/O        | FT              | -       | TIM8_CH3N, FMC_D23, DCMI_D11, LCD_G4, EVENTOUT                        | -                      |
| -                      | -                       | -                       | -                      | E14                     |                    131 |                    154 | E14                     | PI0                                   | I/O        | FT              | -       | TIM5_CH4, SPI2_NSS/I2S2_WS, FMC_D24, DCMI_D13, LCD_G5, EVENTOUT       | -                      |
| -                      | -                       | -                       | -                      | D14                     |                    132 |                    155 | D14                     | PI1                                   | I/O        | FT              | -       | TIM8_BKIN2, SPI2_SCK/I2S2_CK, FMC_D25, DCMI_D8, LCD_G6, EVENTOUT      | -                      |

![Image](DS_stm32f745ie_artifacts/image_000088_0b49a4ea0d4b6cbda48db255c287e0d2cc0ee0379787dee84c7ea4f5d4d8f488.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   |   Pin Number - LQFP176 | Pin Number - LQFP208   | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                          | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|----------------------------------------------------------------------------------------------|------------------------|
| -                      | -                       | -                       | -                      | C14                     |                    133 | 156                    | C14                     | PI2                                   | I/O        | FT              | -       | TIM8_CH4, SPI2_MISO, FMC_D26, DCMI_D9, LCD_G7, EVENTOUT                                      | -                      |
| -                      | -                       | -                       | -                      | C13                     |                    134 | 157                    | C13                     | PI3                                   | I/O        | FT              | -       | TIM8_ETR, SPI2_MOSI/I2S2_SD, FMC_D27, DCMI_D10, EVENTOUT                                     | -                      |
| -                      | -                       | F5                      | -                      | D9                      |                    135 | -                      | F9                      | VSS                                   | S          | -               | -       | -                                                                                            | -                      |
| -                      | -                       | A1                      | -                      | C9                      |                    136 | 158                    | E10                     | VDD                                   | S          | -               | -       | -                                                                                            | -                      |
| 76                     | A9                      | B1                      | 109                    | A14                     |                    137 | 159                    | A14                     | PA14(JT CK- SWCLK)                    | I/O        | FT              | -       | JTCK-SWCLK, EVENTOUT                                                                         | -                      |
| 77                     | A8                      | C2                      | 110                    | A13                     |                    138 | 160                    | A13                     | PA15(JT DI)                           | I/O        | FT              | -       | JTDI, TIM2_CH1/TIM2_ETR, HDMI-CEC, SPI1_NSS/I2S1_WS, SPI3_NSS/I2S3_WS, UART4_RTS, EVENTOUT   | -                      |
| 78                     | B9                      | A2                      | 111                    | B14                     |                    139 | 161                    | B14                     | PC10                                  | I/O        | FT              | -       | SPI3_SCK/I2S3_CK, USART3_TX, UART4_TX, QUADSPI_BK1_IO1, SDMMC1_D2, DCMI_D8, LCD_R2, EVENTOUT | -                      |
| 79                     | B8                      | B2                      | 112                    | B13                     |                    140 | 162                    | B13                     | PC11                                  | I/O        | FT              | -       | SPI3_MISO, USART3_RX, UART4_RX, QUADSPI_BK2_NCS, SDMMC1_D3, DCMI_D4, EVENTOUT                | -                      |
| 80                     | C8                      | C3                      | 113                    | A12                     |                    141 | 163                    | A12                     | PC12                                  | I/O        | FT              | -       | TRACED3, SPI3_MOSI/I2S3_SD, USART3_CK, UART5_TX, SDMMC1_CK, DCMI_D9, EVENTOUT                | -                      |

![Image](DS_stm32f745ie_artifacts/image_000089_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                            | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------|------------------------|
| 81                     | D8                      | B3                      | 114                    | B12                     | 142                    |                    164 | B12                     | PD0                                   | I/O        | FT              | -       | CAN1_RX, FMC_D2, EVENTOUT                                                      | -                      |
| 82                     | E8                      | C4                      | 115                    | C12                     | 143                    |                    165 | C12                     | PD1                                   | I/O        | FT              | -       | CAN1_TX, FMC_D3, EVENTOUT                                                      | -                      |
| 83                     | B7                      | A3                      | 116                    | D12                     | 144                    |                    166 | D12                     | PD2                                   | I/O        | FT              | -       | TRACED2, TIM3_ETR, UART5_RX, SDMMC1_CMD, DCMI_D11, EVENTOUT                    | -                      |
| 84                     | C7                      | B4                      | 117                    | D11                     | 145                    |                    167 | C11                     | PD3                                   | I/O        | FT              | -       | SPI2_SCK/I2S2_CK, USART2_CTS, FMC_CLK, DCMI_D5, LCD_G7, EVENTOUT               | -                      |
| 85                     | D7                      | B5                      | 118                    | D10                     | 146                    |                    168 | D11                     | PD4                                   | I/O        | FT              | -       | USART2_RTS, FMC_NOE, EVENTOUT                                                  | -                      |
| 86                     | B6                      | A4                      | 119                    | C11                     | 147                    |                    169 | C10                     | PD5                                   | I/O        | FT              | -       | USART2_TX, FMC_NWE, EVENTOUT                                                   | -                      |
| -                      | -                       | -                       | 120                    | D8                      | 148                    |                    170 | F8                      | VSS                                   | S          | -               | -       | -                                                                              | -                      |
| -                      | -                       | C5                      | 121                    | C8                      | 149                    |                    171 | E9                      | VDD                                   | S          | -               | -       | -                                                                              | -                      |
| 87                     | C6                      | F4                      | 122                    | B11                     | 150                    |                    172 | B11                     | PD6                                   | I/O        | FT              | -       | SPI3_MOSI/I2S3_SD, SAI1_SD_A, USART2_RX, FMC_NWAIT, DCMI_D10, LCD_B2, EVENTOUT | -                      |
| 88                     | D6                      | A5                      | 123                    | A11                     | 151                    |                    173 | A11                     | PD7                                   | I/O        | FT              | -       | USART2_CK, SPDIFRX_IN0, FMC_NE1, EVENTOUT                                      | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    174 | B10                     | PJ12                                  | I/O        | FT              | -       | LCD_B0, EVENTOUT                                                               | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    175 | B9                      | PJ13                                  | I/O        | FT              | -       | LCD_B1, EVENTOUT                                                               | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    176 | C9                      | PJ14                                  | I/O        | FT              | -       | LCD_B2, EVENTOUT                                                               | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    177 | D10                     | PJ15                                  | I/O        | FT              | -       | LCD_B3, EVENTOUT                                                               | -                      |

![Image](DS_stm32f745ie_artifacts/image_000090_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   |   Pin Number - LQFP144 | Pin Number - UFBGA176   |   Pin Number - LQFP176 |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------------------------------------------|------------------------|
| -                      | -                       | E5                      |                    124 | C10                     |                    152 |                    178 | D9                      | PG9                                   | I/O        | FT              | -       | SPDIFRX_IN3, USART6_RX, QUADSPI_BK2_IO2, SAI2_FS_B, FMC_NE2/FMC_NCE, DCMI_VSYNC, EVENTOUT                          | -                      |
| -                      | -                       | C6                      |                    125 | B10                     |                    153 |                    179 | C8                      | PG10                                  | I/O        | FT              | -       | LCD_G3, SAI2_SD_B, FMC_NE3, DCMI_D2, LCD_B2, EVENTOUT                                                              | -                      |
| -                      | --                      | B6                      |                    126 | B9                      |                    154 |                    180 | B8                      | PG11                                  | I/O        | FT              | -       | SPDIFRX_IN0, ETH_MII_TX_EN/ETH_R MII_TX_EN, DCMI_D3, LCD_B3, EVENTOUT                                              | -                      |
| -                      | -                       | A6                      |                    127 | B8                      |                    155 |                    181 | C7                      | PG12                                  | I/O        | FT              | -       | LPTIM1_IN1, SPI6_MISO, SPDIFRX_IN1, USART6_RTS, LCD_B4, FMC_NE4, LCD_B1, EVENTOUT                                  | -                      |
| -                      | -                       | D6                      |                    128 | A8                      |                    156 |                    182 | B3                      | PG13                                  | I/O        | FT              | -       | TRACED0, LPTIM1_OUT, SPI6_SCK, USART6_CTS, ETH_MII_TXD0/ETH_RM II_TXD0, FMC_A24, LCD_R0, EVENTOUT                  | -                      |
| -                      | -                       | F6                      |                    129 | A7                      |                    157 |                    183 | A4                      | PG14                                  | I/O        | FT              | -       | TRACED1, LPTIM1_ETR, SPI6_MOSI, USART6_TX, QUADSPI_BK2_IO3, ETH_MII_TXD1/ETH_RM II_TXD1, FMC_A25, LCD_B0, EVENTOUT | -                      |
| -                      | -                       | -                       |                    130 | D7                      |                    158 |                    184 | F7                      | VSS                                   | S          | -               | -       | -                                                                                                                  | -                      |
| -                      | -                       | E6                      |                    131 | C7                      |                    159 |                    185 | E8                      | VDD                                   | S          | -               | -       | -                                                                                                                  | -                      |

![Image](DS_stm32f745ie_artifacts/image_000091_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                                                             | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|---------------------------------------------------------------------------------------------------------------------------------|------------------------|
| -                      | -                       | -                       | -                      | -                       | -                      |                    186 | D8                      | PK3                                   | I/O        | FT              | -       | LCD_B4, EVENTOUT                                                                                                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    187 | D7                      | PK4                                   | I/O        | FT              | -       | LCD_B5, EVENTOUT                                                                                                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    188 | C6                      | PK5                                   | I/O        | FT              | -       | LCD_B6, EVENTOUT                                                                                                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    189 | C5                      | PK6                                   | I/O        | FT              | -       | LCD_B7, EVENTOUT                                                                                                                | -                      |
| -                      | -                       | -                       | -                      | -                       | -                      |                    190 | C4                      | PK7                                   | I/O        | FT              | -       | LCD_DE, EVENTOUT                                                                                                                | -                      |
| -                      | -                       | A7                      | 132                    | B7                      | 160                    |                    191 | B7                      | PG15                                  | I/O        | FT              | -       | USART6_CTS, FMC_SDNCAS, DCMI_D13, EVENTOUT                                                                                      | -                      |
| 89                     | A7                      | B7                      | 133                    | A10                     | 161                    |                    192 | A10                     | PB3(JTD O/TRAC ESWO)                  | I/O        | FT              | -       | JTDO/TRACESWO, TIM2_CH2, SPI1_SCK/I2S1_CK, SPI3_SCK/I2S3_CK, EVENTOUT                                                           | -                      |
| 90                     | A6                      | C7                      | 134                    | A9                      | 162                    |                    193 | A9                      | PB4(NJT RST)                          | I/O        | FT              | -       | NJTRST, TIM3_CH1, SPI1_MISO, SPI3_MISO, SPI2_NSS/I2S2_WS, EVENTOUT                                                              | -                      |
| 91                     | C5                      | C8                      | 135                    | A6                      | 163                    |                    194 | A8                      | PB5                                   | I/O        | FT              | -       | TIM3_CH2, I2C1_SMBA, SPI1_MOSI/I2S1_SD, SPI3_MOSI/I2S3_SD, CAN2_RX, OTG_HS_ULPI_D7, ETH_PPS_OUT, FMC_SDCKE1, DCMI_D10, EVENTOUT | -                      |
| 92                     | B5                      | A8                      | 136                    | B6                      | 164                    |                    195 | B6                      | PB6                                   | I/O        | FT              | -       | TIM4_CH1, HDMI-CEC, I2C1_SCL, USART1_TX, CAN2_TX, QUADSPI_BK1_NCS, FMC_SDNE1, DCMI_D5, EVENTOUT                                 | -                      |
| 93                     | A5                      | B8                      | 137                    | B5                      | 165                    |                    196 | B5                      | PB7                                   | I/O        | FT              | -       | TIM4_CH2, I2C1_SDA, USART1_RX, FMC_NL, DCMI_VSYNC, EVENTOUT                                                                     | -                      |
| 94                     | D5                      | C9                      | 138                    | D6                      | 166                    |                    197 | E6                      | BOOT                                  | I          | B               | -       | -                                                                                                                               | VPP                    |

![Image](DS_stm32f745ie_artifacts/image_000092_0b49a4ea0d4b6cbda48db255c287e0d2cc0ee0379787dee84c7ea4f5d4d8f488.png)

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   | Pin Number - LQFP176   |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                            | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|------------------------------------------------------------------------------------------------|------------------------|
| 95                     | B4                      | A9                      | 139                    | A5                      | 167                    |                    198 | A7                      | PB8                                   | I/O        | FT              | -       | TIM4_CH3, TIM10_CH1, I2C1_SCL, CAN1_RX, ETH_MII_TXD3, SDMMC1_D4, DCMI_D6, LCD_B6, EVENTOUT     | -                      |
| 96                     | A4                      | B9                      | 140                    | B4                      | 168                    |                    199 | B4                      | PB9                                   | I/O        | FT              | -       | TIM4_CH4, TIM11_CH1, I2C1_SDA, SPI2_NSS/I2S2_WS, CAN1_TX, SDMMC1_D5, DCMI_D7, LCD_B7, EVENTOUT | -                      |
| 97                     | D4                      | B10                     | 141                    | A4                      | 169                    |                    200 | A6                      | PE0                                   | I/O        | FT              | -       | TIM4_ETR, LPTIM1_ETR, UART8_Rx, SAI2_MCK_A, FMC_NBL0, DCMI_D2, EVENTOUT                        | -                      |
| 98                     | C4                      | A10                     | 142                    | A3                      | 170                    |                    201 | A5                      | PE1                                   | I/O        | FT              | -       | LPTIM1_IN2, UART8_Tx, FMC_NBL1, DCMI_D3, EVENTOUT                                              | -                      |
| 99                     | E4                      | -                       | -                      | D5                      | -                      |                    202 | F6                      | VSS                                   | S          | -               | -       | -                                                                                              | -                      |
| -                      | F7                      | A11                     | 143                    | C6                      | 171                    |                    203 | E5                      | PDR_ON                                | S          | -               | -       | -                                                                                              | -                      |
| 100                    | F4                      | D7                      | 144                    | C5                      | 172                    |                    204 | E7                      | VDD                                   | S          | -               | -       | -                                                                                              | -                      |
| -                      | -                       | -                       | -                      | D4                      | 173                    |                    205 | C3                      | PI4                                   | I/O        | FT              | -       | TIM8_BKIN, SAI2_MCK_A, FMC_NBL2, DCMI_D5, LCD_B4, EVENTOUT                                     | -                      |
| -                      | -                       | -                       | -                      | C4                      | 174                    |                    206 | D3                      | PI5                                   | I/O        | FT              | -       | TIM8_CH1, SAI2_SCK_A, FMC_NBL3, DCMI_VSYNC, LCD_B5, EVENTOUT                                   | -                      |

![Image](DS_stm32f745ie_artifacts/image_000093_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

90

## Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)

| Pin Number - LQFP100   | Pin Number - TFBGA100   | Pin Number - WLCSP143   | Pin Number - LQFP144   | Pin Number - UFBGA176   |   Pin Number - LQFP176 |   Pin Number - LQFP208 | Pin Number - TFBGA216   | Pin name (function after reset) (1)   | type - Pin   | I/O structure   | Notes   | Alternate functions                                     | Additional functions   |
|------------------------|-------------------------|-------------------------|------------------------|-------------------------|------------------------|------------------------|-------------------------|---------------------------------------|--------------|-----------------|---------|---------------------------------------------------------|------------------------|
| -                      | -                       | -                       | -                      | C3                      |                    175 |                    207 | D6                      | PI6                                   | I/O          | FT              | -       | TIM8_CH2, SAI2_SD_A, FMC_D28, DCMI_D6, LCD_B6, EVENTOUT | -                      |
| -                      | -                       | -                       | -                      | C2                      |                    176 |                    208 | D4                      | PI7                                   | I/O          | FT              | -       | TIM8_CH3, SAI2_FS_A, FMC_D29, DCMI_D7, LCD_B7, EVENTOUT | -                      |

1. Function availability depends on the chosen device.
2. PC13, PC14, PC15 and PI8 are supplied through the power switch. Since the switch only sinks a limited amount of current (3 mA), the use of GPIOs PC13 to PC15 and PI8 in output mode is limited:
- The speed should not exceed 2 MHz with a maximum load of 30 pF.
- These I/Os must not be used as a current source (e.g. to drive an LED).
3. Main function after the first backup domain power-up. Later on, it depends on the contents of the RTC registers even after reset (because these registers are not reset by the main reset). For details on how to manage these I/Os, refer to the RTC register description sections in the STM32F75xxx and STM32F74xxx reference manual.
4. FT = 5 V tolerant except when in analog mode or oscillator mode (for PC14, PC15, PH0 and PH1).
5. If the device is delivered in an WLCSP143, UFBGA176, LQFP176, TFBGA100 or TFBGA216 package, and the BYPASS\_REG pin is set to VDD (Regulator OFF/internal reset ON mode), then PA0 is used as an internal Reset (active low).

Note:

For the UFBGA176 package, the balls "F6, F7, F8, F9, F10, G6, G7, G8, G9, G10, H6, H7, H8, H9, H10, J6, J7, J8, J9, J10, K6, K7, K8, K9, K10" are connected to VSS and their purpose is for heat dissipation and package mechanical stability.

![Image](DS_stm32f745ie_artifacts/image_000094_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000095_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 11. FMC pin definition

| Pin name   | NOR/PSRAM/SR AM   | NOR/PSRAM Mux   | NAND16   | SDRAM   |
|------------|-------------------|-----------------|----------|---------|
| PF0        | A0                | -               | -        | A0      |
| PF1        | A1                | -               | -        | A1      |
| PF2        | A2                | -               | -        | A2      |
| PF3        | A3                | -               | -        | A3      |
| PF4        | A4                | -               | -        | A4      |
| PF5        | A5                | -               | -        | A5      |
| PF12       | A6                | -               | -        | A6      |
| PF13       | A7                | -               | -        | A7      |
| PF14       | A8                | -               | -        | A8      |
| PF15       | A9                | -               | -        | A9      |
| PG0        | A10               | -               | -        | A10     |
| PG1        | A11               | -               | -        | A11     |
| PG2        | A12               | -               | -        | A12     |
| PG3        | A13               | -               | -        | -       |
| PG4        | A14               | -               | -        | BA0     |
| PG5        | A15               | -               | -        | BA1     |
| PD11       | A16               | A16             | CLE      | -       |
| PD12       | A17               | A17             | ALE      | -       |
| PD13       | A18               | A18             | -        | -       |
| PE3        | A19               | A19             | -        | -       |
| PE4        | A20               | A20             | -        | -       |
| PE5        | A21               | A21             | -        | -       |
| PE6        | A22               | A22             | -        | -       |
| PE2        | A23               | A23             | -        | -       |
| PG13       | A24               | A24             | -        | -       |
| PG14       | A25               | A25             | -        | -       |
| PD14       | D0                | DA0             | D0       | D0      |
| PD15       | D1                | DA1             | D1       | D1      |
| PD0        | D2                | DA2             | D2       | D2      |
| PD1        | D3                | DA3             | D3       | D3      |
| PE7        | D4                | DA4             | D4       | D4      |
| PE8        | D5                | DA5             | D5       | D5      |
| PE9        | D6                | DA6             | D6       | D6      |
| PE10       | D7                | DA7             | D7       | D7      |

90

Table 11. FMC pin definition (continued)

| Pin name   | NOR/PSRAM/SR AM   | NOR/PSRAM Mux   | NAND16   | SDRAM   |
|------------|-------------------|-----------------|----------|---------|
| PE11       | D8                | DA8             | D8       | D8      |
| PE12       | D9                | DA9             | D9       | D9      |
| PE13       | D10               | DA10            | D10      | D10     |
| PE14       | D11               | DA11            | D11      | D11     |
| PE15       | D12               | DA12            | D12      | D12     |
| PD8        | D13               | DA13            | D13      | D13     |
| PD9        | D14               | DA14            | D14      | D14     |
| PD10       | D15               | DA15            | D15      | D15     |
| PH8        | D16               | -               | -        | D16     |
| PH9        | D17               | -               | -        | D17     |
| PH10       | D18               | -               | -        | D18     |
| PH11       | D19               | -               | -        | D19     |
| PH12       | D20               | -               | -        | D20     |
| PH13       | D21               | -               | -        | D21     |
| PH14       | D22               | -               | -        | D22     |
| PH15       | D23               | -               | -        | D23     |
| PI0        | D24               | -               | -        | D24     |
| PI1        | D25               | -               | -        | D25     |
| PI2        | D26               | -               | -        | D26     |
| PI3        | D27               | -               | -        | D27     |
| PI6        | D28               | -               | -        | D28     |
| PI7        | D29               | -               | -        | D29     |
| PI9        | D30               | -               | -        | D30     |
| PI10       | D31               | -               | -        | D31     |
| PD7        | NE1               | NE1             | -        | -       |
| PG9        | NE2               | NE2             | NCE      | -       |
| PG10       | NE3               | NE3             | -        | -       |
| PG11       | -                 | -               | -        | -       |
| PG12       | NE4               | NE4             | -        | -       |
| PD3        | CLK               | CLK             | -        | -       |
| PD4        | NOE               | NOE             | NOE      | -       |
| PD5        | NWE               | NWE             | NWE      | -       |
| PD6        | NWAIT             | NWAIT           | NWAIT    | -       |
| PB7        | NADV              | NADV            | -        | -       |

![Image](DS_stm32f745ie_artifacts/image_000096_89c51b9beb0d665671877b86f982daa40e3ca8eb6ed399df84eb4f2b0fa59cdd.png)

![Image](DS_stm32f745ie_artifacts/image_000097_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 11. FMC pin definition (continued)

| Pin name   | NOR/PSRAM/SR AM   | NOR/PSRAM Mux   | NAND16   | SDRAM   |
|------------|-------------------|-----------------|----------|---------|
| PF6        | -                 | -               | -        | -       |
| PF7        | -                 | -               | -        | -       |
| PF8        | -                 | -               | -        | -       |
| PF9        | -                 | -               | -        | -       |
| PF10       | -                 | -               | -        | -       |
| PG6        | -                 | -               | -        | -       |
| PG7        | -                 | -               | INT      | -       |
| PE0        | NBL0              | NBL0            | -        | NBL0    |
| PE1        | NBL1              | NBL1            | -        | NBL1    |
| PI4        | NBL2              | -               | -        | NBL2    |
| PI5        | NBL3              | -               | -        | NBL3    |
| PG8        | -                 | -               | -        | SDCLK   |
| PC0        | -                 | -               | -        | SDNWE   |
| PF11       | -                 | -               | -        | SDNRAS  |
| PG15       | -                 | -               | -        | SDNCAS  |
| PH2        | -                 | -               | -        | SDCKE0  |
| PH3        | -                 | -               | -        | SDNE0   |
| PH6        | -                 | -               | -        | SDNE1   |
| PH7        | -                 | -               | -        | SDCKE1  |
| PH5        | -                 | -               | -        | SDNWE   |
| PC2        | -                 | -               | -        | SDNE0   |
| PC3        | -                 | -               | -        | SDCKE0  |
| PB5        | -                 | -               | -        | SDCKE1  |
| PB6        | -                 | -               | -        | SDNE1   |

90

![Image](DS_stm32f745ie_artifacts/image_000098_492f81aab3a8f0bc634a2a0e1e146850a97b1b5d3cfaddb474360e9bed129028.png)

## Table 12. STM32F745xx and STM32F746xx alternate function mapping

| Port   | Port       | AF0 - SYS   | AF1 - TIM1/2        | AF2 - TIM3/4/5       | AF3 AF4 - TIM8/9/10/ 11/LPTIM 1/CEC I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS              | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|------------|-------------|---------------------|----------------------|-------------------------------------------------------|-------------------------|--------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|----------------------------------|-------------------------------|---------------|--------------|--------------|
|        | PA0        | -           | TIM2_C H1/TIM2 _ETR | TIM5_C H1            | TIM8_ET R -                                           | -                       | -                  | USART2 _CTS TX                             | UART4_                                      | -                                         | SAI2_SD_ B                               | ETH_MII_ CRS                     | -                             | -             | -            | EVEN TOUT    |
|        | PA1        | -           | TIM2_C H2           | TIM5_C H2            | - -                                                   | -                       | -                  | USART2 _RTS UART4_ RX                      | QUADSP I_BK1_IO 3                           | SAI2_MC K_B                               | ETH_MII_ RX_CLK/ ETH_RMI I_REF_C LK      |                                  | -                             | -             | LCD_R2       | EVEN TOUT    |
|        | PA2        | -           | TIM2_C H3 TIM5_C    | H3 TIM9_CH 1         | -                                                     | -                       | -                  | USART2 _TX SAI2_SC K_B                     |                                             | - -                                       | ETH_MDI O                                |                                  | -                             | -             | LCD_R1       | EVEN TOUT    |
|        | PA3        | -           | TIM2_C H4           | TIM5_C H4            | TIM9_CH 2 -                                           | -                       | -                  | USART2 _RX                                 | -                                           | -                                         | OTG_HS_ ULPI_D0                          | ETH_MII_ COL                     | -                             | -             | LCD_B5       | EVEN TOUT    |
|        | PA4        | -           | -                   | - -                  | -                                                     | SPI1_NS S/I2S1_ WS      | SPI3_NS S/I2S3_ WS | USART2 _CK                                 | -                                           | -                                         | -                                        | -                                | OTG_HS _SOF                   | DCMI_H SYNC   | LCD_VS YNC   | EVEN TOUT    |
|        | Port A PA5 | -           | TIM2_C H1/TIM2 _ETR | - 1N                 | TIM8_CH -                                             | SPI1_SC K/I2S1_ CK      | -                  | -                                          | -                                           | -                                         | OTG_HS_ ULPI_CK                          | -                                | -                             | -             | LCD_R4       | EVEN TOUT    |
|        | PA6        | -           | TIM1_B KIN TIM3_C   | H1 TIM8_BKI N        | -                                                     | SPI1_MI SO              | -                  | -                                          | -                                           | TIM13_C H1                                | -                                        | -                                | -                             | DCMI_PI XCLK  | LCD_G2       | EVEN TOUT    |
|        | PA7        | -           | TIM1_C H1N          | TIM3_C H2 TIM8_CH 1N | -                                                     | SPI1_M OSI/I2S1 _SD     | -                  | -                                          | -                                           | TIM14_C H1                                | -                                        | ETH_MII_ RX_DV/E TH_RMII_ CRS_DV | FMC_SD NWE                    | -             | -            | EVEN TOUT    |
|        | PA8        | MCO1        | TIM1_C H1           | - TIM8_BKI N2        | I2C3_SC L                                             | -                       | -                  | USART1 _CK -                               |                                             | -                                         | OTG_FS_ SOF                              | -                                | -                             | -             | LCD_R6       | EVEN TOUT    |
|        | PA9        | -           | TIM1_C H2 -         | -                    | I2C3_SM BA                                            | SPI2_SC K/I2S2_ CK      | - USART1 _TX       | -                                          |                                             | - -                                       | -                                        |                                  | - DCMI_D 0                    |               | -            | EVEN TOUT    |
|        | PA10       | -           | TIM1_C H3           | - -                  | -                                                     | -                       | - USART1 _RX       | -                                          |                                             | -                                         | OTG_FS_ ID                               | -                                | -                             | DCMI_D 1      | -            | EVEN TOUT    |
|        | PA11       | -           | TIM1_C H4 -         | -                    | -                                                     | - -                     | USART1 _CTS        | -                                          |                                             | CAN1_R X                                  | OTG_FS_ DM                               | -                                | -                             | -             | LCD_R4       | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000099_8311a55da75b1cd44fe976c153a4abe1fe54ca2a53de2e8012faef79541b12c8.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | Port        | AF0 - SYS       | AF1 - TIM1/2        | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1    | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS   | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|-------------|-----------------|---------------------|------------------|-----------------------------------|-------------------------|-------------------------|---------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|-----------------------|-------------------------------|---------------|--------------|--------------|
|        | PA12        | -               | TIM1_ET R           | -                | -                                 | -                       | -                       | -                   | USART1 _RTS                                | SAI2_FS _B                                  | CAN1_T X                                  | OTG_FS_ DP                               | -                     | -                             | -             | LCD_R5       | EVEN TOUT    |
|        | PA13        | JTMS- SWDIO     | -                   | -                | -                                 | -                       | -                       | -                   | -                                          | -                                           | - -                                       |                                          | -                     | -                             | -             | -            | EVEN TOUT    |
|        | Port A PA14 | JTCK- SWCLK     | -                   | -                | -                                 | -                       | -                       | -                   | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PA15        | JTDI            | TIM2_C H1/TIM2 _ETR | -                | -                                 | HDMI- CEC               | SPI1_NS S/I2S1_ WS      | SPI3_NS S/I2S3_ WS  | -                                          | UART4_ RTS                                  | -                                         | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PB0         | -               | TIM1_C H2N          | TIM3_C H3        | TIM8_CH 2N                        | -                       | -                       | -                   | -                                          | UART4_ CTS                                  | LCD_R3                                    | OTG_HS_ ULPI_D1                          | ETH_MII_ RXD2         | -                             | -             | -            | EVEN TOUT    |
|        | PB1         | -               | TIM1_C H3N          | TIM3_C H4        | TIM8_CH 3N                        | -                       | -                       | -                   | -                                          | -                                           | LCD_R6                                    | OTG_HS_ ULPI_D2                          | ETH_MII_ RXD3         | -                             | -             | -            | EVEN TOUT    |
|        | PB2         | -               | -                   | -                | -                                 | -                       | -                       | SAI1_SD _A          | SPI3_MO SI/I2S3_ SD                        |                                             | QUADSP I_CLK                              | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PB3         | JTDO/T RACES WO | TIM2_C H2           | -                | -                                 | -                       | SPI1_SC K/I2S1_ CK      | SPI3_SC K/I2S3_ CK  | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
| Port B | PB4         | NJTRST          | -                   | TIM3_C H1        | -                                 | -                       | SPI1_MI SO              | SPI3_MI SO          | SPI2_NS S/I2S2_ WS                         | -                                           | -                                         | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
| Port B | PB5         | -               | -                   | TIM3_C H2        | -                                 | I2C1_SM BA              | SPI1_M OSI/I2S1 _SD     | SPI3_M OSI/I2S3 _SD | -                                          | -                                           | CAN2_R X                                  | OTG_HS_ ULPI_D7                          | ETH_PPS _OUT          | FMC_SD CKE1                   | DCMI_D 10     | -            | EVEN TOUT    |
| Port B | PB6         | -               | -                   | TIM4_C H1        | HDMI- CEC                         | I2C1_SC L               | -                       | -                   | USART1 _TX                                 | -                                           | CAN2_T X                                  | QUADSPI _BK1_NC S                        | -                     | FMC_SD NE1                    | DCMI_D 5      | -            | EVEN TOUT    |
| Port B | PB7         | -               | -                   | TIM4_C H2        | -                                 | I2C1_SD A               | -                       | -                   | USART1 _RX                                 | -                                           | -                                         | -                                        | -                     | FMC_NL                        | DCMI_V SYNC   | -            | EVEN TOUT    |
| Port B | PB8         | -               | -                   | TIM4_C H3        | TIM10_C H1                        | I2C1_SC L               | -                       | -                   | -                                          | -                                           | CAN1_R X                                  |                                          | ETH_MII_ TXD3         | SDMMC 1_D4                    | DCMI_D 6      | LCD_B6       | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000100_1f62ca7c4cad1a7378c66e129038375d668d6bc030fdb2698ec409e001f4921b.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | AF0 - Port   | SYS        | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6 SPI3/ SAI1   | AF6 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF7 - SAI2/US /SPDIFR   | AF8 AF9 - ART6/UA RT4/5/7/8 X   | CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS           | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|--------------|------------|----------------|------------------|-----------------------------------|-------------------------|------------------------------------|--------------------------------------------|-------------------------|---------------------------------|-------------------------------------|------------------------------------------|-------------------------------|-------------------------------|---------------|--------------|--------------|
|        | PB9          | -          | -              | TIM4_C H4        | TIM11_CH 1                        | I2C1_SD A               | SPI2_NS S/I2S2_ WS -               | -                                          | -                       | CAN1_T X                        | -                                   | -                                        | SDMMC 1_D5                    | DCMI_D 7                      |               | LCD_B7       | EVEN TOUT    |
|        | PB10         | -          | TIM2_C H3      | -                | - I2C2_SC L                       | SPI2_SC K/I2S2_ CK      | -                                  | USART3 _TX                                 | -                       | -                               | OTG_HS_ ULPI_D3                     | ETH_MII_ RX_ER                           | -                             | -                             |               | LCD_G4       | EVEN TOUT    |
|        | PB11         | -          | TIM2_C H4      | - -              | I2C2_SD A                         | -                       | -                                  | USART3 _RX                                 | -                       | -                               | OTG_HS_ ULPI_D4                     | ETH_MII_ TX_EN/E TH_RMII_ TX_EN          | -                             |                               | -             | LCD_G5       | EVEN TOUT    |
|        | Port B PB12  | -          | TIM1_B KIN     | -                | -                                 | I2C2_SM BA              | SPI2_NS S/I2S2_ WS -               | USART3 _CK                                 | -                       |                                 | CAN2_R X                            | OTG_HS_ ULPI_D5                          | ETH_MII_ TXD0/ET H_RMII_T XD0 | OTG_HS _ID                    | -             | -            | EVEN TOUT    |
|        | PB13         | -          | TIM1_C H1N     | -                | -                                 | -                       | SPI2_SC K/I2S2_ CK -               | USART3 _CTS                                | -                       |                                 | CAN2_T X OTG_HS_ ULPI_D6            | XD1                                      | ETH_MII_ TXD1/ET H_RMII_T     | -                             | -             | -            | EVEN TOUT    |
|        | PB14         | -          | TIM1_C H2N     | -                | TIM8_CH 2N                        | -                       | SPI2_MI SO -                       | USART3 _RTS                                | -                       |                                 | TIM12_C H1                          | -                                        | -                             | OTG_HS _DM                    | -             | -            | EVEN TOUT    |
|        | PB15         | RTC_R EFIN | TIM1_C H3N     | - TIM8_CH 3N     |                                   | -                       | SPI2_M OSI/I2S2 _SD -              | -                                          | -                       | H2                              | TIM12_C                             | -                                        | -                             | OTG_HS _DP                    | -             | -            | EVEN TOUT    |
|        | PC0          | -          | -              | -                | -                                 | -                       | - -                                | -                                          | SAI2_FS _B              |                                 | -                                   | OTG_HS_ ULPI_ST P                        | -                             | FMC_SD NWE                    | -             | LCD_R5       | EVEN TOUT    |
|        | Port C PC1   | TRACE D0   | -              | -                | -                                 | -                       | SPI2_M OSI/I2S2 _SD SAI1_SD _A     | -                                          | -                       |                                 | -                                   | -                                        | ETH_MD C                      | -                             | -             | -            | EVEN TOUT    |
|        | PC2          | -          | -              | -                | -                                 | -                       | SPI2_MI SO -                       | -                                          | -                       |                                 | -                                   | OTG_HS_ ULPI_DIR                         | ETH_MII_ TXD2                 | FMC_SD NE0                    | -             | -            | EVEN TOUT    |
|        | PC3          | -          | -              | -                | -                                 | - SPI2_M OSI/I2S2 _SD   | -                                  | -                                          | -                       |                                 | -                                   | OTG_HS_ ULPI_NX T                        | ETH_MII_ TX_CLK               | FMC_SD CKE0                   | -             | -            | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000101_8311a55da75b1cd44fe976c153a4abe1fe54ca2a53de2e8012faef79541b12c8.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port       | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5      | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS   | AF12 AF13 - FMC/SD MMC1/O TG2_FS DCMI   | AF14 - LCD   | AF15 - SYS   |
|------------|-------------|----------------|---------------------|-----------------------------------|-------------------------|-------------------------|--------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|-----------------------|-----------------------------------------|--------------|--------------|
| PC4        | -           | -              | - -                 | -                                 |                         | I2S1_M CK -             | -                  | SPDIFRX _IN2                               | -                                           | -                                         | ETH_MII_ RXD0/ET H_RMII_ RXD0            | FMC_SD NE0            | -                                       | -            | EVEN TOUT    |
| PC5        | -           | -              | - -                 | -                                 | -                       | -                       | -                  | SPDIFRX _IN3                               | -                                           | -                                         | ETH_MII_ RXD1/ET H_RMII_ RXD1            | FMC_SD CKE0           | -                                       | -            | EVEN TOUT    |
| PC6        | -           | - TIM3_C H1    | TIM8_CH 1           | -                                 | I2S2_M CK               | -                       | -                  | USART6 _TX                                 | -                                           | -                                         | -                                        | SDMMC 1_D6            | DCMI_D 0                                | LCD_HS YNC   | EVEN TOUT    |
| PC7        | -           | -              | TIM3_C H2 TIM8_ CH2 | -                                 | -                       | I2S3_M CK               | -                  | USART6 _RX                                 | -                                           | -                                         | -                                        | SDMMC 1_D7            | DCMI_D 1                                | LCD_G6       | EVEN TOUT    |
| PC8        | TRACE D1    | -              | TIM3_C H3 TIM8_ CH3 | -                                 | -                       | -                       | UART5_ RTS         | USART6 _CK                                 | -                                           | -                                         | -                                        | SDMMC 1_D0            | DCMI_D 2                                | -            | EVEN TOUT    |
| Port C PC9 | MCO2        | -              | TIM3_C H4 TIM8_ CH4 | I2C3_SD A                         | I2S_CKI N               | -                       | UART5_ CTS         | -                                          | QUADSP I_BK1_IO 0                           | -                                         | -                                        | SDMMC 1_D1            | DCMI_D 3                                | -            | EVEN TOUT    |
| PC10       | -           | -              | - -                 | -                                 | -                       | SPI3_SC K/I2S3_ CK      | USART3 _TX         | UART4_T X                                  | QUADSP I_BK1_IO 1                           | -                                         | -                                        | SDMMC 1_D2            | DCMI_D 8                                | LCD_R2       | EVEN TOUT    |
| PC11       | -           | -              | - -                 | -                                 | -                       | SPI3_MI SO              | USART3 _RX         | UART4_ RX                                  | QUADSP I_BK2_N CS                           | -                                         | -                                        | SDMMC 1_D3            | DCMI_D 4                                | -            | EVEN TOUT    |
| PC12       | TRACE D3    | -              | - -                 | -                                 | -                       | SPI3_M OSI/I2S3 _SD     | USART3 _CK         | UART5_T X                                  | -                                           | -                                         | -                                        | SDMMC 1_CK            | DCMI_D 9                                | -            | EVEN TOUT    |
| PC13       | -           | - -            | -                   | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | -                                       | -            | EVEN TOUT    |
| PC14       | -           | -              | - -                 | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | -                                       | -            | EVEN TOUT    |
| PC15       | -           | - -            | -                   | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | -                                       | -            | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000102_492f81aab3a8f0bc634a2a0e1e146850a97b1b5d3cfaddb474360e9bed129028.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port       | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6 SPI3/ SAI1   | AF6 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF7 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR   | AF8 - X CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF9 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF10   | AF11 - ETH/ OTG1_FS   | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|------------|-------------|----------------|------------------|-----------------------------------|-------------------------|------------------------------------|--------------------------------------------|-------------------------------------------|---------------------------------------------|-----------------------------------------|--------|-----------------------|-------------------------------|---------------|--------------|--------------|
| PD0        | -           | - -            | -                | -                                 | -                       | -                                  | -                                          | -                                         | CAN1_R X                                    | -                                       | -      | FMC_D2                | -                             |               | -            | EVEN TOUT    |
| PD1        | -           | - -            | -                | -                                 | -                       | -                                  | -                                          | -                                         | CAN1_T X                                    | -                                       | -      | FMC_D3                | -                             |               | -            | EVEN TOUT    |
| PD2        | TRACE D2    | - TIM3_ET R    | -                | -                                 | -                       | -                                  | -                                          | UART5_ RX                                 | -                                           | -                                       | -      | SDMMC 1_CMD           | DCMI_D 11                     |               | -            | EVEN TOUT    |
| PD3        | -           | - -            | -                | -                                 | SPI2_SC K/I2S2_ CK      | -                                  | USART2 _CTS                                | -                                         | -                                           | -                                       | -      | FMC_CL K              | DCMI_D 5                      |               | LCD_G7       | EVEN TOUT    |
| PD4        | -           | - -            | -                | -                                 | -                       | -                                  | USART2 _RTS                                | -                                         | -                                           | -                                       | -      | FMC_N OE              |                               | -             | -            | EVEN TOUT    |
| PD5        | -           | - -            | -                | -                                 | -                       | -                                  | USART2 _TX                                 | -                                         | -                                           | -                                       | -      | FMC_N WE              | -                             |               | -            | EVEN TOUT    |
| PD6        | -           | - -            | -                | -                                 | SPI3_M OSI/I2S3 _SD     | SAI1_SD _A                         | USART2 _RX                                 | -                                         | -                                           | -                                       | -      | FMC_N WAIT            | 10                            | DCMI_D        | LCD_B2       | EVEN TOUT    |
| Port D PD7 | -           | - -            | -                | -                                 | -                       | -                                  | USART2 _CK                                 | SPDIFRX _IN0                              | -                                           | -                                       | -      | FMC_NE                | 1                             | -             | -            | EVEN TOUT    |
| PD8        | -           | - -            | -                | -                                 | -                       | -                                  | USART3 _TX                                 | SPDIFRX _IN1                              | -                                           | -                                       | -      | FMC_D1 3              |                               | -             | -            | EVEN TOUT    |
| PD9        | -           | - -            | -                | -                                 | -                       | -                                  | USART3 _RX                                 | -                                         | -                                           | -                                       | -      | FMC_D1 4              | -                             |               | -            | EVEN TOUT    |
| PD10       | -           | - -            | -                | -                                 | -                       | -                                  | USART3 _CK                                 | -                                         | -                                           | -                                       | -      |                       | FMC_D1 5                      | -             | LCD_B3       | EVEN TOUT    |
| PD11       | - -         | -              | -                | I2C4_SM BA                        | -                       | -                                  | USART3 _CTS                                | -                                         | QUADSP I_BK1_IO 0                           | SAI2_SD_ A                              | -      | FMC_A1 6/FMC_ CLE     | -                             |               | -            | EVEN TOUT    |
| PD12       | -           | - TIM4_C H1    | LPTIM1_I N1      | I2C4_SC L                         | -                       | -                                  | USART3 _RTS                                | -                                         | QUADSP I_BK1_IO 1                           | SAI2_FS_ A                              | -      |                       | FMC_A1 7/FMC_ ALE             | -             | -            | EVEN TOUT    |
| PD13       | -           | - TIM4_C H2    | LPTIM1_ OUT      | I2C4_SD A                         | -                       | -                                  | -                                          | -                                         | QUADSP I_BK1_IO 3                           | SAI2_SC K_A                             | -      | FMC_A1 8              | -                             |               | -            | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000103_e4e6e852264f96b2e5a85fe9b6826b952532362e0a5849b8da46cad18286f433.png)

## Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | Port        | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS   | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|-------------|-------------|----------------|------------------|-----------------------------------|-------------------------|-------------------------|--------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|-----------------------|-------------------------------|---------------|--------------|--------------|
|        | PD14        | -           | -              | TIM4_C H3        | -                                 | -                       | -                       | -                  | -                                          | UART8_ CTS                                  | -                                         | -                                        | -                     | FMC_D0                        | -             | -            | EVEN TOUT    |
|        | Port D PD15 | -           | -              | TIM4_C H4        | -                                 | -                       | -                       | -                  | -                                          | UART8_ RTS                                  | -                                         | -                                        | -                     | FMC_D1                        | -             | -            | EVEN TOUT    |
|        | PE0         | -           | -              | TIM4_ET R        | LPTIM1_E TR                       | -                       | -                       | -                  | -                                          | UART8_ Rx                                   | -                                         | SAI2_MC K_A                              | -                     | FMC_NB L0                     | DCMI_D 2      | -            | EVEN TOUT    |
|        | PE1         | -           | -              | -                | LPTIM1_I N2                       | -                       | -                       | -                  | -                                          | UART8_T x                                   | -                                         | -                                        | -                     | FMC_NB L1                     | DCMI_D 3      | -            | EVEN TOUT    |
|        | PE2         | TRACE CLK   | -              | -                | -                                 | -                       | SPI4_SC K               | SAI1_M CLK_A       | -                                          | -                                           | QUADSP I_BK1_IO 2                         | -                                        | ETH_MII_ TXD3         | FMC_A2 3                      | -             | -            | EVEN TOUT    |
|        | PE3         | TRACE D0    | -              | -                | -                                 | -                       | -                       | SAI1_SD _B         | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1 9                      | -             | -            | EVEN TOUT    |
|        | PE4         | TRACE D1    | -              | -                | -                                 | -                       | SPI4_NS S               | SAI1_FS _A         | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A2 0                      | DCMI_D 4      | LCD_B0       | EVEN TOUT    |
|        | PE5         | TRACE D2    | -              | -                | TIM9_CH 1                         | -                       | SPI4_MI SO              | SAI1_SC K_A        | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A2 1                      | DCMI_D 6      | LCD_G0       | EVEN TOUT    |
|        | Port E PE6  | TRACE D3    | TIM1_B KIN2    | -                | TIM9_CH 2                         | -                       | SPI4_M OSI              | SAI1_SD _A         | -                                          | -                                           | -                                         | SAI2_MC K_B                              | -                     | FMC_A2 2                      | DCMI_D 7      | LCD_G1       | EVEN TOUT    |
|        | PE7         | -           | TIM1_ET R      | -                | -                                 | -                       | -                       | -                  | -                                          | UART7_ Rx                                   | -                                         | QUADSPI _BK2_IO0                         | -                     | FMC_D4                        | -             | -            | EVEN TOUT    |
|        | PE8         | -           | TIM1_C H1N     | -                | -                                 | -                       | -                       | -                  | -                                          | UART7_T x                                   | -                                         | QUADSPI _BK2_IO1                         | -                     | FMC_D5                        | -             | -            | EVEN TOUT    |
|        | PE9         | -           | TIM1_C H1      | -                | -                                 | -                       | -                       | -                  | -                                          | UART7_ RTS                                  | -                                         | QUADSPI _BK2_IO2                         | -                     | FMC_D6                        | -             | -            | EVEN TOUT    |
|        | PE10        | -           | TIM1_C H2N     | -                | -                                 | -                       | -                       | -                  | -                                          | UART7_ CTS                                  | -                                         | QUADSPI _BK2_IO3                         | -                     | FMC_D7                        | -             | -            | EVEN TOUT    |
|        | PE11        | -           | TIM1_C H2      | -                | -                                 | -                       | SPI4_NS S               | -                  | -                                          | -                                           | -                                         | SAI2_SD_ B                               | -                     | FMC_D8                        | -             | LCD_G3       | EVEN TOUT    |
|        | PE12        | -           | TIM1_C H3N     | -                | -                                 | -                       | SPI4_SC K               | -                  | -                                          | -                                           | -                                         | SAI2_SC K_B                              | -                     | FMC_D9                        | -             | LCD_B4       | EVEN TOUT    |
|        | PE13        | -           | TIM1_C H3      | -                | -                                 | -                       | SPI4_MI SO              | -                  | -                                          | -                                           | -                                         | SAI2_FS_ B                               | -                     | FMC_D1 0                      | -             | LCD_DE       | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000104_93d63f1c386a4d8fe3177319d4383d5c6ff352cf87712ef26c7420adf94666d5.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | Port        | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS   | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|-------------|-------------|----------------|------------------|-----------------------------------|-------------------------|-------------------------|--------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|-----------------------|-------------------------------|---------------|--------------|--------------|
|        | Port E PE14 | -           | TIM1_C H4      | -                | -                                 | -                       | SPI4_M OSI              | -                  | -                                          | -                                           | -                                         | SAI2_MC K_B                              | -                     | FMC_D1 1                      | -             | LCD_CL K     | EVEN TOUT    |
|        | PE15        | -           | TIM1_B KIN     | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D1 2                      | -             | LCD_R7       | EVEN TOUT    |
|        | PF0         | -           | -              | -                | -                                 | I2C2_SD A               | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A0                        | -             | -            | EVEN TOUT    |
|        | PF1         | -           | -              | -                | -                                 | I2C2_SC L               | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1                        | -             | -            | EVEN TOUT    |
|        | PF2         | -           | -              | -                | -                                 | I2C2_SM BA              | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A2                        | -             | -            | EVEN TOUT    |
|        | PF3         | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A3                        | -             | -            | EVEN TOUT    |
|        | PF4         | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A4                        | -             | -            | EVEN TOUT    |
|        | PF5         | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A5                        | -             | -            | EVEN TOUT    |
|        | Port F PF6  | -           | -              | -                | TIM10_C H1                        | -                       | SPI5_NS S               | SAI1_SD _B         | -                                          | UART7_ Rx                                   | QUADSP I_BK1_IO 3                         | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PF7         | -           | -              | -                | TIM11_CH 1                        | -                       | SPI5_SC K               | SAI1_M CLK_B       | -                                          | UART7_T x                                   | QUADSP I_BK1_IO 2                         | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PF8         | -           | -              | -                | -                                 | -                       | SPI5_MI SO              | SAI1_SC K_B        | -                                          | UART7_ RTS                                  | TIM13_C H1                                | QUADSPI _BK1_IO0                         | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PF9         | -           | -              | -                | -                                 | -                       | SPI5_M OSI              | SAI1_FS _B         | -                                          | UART7_ CTS                                  | TIM14_C H1                                | QUADSPI _BK1_IO1                         | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PF10        | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | -                             | DCMI_D 11     | LCD_DE       | EVEN TOUT    |
|        | PF11        | -           | -              | -                | -                                 | -                       | SPI5_M OSI              | -                  | -                                          | -                                           | -                                         | SAI2_SD_ B                               | -                     | FMC_SD NRAS                   | DCMI_D 12     | -            | EVEN TOUT    |
|        | PF12        | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A6                        | -             | -            | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000105_e4e6e852264f96b2e5a85fe9b6826b952532362e0a5849b8da46cad18286f433.png)

## Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | Port   | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS   | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|--------|-------------|----------------|------------------|-----------------------------------|-------------------------|-------------------------|--------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|-----------------------|-------------------------------|---------------|--------------|--------------|
| Port F | PF13   | -           | -              | -                | -                                 | I2C4_SM BA              | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A7                        | -             | -            | EVEN TOUT    |
|        | PF14   | -           | -              | -                | -                                 | I2C4_SC L               | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A8                        | -             | -            | EVEN TOUT    |
|        | PF15   | -           | -              | -                | -                                 | I2C4_SD A               | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A9                        | -             | -            | EVEN TOUT    |
| Port G | PG0    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1 0                      | -             | -            | EVEN TOUT    |
|        | PG1    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1 1                      | -             | -            | EVEN TOUT    |
|        | PG2    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1 2                      | -             | -            | EVEN TOUT    |
|        | PG3    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1 3                      | -             | -            | EVEN TOUT    |
|        | PG4    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1 4/FMC_ BA0             | -             | -            | EVEN TOUT    |
|        | PG5    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_A1 5/FMC_ BA1             | -             | -            | EVEN TOUT    |
|        | PG6    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | -                             | DCMI_D 12     | LCD_R7       | EVEN TOUT    |
|        | PG7    | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | USART6 _CK                                  | -                                         | -                                        | -                     | FMC_IN T                      | DCMI_D 13     | LCD_CL K     | EVEN TOUT    |
|        | PG8    | -           | -              | -                | -                                 | -                       | SPI6_NS S               | -                  | SPDIFRX _IN2                               | USART6 _RTS                                 | -                                         | -                                        | ETH_PPS _OUT          | FMC_SD CLK                    | -             | -            | EVEN TOUT    |
|        | PG9    | -           | -              | -                | -                                 | -                       | -                       | -                  | SPDIFRX _IN3                               | USART6 _RX                                  | QUADSP I_BK2_IO 2                         | SAI2_FS_ B                               | -                     | FMC_NE 2/FMC_ NCE             | DCMI_V SYNC   | -            | EVEN TOUT    |
|        | PG10   | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | LCD_G3                                    | SAI2_SD_ B                               | -                     | FMC_NE 3                      | DCMI_D 2      | LCD_B2       | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000106_93d63f1c386a4d8fe3177319d4383d5c6ff352cf87712ef26c7420adf94666d5.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | Port        | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS             | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|-------------|-------------|----------------|------------------|-----------------------------------|-------------------------|-------------------------|--------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|---------------------------------|-------------------------------|---------------|--------------|--------------|
|        | PG11        | -           | -              | -                | -                                 | -                       | -                       | -                  | SPDIFRX _IN0                               | -                                           | -                                         | -                                        | ETH_MII_ TX_EN/E TH_RMII_ TX_EN | -                             | DCMI_D 3      | LCD_B3       | EVEN TOUT    |
|        | PG12        | -           | -              | -                | LPTIM1_I N1                       | - SPI6_MI SO            |                         | -                  | SPDIFRX _IN1 USART6 _RTS                   | LCD_B4                                      | -                                         | -                                        |                                 | FMC_NE 4                      | -             | LCD_B1       | EVEN TOUT    |
|        | Port G PG13 | TRACE D0    | -              | - LPTIM1_ OUT    | -                                 | SPI6_SC K               |                         | -                  | -                                          | USART6 _CTS                                 | - -                                       | ETH_MII_ TXD0/ET H_RMII_T XD0            |                                 | FMC_A2 4                      | -             | LCD_R0       | EVEN TOUT    |
|        | PG14        | TRACE D1    | -              | -                | LPTIM1_E TR                       | -                       | SPI6_M OSI              | -                  | -                                          | USART6 _TX                                  | QUADSP I_BK2_IO 3                         | -                                        | ETH_MII_ TXD1/ET H_RMII_T XD1   | FMC_A2 5                      | -             | LCD_B0       | EVEN TOUT    |
|        | PG15        | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | USART6 _CTS                                 | -                                         | -                                        | -                               | FMC_SD NCAS                   | DCMI_D 13     | -            | EVEN TOUT    |
|        | PH0         | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                               | -                             | -             | -            | EVEN TOUT    |
|        | PH1         | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                               | -                             | -             | -            | EVEN TOUT    |
|        | PH2         | -           | -              | - LPTIM1_I N2    | -                                 |                         | -                       | -                  | -                                          | -                                           | QUADSP I_BK2_IO 0                         | SAI2_SC K_B                              | ETH_MII_ CRS                    | FMC_SD CKE0                   | -             | LCD_R0       | EVEN TOUT    |
|        | Port H PH3  | -           | -              | -                | -                                 | -                       | -                       | -                  | -                                          | -                                           | QUADSP I_BK2_IO 1                         | SAI2_MC K_B                              | ETH_MII_ COL                    | FMC_SD NE0                    | -             | LCD_R1       | EVEN TOUT    |
|        | PH4         | -           | -              | -                | - I2C2_SC L                       |                         | -                       | -                  | -                                          | -                                           | -                                         | OTG_HS_ ULPI_NX T                        | -                               | -                             | -             | -            | EVEN TOUT    |
|        | PH5         | -           | -              | -                | -                                 | I2C2_SD A               | SPI5_NS S               | -                  | -                                          | -                                           | -                                         | -                                        | -                               | FMC_SD NWE                    | -             | -            | EVEN TOUT    |
|        | PH6         | -           | -              | - -              |                                   | I2C2_SM BA              | SPI5_SC K               | -                  | -                                          | -                                           | TIM12_C H1                                | -                                        | ETH_MII_ RXD2                   | FMC_SD NE1                    | DCMI_D 8      | -            | EVEN TOUT    |
|        | PH7         | -           | -              | -                | -                                 | I2C3_SC L               | SPI5_MI SO              | -                  | -                                          | -                                           | -                                         | -                                        | ETH_MII_ RXD3                   | FMC_SD CKE1                   | DCMI_D 9      | -            | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000107_e4e6e852264f96b2e5a85fe9b6826b952532362e0a5849b8da46cad18286f433.png)

## Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | Port        | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | AF5 - SPI1/2/3/ 4/5/6   | AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS   | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|-------------|-------------|----------------|------------------|-----------------------------------|-------------------------|-------------------------|--------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|-----------------------|-------------------------------|---------------|--------------|--------------|
|        | PH8         | -           | -              | -                | -                                 | I2C3_SD A               | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D1 6                      | DCMI_H SYNC   | LCD_R2       | EVEN TOUT    |
|        | PH9         | -           | -              | -                | -                                 | I2C3_SM BA              | -                       | -                  | -                                          | -                                           | TIM12_C H2                                | -                                        | -                     | FMC_D1 7                      | DCMI_D 0      | LCD_R3       | EVEN TOUT    |
|        | PH10        | -           | -              | TIM5_C H1        | -                                 | I2C4_SM BA              | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D1 8                      | DCMI_D 1      | LCD_R4       | EVEN TOUT    |
|        | PH11        | -           | -              | TIM5_C H2        | -                                 | I2C4_SC L               | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D1 9                      | DCMI_D 2      | LCD_R5       | EVEN TOUT    |
|        | Port H PH12 | -           | -              | TIM5_C H3        | -                                 | I2C4_SD A               | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D2 0                      | DCMI_D 3      | LCD_R6       | EVEN TOUT    |
|        | PH13        | -           | -              | -                | TIM8_CH 1N                        | -                       | -                       | -                  | -                                          | -                                           | CAN1_T X                                  | -                                        | -                     | FMC_D2 1                      | -             | LCD_G2       | EVEN TOUT    |
|        | PH14        | -           | -              | -                | TIM8_CH 2N                        | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D2 2                      | DCMI_D 4      | LCD_G3       | EVEN TOUT    |
|        | PH15        | -           | -              | -                | TIM8_CH 3N                        | -                       | -                       | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D2 3                      | DCMI_D 11     | LCD_G4       | EVEN TOUT    |
|        | PI0         | -           | -              | TIM5_C H4        | -                                 | -                       | SPI2_NS S/I2S2_ WS      | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D2 4                      | DCMI_D 13     | LCD_G5       | EVEN TOUT    |
|        | PI1         | -           | -              | -                | TIM8_BKI N2                       | -                       | SPI2_SC K/I2S2_ CK      | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D2 5                      | DCMI_D 8      | LCD_G6       | EVEN TOUT    |
|        | PI2         | -           | -              | -                | TIM8_CH 4                         | -                       | SPI2_MI SO              | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D2 6                      | DCMI_D 9      | LCD_G7       | EVEN TOUT    |
|        | Port I PI3  | -           | -              | -                | TIM8_ET R                         | -                       | SPI2_M OSI/I2S2 _SD     | -                  | -                                          | -                                           | -                                         | -                                        | -                     | FMC_D2 7                      | DCMI_D 10     | -            | EVEN TOUT    |
|        | PI4         | -           | -              | -                | TIM8_BKI N                        | -                       | -                       | -                  | -                                          | -                                           | -                                         | SAI2_MC K_A                              | -                     | FMC_NB L2                     | DCMI_D 5      | LCD_B4       | EVEN TOUT    |
|        | PI5         | -           | -              | -                | TIM8_CH 1                         | -                       | -                       | -                  | -                                          | -                                           | -                                         | SAI2_SC K_A                              | -                     | FMC_NB L3                     | DCMI_V SYNC   | LCD_B5       | EVEN TOUT    |
|        | PI6         | -           | -              | -                | TIM8_CH 2                         | -                       | -                       | -                  | -                                          | -                                           | -                                         | SAI2_SD_ A                               | -                     | FMC_D2 8                      | DCMI_D 6      | LCD_B6       | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000108_f7a7ce4ea33c02b54be0bac92b2ce9c3a7c7f2babfa41ad18aa55edff6e16dec.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port   | AF0 - SYS   | AF1 - TIM1/2   | AF2 - TIM3/4/5   | AF3 - TIM8/9/10/ 11/LPTIM 1/CEC   | AF4 - I2C1/2/3/ 4/CEC   | SPI1/2/3/ 4/5/6   | AF5 AF6 - SPI3/ SAI1   | AF7 - SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX   | AF8 - SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X   | AF9 - CAN1/2/T IM12/13/ 14/QUAD SPI/LCD   | AF10 - SAI2/QU ADSPI/O TG2_HS/ OTG1_FS   | AF11 - ETH/ OTG1_FS   | AF12 - FMC/SD MMC1/O TG2_FS   | AF13 - DCMI   | AF14 - LCD   | AF15 - SYS   |
|--------|-------------|----------------|------------------|-----------------------------------|-------------------------|-------------------|------------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------|------------------------------------------|-----------------------|-------------------------------|---------------|--------------|--------------|
|        | PI7 -       | -              | -                | TIM8_CH 3                         | -                       | -                 | -                      | -                                          | -                                           | -                                         | SAI2_FS_ A                               | -                     | FMC_D2 9                      | DCMI_D 7      | LCD_B7       | EVEN TOUT    |
|        | PI8 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PI9 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | CAN1_R X                                  | -                                        | -                     | FMC_D3 0                      | -             | LCD_VS YNC   | EVEN TOUT    |
|        | PI10 -      | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | ETH_MII_ RX_ER        | FMC_D3 1                      | -             | LCD_HS YNC   | EVEN TOUT    |
| Port I | PI11 -      | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | OTG_HS_ ULPI_DIR                         | -                     | -                             | -             | -            | EVEN TOUT    |
|        | PI12 -      | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_HS YNC   | EVEN TOUT    |
|        | PI13 -      | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_VS YNC   | EVEN TOUT    |
|        | PI14 -      | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_CL K     | EVEN TOUT    |
|        | PI15 -      | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R0       | EVEN TOUT    |
|        | PJ0 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R1       | EVEN TOUT    |
|        | PJ1 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R2       | EVEN TOUT    |
|        | PJ2 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R3       | EVEN TOUT    |
| Port J | PJ3 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R4       | EVEN TOUT    |
|        | PJ4 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R5       | EVEN TOUT    |
|        | PJ5 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R6       | EVEN TOUT    |
|        | PJ6 -       | -              | -                | -                                 | -                       | -                 | -                      | -                                          | -                                           | -                                         | -                                        | -                     | -                             | -             | LCD_R7       | EVEN TOUT    |

![Image](DS_stm32f745ie_artifacts/image_000109_8311a55da75b1cd44fe976c153a4abe1fe54ca2a53de2e8012faef79541b12c8.png)

## Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

|        |      | AF0   | AF1    | AF2      | AF3                       | AF4             | AF5             | AF6        | AF7                                | AF8                                 | AF9                               | AF10                            | AF11                              | AF12   | AF13   | AF14   | AF15      |
|--------|------|-------|--------|----------|---------------------------|-----------------|-----------------|------------|------------------------------------|-------------------------------------|-----------------------------------|---------------------------------|-----------------------------------|--------|--------|--------|-----------|
| Port   | Port | SYS   | TIM1/2 | TIM3/4/5 | TIM8/9/10/ 11/LPTIM 1/CEC | I2C1/2/3/ 4/CEC | SPI1/2/3/ 4/5/6 | SPI3/ SAI1 | SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX | SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X | CAN1/2/T IM12/13/ 14/QUAD SPI/LCD | SAI2/QU ADSPI/O TG2_HS/ OTG1_FS | ETH/ OTG1_FS FMC/SD MMC1/O TG2_FS | DCMI   |        | LCD    | SYS       |
|        | PJ7  | -     | -      | -        | -                         | -               | -               | -          | - -                                |                                     | - -                               |                                 | -                                 | -      | -      | LCD_G0 | EVEN TOUT |
|        | PJ8  | -     | -      | -        | - -                       |                 | -               | -          | - -                                | -                                   | -                                 |                                 | -                                 | -      | -      | LCD_G1 | EVEN TOUT |
|        | PJ9  | -     | -      | -        | - -                       |                 | -               | -          | - -                                | -                                   | -                                 | -                               |                                   | -      | -      | LCD_G2 | EVEN TOUT |
|        | PJ10 | -     | -      | -        | -                         | -               | -               | -          | - -                                |                                     | -                                 | -                               | -                                 | -      | -      | LCD_G3 | EVEN TOUT |
| Port J | PJ11 | -     | -      | -        | -                         | -               | -               | -          | - -                                |                                     | -                                 | -                               | -                                 | -      | -      | LCD_G4 | EVEN TOUT |
|        | PJ12 | -     | -      | -        | -                         | -               | -               | -          | - -                                |                                     | -                                 | -                               | -                                 | -      | -      | LCD_B0 | EVEN TOUT |
|        | PJ13 | -     | -      | -        | - -                       |                 | -               | -          | - -                                |                                     | -                                 | -                               | -                                 | -      | -      | LCD_B1 | EVEN TOUT |
|        | PJ14 | -     | -      | - -      | -                         |                 | -               | -          | - -                                |                                     | - -                               | -                               |                                   | -      | -      | LCD_B2 | EVEN TOUT |
|        | PJ15 | -     | -      | - -      | -                         | -               |                 | -          | - -                                |                                     | -                                 | -                               | -                                 | -      | -      | LCD_B3 | EVEN TOUT |

![Image](DS_stm32f745ie_artifacts/image_000110_f7a7ce4ea33c02b54be0bac92b2ce9c3a7c7f2babfa41ad18aa55edff6e16dec.png)

Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)

| Port        | AF0 AF1    | AF2      | AF3                       | AF4             | AF5             | AF6        | AF7                                | AF8                                 | AF9                               | AF10                            | AF11         | AF12                 | AF13   | AF14   | AF15      |
|-------------|------------|----------|---------------------------|-----------------|-----------------|------------|------------------------------------|-------------------------------------|-----------------------------------|---------------------------------|--------------|----------------------|--------|--------|-----------|
|             | SYS TIM1/2 | TIM3/4/5 | TIM8/9/10/ 11/LPTIM 1/CEC | I2C1/2/3/ 4/CEC | SPI1/2/3/ 4/5/6 | SPI3/ SAI1 | SPI2/3/U SART1/2/ 3/UART5/ SPDIFRX | SAI2/US ART6/UA RT4/5/7/8 /SPDIFR X | CAN1/2/T IM12/13/ 14/QUAD SPI/LCD | SAI2/QU ADSPI/O TG2_HS/ OTG1_FS | ETH/ OTG1_FS | FMC/SD MMC1/O TG2_FS | DCMI   | LCD    | SYS       |
| Port K PK0  | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_G5 | EVEN TOUT |
| PK1 PK2 PK3 | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_G6 | EVEN TOUT |
|             | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_G7 | EVEN TOUT |
|             | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_B4 | EVEN TOUT |
| PK4         | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_B5 | EVEN TOUT |
| PK5         | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_B6 | EVEN TOUT |
| PK6         | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_B7 | EVEN TOUT |
| PK7         | - -        | -        | -                         | -               | -               | -          | -                                  | -                                   | -                                 | -                               | -            | -                    | -      | LCD_DE | EVEN TOUT |

## 5 Memory mapping

Refer to the product line reference manual for details on the memory mapping as well as the boundary addresses for all peripherals.

The memory map is shown in Figure 19.

Figure 19. Memory map

![Image](DS_stm32f745ie_artifacts/image_000111_a634013ee96927b6b198994a3cd13babf5861e7bf90f5576c1777c67116230ce.png)

![Image](DS_stm32f745ie_artifacts/image_000112_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

117

Table 13. STM32F745xx and STM32F746xx register boundary addresses

| Bus       | Boundary address          | Peripheral                     |
|-----------|---------------------------|--------------------------------|
|           | 0xE00F FFFF - 0xFFFF FFFF | Reserved                       |
| Cortex-M7 | 0xE000 0000 - 0xE00F FFFF | Cortex-M7 internal peripherals |
| AHB3      | 0xD000 0000 - 0xDFFF FFFF | FMC bank 6                     |
| AHB3      | 0xC000 0000 - 0xCFFF FFFF | FMC bank 5                     |
| AHB3      | 0xA000 1000 - 0xBFFF FFFF | Reserved                       |
| AHB3      | 0xA000 0000- 0xA000 0FFF  | FMC control register           |
| AHB3      | 0x9000 0000 - 0x9FFF FFFF | FMC bank 4                     |
| AHB3      | 0x8000 0000 - 0x8FFF FFFF | FMC bank 3                     |
| AHB3      | 0x7000 0000 - 0x7FFF FFFF | FMC bank 2                     |
| AHB3      | 0x6000 0000 - 0x6FFF FFFF | FMC bank 1                     |
| AHB3      | 0x5006 0C00- 0x5FFF FFFF  | Reserved                       |
| AHB2      | 0x5006 0800 - 0X5006 0BFF | RNG                            |
| AHB2      | 0x5005 0400 - X5006 07FF  | Reserved                       |
| AHB2      | 0x5005 0000 - 0X5005 03FF | DCMI                           |
| AHB2      | 0x5004 0000- 0x5004 FFFF  | Reserved                       |
| AHB2      | 0x5000 0000 - 0X5003 FFFF | USB OTG FS                     |

![Image](DS_stm32f745ie_artifacts/image_000113_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000114_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 13. STM32F745xx and STM32F746xx register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral               |
|-------|---------------------------|--------------------------|
|       | 0x4008 0000- 0x4FFF FFFF  | Reserved                 |
|       | 0x4004 0000 - 0x4007 FFFF | USB OTG HS               |
|       | 0x4002 BC00- 0x4003 FFFF  | Reserved                 |
|       | 0x4002 B000 - 0x4002 BBFF | DMA2D                    |
|       | 0x4002 9400 - 0x4002 AFFF | Reserved                 |
|       | 0x4002 9000 - 0x4002 93FF | ETHERNET MAC             |
|       | 0x4002 8C00 - 0x4002 8FFF | ETHERNET MAC             |
|       | 0x4002 8800 - 0x4002 8BFF | ETHERNET MAC             |
|       | 0x4002 8400 - 0x4002 87FF | ETHERNET MAC             |
|       | 0x4002 8000 - 0x4002 83FF | ETHERNET MAC             |
|       | 0x4002 6800 - 0x4002 7FFF | Reserved                 |
|       | 0x4002 6400 - 0x4002 67FF | DMA2                     |
|       | 0x4002 6000 - 0x4002 63FF | DMA1                     |
|       | 0X4002 5000 - 0X4002 5FFF | Reserved                 |
|       | 0x4002 4000 - 0x4002 4FFF | BKPSRAM                  |
| AHB1  | 0x4002 3C00 - 0x4002 3FFF | Flash interface register |
|       | 0x4002 3800 - 0x4002 3BFF | RCC                      |
|       | 0X4002 3400 - 0X4002 37FF | Reserved                 |
|       | 0x4002 3000 - 0x4002 33FF | CRC                      |
|       | 0x4002 2C00 - 0x4002 2FFF | Reserved                 |
|       | 0x4002 2800 - 0x4002 2BFF | GPIOK                    |
|       | 0x4002 2400 - 0x4002 27FF | GPIOJ                    |
|       | 0x4002 2000 - 0x4002 23FF | GPIOI                    |
|       | 0x4002 1C00 - 0x4002 1FFF | GPIOH                    |
|       | 0x4002 1800 - 0x4002 1BFF | GPIOG                    |
|       | 0x4002 1400 - 0x4002 17FF | GPIOF                    |
|       | 0x4002 1000 - 0x4002 13FF | GPIOE                    |
|       | 0X4002 0C00 - 0x4002 0FFF | GPIOD                    |
|       | 0x4002 0800 - 0x4002 0BFF | GPIOC                    |
|       | 0x4002 0400 - 0x4002 07FF | GPIOB                    |
|       | 0x4002 0000 - 0x4002 03FF | GPIOA                    |

117

Table 13. STM32F745xx and STM32F746xx register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral         |
|-------|---------------------------|--------------------|
| APB2  | 0x4001 6C00- 0x4001 FFFF  | Reserved           |
|       | 0x4001 6800 - 0x4001 6BFF | LCD-TFT            |
|       | 0x4001 5C00 - 0x4001 67FF | Reserved           |
|       | 0x4001 5800 - 0x4001 5BFF | SAI1               |
|       | 0x4001 5400 - 0x4001 57FF | SPI6               |
|       | 0x4001 5000 - 0x4001 53FF | SPI5               |
|       | 0x4001 5400 - 0x4001 57FF | SPI6               |
|       | 0x4001 5000 - 0x4001 53FF | SPI5               |
|       | 0x4001 4C00 - 0x4001 4FFF | Reserved           |
|       | 0x4001 4800 - 0x4001 4BFF | TIM11              |
|       | 0x4001 4400 - 0x4001 47FF | TIM10              |
|       | 0x4001 4000 - 0x4001 43FF | TIM9               |
|       | 0x4001 3C00 - 0x4001 3FFF | EXTI               |
|       | 0x4001 3800 - 0x4001 3BFF | SYSCFG             |
|       | 0x4001 3400 - 0x4001 37FF | SPI4               |
|       | 0x4001 3000 - 0x4001 33FF | SPI1               |
|       | 0x4001 2C00 - 0x4001 2FFF | SDMMC1             |
|       | 0x4001 2400 - 0x4001 2BFF | Reserved           |
|       | 0x4001 2000 - 0x4001 23FF | ADC1 - ADC2 - ADC3 |
|       | 0x4001 1800 - 0x4001 1FFF | Reserved           |
|       | 0x4001 1400 - 0x4001 17FF | USART6             |
|       | 0x4001 1000 - 0x4001 13FF | USART1             |
|       | 0x4001 0800 - 0x4001 0FFF | Reserved           |
|       | 0x4001 0400 - 0x4001 07FF | TIM8               |
|       | 0x4001 0000 - 0x4001 03FF | TIM1               |

![Image](DS_stm32f745ie_artifacts/image_000115_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000116_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 13. STM32F745xx and STM32F746xx register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral          |
|-------|---------------------------|---------------------|
|       | 0x4000 8000- 0x4000 FFFF  | Reserved            |
|       | 0x4000 7C00 - 0x4000 7FFF | UART8               |
|       | 0x4000 7800 - 0x4000 7BFF | UART7               |
|       | 0x4000 7400 - 0x4000 77FF | DAC                 |
|       | 0x4000 7000 - 0x4000 73FF | PWR                 |
|       | 0x4000 6C00 - 0x4000 6FFF | Reserved            |
|       | 0x4000 6800 - 0x4000 6BFF | CAN2                |
|       | 0x4000 6400 - 0x4000 67FF | CAN1                |
|       | 0x4000 6000 - 0x4000 63FF | Reserved            |
|       | 0x4000 5C00 - 0x4000 5FFF | I2C3                |
|       | 0x4000 5800 - 0x4000 5BFF | I2C2                |
|       | 0x4000 5400 - 0x4000 57FF | I2C1                |
|       | 0x4000 5000 - 0x4000 53FF | UART5               |
|       | 0x4000 4C00 - 0x4000 4FFF | UART4               |
|       | 0x4000 4800 - 0x4000 4BFF | USART3              |
|       | 0x4000 4400 - 0x4000 47FF | USART2              |
| APB1  | 0x4000 4000 - 0x4000 43FF | I2S3ext             |
|       | 0x4000 3C00 - 0x4000 3FFF | SPI3 / I2S3         |
|       | 0x4000 3800 - 0x4000 3BFF | SPI2 / I2S2         |
|       | 0x4000 3400 - 0x4000 37FF | I2S2ext             |
|       | 0x4000 3000 - 0x4000 33FF | IWDG                |
|       | 0x4000 2C00 - 0x4000 2FFF | WWDG                |
|       | 0x4000 2800 - 0x4000 2BFF | RTC & BKP Registers |
|       | 0x4000 2400 - 0x4000 27FF | Reserved            |
|       | 0x4000 2000 - 0x4000 23FF | TIM14               |
|       | 0x4000 1C00 - 0x4000 1FFF | TIM13               |
|       | 0x4000 1800 - 0x4000 1BFF | TIM12               |
|       | 0x4000 1400 - 0x4000 17FF | TIM7                |
|       | 0x4000 1000 - 0x4000 13FF | TIM6                |
|       | 0x4000 0C00 - 0x4000 0FFF | TIM5                |
|       | 0x4000 0800 - 0x4000 0BFF | TIM4                |
|       | 0x4000 0400 - 0x4000 07FF | TIM3                |
|       | 0x4000 0000 - 0x4000 03FF | TIM2                |

117

Table 14. STM32F745xx and STM32F746xx register boundary addresses

| Bus       | Boundary address          | Peripheral                     |
|-----------|---------------------------|--------------------------------|
|           | 0xE00F FFFF - 0xFFFF FFFF | Reserved                       |
| Cortex-M7 | 0xE000 0000 - 0xE00F FFFF | Cortex-M7 internal peripherals |
| AHB3      | 0xD000 0000 - 0xDFFF FFFF | FMC bank 6                     |
| AHB3      | 0xC000 0000 - 0xCFFF FFFF | FMC bank 5                     |
| AHB3      | 0xA000 2000 - 0xBFFF FFFF | Reserved                       |
| AHB3      | 0xA000 1000 - 0xA000 1FFF | Quad-SPI control register      |
| AHB3      | 0xA000 0000- 0xA000 0FFF  | FMC control register           |
| AHB3      | 0x9000 0000 - 0x9FFF FFFF | Quad-SPI                       |
| AHB3      | 0x8000 0000 - 0x8FFF FFFF | FMC bank 3                     |
| AHB3      | 0x7000 0000 - 0x7FFF FFFF | FMC bank 2                     |
| AHB3      | 0x6000 0000 - 0x6FFF FFFF | FMC bank 1                     |
| AHB3      | 0x5006 0C00- 0x5FFF FFFF  | Reserved                       |
| AHB2      | 0x5006 0800 - 0x5006 0BFF | RNG                            |
| AHB2      | 0x5005 0400 - 0x5006 07FF | Reserved                       |
| AHB2      | 0x5005 0000 - 0x5005 03FF | DCMI                           |
| AHB2      | 0x5004 0000- 0x5004 FFFF  | Reserved                       |
| AHB2      | 0x5000 0000 - 0x5003 FFFF | USB OTG FS                     |

![Image](DS_stm32f745ie_artifacts/image_000117_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000118_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 14. STM32F745xx and STM32F746xx register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral               |
|-------|---------------------------|--------------------------|
|       | 0x4008 0000- 0x4FFF FFFF  | Reserved                 |
|       | 0x4004 0000 - 0x4007 FFFF | USB OTG HS               |
|       | 0x4002 BC00- 0x4003 FFFF  | Reserved                 |
|       | 0x4002 B000 - 0x4002 BBFF | Chrom-ART (DMA2D)        |
|       | 0x4002 9400 - 0x4002 AFFF | Reserved                 |
|       | 0x4002 9000 - 0x4002 93FF | ETHERNET MAC             |
|       | 0x4002 8C00 - 0x4002 8FFF | ETHERNET MAC             |
|       | 0x4002 8800 - 0x4002 8BFF | ETHERNET MAC             |
|       | 0x4002 8400 - 0x4002 87FF | ETHERNET MAC             |
|       | 0x4002 8000 - 0x4002 83FF | ETHERNET MAC             |
|       | 0x4002 6800 - 0x4002 7FFF | Reserved                 |
|       | 0x4002 6400 - 0x4002 67FF | DMA2                     |
|       | 0x4002 6000 - 0x4002 63FF | DMA1                     |
|       | 0x4002 5000 - 0X4002 5FFF | Reserved                 |
|       | 0x4002 4000 - 0x4002 4FFF | BKPSRAM                  |
| AHB1  | 0x4002 3C00 - 0x4002 3FFF | Flash interface register |
|       | 0x4002 3800 - 0x4002 3BFF | RCC                      |
|       | 0X4002 3400 - 0X4002 37FF | Reserved                 |
|       | 0x4002 3000 - 0x4002 33FF | CRC                      |
|       | 0x4002 2C00 - 0x4002 2FFF | Reserved                 |
|       | 0x4002 2800 - 0x4002 2BFF | GPIOK                    |
|       | 0x4002 2400 - 0x4002 27FF | GPIOJ                    |
|       | 0x4002 2000 - 0x4002 23FF | GPIOI                    |
|       | 0x4002 1C00 - 0x4002 1FFF | GPIOH                    |
|       | 0x4002 1800 - 0x4002 1BFF | GPIOG                    |
|       | 0x4002 1400 - 0x4002 17FF | GPIOF                    |
|       | 0x4002 1000 - 0x4002 13FF | GPIOE                    |
|       | 0X4002 0C00 - 0x4002 0FFF | GPIOD                    |
|       | 0x4002 0800 - 0x4002 0BFF | GPIOC                    |
|       | 0x4002 0400 - 0x4002 07FF | GPIOB                    |
|       | 0x4002 0000 - 0x4002 03FF | GPIOA                    |

117

Table 14. STM32F745xx and STM32F746xx register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral         |
|-------|---------------------------|--------------------|
| APB2  | 0x4001 6C00- 0x4001 FFFF  | Reserved           |
|       | 0x4001 6800 - 0x4001 6BFF | LCD-TFT            |
|       | 0x4001 6000 - 0x4001 67FF | Reserved           |
|       | 0x4001 5C00 - 0x4001 5FFF | SAI2               |
|       | 0x4001 5800 - 0x4001 5BFF | SAI1               |
|       | 0x4001 5400 - 0x4001 57FF | SPI6               |
|       | 0x4001 5000 - 0x4001 53FF | SPI5               |
|       | 0x4001 4C00 - 0x4001 4FFF | Reserved           |
|       | 0x4001 4800 - 0x4001 4BFF | TIM11              |
|       | 0x4001 4400 - 0x4001 47FF | TIM10              |
|       | 0x4001 4000 - 0x4001 43FF | TIM9               |
|       | 0x4001 3C00 - 0x4001 3FFF | EXTI               |
|       | 0x4001 3800 - 0x4001 3BFF | SYSCFG             |
|       | 0x4001 3400 - 0x4001 37FF | SPI4               |
|       | 0x4001 3000 - 0x4001 33FF | SPI1/I2S1          |
|       | 0x4001 2C00 - 0x4001 2FFF | SDMMC              |
|       | 0x4001 2400 - 0x4001 2BFF | Reserved           |
|       | 0x4001 2000 - 0x4001 23FF | ADC1 - ADC2 - ADC3 |
|       | 0x4001 1800 - 0x4001 1FFF | Reserved           |
|       | 0x4001 1400 - 0x4001 17FF | USART6             |
|       | 0x4001 1000 - 0x4001 13FF | USART1             |
|       | 0x4001 0800 - 0x4001 0FFF | Reserved           |
|       | 0x4001 0400 - 0x4001 07FF | TIM8               |
|       | 0x4001 0000 - 0x4001 03FF | TIM1               |

![Image](DS_stm32f745ie_artifacts/image_000119_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000120_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 14. STM32F745xx and STM32F746xx register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral          |
|-------|---------------------------|---------------------|
|       | 0x4000 8000- 0x4000 FFFF  | Reserved            |
|       | 0x4000 7C00 - 0x4000 7FFF | UART8               |
|       | 0x4000 7800 - 0x4000 7BFF | UART7               |
|       | 0x4000 7400 - 0x4000 77FF | DAC                 |
|       | 0x4000 7000 - 0x4000 73FF | PWR                 |
|       | 0x4000 6C00 - 0x4000 6FFF | HDMI-CEC            |
|       | 0x4000 6800 - 0x4000 6BFF | CAN2                |
|       | 0x4000 6400 - 0x4000 67FF | CAN1                |
|       | 0x4000 6000 - 0x4000 63FF | I2C4                |
|       | 0x4000 5C00 - 0x4000 5FFF | I2C3                |
|       | 0x4000 5800 - 0x4000 5BFF | I2C2                |
|       | 0x4000 5400 - 0x4000 57FF | I2C1                |
|       | 0x4000 5000 - 0x4000 53FF | UART5               |
|       | 0x4000 4C00 - 0x4000 4FFF | UART4               |
|       | 0x4000 4800 - 0x4000 4BFF | USART3              |
|       | 0x4000 4400 - 0x4000 47FF | USART2              |
| APB1  | 0x4000 4000 - 0x4000 43FF | SPDIFRX             |
|       | 0x4000 3C00 - 0x4000 3FFF | SPI3 / I2S3         |
|       | 0x4000 3800 - 0x4000 3BFF | SPI2 / I2S2         |
|       | 0x4000 3400 - 0x4000 37FF | Reserved            |
|       | 0x4000 3000 - 0x4000 33FF | IWDG                |
|       | 0x4000 2C00 - 0x4000 2FFF | WWDG                |
|       | 0x4000 2800 - 0x4000 2BFF | RTC & BKP Registers |
|       | 0x4000 2400 - 0x4000 27FF | LPTIM1              |
|       | 0x4000 2000 - 0x4000 23FF | TIM14               |
|       | 0x4000 1C00 - 0x4000 1FFF | TIM13               |
|       | 0x4000 1800 - 0x4000 1BFF | TIM12               |
|       | 0x4000 1400 - 0x4000 17FF | TIM7                |
|       | 0x4000 1000 - 0x4000 13FF | TIM6                |
|       | 0x4000 0C00 - 0x4000 0FFF | TIM5                |
|       | 0x4000 0800 - 0x4000 0BFF | TIM4                |
|       | 0x4000 0400 - 0x4000 07FF | TIM3                |
|       | 0x4000 0000 - 0x4000 03FF | TIM2                |

117

## 6 Electrical characteristics

## 6.1 Parameter conditions

Unless otherwise specified, all voltages are referenced to VSS.

## 6.1.1 Minimum and maximum values

Unless otherwise specified the minimum and maximum values are guaranteed in the worst conditions of ambient temperature, supply voltage and frequencies by tests in production on 100% of the devices with an ambient temperature at TA = 25 °C and TA = TAmax (given by the selected temperature range).

Data based on characterization results, design simulation and/or technology characteristics are indicated in the table footnotes and are not tested in production. Based on characterization, the minimum and maximum values refer to sample tests and represent the mean value plus or minus three times the standard deviation (mean±3σ).

## 6.1.2 Typical values

Unless otherwise specified, typical data are based on TA = 25 °C, VDD = 3.3 V (for the 1.7 V ≤ VDD ≤ 3.6 V voltage range). They are given only as design guidelines and are not tested.

Typical ADC accuracy values are determined by characterization of a batch of samples from a standard diffusion lot over the full temperature range, where 95% of the devices have an error less than or equal to the value indicated (mean±2σ).

## 6.1.3 Typical curves

Unless otherwise specified, all typical curves are given only as design guidelines and are not tested.

## 6.1.4 Loading capacitor

The loading conditions used for pin parameter measurement are shown in Figure 20.

## 6.1.5 Pin input voltage

The input voltage measurement on a pin of the device is described in Figure 21.

![Image](DS_stm32f745ie_artifacts/image_000121_124169b35f54095550f927836f56efd89018732dfd273ed37bb2fab35e57b703.png)

![Image](DS_stm32f745ie_artifacts/image_000122_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 6.1.6 Power supply scheme

Figure 22. Power supply scheme

![Image](DS_stm32f745ie_artifacts/image_000123_2dc475f9e030a6851c6eec93ae5378b66ef774ecb109a053ec37f1f0f57ace9d.png)

1. To connect BYPASS\_REG and PDR\_ON pins, refer to Section 3.17: Power supply supervisor and Section 3.18: Voltage regulator
2. The two 2.2 µF ceramic capacitors should be replaced by two 100 nF decoupling capacitors when the voltage regulator is OFF.
3. The 4.7 µF ceramic capacitor must be connected to one of the VDD pin.
4. VDDA=VDD and VSSA=VSS.

Caution: Each power supply pair (VDD/VSS, VDDA/VSSA ...) must be decoupled with filtering ceramic capacitors as shown above. These capacitors must be placed as close as possible to, or below, the appropriate pins on the underside of the PCB to ensure good operation of the device. It is not recommended to remove filtering capacitors to reduce PCB size or cost. This might cause incorrect operation of the device.

![Image](DS_stm32f745ie_artifacts/image_000124_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

220

## 6.1.7 Current consumption measurement

Figure 23. Current consumption measurement scheme

![Image](DS_stm32f745ie_artifacts/image_000125_65865fb80e2c0546d5fe70ce95cda2da28eefc3da9982600d0ccd5ab9ffb7448.png)

## 6.2 Absolute maximum ratings

Stresses above the absolute maximum ratings listed in Table 15: Voltage characteristics, Table 16: Current characteristics, and Table 17: Thermal characteristics may cause permanent damage to the device. These are stress ratings only and functional operation of the device at these conditions is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

Table 15. Voltage characteristics

| Symbol                | Ratings                                                                 | Min                                                                   | Max                                                                   | Unit   |
|-----------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|--------|
| VDD-VSS               | External main supply voltage (including VDDA, VDD, VBAT and VDDUSB) (1) | - 0.3                                                                 | 4.0                                                                   | V      |
| VIN                   | Input voltage on FT pins (2)                                            | VSS - 0.3                                                             | VDD+4.0                                                               | V      |
| VIN                   | Input voltage on TTa pins                                               | VSS - 0.3                                                             | 4.0                                                                   | V      |
| VIN                   | Input voltage on any other pin                                          | VSS - 0.3                                                             | 4.0                                                                   | V      |
| VIN                   | Input voltage on BOOT pin                                               | VSS                                                                   | 9.0                                                                   | V      |
| &#124;ΔVDDx&#124;     | Variations between different VDD power pins                             | -                                                                     | 50                                                                    | mV     |
| &#124;VSSX -VSS&#124; | Variations between all the different ground pins (3)                    | -                                                                     | 50                                                                    | mV     |
| VESD(HBM)             | Electrostatic discharge voltage (human body model)                      | see Section 6.3.15: Absolute maximum ratings (electrical sensitivity) | see Section 6.3.15: Absolute maximum ratings (electrical sensitivity) | -      |

1. All main power (VDD, VDDA, VDDUSB) and ground (VSS, VSSA) pins must always be connected to the external power supply, in the permitted range.

2. VIN maximum value must always be respected. Refer to Table 16 for the values of the maximum allowed injected current.

3. Include VREF- pin.

![Image](DS_stm32f745ie_artifacts/image_000126_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 16. Current characteristics

| Symbol         | Ratings                                                              | Max.   | Unit   |
|----------------|----------------------------------------------------------------------|--------|--------|
| ΣIVDD          | Total current into sum of all VDD_x power lines (source) (1)         | 320    | mA     |
| Σ IVSS         | Total current out of sum of all VSS_x ground lines (sink) (1)        | - 320  | mA     |
| Σ IVDDUSB      | Total current into VDDUSB power line (source)                        | 25     | mA     |
| IVDD           | Maximum current into each VDD_x power line (source) (1)              | 100    | mA     |
| IVSS           | Maximum current out of each VSS_x ground line (sink) (1)             | - 100  | mA     |
| IIO            | Output current sunk by any I/O and control pin                       | 25     | mA     |
| IIO            | Output current sourced by any I/Os and control pin                   | - 25   | mA     |
| ΣIIO           | Total output current sunk by sum of all I/O and control pins (2)     | 120    | mA     |
| ΣIIO           | Total output current sunk by sum of all USB I/Os                     | 25     | mA     |
| ΣIIO           | Total output current sourced by sum of all I/Os and control pins (2) | - 120  | mA     |
| IINJ(PIN)      | Injected current on FT, FTf, RST and B pins (3)                      | - 5/+0 | mA     |
| IINJ(PIN)      | Injected current on TTa pins (4)                                     | ±5     | mA     |
| ΣIINJ(PIN) (4) | Total injected current (sum of all I/O and control pins) (5)         | ±25    | mA     |

1. All main power (VDD, VDDA) and ground (VSS, VSSA) pins must always be connected to the external power supply, in the permitted range.

2. This current consumption must be correctly distributed over all I/Os and control pins. The total output current must not be sunk/sourced between two consecutive power supply pins referring to high pin count LQFP packages.

3. Positive injection is not possible on these I/Os and does not occur for input voltages lower than the specified maximum value.

4. A positive injection is induced by VIN&gt;VDDA while a negative injection is induced by VIN&lt;VSS. IINJ(PIN) must never be exceeded. Refer to Table 15: Voltage characteristics for the values of the maximum allowed input voltage.
5. When several inputs are submitted to a current injection, the maximum ΣIINJ(PIN) is the absolute sum of the positive and negative injected currents (instantaneous values).

Table 17. Thermal characteristics

| Symbol   | Ratings                      | Value        | Unit   |
|----------|------------------------------|--------------|--------|
| TSTG     | Storage temperature range    | - 65 to +150 | °C     |
| TJ       | Maximum junction temperature | 125          | °C     |

![Image](DS_stm32f745ie_artifacts/image_000127_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

220

## 6.3 Operating conditions

## 6.3.1 General operating conditions

Table 18. General operating conditions

| Symbol       | Parameter                                                             | Conditions (1)                                                                        |                 | Min     | Typ   | Max     | Unit   |
|--------------|-----------------------------------------------------------------------|---------------------------------------------------------------------------------------|-----------------|---------|-------|---------|--------|
| fHCLK        | Internal AHB clock frequency                                          | Power Scale 3 (VOS[1:0] bits in PWR_CR register = 0x01), Regulator ON, over-drive OFF |                 | 0       | -     | 144     | MHz    |
|              |                                                                       | Power Scale 2 (VOS[1:0] bits in PWR_CR register = 0x10), Regulator ON                 | Over- drive OFF | 0       | -     | 168     |        |
|              |                                                                       |                                                                                       | Over- drive ON  |         | -     | 180     |        |
|              |                                                                       | Power Scale 1 (VOS[1:0] bits in PWR_CR register= 0x11), Regulator ON                  | Over- drive OFF | 0       | -     | 180     |        |
|              |                                                                       |                                                                                       | Over- drive ON  |         | -     | 216 (2) |        |
| fPCLK1       | Internal APB1 clock frequency                                         | Over-drive OFF                                                                        |                 | 0       | -     | 45      |        |
|              |                                                                       | Over-drive ON                                                                         |                 | 0       | -     | 54      |        |
| fPCLK2       | Internal APB2 clock frequency                                         | Over-drive OFF                                                                        |                 | 0       | -     | 90      |        |
|              |                                                                       | Over-drive ON                                                                         |                 | 0       | -     | 108     |        |
| VDD          | Standard operating voltage                                            | -                                                                                     |                 | 1.7 (3) | -     | 3.6     | V      |
| VDDA (4) (5) | Analog operating voltage (ADC limited to 1.2 M samples)               | Must be the same potential as                                                         | VDD (6)         | 1.7 (3) | -     | 2.4     |        |
|              | Analog operating voltage (ADC limited to 2.4 M samples)               |                                                                                       |                 | 2.4     | -     | 3.6     |        |
| VDDUSB       | USB supply voltage (supply voltage for PA11,PA12, PB14 and PB15 pins) | USB not used                                                                          |                 | 1.7     | 3.3   | 3.6     |        |
|              |                                                                       | USB used                                                                              |                 | 3.0     | -     | 3.6     |        |
| VBAT         | Backup operating voltage                                              | -                                                                                     |                 | 1.65    | -     | 3.6     |        |

![Image](DS_stm32f745ie_artifacts/image_000128_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 18. General operating conditions (continued)

| Symbol   | Parameter                                                                                                | Conditions (1)                                                                                                                         | Min   | Typ   | Max       | Unit   |
|----------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|-------|-------|-----------|--------|
| V12      | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                               | Power Scale 3 ((VOS[1:0] bits in PWR_CR register = 0x01), 144 MHz HCLK max frequency                                                   | 1.08  | 1.14  | 1.20      | V      |
| V12      | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                               | Power Scale 2 ((VOS[1:0] bits in PWR_CR register = 0x10), 168 MHz HCLK max frequency with over-drive OFF or 180 MHz with over-drive ON | 1.20  | 1.26  | 1.32      | V      |
| V12      | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                               | Power Scale 1 ((VOS[1:0] bits in PWR_CR register = 0x11), 180 MHz HCLK max frequency with over-drive OFF or 216 MHz with over-drive ON | 1.26  | 1.32  | 1.40      | V      |
| V12      | Regulator OFF: 1.2 V external voltage must be supplied from external regulator on VCAP_1/VCAP_2 pins (7) | Max frequency 144 MHz                                                                                                                  | 1.10  | 1.14  | 1.20      | V      |
| V12      | Regulator OFF: 1.2 V external voltage must be supplied from external regulator on VCAP_1/VCAP_2 pins (7) | Max frequency 168MHz                                                                                                                   | 1.20  | 1.26  | 1.32      | V      |
| V12      | Regulator OFF: 1.2 V external voltage must be supplied from external regulator on VCAP_1/VCAP_2 pins (7) | Max frequency 180 MHz                                                                                                                  | 1.26  | 1.32  | 1.38      | V      |
| VIN      | Input voltage on RST and FT pins (8)                                                                     | 2 V ≤ VDD ≤ 3.6 V                                                                                                                      | - 0.3 | -     | 5.5       |        |
| VIN      | Input voltage on RST and FT pins (8)                                                                     | VDD ≤ 2 V                                                                                                                              | - 0.3 | -     | 5.2       |        |
| VIN      | Input voltage on TTa pins                                                                                | -                                                                                                                                      | - 0.3 | -     | VDDA+ 0.3 |        |
| VIN      | Input voltage on BOOT pin                                                                                | -                                                                                                                                      | 0     | -     | 9         |        |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | LQFP100                                                                                                                                | -     | -     | 465       | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | TFBGA100                                                                                                                               | -     | -     | 351       | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | WLCSP143                                                                                                                               | -     | -     | 641       | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | LQFP144                                                                                                                                | -     | -     | 500       | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | LQFP176                                                                                                                                | -     | -     | 526       | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | UFBGA176                                                                                                                               | -     | -     | 513       | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | LQFP208                                                                                                                                | -     | -     | 1053      | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9)                             | TFBGA216                                                                                                                               | -     | -     | 690       | mW     |
| TA       | Ambient temperature for 6 suffix version                                                                 | Maximum power dissipation                                                                                                              | - 40  | -     | 85        | °C     |
| TA       | Ambient temperature for 6 suffix version                                                                 | Low power dissipation (10)                                                                                                             | - 40  | -     | 105       | °C     |
| TA       | Ambient temperature for 7 suffix version                                                                 | Maximum power dissipation                                                                                                              | - 40  | -     | 105       | °C     |
| TA       | Ambient temperature for 7 suffix version                                                                 | Low power dissipation (10)                                                                                                             | - 40  | -     | 125       | °C     |
| TJ       | Junction temperature range                                                                               | 6 suffix version                                                                                                                       | - 40  | -     | 105       | °C     |
| TJ       | Junction temperature range                                                                               | 7 suffix version                                                                                                                       | - 40  | -     | 125       | °C     |

1. The over-drive mode is not supported at the voltage ranges from 1.7 to 2.1 V.

2. 216 MHz maximum frequency for 6 suffix version (200 MHz maximum frequency for 7 suffix version).

3. VDD/VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.17.2: Internal reset OFF).

4. When the ADC is used, refer to Table 63: ADC characteristics.

5. If VREF+ pin is present, it must respect the following condition: VDDA-VREF+ &lt; 1.2 V.

![Image](DS_stm32f745ie_artifacts/image_000129_e1e9a7a725748c5ce93f76ac1407add76004a1bb6975b676b204689d7f4bc50d.png)

220

6. It is recommended to power VDD and VDDA from the same source. A maximum difference of 300 mV between VDD and VDDA can be tolerated during power-up and power-down operation.
7. The over-drive mode is not supported when the internal regulator is OFF.
8. To sustain a voltage higher than VDD+0.3, the internal Pull-up and Pull-Down resistors must be disabled
9. If TA is lower, higher PD values are allowed as long as TJ does not exceed TJmax.
10. In low power dissipation state, TA can be extended to this range as long as TJ does not exceed TJmax.
1. Applicable only when the code is executed from flash memory. When the code is executed from RAM, no wait state is required.
2. Thanks to the ART accelerator on ITCM interface and L1-cache on AXI interface, the number of wait states given here does not impact the execution speed from flash memory since the ART accelerator or L1-cache allows to achieve a performance equivalent to 0-wait state program execution.
3. VDD/VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.17.2: Internal reset OFF).
4. The voltage range for USB full speed PHYs can drop down to 2.7 V. However the electrical characteristics of D- and D+ pins will be degraded between 2.7 and 3 V.

Table 19. Limitations depending on the operating power supply range

| Operating power supply range   | ADC operation                  | Maximum flash memory access frequency with no wait states (fFlashmax)   | Maximum HCLK frequency vs flash memory wait states (1)(2)   | I/O operation          | Possible flash memory operations        |
|--------------------------------|--------------------------------|-------------------------------------------------------------------------|-------------------------------------------------------------|------------------------|-----------------------------------------|
| VDD =1.7 to 2.1 V (3)          | Conversion time up to 1.2 Msps | 20 MHz                                                                  | 180 MHz with 8 wait states and over-drive OFF               | No I/O compensation    | 8-bit erase and program operations only |
| VDD = 2.1 to 2.4 V             | Conversion time up to 1.2 Msps | 22 MHz                                                                  | 216 MHz with 9 wait states and over-drive ON                | No I/O compensation    | 16-bit erase and program operations     |
| VDD = 2.4 to 2.7 V             | Conversion time up to 2.4 Msps | 24 MHz                                                                  | 216 MHz with 8 wait states and over-drive ON                | I/O compensation works | 16-bit erase and program operations     |
| VDD = 2.7 to 3.6 V (4)         | Conversion time up to 2.4 Msps | 30 MHz                                                                  | 216 MHz with 7 wait states and over-drive ON                | I/O compensation works | 32-bit erase and program operations     |

## 6.3.2 VCAP1/VCAP2 external capacitor

Stabilization for the main regulator is achieved by connecting an external capacitor CEXT to the VCAP1/VCAP2 pins. CEXT is specified in Table 20.

Figure 24. External capacitor CEXT

![Image](DS_stm32f745ie_artifacts/image_000130_07b6ad16dca62cc196c79575727848dc910490a2706f66d171a9df2a91b19991.png)

1. Legend: ESR is the equivalent series resistance.

![Image](DS_stm32f745ie_artifacts/image_000131_8051785a7ef840635e43593e9d8f182093a369fe87223e91ad88e33b44c36900.png)

Table 20. VCAP1/VCAP2 operating conditions (1)

| Symbol   | Parameter                         | Conditions   |
|----------|-----------------------------------|--------------|
| CEXT     | Capacitance of external capacitor | 2.2 µF       |
| ESR      | ESR of external capacitor         | < 2 Ω        |

1. When bypassing the voltage regulator, the two 2.2 µF VCAP capacitors are not required and should be replaced by two 100 nF decoupling capacitors.

## 6.3.3 Operating conditions at power-up / power-down (regulator ON)

Subject to general operating conditions for TA.

Table 21. Operating conditions at power-up / power-down (regulator ON)

| Symbol   | Parameter          |   Min | Max   | Unit   |
|----------|--------------------|-------|-------|--------|
| tVDD     | VDD rise time rate |    20 | ∞     | µs/V   |
| tVDD     | VDD fall time rate |    20 | ∞     | µs/V   |

## 6.3.4 Operating conditions at power-up / power-down (regulator OFF)

Subject to general operating conditions for TA.

Table 22. Operating conditions at power-up / power-down (regulator OFF) (1)

| Symbol   | Parameter                        | Conditions   |   Min | Max   | Unit   |
|----------|----------------------------------|--------------|-------|-------|--------|
| tVDD     | VDD rise time rate               | Power-up     |    20 | ∞     | µs/V   |
| tVDD     | VDD fall time rate               | Power-down   |    20 | ∞     | µs/V   |
| tVCAP    | VCAP_1 and VCAP_2 rise time rate | Power-up     |    20 | ∞     | µs/V   |
| tVCAP    | VCAP_1 and VCAP_2 fall time rate | Power-down   |    20 | ∞     | µs/V   |

1. To reset the internal logic at power-down, a reset must be applied on pin PA0 when VDD reach below 1.08 V.

## 6.3.5 Reset and power control block characteristics

The parameters given in Table 23 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 18.

![Image](DS_stm32f745ie_artifacts/image_000132_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

220

Table 23. Reset and power control block characteristics

| Symbol           | Parameter                                                                   | Conditions                                         | Min   | Typ   | Max   | Unit   |
|------------------|-----------------------------------------------------------------------------|----------------------------------------------------|-------|-------|-------|--------|
| VPVD             | Programmable voltage detector level selection                               | PLS[2:0]=000 (rising edge)                         | 2.09  | 2.14  | 2.19  | V      |
| VPVD             |                                                                             | PLS[2:0]=000 (falling edge)                        | 1.98  | 2.04  | 2.08  | V      |
| VPVD             |                                                                             | PLS[2:0]=001 (rising edge)                         | 2.23  | 2.30  | 2.37  | V      |
| VPVD             |                                                                             | PLS[2:0]=001 (falling edge)                        | 2.13  | 2.19  | 2.25  | V      |
| VPVD             |                                                                             | PLS[2:0]=010 (rising edge)                         | 2.39  | 2.45  | 2.51  | V      |
| VPVD             |                                                                             | PLS[2:0]=010 (falling edge)                        | 2.29  | 2.35  | 2.39  | V      |
| VPVD             |                                                                             | PLS[2:0]=011 (rising edge)                         | 2.54  | 2.60  | 2.65  | V      |
| VPVD             |                                                                             | PLS[2:0]=011 (falling edge)                        | 2.44  | 2.51  | 2.56  | V      |
| VPVD             |                                                                             | PLS[2:0]=100 (rising edge)                         | 2.70  | 2.76  | 2.82  | V      |
| VPVD             |                                                                             | PLS[2:0]=100 (falling edge)                        | 2.59  | 2.66  | 2.71  | V      |
| VPVD             |                                                                             | PLS[2:0]=101 (rising edge)                         | 2.86  | 2.93  | 2.99  | V      |
| VPVD             |                                                                             | PLS[2:0]=101 (falling edge)                        | 2.75  | 2.84  | 2.92  | V      |
| VPVD             |                                                                             | PLS[2:0]=110 (rising edge)                         | 2.96  | 3.03  | 3.10  | V      |
| VPVD             |                                                                             | PLS[2:0]=110 (falling edge)                        | 2.85  | 2.93  | 2.99  | V      |
| VPVD             |                                                                             | PLS[2:0]=111 (rising edge)                         | 3.07  | 3.14  | 3.21  | V      |
| VPVD             |                                                                             | PLS[2:0]=111 (falling edge)                        | 2.95  | 3.03  | 3.09  | V      |
| VPVDhyst (1)     | PVD hysteresis                                                              | -                                                  | -     | 100   | -     | mV     |
| VPOR/PDR         | Power-on/power-down                                                         | Falling edge                                       | 1.60  | 1.68  | 1.76  | V      |
|                  | reset threshold                                                             | Rising edge                                        | 1.64  | 1.72  | 1.80  | V      |
| VPDRhyst (1)     | PDR hysteresis                                                              | -                                                  | -     | 40    | -     | mV     |
| VBOR1            | Brownout level 1                                                            | Falling edge                                       | 2.13  | 2.19  | 2.24  | V      |
| VBOR1            | threshold                                                                   | Rising edge                                        | 2.23  | 2.29  | 2.33  | V      |
| VBOR2            | Brownout level 2 threshold                                                  | Falling edge                                       | 2.44  | 2.50  | 2.56  | V      |
| VBOR2            | Brownout level 2 threshold                                                  | Rising edge                                        | 2.53  | 2.59  | 2.63  | V      |
| VBOR3            | Brownout level 3 threshold                                                  | Falling edge                                       | 2.75  | 2.83  | 2.88  | V      |
| VBOR3            | Brownout level 3 threshold                                                  | Rising edge                                        | 2.85  | 2.92  | 2.97  | V      |
| VBORhyst (1)     | BOR hysteresis                                                              | -                                                  | -     | 100   | -     | mV     |
| TRSTTEMPO (1)(2) | POR reset temporization                                                     | -                                                  | 0.5   | 1.5   | 3.0   | ms     |
| IRUSH (1)        | InRush current on voltage regulator power- on (POR or wake-up from Standby) | -                                                  | -     | 160   | 250   | mA     |
| ERUSH (1)        | InRush energy on voltage regulator power- on (POR or wake-up from Standby)  | VDD = 1.7 V, TA = 105 °C, IRUSH = 171 mA for 31 µs | -     | -     | 5.4   | µC     |

![Image](DS_stm32f745ie_artifacts/image_000133_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

1. Guaranteed by design.
2. The reset temporization is measured from the power-on (POR reset or wake-up from VBAT) to the instant when first instruction is read by the user application code.

## 6.3.6 Over-drive switching characteristics

When the over-drive mode switches from enabled to disabled or disabled to enabled, the system clock is stalled during the internal voltage set-up.

The over-drive switching characteristics are given in Table 24. They are sbject to general operating conditions for TA.

Table 24. Over-drive switching characteristics (1)

| Symbol    | Parameter                      | Conditions                            | Min   | Typ   | Max   | Unit   |
|-----------|--------------------------------|---------------------------------------|-------|-------|-------|--------|
| Tod_swen  | Over_drive switch enable time  | HSI                                   | -     | 45    | -     | µs     |
| Tod_swen  | Over_drive switch enable time  | HSE max for 4 MHz and min for 26 MHz  | 45    | -     | 100   | µs     |
| Tod_swen  | Over_drive switch enable time  | External HSE 50 MHz                   | -     | 40    | -     | µs     |
| Tod_swdis | Over_drive switch disable time | HSI                                   | -     | 20    | -     | µs     |
| Tod_swdis | Over_drive switch disable time | HSE max for 4 MHz and min for 26 MHz. | 20    | -     | 80    | µs     |
| Tod_swdis | Over_drive switch disable time | External HSE 50 MHz                   | -     | 15    | -     | µs     |

1. Guaranteed by design.

## 6.3.7 Supply current characteristics

The current consumption is a function of several parameters and factors such as the operating voltage, ambient temperature, I/O pin loading, device software configuration, operating frequencies, I/O pin switching rate, program location in memory and executed binary code.

The current consumption is measured as described in Figure 23: Current consumption measurement scheme.

All the run-mode current consumption measurements given in this section are performed with a reduced code that gives a consumption equivalent to CoreMark code.

![Image](DS_stm32f745ie_artifacts/image_000134_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

## Typical and maximum current consumption

The MCU is placed under the following conditions:

- All I/O pins are in input mode with a static value at VDD or VSS (no load).
- All peripherals are disabled except if it is explicitly mentioned.
- The flash memory access time is adjusted both to fHCLK frequency and VDD range (see Table 19: Limitations depending on the operating power supply range).
- When the regulator is ON, the voltage scaling and over-drive mode are adjusted to fHCLK frequency as follows:
- Scale 3 for fHCLK ≤ 144 MHz
- Scale 2 for 144 MHz &lt; fHCLK ≤ 168 MHz
- Scale 1 for 168 MHz &lt; fHCLK ≤ 216 MHz. The over-drive is only ON at 216 MHz.
- When the regulator is OFF, the V12 is provided externally as described in Table 18: General operating conditions:
- The system clock is HCLK, fPCLK1 = fHCLK/4, and fPCLK2 = fHCLK/2.
- External clock frequency is 25 MHz and PLL is ON when fHCLK is higher than 25 MHz.
- The typical current consumption values are obtained for 1.7 V ≤ VDD ≤ 3.6 V voltage range and for TA= 25 °C unless otherwise specified.
- The maximum values are obtained for 1.7 V ≤ VDD ≤ 3.6 V voltage range and a maximum ambient temperature (TA) unless otherwise specified.
- For the voltage range 1.7 V ≤ VDD ≤ 3.6 V, the maximum frequency is 180 MHz.

Table 25. Typical and maximum current consumption in Run mode, code with data processing running from ITCM RAM, regulator ON

| Symbol   | Parameter                  | Conditions                     |   fHCLK (MHz) |   Typ | Max (1) - TA = 25 °C   | Max (1) - TA = 85 °C   | Max (1) - TA = 105 °C   | Unit   |
|----------|----------------------------|--------------------------------|---------------|-------|------------------------|------------------------|-------------------------|--------|
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           216 |   178 | 208 (4)                | 230 (4)                | -                       | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           200 |   165 | 193                    | 212                    | 230                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           180 |   147 | 171 (4)                | 185 (4)                | 198 (4)                 | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           168 |   130 | 152                    | 164                    | 177                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           144 |   100 | 116                    | 127                    | 137                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            60 |    44 | 52                     | 63                     | 73                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            25 |    21 | 25                     | 36                     | 46                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           216 |   102 | 120 (4)                | 141 (4)                | -                       | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           200 |    95 | 111                    | 131                    | 149                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           180 |    84 | 98 (4)                 | 112 (4)                | 125 (4)                 | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           168 |    75 | 87                     | 100                    | 112                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           144 |    58 | 67                     | 77                     | 88                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            60 |    25 | 30                     | 41                     | 51                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            25 |    12 | 15                     | 25                     | 36                      | mA     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000135_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.
3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.
4. Guaranteed by test in production.

## Table 26. Typical and maximum current consumption in Run mode, code with data processing running from flash memory (ART ON except prefetch / L1-cache ON)

## or SRAM on AXI (L1-cache ON), regulator ON

| Symbol   | Parameter                  | Conditions                     |   fHCLK (MHz) |   Typ |   Max (1) - TA = 25 °C |   Max (1) - TA = 85 °C | Max (1) - TA = 105 °C   | Unit   |
|----------|----------------------------|--------------------------------|---------------|-------|------------------------|------------------------|-------------------------|--------|
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           216 |   186 |                    213 |                    234 | -                       | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           200 |   172 |                    197 |                    217 | 235                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           180 |   152 |                    175 |                    189 | 202                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           168 |   135 |                    155 |                    168 | 180                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           144 |   104 |                    119 |                    130 | 140                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            60 |    46 |                     53 |                     64 | 74                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            25 |    22 |                     25 |                     36 | 47                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           216 |   108 |                    124 |                    146 | -                       | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           200 |   100 |                    115 |                    135 | 154                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           180 |    89 |                    102 |                    116 | 129                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           168 |    79 |                     90 |                    103 | 115                     | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           144 |    61 |                     69 |                     80 | 90                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            60 |    27 |                     31 |                     42 | 52                      | mA     |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            25 |    12 |                     15 |                     26 | 36                      | mA     |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f745ie_artifacts/image_000136_5cb86d2b4ac0b71804a48c3ab6bea8a4a3b99e9e82bc4ff399436ed0315313f3.png)

220

Table 27. Typical and maximum current consumption in Run mode, code with data processing running from flash memory or SRAM on AXI (L1-cache disabled), regulator ON

| Symbol   | Parameter                  | Conditions                     |   fHCLK (MHz) |   Typ |   Max (1) - TA= 25 °C |   Max (1) - TA=85 °C | Max (1) - TA=105 °C   |    |
|----------|----------------------------|--------------------------------|---------------|-------|-----------------------|----------------------|-----------------------|----|
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           216 |   181 |                   210 |                  233 | -                     | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           200 |   168 |                   194 |                  216 | 234                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           180 |   153 |                   176 |                  192 | 206                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           168 |   136 |                   157 |                  172 | 184                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           144 |   109 |                   125 |                  137 | 148                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            60 |    53 |                    61 |                   73 | 84                    | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            25 |    26 |                    30 |                   41 | 52                    | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           216 |   105 |                   121 |                  145 | -                     | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           200 |    98 |                   112 |                  134 | 153                   | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           180 |    90 |                   103 |                  119 | 132                   | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           168 |    81 |                    93 |                  107 | 120                   | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           144 |    67 |                    76 |                   88 | 89                    | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            60 |    34 |                    40 |                   51 | 62                    | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            25 |    17 |                    20 |                   31 | 42                    | mA |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f745ie_artifacts/image_000137_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 28. Typical and maximum current consumption in Run mode, code with data processing running from flash memory on ITCM interface (ART disabled), regulator ON

| Symbol   | Parameter                  | Conditions                     |   fHCLK (MHz) |   Typ |   Max (1) - TA= 25 °C |   Max (1) - TA=85 °C | Max (1) - TA=105 °C   |    |
|----------|----------------------------|--------------------------------|---------------|-------|-----------------------|----------------------|-----------------------|----|
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           216 |   205 |                   237 |                  261 | -                     | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           200 |   191 |                   219 |                  241 | 260                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           180 |   176 |                   202 |                  218 | 232                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           168 |   158 |                   181 |                  196 | 209                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |           144 |   130 |                   148 |                  161 | 172                   | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            60 |    58 |                    67 |                   79 | 89                    | mA |
| IDD      | Supply current in RUN mode | All peripherals enabled (2)(3) |            25 |    27 |                    32 |                   43 | 54                    | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           216 |   130 |                   149 |                  173 | -                     | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           200 |   121 |                   138 |                  160 | 179                   | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           180 |   113 |                   129 |                  145 | 159                   | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           168 |   102 |                   116 |                  131 | 144                   | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |           144 |    88 |                   100 |                  112 | 123                   | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            60 |    40 |                    45 |                   57 | 68                    | mA |
| IDD      | Supply current in RUN mode | All peripherals disabled (3)   |            25 |    19 |                    22 |                   33 | 44                    | mA |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f745ie_artifacts/image_000138_5cb86d2b4ac0b71804a48c3ab6bea8a4a3b99e9e82bc4ff399436ed0315313f3.png)

220

Table 29. Typical and maximum current consumption in Run mode, code with data processing running from flash memory (ART ON except prefetch / L1-cache ON) or SRAM on AXI (L1-cache ON), regulator OFF

| Symbol     | Parameter                                          | Conditions                     |   fHCLK (MHz) |   Typ - IDD12 |   Typ - IDD |   Max (1) - TA= 25 °C - IDD12 |   Max (1) - TA= 25 °C - IDD |   Max (1) - TA= 85 °C - IDD12 |   Max (1) - TA= 85 °C - IDD |   Max (1) - TA= 105 °C - IDD12 |   Max (1) - TA= 105 °C - IDD | Unit   |
|------------|----------------------------------------------------|--------------------------------|---------------|---------------|-------------|-------------------------------|-----------------------------|-------------------------------|-----------------------------|--------------------------------|------------------------------|--------|
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2)(3) |           180 |           151 |           1 |                           174 |                           2 |                           190 |                           2 |                            204 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2)(3) |           168 |           135 |           1 |                           156 |                           2 |                           170 |                           2 |                            182 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2)(3) |           144 |           108 |           1 |                           124 |                           2 |                           136 |                           2 |                            146 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2)(3) |            60 |            52 |           1 |                            60 |                           2 |                            71 |                           2 |                             82 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2)(3) |            25 |            25 |           1 |                            29 |                           2 |                            40 |                           2 |                             50 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled (3)   |           180 |            89 |           1 |                           102 |                           2 |                           117 |                           2 |                            130 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled (3)   |           168 |            80 |           1 |                            91 |                           2 |                           105 |                           2 |                            118 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled (3)   |           144 |            66 |           1 |                            75 |                           2 |                            86 |                           2 |                             97 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled (3)   |            60 |            33 |           1 |                            38 |                           2 |                            49 |                           2 |                             60 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled (3)   |            25 |            16 |           1 |                            18 |                           2 |                            29 |                           2 |                             40 |                            2 | mA     |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f745ie_artifacts/image_000139_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 30. Typical and maximum current consumption in Sleep mode, regulator ON

| Symbol   | Parameter                    | Conditions                  |   fHCLK (MHz) |   Typ | Max (1) - TA = 25 °C   | Max (1) - TA = 85 °C   | Max (1) - TA = 105 °C   | Unit   |
|----------|------------------------------|-----------------------------|---------------|-------|------------------------|------------------------|-------------------------|--------|
| IDD      | Supply current in Sleep mode | All peripherals enabled (2) |           216 |   116 | 137 (3)                | 159 (3)                | -                       | mA     |
| IDD      | Supply current in Sleep mode | All peripherals enabled (2) |           200 |   108 | 127                    | 147                    | 166                     | mA     |
| IDD      | Supply current in Sleep mode | All peripherals enabled (2) |           180 |    95 | 112 (3)                | 126 (3)                | 140 (3)                 | mA     |
| IDD      | Supply current in Sleep mode | All peripherals enabled (2) |           168 |    85 | 99                     | 112                    | 125                     | mA     |
| IDD      | Supply current in Sleep mode | All peripherals enabled (2) |           144 |    65 | 76                     | 87                     | 98                      | mA     |
| IDD      | Supply current in Sleep mode | All peripherals enabled (2) |            60 |    30 | 35                     | 46                     | 57                      | mA     |
| IDD      | Supply current in Sleep mode | All peripherals enabled (2) |            25 |    15 | 18                     | 29                     | 39                      | mA     |
| IDD      | Supply current in Sleep mode | All peripherals disabled    |           216 |    35 | 46 (3)                 | 71 (3)                 | -                       | mA     |
| IDD      | Supply current in Sleep mode | All peripherals disabled    |           200 |    32 | 43                     | 66                     | 86                      | mA     |
| IDD      | Supply current in Sleep mode | All peripherals disabled    |           180 |    28 | 38 (3)                 | 53 (3)                 | 70 (3)                  | mA     |
| IDD      | Supply current in Sleep mode | All peripherals disabled    |           168 |    25 | 33                     | 47                     | 61                      | mA     |
| IDD      | Supply current in Sleep mode | All peripherals disabled    |           144 |    20 | 26                     | 37                     | 50                      | mA     |
| IDD      | Supply current in Sleep mode | All peripherals disabled    |            60 |    10 | 14                     | 26                     | 36                      | mA     |
| IDD      | Supply current in Sleep mode | All peripherals disabled    |            25 |     5 | 8                      | 20                     | 31                      | mA     |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. Guaranteed by test in production.

Table 31. Typical and maximum current consumption in Sleep mode, regulator OFF

| Symbol     | Parameter                                          | Conditions                  |   fHCLK (MHz) |   Typ - IDD12 |   Typ - IDD |   Max (1) - TA= 25 °C - IDD12 |   Max (1) - TA= 25 °C - IDD |   Max (1) - TA= 85 °C - IDD12 |   Max (1) - TA= 85 °C - IDD |   Max (1) - TA= 105 °C - IDD12 |   Max (1) - TA= 105 °C - IDD | Unit   |
|------------|----------------------------------------------------|-----------------------------|---------------|---------------|-------------|-------------------------------|-----------------------------|-------------------------------|-----------------------------|--------------------------------|------------------------------|--------|
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2) |           180 |            94 |           1 |                           110 |                           2 |                           125 |                           2 |                            138 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2) |           168 |            83 |           1 |                            96 |                           2 |                           111 |                           2 |                            123 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2) |           144 |            64 |           1 |                            74 |                           2 |                            85 |                           2 |                             96 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2) |            60 |            29 |           1 |                            34 |                           2 |                            44 |                           2 |                             55 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Enabled (2) |            25 |            14 |           1 |                            16 |                           2 |                            27 |                           2 |                             37 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled    |           180 |            27 |           1 |                            36 |                           2 |                            51 |                           2 |                             68 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled    |           168 |            24 |           1 |                            31 |                           2 |                            45 |                           2 |                             59 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled    |           144 |            18 |           1 |                            24 |                           2 |                            35 |                           2 |                             48 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled    |            60 |             9 |           1 |                            12 |                           2 |                            24 |                           2 |                             34 |                            2 | mA     |
| IDD12/ IDD | Supply current in RUN mode from V12 and VDD supply | All Peripherals Disabled    |            25 |             4 |           1 |                             6 |                           2 |                            18 |                           2 |                             29 |                            2 | mA     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000140_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

Table 32. Typical and maximum current consumptions in Stop mode

| Symbol Parameter                |                                                                                   | Conditions                                                                                      |   Typ - TA = 25 °C |   Max (1) - VDD = 3.6 V - TA = 25 °C |   Max (1) - VDD = 3.6 V - TA = 85 °C |   Max (1) - VDD = 3.6 V - TA = 105 °C | Unit   |
|---------------------------------|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|--------------------|--------------------------------------|--------------------------------------|---------------------------------------|--------|
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in Run mode                           | Flash memory in Stop mode, all oscillators OFF, no IWDG                                         |               0.45 |                                 2.00 |                                14.00 |                                 22.00 |        |
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in Run mode                           | Flash memory in Deep power down mode, all oscillators OFF                                       |               0.40 |                                 2.00 |                                14.00 |                                 22.00 |        |
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in Low-power mode                     | Flash memory in Stop mode, all oscillators OFF, no IWDG                                         |               0.32 |                                 1.50 |                                10.00 |                                 18.00 |        |
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in Low-power mode                     | Flash memory in Deep power down mode, all oscillators OFF, no IWDG                              |               0.27 |                                 1.50 |                                10.00 |                                 18.00 | mA     |
| IDD_STOP_UDM (under-drive mode) | Supply current in Stop mode, main regulator in Low voltage and under- drive modes | Regulator in Run mode, flash memory in Deep power down mode, all oscillators OFF, no IWDG       |               0.15 |                                 0.80 |                                 4.00 |                                  7.00 |        |
| IDD_STOP_UDM (under-drive mode) | Supply current in Stop mode, main regulator in Low voltage and under- drive modes | Regulator in Low-power mode, flash memory in Deep power down mode, all oscillators OFF, no IWDG |               0.10 |                                 0.70 |                                 4.00 |                                  7.00 |        |

1. Data based on characterization, tested in production.

![Image](DS_stm32f745ie_artifacts/image_000141_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 33. Typical and maximum current consumptions in Standby mode

| Symbol   | Parameter                      | Conditions                                                |   Typ (1) - TA = 25 °C - VDD = 1.7 V |   Typ (1) - TA = 25 °C - VDD= 2.4 V |   Typ (1) - TA = 25 °C - VDD = 3.3 V | Max (2) - TA = 25 °C - VDD = 3.3 V   | Max (2) - TA = 85 °C - VDD = 3.3 V   | Max (2) - Unit TA = 105 °C - VDD = 3.3 V   |    |
|----------|--------------------------------|-----------------------------------------------------------|--------------------------------------|-------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------------|----|
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC and LSE OFF                          |                                  1.7 |                                 1.9 |                                  2.3 | 5 (3)                                | 15 (3)                               | 31 (3)                                     | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC and LSE OFF                           |                                  2.4 |                                 2.6 |                                  3.0 | 6 (3)                                | 20 (3)                               | 40 (3)                                     | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in low drive mode         |                                  2.1 |                                 2.4 |                                  2.9 | 6                                    | 19                                   | 39                                         | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in medium low drive mode  |                                  2.1 |                                 2.4 |                                  2.9 | 6                                    | 19                                   | 39                                         | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in medium high drive mode |                                  2.2 |                                 2.5 |                                  3.0 | 7                                    | 20                                   | 40                                         | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in high drive mode        |                                  2.3 |                                 2.6 |                                  3.1 | 7                                    | 20                                   | 42                                         | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in low drive mode          |                                  2.7 |                                 3.0 |                                  3.6 | 8                                    | 23                                   | 49                                         | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in Medium low drive mode   |                                  2.7 |                                 3.0 |                                  3.6 | 8                                    | 23                                   | 49                                         | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in Medium high drive mode  |                                  2.8 |                                 3.1 |                                  3.7 | 8                                    | 24                                   | 50                                         | µA |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in High drive mode         |                                  2.9 |                                 3.2 |                                  3.8 | 8                                    | 25                                   | 51                                         | µA |

1. PDR is OFF for VDD=1.7V. When the PDR is OFF (internal reset OFF), the typical current consumption is reduced by additional 1.2 µA.

2. Guaranteed by characterization results.
3. Based on characterization, tested in production.

![Image](DS_stm32f745ie_artifacts/image_000142_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

220

Table 34. Typical and maximum current consumptions in VBAT mode

| Symbol   | Parameter                   | Conditions (1)                                            |   Typ - TA =25 °C - VBAT = 1.7 V |   Typ - TA =25 °C - VBAT= 2.4 V |   Typ - TA =25 °C - VBAT= 3.3 V |   Max (2) - TA =85 °C - VBAT = 3.6 V |   Max (2) - Unit TA =105 °C - VBAT = 3.6 V |    |
|----------|-----------------------------|-----------------------------------------------------------|----------------------------------|---------------------------------|---------------------------------|--------------------------------------|--------------------------------------------|----|
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC and LSE OFF                          |                             0.03 |                            0.03 |                            0.04 |                                  0.2 |                                        0.4 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC and LSE OFF                           |                             0.74 |                            0.75 |                            0.78 |                                  3.0 |                                        7.0 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in low drive mode         |                             0.40 |                            0.52 |                            0.72 |                                  2.8 |                                        6.5 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in medium low drive mode  |                             0.40 |                            0.52 |                            0.72 |                                  2.8 |                                        6.5 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in medium high drive mode |                             0.54 |                            0.64 |                            0.85 |                                  3.3 |                                        7.6 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in high drive mode        |                             0.62 |                            0.73 |                            0.94 |                                  3.6 |                                        8.4 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in low drive mode          |                             1.06 |                            1.18 |                            1.41 |                                  5.4 |                                       12.7 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in Medium low drive mode   |                             1.16 |                            1.28 |                            1.51 |                                  5.8 |                                       13.6 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in Medium high drive mode  |                             1.18 |                             1.3 |                            1.54 |                                  5.9 |                                       13.8 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in High drive mode         |                             1.36 |                            1.48 |                            1.73 |                                  6.7 |                                       15.5 | µA |

1. Crystal used: Abracon ABS07-120-32.768 kHz-T with a CL of 6 pF for typical values.

2. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000143_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Figure 25. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in low drive mode)

![Image](DS_stm32f745ie_artifacts/image_000144_3fb5f6a4f47d1cf2661820e44072648d4cf0f7367822ecb6e566acac8a8b4a28.png)

Figure 26. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in medium low drive mode)

![Image](DS_stm32f745ie_artifacts/image_000145_1d2d55579968b1f0d66bf421b55c5336e22bac98df4303892749777de281691b.png)

![Image](DS_stm32f745ie_artifacts/image_000146_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

220

Figure 27. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in medium high drive mode)

![Image](DS_stm32f745ie_artifacts/image_000147_564033f20e3ccfbf7c69eb4bee6b89172fc55e8ac245131c352915848fc32212.png)

Figure 28. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in high drive mode)

![Image](DS_stm32f745ie_artifacts/image_000148_7d780078b44bcb1eb6bc689fbc6b6b35fa4ce4a8713eee519f93e1cdb76bfdf0.png)

![Image](DS_stm32f745ie_artifacts/image_000149_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Figure 29. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in high medium drive mode)

![Image](DS_stm32f745ie_artifacts/image_000150_90e06a53b80e0c5f0c7041f54aba2b0d2d0d9cf4a623dabf903fe73bc1565a88.png)

## I/O system current consumption

The current consumption of the I/O system has two components: static and dynamic.

I/O static current consumption

All the I/Os used as input with pull-up or pull-down generate current consumption when the pin is externally held to the opposite level. The value of this current consumption can be simply computed by using the pull-up/pull-down resistors values given in Table 57: I/O static characteristics.

For the output pins, any internal or external pull-up or pull-down or external load must also be considered to estimate the current consumption.

Additional I/O current consumption is due to I/Os configured as inputs if an intermediate voltage level is externally applied. This current consumption is caused by the input Schmitt trigger circuits used to discriminate the input value. Unless this specific configuration is required by the application, this supply current consumption can be avoided by configuring these I/Os in analog mode. This is notably the case of ADC input pins which should be configured as analog inputs.

Caution: Any floating input pin can also settle to an intermediate voltage level or switch inadvertently, as a result of external electromagnetic noise. To avoid current consumption related to floating pins, they must either be configured in analog mode, or forced internally to a definite digital value. This can be done either by using pull-up/down resistors or by configuring the pins in output mode.

I/O dynamic current consumption

In addition to the internal peripheral current consumption (see Table 36: Peripheral current consumption), the I/Os used by an application also contribute to the current consumption.

![Image](DS_stm32f745ie_artifacts/image_000151_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

When an I/O pin switches, it uses the current from the MCU supply voltage to supply the I/O pin circuitry and to charge/discharge the capacitive load connected to the pin:

<!-- formula-not-decoded -->

where

ISW is the current sunk by a switching I/O to charge/discharge the capacitive load

VDD is the MCU supply voltage

fSW is the I/O switching frequency

C is the total capacitance seen by the I/O pin: C = CINT+ CEXT

The test pin is configured in push-pull output mode and is toggled by software at a fixed frequency.

Table 35. Switching output I/O current consumption (1)

| Symbol   | Parameter             | Conditions                        |   I/O toggling frequency (fsw) MHz |   Typ VDD = 3.3 V | Typ VDD = 1.8 V   | Unit   |
|----------|-----------------------|-----------------------------------|------------------------------------|-------------------|-------------------|--------|
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                  2 |               0.1 | 0.1               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                  8 |               0.4 | 0.2               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 25 |               1.1 | 0.7               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 50 |               2.4 | 1.3               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 60 |               3.1 | 1.6               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 84 |               4.3 | 2.4               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 90 |               4.9 | 2.6               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                100 |               5.4 | 2.8               | mA     |
| IDDIO    | I/O switching Current | CEXT = 0 pF C = CINT + CS + CEXT  |                                108 |               5.6 | -                 | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                  2 |               0.2 | 0.1               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                  8 |               0.6 | 0.3               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                 25 |               1.8 | 1.1               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                 50 |               3.1 | 2.3               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                 60 |               4.6 | 3.4               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                 84 |               9.7 | 3.6               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                 90 |             10.12 | 5.2               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                100 |             14.92 | 5.4               | mA     |
| IDDIO    | I/O switching Current | CEXT = 10 pF C = CINT + CS + CEXT |                                108 |             18.11 | -                 | mA     |

![Image](DS_stm32f745ie_artifacts/image_000152_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 35. Switching output I/O current consumption (1) (continued)

| Symbol   | Parameter             | Conditions                        |   I/O toggling frequency (fsw) MHz |   Typ VDD = 3.3 V | Typ VDD = 1.8 V   | Unit   |
|----------|-----------------------|-----------------------------------|------------------------------------|-------------------|-------------------|--------|
| IDDIO    | I/O switching Current | CEXT = 22 pF C = CINT + CS + CEXT |                                  2 |               0.3 | 0.1               | mA     |
| IDDIO    | I/O switching Current | CEXT = 22 pF C = CINT + CS + CEXT |                                  8 |               1.0 | 0.5               | mA     |
| IDDIO    | I/O switching Current | CEXT = 22 pF C = CINT + CS + CEXT |                                 25 |               3.5 | 1.6               | mA     |
| IDDIO    | I/O switching Current | CEXT = 22 pF C = CINT + CS + CEXT |                                 50 |               5.9 | 4.2               | mA     |
| IDDIO    | I/O switching Current | CEXT = 22 pF C = CINT + CS + CEXT |                                 60 |              10.0 | 4.4               | mA     |
| IDDIO    | I/O switching Current | CEXT = 22 pF C = CINT + CS + CEXT |                                 84 |             19.12 | 5.8               | mA     |
| IDDIO    | I/O switching Current | CEXT = 22 pF C = CINT + CS + CEXT |                                 90 |              19.6 | -                 | mA     |
| IDDIO    | I/O switching Current | CEXT = 33 pF C = CINT + CS + CEXT |                                  2 |               0.3 | 0.2               | mA     |
| IDDIO    | I/O switching Current | CEXT = 33 pF C = CINT + CS + CEXT |                                  8 |               1.3 | 0.7               | mA     |
| IDDIO    | I/O switching Current | CEXT = 33 pF C = CINT + CS + CEXT |                                 25 |               3.5 | 2.3               | mA     |
| IDDIO    | I/O switching Current | CEXT = 33 pF C = CINT + CS + CEXT |                                 50 |             10.26 | 5.19              | mA     |
| IDDIO    | I/O switching Current | CEXT = 33 pF C = CINT + CS + CEXT |                                 60 |             16.53 | -                 | mA     |

1. CINT + CS, PCB board capacitance including the pad pin is estimated to15 pF.

## On-chip peripheral current consumption

The MCU is placed under the following conditions:

- At startup, all I/O pins are in analog input configuration.
- All peripherals are disabled unless otherwise mentioned.
- I/O compensation cell enabled.
- The ART/L1-cache is ON.
- Scale 1 mode selected, internal digital voltage V12 = 1.32 V.
- HCLK is the system clock. fPCLK1 = fHCLK/4, and fPCLK2 = fHCLK/2.

The given value is calculated by measuring the difference of current consumption

- with all peripherals clocked off
- with only one peripheral clocked on
- fHCLK = 216 MHz (Scale 1 + over-drive ON), fHCLK = 168 MHz (Scale 2), fHCLK = 144 MHz (Scale 3)
- Ambient operating temperature is 25 °C and VDD=3.3 V.

![Image](DS_stm32f745ie_artifacts/image_000153_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

Table 36. Peripheral current consumption

| Peripheral           |                                           | IDD(Typ) (1) - Scale 1   | IDD(Typ) (1) - Scale 2   | IDD(Typ) (1) - Scale 3   | Unit   |
|----------------------|-------------------------------------------|--------------------------|--------------------------|--------------------------|--------|
| AHB1 (up to 216 MHz) | GPIOA                                     | 2.2                      | 2.1                      | 1.9                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOB                                     | 2.1                      | 1.8                      | 1.7                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOC                                     | 2.3                      | 2.0                      | 1.9                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOD                                     | 2.2                      | 1.9                      | 1.8                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOE                                     | 2.2                      | 1.9                      | 1.8                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOF                                     | 2.2                      | 1.9                      | 1.8                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOG                                     | 2.1                      | 1.8                      | 1.7                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOH                                     | 2.0                      | 1.7                      | 1.7                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOI                                     | 2.3                      | 2.0                      | 1.7                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOJ                                     | 2.2                      | 1.9                      | 1.7                      | µA/MHz |
| AHB1 (up to 216 MHz) | GPIOK                                     | 2.0                      | 1.7                      | 1.7                      | µA/MHz |
| AHB1 (up to 216 MHz) | CRC                                       | 1.0                      | 0.9                      | 0.8                      | µA/MHz |
| AHB1 (up to 216 MHz) | BKPSRAM                                   | 0.8                      | 0.7                      | 0.6                      | µA/MHz |
| AHB1 (up to 216 MHz) | DMA1                                      | 2.7 x N + 5.1            | 2.6 x N + 4.7            | 2.2 x N + 4              | µA/MHz |
| AHB1 (up to 216 MHz) | DMA2                                      | 2.2 x N + 4.9            | 2.6 x N + 4.4            | 2.2 x N + 4.1            | µA/MHz |
| AHB1 (up to 216 MHz) | DMA2D                                     | 87.1                     | 82.5                     | 69.6                     | µA/MHz |
| AHB1 (up to 216 MHz) | ETH_MAC ETH_MAC_TX ETH_MAC_RX ETH_MAC_PTP | 42.1                     | 39.7                     | 34.1                     | µA/MHz |
| AHB1 (up to 216 MHz) | OTG_HS                                    | 57.5                     | 54.4                     | 47.6                     | µA/MHz |
| AHB1 (up to 216 MHz) | OTG_HS+ULPI                               | 57.5                     | 54.4                     | 47.6                     | µA/MHz |
| AHB2 (up to 216 MHz) | DCMI                                      | 5.1                      | 4.7                      | 4.0                      | µA/MHz |
| AHB2 (up to 216 MHz) | RNG                                       | 2.8                      | 2.4                      | 2.3                      | µA/MHz |
|                      | USB_OTG_FS                                | 31.8                     | 29.9                     | 25.8                     | µA/MHz |
| AHB3 (up to          | FMC                                       | 18.9                     | 17.7                     | 15.2                     | µA/MHz |
| 216 MHz)             | QSPI                                      | 23.2                     | 21.8                     | 18.5                     | µA/MHz |
| Bus matrix (2)       | Bus matrix (2)                            | 21.06                    | 20.3                     | 17.2                     | µA/MHz |

![Image](DS_stm32f745ie_artifacts/image_000154_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000155_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 36. Peripheral current consumption (continued)

| Peripheral     |   IDD(Typ) (1) - Scale 1 |   IDD(Typ) (1) - Scale 2 |   IDD(Typ) (1) - Scale 3 | Unit   |
|----------------|--------------------------|--------------------------|--------------------------|--------|
| TIM2           |                     19.8 |                     18.7 |                     16.1 | µA/MHz |
| TIM3           |                     16.6 |                     15.1 |                     13.6 |        |
| TIM4           |                     16.2 |                     15.1 |                     13.3 |        |
| TIM5           |                       19 |                     17.8 |                     15.8 |        |
| TIM6           |                        3 |                      2.7 |                      2.5 |        |
| TIM7           |                        3 |                      2.7 |                      2.5 |        |
| TIM12          |                     12.4 |                     11.3 |                     10.3 |        |
| TIM13          |                        6 |                      5.3 |                        5 |        |
| TIM14          |                        6 |                      5.3 |                        5 |        |
| LPTIM1         |                      9.4 |                      8.7 |                      8.1 |        |
| WWDG           |                      1.8 |                      1.6 |                      1.4 |        |
| SPI2/I2S2 (3)  |                        3 |                      2.9 |                      2.8 |        |
| SPI3/I2S3 (3)  |                      3.2 |                      2.9 |                      2.8 |        |
| APB1 SPDIFRX   |                      2.2 |                        2 |                      1.7 |        |
| (up to USART2  |                     12.8 |                       12 |                     10.8 |        |
| 54 MHz) USART3 |                     15.6 |                     14.2 |                     13.1 |        |
| UART4          |                     11.8 |                     10.7 |                      9.7 |        |
| UART5          |                     11.2 |                       10 |                      9.2 |        |
| I2C1           |                      9.8 |                      8.7 |                      7.8 |        |
| I2C2           |                      8.6 |                      7.8 |                      7.2 |        |
| I2C3           |                      8.6 |                      7.8 |                      7.2 |        |
| I2C4           |                       12 |                     10.9 |                      9.7 |        |
| CAN1           |                      6.8 |                        6 |                      5.6 |        |
| CAN2           |                      6.8 |                        6 |                      5.8 |        |
| CEC            |                        1 |                      0.7 |                      0.8 |        |
| PWR            |                      1.2 |                      0.9 |                      0.8 |        |
| DAC (4)        |                        3 |                      2.7 |                      2.5 |        |
| UART7          |                     12.4 |                     11.6 |                       10 |        |
| UART8          |                     10.4 |                      9.3 |                      8.6 |        |

220

Table 36. Peripheral current consumption (continued)

| Peripheral         |   IDD(Typ) (1) - Scale 1 |   IDD(Typ) (1) - Scale 2 |   IDD(Typ) (1) - Scale 3 | Unit   |
|--------------------|--------------------------|--------------------------|--------------------------|--------|
| TIM1               |                     25.2 |                     23.9 |                     20.4 | µA/MHz |
| TIM8               |                     25.3 |                       24 |                     20.4 | µA/MHz |
| USART1             |                     10.3 |                      9.8 |                      8.2 | µA/MHz |
| USART6             |                     10.1 |                      9.7 |                      8.1 | µA/MHz |
| ADC1 (5)           |                      4.5 |                      4.4 |                      3.5 | µA/MHz |
| ADC2 (5)           |                      4.5 |                      4.4 |                      3.5 | µA/MHz |
| ADC3 (5)           |                      4.5 |                      4.4 |                      3.3 | µA/MHz |
| SDMMC1             |                      8.5 |                      7.9 |                      6.7 | µA/MHz |
| APB2 SPI1/I2S1 (3) |                      3.1 |                        3 |                      2.5 | µA/MHz |
| (up to SPI4        |                      3.1 |                        3 |                      2.5 | µA/MHz |
| 108 MHz) SYSCFG    |                      1.5 |                      1.4 |                        1 | µA/MHz |
| TIM9               |                      8.8 |                      8.4 |                      6.9 | µA/MHz |
| TIM10              |                      5.6 |                      5.2 |                      4.3 | µA/MHz |
| TIM11              |                      5.4 |                      5.2 |                      4.3 | µA/MHz |
| SPI5               |                        3 |                      2.8 |                      2.2 | µA/MHz |
| SPI6               |                        3 |                      2.8 |                      2.2 | µA/MHz |
| SAI1               |                      3.4 |                      3.3 |                      2.6 | µA/MHz |
| SAI2               |                      3.3 |                      3.2 |                      2.5 | µA/MHz |
| LTDC               |                     56.7 |                     53.8 |                     45.7 | µA/MHz |

1. When the I/O compensation cell is ON, IDD typical value increases by 0.22 mA.
2. The BusMatrix is automatically active when at least one master is ON.
3. To enable an I2S peripheral, first set the I2SMOD bit and then the I2SE bit in the SPI\_I2SCFGR register.
4. When the DAC is ON and EN1/2 bits are set in DAC\_CR register, add an additional power consumption of 0.75 mA per DAC channel for the analog part.
5. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f745ie_artifacts/image_000156_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 6.3.8 Wake-up time from low-power modes

The wake-up times given in Table 37 are measured starting from the wake-up event trigger up to the first instruction executed by the CPU:

- For Stop or Sleep modes: the wake-up event is WFE.
- WKUP (PA0) pin is used to wake-up from Standby, Stop and Sleep modes.

All timings are derived from tests performed under ambient temperature and VDD=3.3 V.

Table 37. Low-power mode wake-up timings

| Symbol       | Parameter                                                       | Conditions                                                                      |   Typ (1) |   Max (1) | Unit             |
|--------------|-----------------------------------------------------------------|---------------------------------------------------------------------------------|-----------|-----------|------------------|
| tWUSLEEP (2) | Wake up from Sleep                                              | -                                                                               |        13 |        13 | CPU clock cycles |
| tWUSTOP (2)  | Wake up from Stop mode with MR/LP regulator in normal mode      | Main regulator is ON                                                            |        14 |      14.9 | µs               |
| tWUSTOP (2)  | Wake up from Stop mode with MR/LP regulator in normal mode      | Main regulator is ON and flash memory in Deep power down mode                   |     104.1 |     107.6 | µs               |
| tWUSTOP (2)  | Wake up from Stop mode with MR/LP regulator in normal mode      | Low power regulator is ON                                                       |      21.4 |      24.2 | µs               |
| tWUSTOP (2)  | Wake up from Stop mode with MR/LP regulator in normal mode      | Low power regulator is ON and flash memory in Deep power down mode              |     111.5 |     116.5 | µs               |
| tWUSTOP (2)  | Wake up from Stop mode with MR/LP regulator in Under-drive mode | Main regulator in under-drive mode (flash memory in Deep power-down mode)       |     107.4 |     113.2 | µs               |
| tWUSTOP (2)  | Wake up from Stop mode with MR/LP regulator in Under-drive mode | Low power regulator in under-drive mode (flash memory in Deep power-down mode ) |     112.7 |       120 | µs               |
| tWUSTDBY (2) | Wake up from Standby mode                                       | Exit Standby mode on rising edge                                                |       308 |       313 | µs               |
| tWUSTDBY (2) | Wake up from Standby mode                                       | Exit Standby mode on falling edge                                               |       307 |       313 | µs               |

1. Guaranteed by characterization results.

2. The wake-up times are measured from the wake-up event to the point in which the application code reads the first

![Image](DS_stm32f745ie_artifacts/image_000157_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

220

## 6.3.9 External clock source characteristics

## High-speed external user clock generated from an external source

In bypass mode the HSE oscillator is switched off and the input pin is a standard I/O. The external clock signal has to respect the Table 57: I/O static characteristics. However, the recommended clock input waveform is shown in Figure 30.

The characteristics given in Table 38 result from tests performed using an high-speed external clock source, and under ambient temperature and supply voltage conditions summarized in Table 18.

Table 38. High-speed external user clock characteristics

| Symbol          | Parameter                                | Conditions      | Min    | Typ   | Max    | Unit   |
|-----------------|------------------------------------------|-----------------|--------|-------|--------|--------|
| fHSE_ext        | External user clock source frequency (1) | -               | 1      | -     | 50     | MHz    |
| VHSEH           | OSC_IN input pin high level voltage      | -               | 0.7VDD | -     | VDD    | V      |
| VHSEL           | OSC_IN input pin low level voltage       | -               | VSS    | -     | 0.3VDD | V      |
| tw(HSE) tw(HSE) | OSC_IN high or low time (1)              | -               | 5      | -     | -      | ns     |
| tr(HSE) tf(HSE) | OSC_IN rise or fall time (1)             | -               | -      | -     | 10     | ns     |
| Cin(HSE)        | OSC_IN input capacitance (1)             | -               | -      | 5     | -      | pF     |
| DuCy(HSE)       | Duty cycle                               | -               | 45     | -     | 55     | %      |
| IL              | OSC_IN Input leakage current             | VSS ≤ VIN ≤ VDD | -      | -     | ±1     | µA     |

1. Guaranteed by design.

## Low-speed external user clock generated from an external source

In bypass mode the LSE oscillator is switched off and the input pin is a standard I/O. The external clock signal has to respect the Table 57: I/O static characteristics. However, the recommended clock input waveform is shown in Figure 31.

The characteristics given in Table 39 result from tests performed using an low-speed external clock source, and under ambient temperature and supply voltage conditions summarized in Table 18.

![Image](DS_stm32f745ie_artifacts/image_000158_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

Table 39. Low-speed external user clock characteristics

| Symbol          | Parameter                                | Conditions      | Min    | Typ    | Max    | Unit   |
|-----------------|------------------------------------------|-----------------|--------|--------|--------|--------|
| fLSE_ext        | User External clock source frequency (1) | -               | -      | 32.768 | 1000   | kHz    |
| VLSEH           | OSC32_IN input pin high level voltage    | -               | 0.7VDD | -      | VDD    | V      |
| VLSEL           | OSC32_IN input pin low level voltage     | -               | VSS    | -      | 0.3VDD | V      |
| tw(LSE) tf(LSE) | OSC32_IN high or low time (1)            | -               | 450    | -      | -      | ns     |
| tr(LSE) tf(LSE) | OSC32_IN rise or fall time (1)           | -               | -      | -      | 50     | ns     |
| Cin(LSE)        | OSC32_IN input capacitance (1)           | -               | -      | 5      | -      | pF     |
| DuCy(LSE)       | Duty cycle                               | -               | 30     | -      | 70     | %      |
| IL              | OSC32_IN Input leakage current           | VSS ≤ VIN ≤ VDD | -      | -      | ±1     | µA     |

1. Guaranteed by design.

Figure 30. High-speed external clock source AC timing diagram

![Image](DS_stm32f745ie_artifacts/image_000159_4287a2511a3eaf6a1f272edab21515a1bbc5b143017b02e642f01b20f50617c9.png)

![Image](DS_stm32f745ie_artifacts/image_000160_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

220

Figure 31. Low-speed external clock source AC timing diagram

![Image](DS_stm32f745ie_artifacts/image_000161_ee6f76b5f3fe06ed7fb7866f0da79e3ccf1c999fef42d5755ba8a61cd84a2e7b.png)

## High-speed external clock generated from a crystal/ceramic resonator

The high-speed external (HSE) clock can be supplied with a 4 to 26 MHz crystal/ceramic resonator oscillator. All the information given in this paragraph are based on characterization results obtained with typical external components specified in Table 40. In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins in order to minimize output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

Table 40. HSE 4-26 MHz oscillator characteristics (1)

| Symbol      | Parameter                   | Conditions                            | Min   | Typ   | Max   | Unit   |
|-------------|-----------------------------|---------------------------------------|-------|-------|-------|--------|
| fOSC_IN     | Oscillator frequency        | -                                     | 4     | -     | 26    | MHz    |
| RF          | Feedback resistor           | -                                     | -     | 200   | -     | kΩ     |
| IDD         | HSE current consumption     | VDD=3.3 V, ESR= 30 Ω, CL=5 pF@25 MHz  | -     | 450   | -     | µA     |
| IDD         | HSE current consumption     | VDD=3.3 V, ESR= 30 Ω, CL=10 pF@25 MHz | -     | 530   | -     | µA     |
| ACCHSE (2)  | HSE accuracy                | -                                     | - 500 | -     | 500   | ppm    |
| Gm_crit_max | Maximum critical crystal gm | Startup                               | -     | -     | 1     | mA/V   |
| tSU(HSE (3) | Startup time                | VDD is stabilized                     | -     | 2     | -     | ms     |

1. Guaranteed by design.

2. This parameter depends on the crystal used in the application. The minimum and maximum values must be respected to comply with USB standard specifications.

3. tSU(HSE) is the startup time measured from the moment it is enabled (by software) to a stabilized 8 MHz oscillation is reached. This value is based on characterization results. It is measured for a standard crystal resonator and it can vary significantly with the crystal manufacturer.

![Image](DS_stm32f745ie_artifacts/image_000162_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

For CL1 and CL2, it is recommended to use high-quality external ceramic capacitors designed for high-frequency applications, and selected to match the requirements of the crystal or resonator (see Figure 32). CL1 and CL2 are usually the same size. The crystal manufacturer typically specifies a load capacitance which is the series combination of CL1 and CL2. PCB and MCU pin capacitance must be included when sizing CL1 and CL2.

Note: For information on selecting the crystal, refer to the application note AN2867 "Guidelines for Oscillator Design on STM8AF/AL/S and STM32 MCUs/MPUs." available from the ST website www.st.com.

Figure 32. Typical application with an 8 MHz crystal

![Image](DS_stm32f745ie_artifacts/image_000163_7311656ee8646c06df54b797311ab444de0f0ffd91e933934ab65ed883715ddc.png)

1. REXT value depends on the crystal characteristics.

## Low-speed external clock generated from a crystal/ceramic resonator

The low-speed external (LSE) clock can be supplied with a 32.768 kHz crystal/ceramic resonator oscillator. All the information given in this paragraph are based on characterization results obtained with typical external components specified in Table 41. In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins in order to minimize output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

Table 41. LSE oscillator characteristics (fLSE = 32.768 kHz) (1)

| Symbol   | Parameter               | Conditions                                  | Min   |   Typ | Max   | Unit   |
|----------|-------------------------|---------------------------------------------|-------|-------|-------|--------|
| IDD      | LSE current consumption | LSEDRV[1:0]=00 Low drive capability         | -     |   250 | -     | nA     |
| IDD      | LSE current consumption | LSEDRV[1:0]=10 Medium low drive capability  | -     |   300 | -     | nA     |
| IDD      | LSE current consumption | LSEDRV[1:0]=01 Medium high drive capability | -     |   370 | -     | nA     |
| IDD      | LSE current consumption | LSEDRV[1:0]=11 High drive capability        | -     |   480 | -     | nA     |

![Image](DS_stm32f745ie_artifacts/image_000164_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

220

Table 41. LSE oscillator characteristics (fLSE = 32.768 kHz) (1) (continued)

| Symbol      | Parameter                   | Conditions                                  | Min   | Typ   | Max   | Unit   |
|-------------|-----------------------------|---------------------------------------------|-------|-------|-------|--------|
| Gm_crit_max | Maximum critical crystal gm | LSEDRV[1:0]=00 Low drive capability         | -     | -     | 0.48  | µA/V   |
| Gm_crit_max | Maximum critical crystal gm | LSEDRV[1:0]=10 Medium low drive capability  | -     | -     | 0.75  | µA/V   |
| Gm_crit_max | Maximum critical crystal gm | LSEDRV[1:0]=01 Medium high drive capability | -     | -     | 1.7   | µA/V   |
| Gm_crit_max | Maximum critical crystal gm | LSEDRV[1:0]=11 High drive capability        | -     | -     | 2.7   | µA/V   |
| tSU (2)     | start-up time               | VDD is stabilized                           | -     | 2     | -     | s      |

1. Guaranteed by design.

2. Guaranteed by characterization results. tSU is the start-up time measured from the moment it is enabled (by software) to a stabilized 32.768 kHz oscillation is reached. This value is measured for a standard crystal resonator and it can vary significantly with the crystal manufacturer.

Note: For information on selecting the crystal, refer to the application note AN2867 "Guidelines for Oscillator Design on STM8AF/AL/S and STM32 MCUs/MPUs." available from the ST website www.st.com.

Figure 33. Typical application with a 32.768 kHz crystal

![Image](DS_stm32f745ie_artifacts/image_000165_f7092da20e1662925ef2eb853ec559a08895d166bf2aa2d262cffd75816776c0.png)

![Image](DS_stm32f745ie_artifacts/image_000166_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

## 6.3.10 Internal clock source characteristics

The parameters given in Table 42 and Table 43 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 18.

## High-speed internal (HSI) RC oscillator

Table 42. HSI oscillator characteristics (1)

| Symbol       | Parameter                        | Conditions             | Min   | Typ   | Max   | Unit   |
|--------------|----------------------------------|------------------------|-------|-------|-------|--------|
| fHSI         | Frequency                        | -                      | -     | 16    | -     | MHz    |
| ACCHSI       | HSI user trimming step (2)       | -                      | -     | -     | 1     | %      |
| ACCHSI       | Accuracy of the HSI oscillator   | TA = -40 to 105 °C (3) | - 8   | -     | 4.5   | %      |
| ACCHSI       | Accuracy of the HSI oscillator   | TA = -10 to 85 °C (3)  | - 4   | -     | 4     | %      |
| ACCHSI       | Accuracy of the HSI oscillator   | TA = 25 °C (4)         | - 1   | -     | 1     | %      |
| tsu(HSI) (2) | HSI oscillator startup time      | -                      | -     | 2.2   | 4     | µs     |
| IDD(HSI) (2) | HSI oscillator power consumption | -                      | -     | 60    | 80    | µA     |

1. VDD = 3.3 V, PLL OFF, TA = -40 to 125 °C unless otherwise specified.
2. Guaranteed by design.
3. Guaranteed by characterization results.
4. Factory calibrated, parts not soldered.
1. Guaranteed by characterization results.

Figure 34. HSI deviation versus temperature

![Image](DS_stm32f745ie_artifacts/image_000167_b949a8ef021e31be94a573591d82a3bd3a4a9fd0e538ea5c47fdfe765c3f95b5.png)

![Image](DS_stm32f745ie_artifacts/image_000168_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

220

## Low-speed internal (LSI) RC oscillator

Table 43. LSI oscillator characteristics (1)

| Symbol       | Parameter                        | Min   |   Typ |   Max | Unit   |
|--------------|----------------------------------|-------|-------|-------|--------|
| fLSI (2)     | Frequency                        | 17    |    32 |    47 | kHz    |
| tsu(LSI) (3) | LSI oscillator startup time      | -     |    15 |    40 | µs     |
| IDD(LSI) (3) | LSI oscillator power consumption | -     |   0.4 |   0.6 | µA     |

1. VDD = 3 V, TA = -40 to 105 °C unless otherwise specified.
2. Guaranteed by characterization results.
3. Guaranteed by design.

Figure 35. LSI deviation versus temperature

![Image](DS_stm32f745ie_artifacts/image_000169_c29aec53c1609cd3123e1cd1b20bab7dbb9eb17da216ab8f24ff575fd4e08a60.png)

## 6.3.11 PLL characteristics

The parameters given in Table 44 and Table 45 are derived from tests performed under temperature and VDD supply voltage conditions summarized in Table 18.

Table 44. Main PLL characteristics

| Symbol     | Parameter                          | Conditions   | Min      | Typ   |   Max | Unit   |
|------------|------------------------------------|--------------|----------|-------|-------|--------|
| fPLL_IN    | PLL input clock (1)                | -            | 0.95 (2) | 1     |  2.10 | MHz    |
| fPLL_OUT   | PLL multiplier output clock        | -            | 24       | -     |   216 | MHz    |
| fPLL48_OUT | 48 MHz PLL multiplier output clock | -            | -        | 48    |    75 | MHz    |
| fVCO_OUT   | PLL VCO output                     | -            | 100      | -     |   432 | MHz    |

![Image](DS_stm32f745ie_artifacts/image_000170_951ea8550e6e925cbd254cc7f7f15c6d9e5433d63d17408e917ed2642a00f945.png)

Table 44. Main PLL characteristics (continued)

| Symbol        | Parameter                                 | Conditions                               |                                          | Min       | Typ   | Max       | Unit   |
|---------------|-------------------------------------------|------------------------------------------|------------------------------------------|-----------|-------|-----------|--------|
| tLOCK         | PLL lock time                             | VCO freq = 100 MHz                       | VCO freq = 100 MHz                       | 75        | -     | 200       | µs     |
| tLOCK         | PLL lock time                             | VCO freq = 432 MHz                       | VCO freq = 432 MHz                       | 100       | -     | 300       | µs     |
| Jitter (3)    | Cycle-to-cycle jitter                     | System clock 216 MHz                     | RMS                                      | -         | 25    | -         | ps     |
| Jitter (3)    | Cycle-to-cycle jitter                     | System clock 216 MHz                     | peak to peak                             | -         | ±150  | -         | ps     |
| Jitter (3)    | Period Jitter                             | System clock 216 MHz                     | RMS                                      | -         | 15    | -         | ps     |
| Jitter (3)    | Period Jitter                             | System clock 216 MHz                     | peak to peak                             | -         | ±200  | -         | ps     |
| Jitter (3)    | Main clock output (MCO) for RMII Ethernet | Cycle to cycle at 50 MHz on 1000 samples | Cycle to cycle at 50 MHz on 1000 samples | -         | 32    | -         | ps     |
| Jitter (3)    | Main clock output (MCO) for MII Ethernet  | Cycle to cycle at 25 MHz on 1000 samples | Cycle to cycle at 25 MHz on 1000 samples | -         | 40    | -         | ps     |
| Jitter (3)    | Bit Time CAN jitter                       | Cycle to cycle at 1 MHz on 1000 samples  | Cycle to cycle at 1 MHz on 1000 samples  | -         | 330   | -         | ps     |
| IDD(PLL) (4)  | PLL power consumption on VDD              | VCO freq = 100 MHz VCO freq = 432 MHz    | VCO freq = 100 MHz VCO freq = 432 MHz    | 0.15 0.45 | -     | 0.40 0.75 | mA     |
| IDDA(PLL) (4) | PLL power consumption on VDDA             | VCO freq = 100 MHz VCO freq = 432 MHz    | VCO freq = 100 MHz VCO freq = 432 MHz    | 0.30 0.55 | -     | 0.40 0.85 | mA     |

1. Take care of using the appropriate division factor M to obtain the specified PLL input clock values. The M factor is shared between PLL and PLLI2S.

2. Guaranteed by design.

3. The use of 2 PLLs in parallel could degraded the Jitter up to +30%.
4. Guaranteed by characterization results.

Table 45. PLLI2S characteristics

| Symbol       | Parameter                                  | Conditions         | Min      | Typ   |   Max | Unit   |
|--------------|--------------------------------------------|--------------------|----------|-------|-------|--------|
| fPLLI2S_IN   | PLLI2S input clock (1)                     | -                  | 0.95 (2) | 1     |  2.10 | MHz    |
| fPLLI2SP_OUT | PLLI2S multiplier output clock for SPDIFRX | -                  | -        | -     |   216 | MHz    |
| fPLLI2SQ_OUT | PLLI2S multiplier output clock for SAI     | -                  | -        | -     |   216 | MHz    |
| fPLLI2SR_OUT | PLLI2S multiplier output clock for I2S     | -                  | -        | -     |   216 | MHz    |
| fVCO_OUT     | PLLI2S VCO output                          | -                  | 100      | -     |   432 | MHz    |
| tLOCK        | PLLI2S lock time                           | VCO freq = 100 MHz | 75       | -     |   200 | µs     |
| tLOCK        | PLLI2S lock time                           | VCO freq = 432 MHz | 100      | -     |   300 | µs     |

![Image](DS_stm32f745ie_artifacts/image_000171_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

Table 45. PLLI2S characteristics (continued)

| Symbol           | Parameter                        | Conditions                                                     | Conditions                                                     | Min       | Typ     | Max       | Unit   |
|------------------|----------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|-----------|---------|-----------|--------|
| Jitter (3)       | Master I2S clock jitter          | Cycle to cycle at 12.288 MHz on 48KHz period, N=432, R=5       | RMS peak to peak                                               | - -       | 90 ±280 | - -       | ps     |
| Jitter (3)       |                                  | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | -         | 90      | -         | ps     |
| Jitter (3)       | WS I2S clock jitter              | Cycle to cycle at 48 KHz on 1000 samples                       | Cycle to cycle at 48 KHz on 1000 samples                       | -         | 400     | -         | ps     |
| IDD(PLLI2S) (4)  | PLLI2S power consumption on VDD  | VCO freq = 100 MHz VCO freq = 432 MHz                          | VCO freq = 100 MHz VCO freq = 432 MHz                          | 0.15 0.45 | -       | 0.40 0.75 | mA     |
| IDDA(PLLI2S) (4) | PLLI2S power consumption on VDDA | VCO freq = 100 MHz VCO freq = 432 MHz                          | VCO freq = 100 MHz VCO freq = 432 MHz                          | 0.30 0.55 | -       | 0.40 0.85 | mA     |

1. Take care of using the appropriate division factor M to have the specified PLL input clock values.
2. Guaranteed by design.
3. Value given with main PLL running.
4. Guaranteed by characterization results.

Table 46. PLLISAI characteristics

| Symbol       | Parameter                                  | Conditions         | Min      | Typ   |   Max | Unit   |
|--------------|--------------------------------------------|--------------------|----------|-------|-------|--------|
| fPLLSAI_IN   | PLLSAI input clock (1)                     | -                  | 0.95 (2) | 1     |  2.10 | MHz    |
| fPLLSAIP_OUT | PLLSAI multiplier output clock for 48 MHz  | -                  | -        | 48    |    75 | MHz    |
| fPLLSAIQ_OUT | PLLSAI multiplier output clock for SAI     | -                  | -        | -     |   216 | MHz    |
| fPLLSAIR_OUT | PLLSAI multiplier output clock for LCD-TFT | -                  | -        | -     |   216 | MHz    |
| fVCO_OUT     | PLLSAI VCO output                          | -                  | 100      | -     |   432 | MHz    |
| tLOCK        | PLLSAI lock time                           | VCO freq = 100 MHz | 75       | -     |   200 | µs     |
| tLOCK        | PLLSAI lock time                           | VCO freq = 432 MHz | 100      | -     |   300 | µs     |

![Image](DS_stm32f745ie_artifacts/image_000172_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 46. PLLISAI characteristics (continued)

| Symbol           | Parameter                        | Conditions                                                     | Conditions                                                     | Min       | Typ     | Max       | Unit   |
|------------------|----------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|-----------|---------|-----------|--------|
| Jitter (3)       | Master SAI clock jitter          | Cycle to cycle at 12.288 MHz on 48KHz period, N=432, R=5       | RMS peak to peak                                               | - -       | 90 ±280 | - -       | ps     |
| Jitter (3)       |                                  | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | -         | 90      | -         | ps     |
| Jitter (3)       | FS clock jitter                  | Cycle to cycle at 48 KHz on 1000 samples                       | Cycle to cycle at 48 KHz on 1000 samples                       | -         | 400     | -         | ps     |
| IDD(PLLSAI) (4)  | PLLSAI power consumption on VDD  | VCO freq = 100 MHz VCO freq = 432 MHz                          | VCO freq = 100 MHz VCO freq = 432 MHz                          | 0.15 0.45 | -       | 0.40 0.75 | mA     |
| IDDA(PLLSAI) (4) | PLLSAI power consumption on VDDA | VCO freq = 100 MHz VCO freq = 432 MHz                          | VCO freq = 100 MHz VCO freq = 432 MHz                          | 0.30 0.55 | -       | 0.40 0.85 | mA     |

1. Take care of using the appropriate division factor M to have the specified PLL input clock values.

2. Guaranteed by design.
3. Value given with main PLL running.
4. Guaranteed by characterization results.

## 6.3.12 PLL spread spectrum clock generation (SSCG) characteristics

The spread spectrum clock generation (SSCG) feature allows to reduce electromagnetic interferences (see Table 53: EMI characteristics). It is available only on the main PLL.

Table 47. SSCG parameters constraint

| Symbol            | Parameter             | Min   | Typ   | Max (1)   | Unit   |
|-------------------|-----------------------|-------|-------|-----------|--------|
| fMod              | Modulation frequency  | -     | -     | 10        | KHz    |
| md                | Peak modulation depth | 0.25  | -     | 2         | %      |
| MODEPER * INCSTEP | -                     | -     | -     | 2 15 - 1  | -      |

1. Guaranteed by design.

## Equation 1

The frequency modulation period (MODEPER) is given by the equation below:

<!-- formula-not-decoded -->

fPLL\_IN and fMod must be expressed in Hz.

As an example:

If fPLL\_IN = 1 MHz, and fMOD = 1 kHz, the modulation depth (MODEPER) is given by equation 1:

<!-- formula-not-decoded -->

![Image](DS_stm32f745ie_artifacts/image_000173_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

220

Equation 2

Equation 2 allows to calculate the increment step (INCSTEP):

<!-- formula-not-decoded -->

fVCO\_OUT must be expressed in MHz.

With a modulation depth (md) = ±2 % (4 % peak to peak), and PLLN = 240 (in MHz):

<!-- formula-not-decoded -->

An amplitude quantization error may be generated because the linear modulation profile is obtained by taking the quantized values (rounded to the nearest integer) of MODPER and INCSTEP. As a result, the achieved modulation depth is quantized. The percentage quantized modulation depth is given by the following formula:

<!-- formula-not-decoded -->

As a result:

<!-- formula-not-decoded -->

Figure 36 and Figure 37 show the main PLL output clock waveforms in center spread and down spread modes, where:

F0 is fPLL\_OUT nominal.

Tmode is the modulation period.

md is the modulation depth.

Figure 36. PLL output clock waveforms in center spread mode

![Image](DS_stm32f745ie_artifacts/image_000174_40a0081bc79f03b785835507a8c81b5c3e5e477e4972ee65fb7a46477eac8b13.png)

![Image](DS_stm32f745ie_artifacts/image_000175_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

Figure 37. PLL output clock waveforms in down spread mode

![Image](DS_stm32f745ie_artifacts/image_000176_ae79dca1da0848969edc3c118f44e3097b46f727225e10083e936959cd5fada0.png)

## 6.3.13 Memory characteristics

## Flash memory

The characteristics are given at TA = -40 to 105 °C unless otherwise specified.

The devices are shipped to customers with the flash memory erased.

Table 48. Flash memory characteristics

| Symbol   | Parameter      | Conditions                             | Min   |   Typ | Max   | Unit   |
|----------|----------------|----------------------------------------|-------|-------|-------|--------|
| IDD      | Supply current | Write / Erase 8-bit mode, VDD = 1.7 V  | -     |    14 | -     | mA     |
| IDD      | Supply current | Write / Erase 16-bit mode, VDD = 2.1 V | -     |    17 | -     | mA     |
| IDD      | Supply current | Write / Erase 32-bit mode, VDD = 3.3 V | -     |    24 | -     | mA     |

Table 49. Flash memory programming

| Symbol      | Parameter                  | Conditions                                    | Min (1)   |   Typ | Max (1)   | Unit   |
|-------------|----------------------------|-----------------------------------------------|-----------|-------|-----------|--------|
| tprog       | Word programming time      | Program/erase parallelism (PSIZE) = x 8/16/32 | -         |    16 | 100 (2)   | µs     |
| tERASE32KB  | Sector (32 KB) erase time  | Program/erase parallelism (PSIZE) = x 8       | -         |   400 | 800       | ms     |
| tERASE32KB  | Sector (32 KB) erase time  | Program/erase parallelism (PSIZE) = x 16      | -         |   250 | 600       | ms     |
| tERASE32KB  | Sector (32 KB) erase time  | Program/erase parallelism (PSIZE) = x 32      | -         |   200 | 500       | ms     |
| tERASE128KB | Sector (128 KB) erase time | Program/erase parallelism (PSIZE) = x 8       | -         |  1100 | 2400      | ms     |
| tERASE128KB | Sector (128 KB) erase time | Program/erase parallelism (PSIZE) = x 16      | -         |   800 | 1400      | ms     |
| tERASE128KB | Sector (128 KB) erase time | Program/erase parallelism (PSIZE) = x 32      | -         |   500 | 1100      | ms     |

![Image](DS_stm32f745ie_artifacts/image_000177_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

220

Table 49. Flash memory programming (continued)

| Symbol             | Parameter           | Conditions                               | Min (1)   | Typ   |   Max (1) | Unit   |
|--------------------|---------------------|------------------------------------------|-----------|-------|-----------|--------|
| tERASE256KB Sector | (256 KB) erase time | Program/erase parallelism (PSIZE) = x 8  | -         | 2.1   |         4 | s      |
| tERASE256KB Sector | (256 KB) erase time | Program/erase parallelism (PSIZE) = x 16 | -         | 1.5   |       2.6 | s      |
| tERASE256KB Sector | (256 KB) erase time | Program/erase parallelism (PSIZE) = x 32 | -         | 1     |         2 | s      |
| tME                | erase time          | Program/erase parallelism (PSIZE) = x 8  | -         | 8     |        16 | s      |
| Mass               | erase time          | Program/erase parallelism (PSIZE) = x 16 | -         | 5.6   |      11.2 | s      |
| tME                | erase time          | Program/erase parallelism (PSIZE) = x 32 | -         | 4     |         8 | s      |
| Vprog              | Programming voltage | 32-bit program operation                 | 2.7       | -     |       3.6 | V      |
| Vprog              | Programming voltage | 16-bit program operation                 | 2.1       | -     |       3.6 | V      |
| Vprog              | Programming voltage | 8-bit program operation                  | 1.7       | -     |       3.6 | V      |

1. Guaranteed by characterization results.

2. The maximum programming time is measured after 100K erase operations.

Table 50. Flash memory programming with VPP

| Symbol      | Parameter                                   | Conditions                               | Min (1)   | Typ   | Max (1)   | Unit   |
|-------------|---------------------------------------------|------------------------------------------|-----------|-------|-----------|--------|
| tprog       | Double word programming                     | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 16    | 100 (2)   | µs     |
| tERASE32KB  | Sector (32 KB) erase time                   | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 180   | -         | ms     |
| tERASE128KB | Sector (128 KB) erase time                  | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 450   | -         | ms     |
| tERASE256KB | Sector (256 KB) erase time                  | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 900   | -         | ms     |
| tME         | Mass erase time                             | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 6.9   | -         | s      |
| Vprog       | Programming voltage                         | -                                        | 2.7       | -     | 3.6       | V      |
| VPP         | VPP voltage range                           | -                                        | 7         | -     | 9         | V      |
| IPP         | Minimum current sunk on the VPP pin         | -                                        | 10        | -     | -         | mA     |
| tVPP (3)    | Cumulative time during which VPP is applied | -                                        | -         | -     | 1         | hour   |

1. Guaranteed by design.

2. The maximum programming time is measured after 100K erase operations.

3. VPP should only be connected during programming/erasing.

![Image](DS_stm32f745ie_artifacts/image_000178_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 51. Flash memory endurance and data retention

| Symbol   | Parameter      | Conditions                                                                     |   Value Min (1) | Unit    |
|----------|----------------|--------------------------------------------------------------------------------|-----------------|---------|
| NEND     | Endurance      | TA = -40 to +85 °C (6 suffix versions) TA = -40 to +105 °C (7 suffix versions) |              10 | kcycles |
| tRET     | Data retention | 1 kcycle (2) at TA = 85 °C                                                     |              30 | Years   |
| tRET     | Data retention | 1 kcycle (2) at TA = 105 °C                                                    |              10 | Years   |
| tRET     | Data retention | 10 kcycles (2) at TA = 55 °C                                                   |              20 | Years   |

1. Guaranteed by characterization results.

2. Cycling performed over the whole temperature range.

## 6.3.14 EMC characteristics

Susceptibility tests are performed on a sample basis during device characterization.

## Functional EMS (electromagnetic susceptibility)

While a simple application is executed on the device (toggling 2 LEDs through I/O ports). the device is stressed by two electromagnetic events until a failure occurs. The failure is indicated by the LEDs:

- Electrostatic discharge (ESD) (positive and negative) is applied to all device pins until a functional disturbance occurs. This test is compliant with the IEC 61000-4-2 standard.
- FTB: A burst of fast transient voltage (positive and negative) is applied to VDD and VSS through a 100 pF capacitor, until a functional disturbance occurs. This test is compliant with the IEC 61000-4-4 standard.

A device reset allows normal operations to be resumed.

The test results are given in Table 52. They are based on the EMS levels and classes defined in application note AN1709.

Table 52. EMS characteristics

| Symbol   | Parameter                                                                                                               | Conditions                                                                    | Level/ Class   |
|----------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|----------------|
| VFESD    | Voltage limits to be applied on any I/O pin to induce a functional disturbance                                          | VDD = 3.3 V, TA = +25 °C, fHCLK = 216 MHz, conforms to IEC 61000- 4-2         | 2B             |
| VEFTB    | Fast transient voltage burst limits to be applied through 100 pF on VDD and VSS pins to induce a functional disturbance | VDD = 3.3 V, TFBGA216, TA =+25 °C, fHCLK = 216 MHz, conforms to IEC 61000-4-2 | 4A             |

As a consequence, it is recommended to add a serial resistor (1 kΏ) located as close as possible to the MCU to the pins exposed to noise (connected to tracks longer than 50 mm on PCB).

![Image](DS_stm32f745ie_artifacts/image_000179_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

## Designing hardened software to avoid noise problems

EMC characterization and optimization are performed at component level with a typical application environment and simplified MCU software. It should be noted that good EMC performance is highly dependent on the user application and the software in particular.

Therefore it is recommended that the user applies EMC software optimization and prequalification tests in relation with the EMC level requested for his application.

Software recommendations

The software flowchart must include the management of runaway conditions such as:

- Corrupted program counter
- Unexpected reset
- Critical Data corruption (control registers...)

Prequalification trials

Most of the common failures (unexpected reset and program counter corruption) can be reproduced by manually forcing a low state on the NRST pin or the Oscillator pins for 1 second.

To complete these trials, ESD stress can be applied directly on the device, over the range of specification values. When unexpected behavior is detected, the software can be hardened to prevent unrecoverable errors occurring (see application note AN1015).

## Electromagnetic Interference (EMI)

The electromagnetic field emitted by the device are monitored while a simple application, executing EEMBC code, is running. This emission test is compliant with SAE IEC61967-2 standard which specifies the test board and the pin loading.

Table 53. EMI characteristics

| Symbol   | Parameter   | Conditions                                                         | Monitored frequency band   |   Max vs. [fHSE/fCPU] 25/200 MHz | Unit   |
|----------|-------------|--------------------------------------------------------------------|----------------------------|----------------------------------|--------|
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 °C, LQFP64 package compliant with IEC 61967-2 | 0.1 MHz to 30 MHz          |                                7 | dBµV   |
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 °C, LQFP64 package compliant with IEC 61967-2 | 30 MHz to 130 MHz          |                               -1 | dBµV   |
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 °C, LQFP64 package compliant with IEC 61967-2 | 130 MHz to 1 GHz           |                                8 | dBµV   |
| SEMI     | Peak (1)    | VDD = 3.6 V, TA = 25 °C, LQFP64 package compliant with IEC 61967-2 | 1 GHz to 2 GHz             |                                7 | dBµV   |
| SEMI     | Level (2)   | VDD = 3.6 V, TA = 25 °C, LQFP64 package compliant with IEC 61967-2 | 0.1 MHz to 2 GHz           |                              2.5 | -      |

1. Refer to AN1709 "EMI radiated test" chapter.

2. Refer to AN1709 "EMI level classification" chapter

## 6.3.15 Absolute maximum ratings (electrical sensitivity)

Based on three different tests (ESD, LU) using specific measurement methods, the device is stressed in order to determine its performance in terms of electrical sensitivity.

![Image](DS_stm32f745ie_artifacts/image_000180_8051785a7ef840635e43593e9d8f182093a369fe87223e91ad88e33b44c36900.png)

## Electrostatic discharge (ESD)

Electrostatic discharges (a positive then a negative pulse separated by 1 second) are applied to the pins of each sample according to each pin combination. The sample size depends on the number of supply pins in the device (3 parts × (n+1) supply pins). This test conforms to the ANSI/ESDA/JEDEC JS-001-2012 and ANSI/ESD S5.3.1-2009 standards.

Table 54. ESD absolute maximum ratings

| Symbol    | Ratings                                               | Conditions                                                                                                                             | Class   |   Maximum value (1) | Unit   |
|-----------|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|---------|---------------------|--------|
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = +25 °C conforming to ANSI/ESDA/JEDEC JS-001-2012                                                                                  | 2       |                2000 |        |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = +25 °C conforming to ANSI/ESD S5.3.1-2009, LQFP100, LQFP144, LQFP176, LQFP208, WLCSP143, UFBGA176, TFBGA100 and TFBGA216 packages | C3      |                 250 | V      |

1. Guaranteed by characterization results.

## Static latchup

Two complementary static tests are required on six parts to assess the latchup performance:

- A supply overvoltage is applied to each power supply pin
- A current injection is applied to each input, output and configurable I/O pin

These tests are compliant with EIA/JESD 78A IC latchup standard.

Table 55. Electrical sensitivities

| Symbol   | Parameter             | Conditions                         | Class      |
|----------|-----------------------|------------------------------------|------------|
| LU       | Static latch-up class | TA = +105 °C conforming to JESD78A | II level A |

## 6.3.16 I/O current injection characteristics

As a general rule, current injection to the I/O pins, due to external voltage below VSS or above VDD (for standard, 3 V-capable I/O pins) should be avoided during normal product operation. However, in order to give an indication of the robustness of the microcontroller in cases when abnormal injection accidentally happens, susceptibility tests are performed on a sample basis during device characterization.

## Functional susceptibilty to I/O current injection

While a simple application is executed on the device, the device is stressed by injecting current into the I/O pins programmed in floating input mode. While current is injected into the I/O pin, one at a time, the device is checked for functional failures.

The failure is indicated by an out of range parameter: ADC error above a certain limit (&gt;5 LSB TUE), out of conventional limits of induced leakage current on adjacent pins (out of - 5 µA/+0 µA range), or other functional failure (for example reset, oscillator frequency deviation).

![Image](DS_stm32f745ie_artifacts/image_000181_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

220

Negative induced leakage current is caused by negative injection and positive induced leakage current by positive injection.

The test results are given in Table 56.

Table 56. I/O current injection susceptibility (1)

| Symbol   | Description                          | Functional susceptibility - Negative injection   | Functional susceptibility - Positive injection   | Unit   |
|----------|--------------------------------------|--------------------------------------------------|--------------------------------------------------|--------|
| IINJ     | Injected current on BOOT pin         | - 0                                              | NA                                               | mA     |
| IINJ     | Injected current on NRST pin         | - 0                                              | NA                                               | mA     |
| IINJ     | Injected current on PA0, PC0 pins    | - 0                                              | NA                                               | mA     |
| IINJ     | Injected current on any other FT pin | - 5                                              | NA                                               | mA     |
| IINJ     | Injected current on any other pins   | - 5                                              | +5                                               | mA     |

1. NA = not applicable.

Note:

It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative currents.

## 6.3.17 I/O port characteristics

## General input/output characteristics

Unless otherwise specified, the parameters given in Table 57: I/O static characteristics are derived from tests performed under the conditions summarized in Table 18. All I/Os are CMOS and TTL compliant.

For information on GPIO configuration, refer to the application note AN4899 "STM32 GPIO configuration for hardware settings and low-power consumption" available from the ST website www.st.com.

Table 57. I/O static characteristics

| Symbol   | Parameter                                    | Conditions                                | Min   | Typ   | Max                           | Unit   |
|----------|----------------------------------------------|-------------------------------------------|-------|-------|-------------------------------|--------|
| VIL      | FT, TTa and NRST I/O input low level voltage | 1.7 V≤ VDD≤ 3.6 V                         | -     | -     | 0.35VDD - 0.04 (1) 0.3VDD (2) | V      |
| VIL      | BOOT I/O input low level voltage             | 1.75 V≤ VDD ≤ 3.6 V, - 40 °C≤ TA ≤ 105 °C | -     | -     | 0.1VDD+0.1 (1)                | V      |
| VIL      | BOOT I/O input low level voltage             | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 105 °C     | -     | -     | 0.1VDD+0.1 (1)                | V      |

![Image](DS_stm32f745ie_artifacts/image_000182_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Note:

Table 57. I/O static characteristics (continued)

| Symbol   | Parameter                                    | Parameter                                             | Conditions                                | Min             | Typ   | Max   | Unit   |
|----------|----------------------------------------------|-------------------------------------------------------|-------------------------------------------|-----------------|-------|-------|--------|
|          | FT, TTa and NRST I/O input level voltage (5) | FT, TTa and NRST I/O input level voltage (5)          | 1.7 V≤ VDD≤ 3.6 V                         | 0.45VDD+0.3 (1) | -     | -     | V      |
|          | high                                         | high                                                  | 1.7 V≤ VDD≤ 3.6 V                         | 0.7VDD (2)      | -     | -     | V      |
| VIH      | BOOT I/O input high level                    | BOOT I/O input high level                             | 1.75 V≤ VDD ≤ 3.6 V, - 40 °C≤ TA ≤ 105 °C | 0.17VDD+0.7 (1) | -     | -     | V      |
| VIH      | voltage                                      | voltage                                               | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 105 °C     | 0.17VDD+0.7 (1) | -     | -     | V      |
| VHYS     | FT, TTa and NRST I/O input hysteresis        | FT, TTa and NRST I/O input hysteresis                 | 1.7 V≤ VDD≤ 3.6 V                         | 10%VDD (3)      | -     | -     | V      |
| VHYS     |                                              |                                                       | 1.75 V≤ VDD ≤ 3.6 V, - 40 °C≤ TA ≤ 105 °C | 0.1             | -     | -     | V      |
| VHYS     | BOOT I/O input hysteresis                    | BOOT I/O input hysteresis                             | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 105 °C     | 0.1             | -     | -     | V      |
| Ilkg     | I/O input leakage current (4)                | I/O input leakage current (4)                         | VSS ≤ VIN ≤ VDD                           | -               | -     | ±1    | µA     |
| Ilkg     | I/O FT input leakage current (5)             | I/O FT input leakage current (5)                      | VIN = 5 V                                 | -               | -     | 3     | µA     |
| RPU      | Weak pull-up equivalent resistor (6)         | All pins except for PA10/PB12 (OTG_FS_ID ,OTG_HS_ID ) | VIN = VSS                                 | 30              | 40    | 50    | kΩ     |
| RPU      |                                              | PA10/PB12 (OTG_FS_ID ,OTG_HS_ID )                     | VIN = VSS                                 | 7               | 10    | 14    | kΩ     |
| RPD      | Weak pull- down equivalent resistor (7)      | All pins except for PA10/PB12 (OTG_FS_ID ,OTG_HS_ID ) | VIN = VDD                                 | 30              | 40    | 50    | kΩ     |
| RPD      |                                              | PA10/PB12 (OTG_FS_ID ,OTG_HS_ID )                     | VIN = VDD                                 | 7               | 10    | 14    | kΩ     |
| CIO (8)  | I/O pin capacitance                          | I/O pin capacitance                                   | -                                         | -               | 5     | -     | pF     |

1. Guaranteed by design.

2. Tested in production.

3. With a minimum of 200 mV.

4. Leakage could be higher than the maximum value, if negative current is injected on adjacent pins, Refer to Table 56: I/O current injection susceptibility

5. To sustain a voltage higher than VDD +0.3 V, the internal pull-up/pull-down resistors must be disabled. Leakage could be higher than the maximum value, if negative current is injected on adjacent pins.Refer to Table 56: I/O current injection susceptibility

6. Pull-up resistors are designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance is minimum (~10% order).

![Image](DS_stm32f745ie_artifacts/image_000183_ac8742e1e46585b625605c674fce1bbd8ff7da5ad834b0925d0e0c0f851729d3.png)

220

7. Pull-down resistors are designed with a true resistance in series with a switchable NMOS. This NMOS contribution to the series resistance is minimum (~10% order).
8. Hysteresis voltage between Schmitt trigger switching levels. Guaranteed by characterization results.

All I/Os are CMOS and TTL compliant (no software configuration required). Their characteristics cover more than the strict CMOS-technology or TTL parameters. The coverage of these requirements for FT I/Os is shown in Figure 38.

Figure 38. FT I/O input characteristics

![Image](DS_stm32f745ie_artifacts/image_000184_45e83ae83ca5b1ec2388d29724cf4098f06647187cc1183f337b03689527b942.png)

## Output driving current

The GPIOs (general purpose input/outputs) can sink or source up to ±8 mA, and sink or source up to ±20 mA (with a relaxed VOL/VOH) except PC13, PC14, PC15 and PI8 which can sink or source up to ±3mA. When using the PC13 to PC15 and PI8 GPIOs in output mode, the speed should not exceed 2 MHz with a maximum load of 30 pF.

In the user application, the number of I/O pins which can drive current must be limited to respect the absolute maximum rating specified in Section 6.2. In particular:

- The sum of the currents sourced by all the I/Os on VDD, plus the maximum Run consumption of the MCU sourced on VDD, cannot exceed the absolute maximum rating ΣIVDD (see Table 16).
- The sum of the currents sunk by all the I/Os on VSS plus the maximum Run consumption of the MCU sunk on VSS cannot exceed the absolute maximum rating ΣIVSS (see Table 16).

![Image](DS_stm32f745ie_artifacts/image_000185_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000186_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

## Output voltage levels

Unless otherwise specified, the parameters given in Table 58 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 18. All I/Os are CMOS and TTL compliant.

Table 58. Output voltage characteristics

| Symbol   | Parameter                                            | Conditions                                    | Min         | Max     | Unit   |
|----------|------------------------------------------------------|-----------------------------------------------|-------------|---------|--------|
| VOL (1)  | Output low level voltage for an I/O pin              | CMOS port (2) IIO = +8 mA 2.7 V ≤ VDD ≤ 3.6 V | -           | 0.4     | V      |
| VOH (3)  | Output high level voltage for an I/O pin except PC14 | CMOS port (2) IIO = -8 mA 2.7 V ≤ VDD ≤ 3.6 V | VDD - 0.4   | -       | V      |
| VOH (3)  | Output high level voltage for PC14                   | CMOS port (2) IIO = -2 mA 2.7 V ≤ VDD ≤ 3.6 V | VDD - 0.4   | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin              | TTL port (2) IIO =+8mA 2.7 V ≤ VDD ≤ 3.6 V    | -           | 0.4     | V      |
| VOH (3)  | Output high level voltage for an I/O pin except PC14 | TTL port (2) IIO =-8mA 2.7 V ≤ VDD ≤ 3.6 V    | 2.4         | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin              | IIO = +20 mA 2.7 V ≤ VDD ≤ 3.6 V              | -           | 1.3 (4) | V      |
| VOH (3)  | Output high level voltage for an I/O pin except PC14 | IIO = -20 mA 2.7 V ≤ VDD ≤ 3.6 V              | VDD-1.3 (4) | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin              | IIO = +6 mA 1.8 V ≤ VDD ≤ 3.6 V               | -           | 0.4 (4) | V      |
| VOH (3)  | Output high level voltage for an I/O pin except PC14 | IIO = -6 mA 1.8 V ≤ VDD ≤ 3.6 V               | VDD-0.4 (4) | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin              | IIO = +4 mA 1.7 V ≤ VDD ≤ 3.6V                | -           | 0.4 (5) | V      |
| VOH (3)  | Output high level voltage for an I/O pin except PC14 | IIO = -4 mA 1.7 V ≤ VDD ≤ 3.6V                | VDD-0.4 (5) | -       | V      |
| VOH (3)  | Output high level voltage for PC14                   | IIO = -1 mA 1.7 V ≤ VDD ≤ 3.6V                | VDD-0.4 (5) | -       | V      |

1. The IIO current sunk by the device must always respect the absolute maximum rating specified in Table 16. and the sum of IIO (I/O ports and control pins) must not exceed IVSS.

2. TTL and CMOS outputs are compatible with JEDEC standards JESD36 and JESD52.
3. The IIO current sourced by the device must always respect the absolute maximum rating specified in Table 16 and the sum of IIO (I/O ports and control pins) must not exceed IVDD.
4. Based on characterization data.
5. Guaranteed by design.

220

Input/output AC characteristics

The definition and values of input/output AC characteristics are given in Figure 39 and Table 59, respectively.

Unless otherwise specified, the parameters given in Table 59 are derived from tests performed under the ambient temperature and VDD supply voltage conditions summarized in Table 18.

Table 59. I/O AC characteristics (1)(2)

|   OSPEEDRy [1:0] bit value (1) | Symbol               | Parameter                                                                 | Conditions                       | Min   | Typ   | Max     | Unit   |
|--------------------------------|----------------------|---------------------------------------------------------------------------|----------------------------------|-------|-------|---------|--------|
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD ≥ 2.7 V          | -     | -     | 4       | MHz    |
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD ≥ 1.7 V          | -     | -     | 2       | MHz    |
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 2.7 V          | -     | -     | 8       | MHz    |
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.8 V          | -     | -     | 4       | MHz    |
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 3       | MHz    |
|                             00 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 50 pF, VDD = 1.7 V to 3.6 V | -     | -     | 100     | ns     |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD≥ 2.7 V           | -     | -     | 25      | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD≥ 1.8 V           | -     | -     | 12.5    | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD≥ 1.7 V           | -     | -     | 10      | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 2.7 V          | -     | -     | 50      | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD≥ 1.8 V           | -     | -     | 20      | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD≥ 1.7 V           | -     | -     | 12.5    | MHz    |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 50 pF, VDD ≥ 2.7 V          | -     | -     | 10      | ns     |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥ 2.7 V          | -     | -     | 6       | ns     |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 50 pF, VDD ≥ 1.7 V          | -     | -     | 20      | ns     |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 10      | ns     |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 40 pF, VDD ≥ 2.7 V          | -     | -     | 50 (4)  | MHz    |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 2.7 V          | -     | -     | 100 (4) | MHz    |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 40 pF, VDD ≥ 1.7 V          | -     | -     | 25      | MHz    |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.8 V          | -     | -     | 50      | MHz    |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 42.5    | MHz    |
|                                | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 40 pF, VDD ≥2.7 V           | -     | -     | 6       | ns     |
|                                | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥ 2.7 V          | -     | -     | 4       | ns     |
|                                | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 40 pF, VDD ≥ 1.7 V          | -     | -     | 10      | ns     |
|                                | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 6       | ns     |

![Image](DS_stm32f745ie_artifacts/image_000187_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 59. I/O AC characteristics (1)(2) (continued)

| OSPEEDRy [1:0] bit value (1)   | Symbol               | Parameter                                                                 | Conditions              | Min   | Typ   | Max     | Unit   |
|--------------------------------|----------------------|---------------------------------------------------------------------------|-------------------------|-------|-------|---------|--------|
| 11                             | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 30 pF, VDD ≥ 2.7 V | -     | -     | 100 (4) | MHz    |
| 11                             | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 30 pF, VDD ≥ 1.8 V | -     | -     | 50      | MHz    |
| 11                             | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 30 pF, VDD ≥ 1.7 V | -     | -     | 42.5    | MHz    |
| 11                             | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD≥ 2.7 V  | -     | -     | 180 (4) | MHz    |
| 11                             | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.8 V | -     | -     | 100     | MHz    |
| 11                             | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.7 V | -     | -     | 72.5    | MHz    |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 30 pF, VDD ≥ 2.7 V | -     | -     | 4       | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 30 pF, VDD ≥1.8 V  | -     | -     | 6       | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 30 pF, VDD ≥1.7 V  | -     | -     | 7       | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥ 2.7 V | -     | -     | 2.5     | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥1.8 V  | -     | -     | 3.5     | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥1.7 V  | -     | -     | 4       | ns     |
| -                              | tEXTIpw              | Pulse width of external signals detected by the EXTI controller           | -                       | 10    | -     | -       | ns     |

1. Guaranteed by design.

2. The I/O speed is configured using the OSPEEDRy[1:0] bits. Refer to the STM32F75xxx and STM32F74xxx reference manual for a description of the GPIOx\_SPEEDR GPIO port output speed register.
3. The maximum frequency is defined in Figure 39.
4. For maximum frequencies above 50 MHz and VDD &gt; 2.4 V, the compensation cell should be used.

Figure 39. I/O AC characteristics definition

![Image](DS_stm32f745ie_artifacts/image_000188_59141b63b8cb5b8195c1db628cff63339f363635b7ef9ef01f5f32ef8c3236b6.png)

![Image](DS_stm32f745ie_artifacts/image_000189_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

## 6.3.18 NRST pin characteristics

The NRST pin input driver uses CMOS technology. It is connected to a permanent pull-up resistor, RPU (see Table 57: I/O static characteristics).

Unless otherwise specified, the parameters given in Table 60 are derived from tests performed under the ambient temperature and VDD supply voltage conditions summarized in Table 18.

Table 60. NRST pin characteristics

| Symbol        | Parameter                            | Conditions            | Min   | Typ   | Max   | Unit   |
|---------------|--------------------------------------|-----------------------|-------|-------|-------|--------|
| RPU           | Weak pull-up equivalent resistor (1) | VIN = VSS             | 30    | 40    | 50    | kΩ     |
| VF(NRST) (2)  | NRST Input filtered pulse            | -                     | -     | -     | 100   | ns     |
| VNF(NRST) (2) | NRST Input not filtered pulse        | VDD > 2.7 V           | 300   | -     | -     | ns     |
| TNRST_OUT     | Generated reset pulse duration       | Internal Reset source | 20    | -     | -     | µs     |

1. The pull-up is designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance must be minimum (~10% order).

2. Guaranteed by design.
1. The reset network protects the device against parasitic resets.
2. The user must ensure that the level on the NRST pin can go below the VIL(NRST) max level specified in Table 57. Otherwise the reset is not taken into account by the device.

Figure 40. Recommended NRST pin protection

![Image](DS_stm32f745ie_artifacts/image_000190_6bbd555f11d4a3001d13088f513a406e2ba1ff590d3aa46dc98d9f4faf5d766b.png)

![Image](DS_stm32f745ie_artifacts/image_000191_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

## 6.3.19 TIM timer characteristics

The parameters given in Table 61 are guaranteed by design.

Refer to Section 6.3.17: I/O port characteristics for details on the input/output alternate function characteristics (output compare, input capture, external clock, PWM output).

Table 61. TIMx characteristics (1)(2)

| Symbol     | Parameter                                    | Conditions (3)                                     | Min   | Max           | Unit     |
|------------|----------------------------------------------|----------------------------------------------------|-------|---------------|----------|
| tres(TIM)  | Timer resolution time                        | AHB/APBx prescaler=1 or 2 or 4, fTIMxCLK = 216 MHz | 1     | -             | tTIMxCLK |
| tres(TIM)  | Timer resolution time                        | AHB/APBx prescaler>4, fTIMxCLK = 108 MHz           | 1     | -             | tTIMxCLK |
| fEXT       | Timer external clock frequency on CH1 to CH4 | fTIMxCLK = 216 MHz                                 | 0     | fTIMxCLK/2    | MHz      |
| ResTIM     | Timer resolution                             | fTIMxCLK = 216 MHz                                 | -     | 16/32         | bit      |
| tMAX_COUNT | Maximum possible count with 32-bit counter   | -                                                  | -     | 65536 × 65536 | tTIMxCLK |

1. TIMx is used as a general term to refer to the TIM1 to TIM12 timers.

2. Guaranteed by design.

3. The maximum timer frequency on APB1 or APB2 is up to 216 MHz, by setting the TIMPRE bit in the RCC\_DCKCFGR register, if APBx prescaler is 1 or 2 or 4, then TIMxCLK = HCLK, otherwise TIMxCLK = 4x PCLKx.

## 6.3.20 RTC characteristics

Table 62. RTC characteristics

| Symbol   | Parameter                     | Conditions                                       |   Min | Max   |
|----------|-------------------------------|--------------------------------------------------|-------|-------|
| -        | fPCLK1/RTCCLK frequency ratio | Any read/write operation from/to an RTC register |     4 | -     |

## 6.3.21 12-bit ADC characteristics

Unless otherwise specified, the parameters given in Table 63 are derived from tests performed under the ambient temperature, fPCLK2 frequency and VDDA supply voltage conditions summarized in Table 18.

Table 63. ADC characteristics

| Symbol   | Parameter                  | Conditions           | Min     | Typ   | Max   | Unit   |
|----------|----------------------------|----------------------|---------|-------|-------|--------|
| VDDA     | Power supply               | VDDA - VREF+ < 1.2 V | 1.7 (1) | -     | 3.6   | V      |
| VREF+    | Positive reference voltage | VDDA - VREF+ < 1.2 V | 1.7 (1) | -     | VDDA  | V      |
| VREF-    | Negative reference voltage | -                    | -       | 0     | -     | V      |

![Image](DS_stm32f745ie_artifacts/image_000192_e1e9a7a725748c5ce93f76ac1407add76004a1bb6975b676b204689d7f4bc50d.png)

220

Table 63. ADC characteristics (continued)

| Symbol      | Parameter                                            | Conditions                                                                | Min                                                                       | Typ                                                                       | Max                                                                       | Unit   |
|-------------|------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|--------|
| fADC        | ADC clock frequency                                  | VDDA = 1.7 (1) to 2.4 V                                                   | 0.6                                                                       | 15                                                                        | 18                                                                        | MHz    |
| fADC        | ADC clock frequency                                  | VDDA = 2.4 to 3.6 V                                                       | 0.6                                                                       | 30                                                                        | 36                                                                        | MHz    |
| fTRIG (2)   | External trigger frequency                           | fADC = 30 MHz, 12-bit resolution                                          | -                                                                         | -                                                                         | 1764                                                                      | kHz    |
| fTRIG (2)   | External trigger frequency                           | -                                                                         | -                                                                         | -                                                                         | 17                                                                        | 1/fADC |
| VAIN        | Conversion voltage range (3)                         | -                                                                         | 0 (VSSA or VREF- tied to ground)                                          | -                                                                         | VREF+                                                                     | V      |
| RAIN (2)    | External input impedance                             | See Equation 1 for details                                                | -                                                                         | -                                                                         | 50                                                                        | kΩ     |
| RADC (2)(4) | Sampling switch resistance                           | -                                                                         | -                                                                         | -                                                                         | 6                                                                         | kΩ     |
| CADC (2)    | Internal sample and hold capacitor                   | -                                                                         | -                                                                         | 4                                                                         | 7                                                                         | pF     |
| tlat (2)    | Injection trigger conversion latency                 | fADC = 30 MHz                                                             | -                                                                         | -                                                                         | 0.100                                                                     | µs     |
| tlat (2)    | Injection trigger conversion latency                 |                                                                           | -                                                                         | -                                                                         | 3 (5)                                                                     | 1/fADC |
| tlatr (2)   | Regular trigger conversion latency                   | fADC = 30 MHz                                                             | -                                                                         | -                                                                         | 0.067                                                                     | µs     |
| tlatr (2)   | Regular trigger conversion latency                   |                                                                           | -                                                                         | -                                                                         | 2 (5)                                                                     | 1/fADC |
| tS (2)      | Sampling time                                        | fADC = 30 MHz                                                             | 0.100                                                                     | -                                                                         | 16                                                                        | µs     |
| tS (2)      | Sampling time                                        | -                                                                         | 3                                                                         | -                                                                         | 480                                                                       | 1/fADC |
| tSTAB (2)   | Power-up time                                        | -                                                                         | -                                                                         | 2                                                                         | 3                                                                         | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 12-bit resolution                                           | 0.50                                                                      | -                                                                         | 16.40                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 10-bit resolution                                           | 0.43                                                                      | -                                                                         | 16.34                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 8-bit resolution                                            | 0.37                                                                      | -                                                                         | 16.27                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 6-bit resolution                                            | 0.30                                                                      | -                                                                         | 16.20                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 1/fADC |
| fS (2)      | Sampling rate (fADC = 30 MHz, and tS = 3 ADC cycles) | 12-bit resolution Single ADC                                              | -                                                                         | -                                                                         | 2                                                                         | Msps   |
| fS (2)      | Sampling rate (fADC = 30 MHz, and tS = 3 ADC cycles) | 12-bit resolution Interleave Dual ADC mode                                | -                                                                         | -                                                                         | 3.75                                                                      | Msps   |
| fS (2)      | Sampling rate (fADC = 30 MHz, and tS = 3 ADC cycles) | 12-bit resolution Interleave Triple ADC mode                              | -                                                                         | -                                                                         | 6                                                                         | Msps   |

![Image](DS_stm32f745ie_artifacts/image_000193_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 63. ADC characteristics (continued)

| Symbol     | Parameter                                          | Conditions   | Min   |   Typ |   Max | Unit   |
|------------|----------------------------------------------------|--------------|-------|-------|-------|--------|
| IVREF+ (2) | ADC VREF DC current consumption in conversion mode | -            | -     |   300 |   500 | µA     |
| IVDDA (2)  | ADC VDDA DC current consumption in conversion mode | -            | -     |   1.6 |   1.8 | mA     |

1. VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.17.2: Internal reset OFF).

2. Guaranteed by characterization results.
3. VREF+ is internally connected to VDDA and VREF- is internally connected to VSSA.
4. RADC maximum value is given for VDD=1.7 V, and minimum value for VDD=3.3 V.
5. For external triggers, a delay of 1/fPCLK2 must be added to the latency specified in Table 63.

## Equation 1: RAIN max formula

<!-- formula-not-decoded -->

The formula above (Equation 1) is used to determine the maximum external impedance allowed for an error below 1/4 of LSB. N = 12 (from 12-bit resolution) and k is the number of sampling periods defined in the ADC\_SMPR1 register.

Table 64. ADC static accuracy at fADC = 18 MHz

| Symbol   | Parameter                    | Test conditions                                             | Typ   | Max (1)   | Unit   |
|----------|------------------------------|-------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±4        | LSB    |
| EO       | Offset error                 | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EG       | Gain error                   | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±1    | ±3        | LSB    |
| ED       | Differential linearity error | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±1    | ±2        | LSB    |
| EL       | Integral linearity error     | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |

1. Guaranteed by characterization results.

Table 65. ADC static accuracy at fADC = 30 MHz

| Symbol   | Parameter                    | Test conditions                                                                            | Typ   | Max (1)   | Unit   |
|----------|------------------------------|--------------------------------------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±2    | ±5        | LSB    |
| EO       | Offset error                 | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±2.5      | LSB    |
| EG       | Gain error                   | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±4        | LSB    |
| ED       | Differential linearity error | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1    | ±2        | LSB    |
| EL       | Integral linearity error     | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±3        | LSB    |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000194_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

220

Table 66. ADC static accuracy at fADC = 36 MHz

| Symbol   | Parameter                    | Test conditions                                                            | Typ   | Max (1)   | Unit   |
|----------|------------------------------|----------------------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±4    | ±7        | LSB    |
| EO       | Offset error                 | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EG       | Gain error                   | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±6        | LSB    |
| ED       | Differential linearity error | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EL       | Integral linearity error     | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±6        | LSB    |

1. Guaranteed by characterization results.

Table 67. ADC dynamic accuracy at fADC = 18 MHz - limited test conditions (1)

| Symbol   | Parameter                            | Test conditions                                                               | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------------|-------------------------------------------------------------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | 10.3  | 10.4  | -     | bits   |
| SINAD    | Signal-to-noise and distortion ratio | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | 64    | 64.2  | -     | dB     |
| SNR      | Signal-to-noise ratio                | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | 64    | 65    | -     | dB     |
| THD      | Total harmonic distortion            | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | - 67  | - 72  | -     | dB     |

1. Guaranteed by characterization results.

Table 68. ADC dynamic accuracy at fADC = 36 MHz - limited test conditions (1)

| Symbol   | Parameter                            | Test conditions                                                                | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------------|--------------------------------------------------------------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | 10.6  | 10.8  | -     | bits   |
| SINAD    | Signal-to noise and distortion ratio | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | 66    | 67    | -     | dB     |
| SNR      | Signal-to noise ratio                | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | 64    | 68    | -     | dB     |
| THD      | Total harmonic distortion            | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | - 70  | - 72  | -     | dB     |

1. Guaranteed by characterization results.

## Note:

ADC accuracy vs. negative injection current: injecting a negative current on any analog input pins should be avoided as this significantly reduces the accuracy of the conversion being performed on another analog input. It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative currents.

Any positive injection current within the limits specified for IINJ(PIN) and ΣIINJ(PIN) in Section 6.3.17 does not affect the ADC accuracy.

![Image](DS_stm32f745ie_artifacts/image_000195_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000196_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

Figure 41. ADC accuracy characteristics

![Image](DS_stm32f745ie_artifacts/image_000197_b8ed7c2d24a32bd7a9229a630914bff9a2979653c4410b6581bcc64c927155d1.png)

1. See also Table 65.
2. Example of an actual transfer curve.
3. Ideal transfer curve.
4. End point correlation line.
5. ET = Total Unadjusted Error: maximum deviation between the actual and the ideal transfer curves.
6. EO = Offset Error: deviation between the first actual transition and the first ideal one.
7. EG = Gain Error: deviation between the last ideal transition and the last actual one.
8. ED = Differential Linearity Error: maximum deviation between actual steps and the ideal one.
9. EL = Integral Linearity Error: maximum deviation between any actual transition and the end point correlation line.
1. Refer to Table 63 for the values of RAIN, RADC and CADC.
2. Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (roughly 5 pF). A high Cparasitic value downgrades conversion accuracy. To remedy this, fADC should be reduced.
3. Refer to Table 57: I/O static characteristics for the value of IIkg.
4. Refer to Figure 22: Power supply scheme.

Figure 42. Typical connection diagram using the ADC

![Image](DS_stm32f745ie_artifacts/image_000198_a1b87d78e1f2af2a5c30865ae739f30aaefb83f080aeda70a0428b4cf8969464.png)

220

## General PCB design guidelines

Power supply decoupling should be performed as shown in Figure 43 or Figure 44, depending on whether VREF+ is connected to VDDA or not. The 10 nF capacitors should be ceramic (good quality). They should be placed them as close as possible to the chip.

Figure 43. Power supply and reference decoupling (VREF+ not connected to VDDA)

![Image](DS_stm32f745ie_artifacts/image_000199_e961f112637bb8bc84450638c5cffc79532e3b09e842fcf69619a3424f26eab6.png)

1. VREF+ input is available on all the packages except TFBGA100 whereas the VREF- is available only on UFBGA176 and TFBGA216. When VREF- is not available, it is internally connected to VDDA and VSSA.

Figure 44. Power supply and reference decoupling (VREF+ connected to VDDA)

![Image](DS_stm32f745ie_artifacts/image_000200_88fb793ae3c6a480001772cc2c78ae203b9676f635e40cdbbf1ad770a9eb9978.png)

1. VREF+ input is available on all the packages except TFBGA100, whereas the VREF- is available only on UFBGA176 and TFBGA216. When VREF- is not available, it is internally connected to VDDA and VSSA.

![Image](DS_stm32f745ie_artifacts/image_000201_951ea8550e6e925cbd254cc7f7f15c6d9e5433d63d17408e917ed2642a00f945.png)

## 6.3.22 Temperature sensor characteristics

Table 69. Temperature sensor characteristics

| Symbol        | Parameter                                                      | Min   | Typ   | Max   | Unit   |
|---------------|----------------------------------------------------------------|-------|-------|-------|--------|
| TL (1)        | VSENSE linearity with temperature                              | -     | ±1    | ±2    | °C     |
| Avg_Slope (1) | Average slope                                                  | -     | 2.5   | -     | mV/°C  |
| V25 (1)       | Voltage at 25 °C                                               | -     | 0.76  | -     | V      |
| tSTART (2)    | Startup time                                                   | -     | 6     | 10    | µs     |
| TS_temp (2)   | ADC sampling time when reading the temperature (1 °C accuracy) | 10    | -     | -     | µs     |

1. Guaranteed by characterization results.

2. Guaranteed by design.

Table 70. Temperature sensor calibration values

| Symbol   | Parameter                                                      | Memory address            |
|----------|----------------------------------------------------------------|---------------------------|
| TS_CAL1  | TS ADC raw data acquired at temperature of 30 °C, VDDA= 3.3 V  | 0x1FF0 F44C - 0x1FF0 F44D |
| TS_CAL2  | TS ADC raw data acquired at temperature of 110 °C, VDDA= 3.3 V | 0x1FF0 F44E - 0x1FF0 F44F |

## 6.3.23 VBAT monitoring characteristics

Table 71. VBAT monitoring characteristics

| Symbol         | Parameter                                             | Min   | Typ   | Max   | Unit   |
|----------------|-------------------------------------------------------|-------|-------|-------|--------|
| R              | Resistor bridge for VBAT                              | -     | 50    | -     | KΩ     |
| Q              | Ratio on VBAT measurement                             | -     | 4     | -     | -      |
| Er (1)         | Error on Q                                            | -1    | -     | +1    | %      |
| TS_vbat (2)(2) | ADC sampling time when reading the VBAT 1 mV accuracy | 5     | -     | -     | µs     |

1. Guaranteed by design.

2. Shortest sampling time can be determined in the application by multiple iterations.

## 6.3.24 Reference voltage

The parameters given in Table 72 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 18.

Table 72. internal reference voltage

| Symbol         | Parameter                                                     | Conditions            | Min   | Typ   | Max   | Unit   |
|----------------|---------------------------------------------------------------|-----------------------|-------|-------|-------|--------|
| VREFINT        | Internal reference voltage                                    | -40 °C < TA < +105 °C | 1.18  | 1.21  | 1.24  | V      |
| TS_vrefint (1) | ADC sampling time when reading the internal reference voltage | -                     | 10    | -     | -     | µs     |
| VRERINT_s (2)  | Internal reference voltage spread over the temperature range  | VDD = 3V ± 10mV       | -     | 3     | 5     | mV     |

![Image](DS_stm32f745ie_artifacts/image_000202_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

220

Table 72. internal reference voltage (continued)

| Symbol     | Parameter               | Conditions   | Min   |   Typ |   Max | Unit   |
|------------|-------------------------|--------------|-------|-------|-------|--------|
| TCoeff (2) | Temperature coefficient | -            | -     |    30 |    50 | ppm/°C |
| tSTART (2) | Startup time            | -            | -     |     6 |    10 | µs     |

1. Shortest sampling time can be determined in the application by multiple iterations.

2. Guaranteed by design.

Table 73. Internal reference voltage calibration values

| Symbol     | Parameter                                              | Memory address            |
|------------|--------------------------------------------------------|---------------------------|
| VREFIN_CAL | Raw data acquired at temperature of 30 °C VDDA = 3.3 V | 0x1FF0 F44A - 0x1FF0 F44B |

## 6.3.25 DAC electrical characteristics

Table 74. DAC characteristics

| Symbol          | Parameter                                                        | Min     | Typ   | Max          | Unit   | Comments                                                                                                                                                          |
|-----------------|------------------------------------------------------------------|---------|-------|--------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| VDDA            | Analog supply voltage                                            | 1.7 (1) | -     | 3.6          | V      | -                                                                                                                                                                 |
| VREF+           | Reference supply voltage                                         | 1.7 (1) | -     | 3.6          | V      | VREF+ ≤ VDDA                                                                                                                                                      |
| VSSA            | Ground                                                           | 0       | -     | 0            | V      | -                                                                                                                                                                 |
| RLOAD (2)       | Resistive load with buffer ON                                    | 5       | -     | -            | kΩ     | -                                                                                                                                                                 |
| RO (2)          | Impedance output with buffer OFF                                 | -       | -     | 15           | kΩ     | When the buffer is OFF, the Minimum resistive load between DAC_OUT and VSS to have a 1% accuracy is 1.5 MΩ                                                        |
| CLOAD (2)       | Capacitive load                                                  | -       | -     | 50           | pF     | Maximum capacitive load at DAC_OUT pin (when the buffer is ON).                                                                                                   |
| DAC_OUT min (2) | Lower DAC_OUT voltage with buffer ON                             | 0.2     | -     | -            | V      | It gives the maximum output excursion of the DAC. It corresponds to 12-bit input code (0x0E0) to (0xF1C) at VREF+ = 3.6 V and (0x1C7) to (0xE38) at VREF+ = 1.7 V |
| DAC_OUT max (2) | Higher DAC_OUT voltage with buffer ON                            | -       | -     | VDDA - 0.2   | V      | It gives the maximum output excursion of the DAC. It corresponds to 12-bit input code (0x0E0) to (0xF1C) at VREF+ = 3.6 V and (0x1C7) to (0xE38) at VREF+ = 1.7 V |
| DAC_OUT min (2) | Lower DAC_OUT voltage with buffer OFF                            | -       | 0.5   | -            | mV     | It gives the maximum output excursion of the DAC.                                                                                                                 |
| DAC_OUT max (2) | Higher DAC_OUT voltage with buffer OFF                           | -       | -     | VREF+ - 1LSB | V      | It gives the maximum output excursion of the DAC.                                                                                                                 |
| IVREF+ (4)      | DAC DC VREF current consumption in quiescent mode (Standby mode) | -       | 170   | 240          | µA     | With no load, worst code (0x800) at VREF+ = 3.6 V in terms of DC consumption on the inputs                                                                        |
| IVREF+ (4)      | DAC DC VREF current consumption in quiescent mode (Standby mode) | -       | 50    | 75           | µA     | With no load, worst code (0xF1C) at VREF+ = 3.6 V in terms of DC consumption on the inputs                                                                        |

![Image](DS_stm32f745ie_artifacts/image_000203_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 74. DAC characteristics (continued)

| Symbol          | Parameter                                                                                                                                           | Min   | Typ   | Max   | Unit   | Comments                                                                                   |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-------|-------|-------|--------|--------------------------------------------------------------------------------------------|
| IDDA (4)        | DAC DC VDDA current consumption in quiescent mode (3)                                                                                               | -     | 280   | 380   | µA     | With no load, middle code (0x800) on the inputs                                            |
| IDDA (4)        | DAC DC VDDA current consumption in quiescent mode (3)                                                                                               | -     | 475   | 625   | µA     | With no load, worst code (0xF1C) at VREF+ = 3.6 V in terms of DC consumption on the inputs |
| DNL (4)         | Differential non linearity Difference between two consecutive code-1LSB)                                                                            | -     | -     | ±0.5  | LSB    | Given for the DAC in 10-bit configuration.                                                 |
| DNL (4)         | Differential non linearity Difference between two consecutive code-1LSB)                                                                            | -     | -     | ±2    | LSB    | Given for the DAC in 12-bit configuration.                                                 |
| INL (4)         | Integral non linearity (difference between measured value at Code i and the value at Code i on a line drawn between Code 0 and last Code 1023)      | -     | -     | ±1    | LSB    | Given for the DAC in 10-bit configuration.                                                 |
| INL (4)         | Integral non linearity (difference between measured value at Code i and the value at Code i on a line drawn between Code 0 and last Code 1023)      | -     | -     | ±4    | LSB    | Given for the DAC in 12-bit configuration.                                                 |
| Offset (4)      | Offset error (difference between measured value at Code (0x800) and the ideal value = VREF+/2)                                                      | -     | -     | ±10   | mV     | Given for the DAC in 12-bit configuration                                                  |
| Offset (4)      | Offset error (difference between measured value at Code (0x800) and the ideal value = VREF+/2)                                                      | -     | -     | ±3    | LSB    | Given for the DAC in 10-bit at VREF+ = 3.6 V                                               |
| Offset (4)      | Offset error (difference between measured value at Code (0x800) and the ideal value = VREF+/2)                                                      | -     | -     | ±12   | LSB    | Given for the DAC in 12-bit at VREF+ = 3.6 V                                               |
| Gain error (4)  | Gain error                                                                                                                                          | -     | -     | ±0.5  | %      | Given for the DAC in 12-bit configuration                                                  |
| tSETTLING (4)   | Settling time (full scale: for a 10-bit input code transition between the lowest and the highest input codes when DAC_OUT reaches final value ±4LSB | -     | 3     | 6     | µs     | CLOAD ≤ 50 pF, RLOAD ≥ 5 kΩ                                                                |
| THD (4)         | Total Harmonic Distortion Buffer ON                                                                                                                 | -     | -     | -     | dB     | CLOAD ≤ 50 pF, RLOAD ≥ 5 kΩ                                                                |
| Update rate (2) | Max frequency for a correct DAC_OUT change when small variation in the input code (from code i to i+1LSB)                                           | -     | -     | 1     | MS/s   | CLOAD ≤ 50 pF, RLOAD ≥ 5 kΩ                                                                |
| tWAKEUP (4)     | Wake-up time from off state (Setting the ENx bit in the DAC Control register)                                                                       | -     | 6.5   | 10    | µs     | CLOAD ≤ 50 pF, RLOAD ≥ 5 kΩ input code between lowest and highest possible ones.           |
| PSRR+ (2)       | Power supply rejection ratio (to VDDA) (static DC measurement)                                                                                      | -     | -67   | -40   | dB     | No RLOAD, CLOAD = 50 pF                                                                    |

1. VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.17.2: Internal reset OFF).

2. Guaranteed by design.
3. The quiescent mode corresponds to a state where the DAC maintains a stable output level to ensure that no dynamic consumption occurs.
4. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000204_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

220

Figure 45. 12-bit buffered /non-buffered DAC

![Image](DS_stm32f745ie_artifacts/image_000205_faa62763d340eb22033912544711f4a86e9e350044e341dd0871ec077675ad92.png)

1. The DAC integrates an output buffer that can be used to reduce the output impedance and to drive external loads directly without the use of an external operational amplifier. The buffer can be bypassed by configuring the BOFFx bit in the DAC\_CR register.

## 6.3.26 Communications interfaces

## I 2 C interface characteristics

The I 2 C interface meets the timings requirements of the I 2 C-bus specification and user manual rev. 03 for:

- Standard-mode (Sm): with a bit rate up to 100 kbit/s
- Fast-mode (Fm): with a bit rate up to 400 kbit/s.
- Fast-mode Plus (Fm+): with a bit rate up to 1Mbit/s.

The I 2 C timings requirements are guaranteed by design when the I2C peripheral is properly configured (refer to RM0385 reference manual) and when the I2CCLK frequency is greater than the minimum shown in the table below:

Table 75. Minimum I2CCLK frequency in all I2C modes

| Symbol    | Parameter        | Condition      | Condition               |   Min | Unit   |
|-----------|------------------|----------------|-------------------------|-------|--------|
| f(I2CCLK) | I2CCLK frequency | Standard-mode  |                         |     2 | MHz    |
| f(I2CCLK) | I2CCLK frequency | Fast-mode      | Analog Filter ON DNF=0  |    10 | MHz    |
| f(I2CCLK) | I2CCLK frequency | Fast-mode      | Analog Filter OFF DNF=1 |     9 | MHz    |
| f(I2CCLK) | I2CCLK frequency | Fast-mode Plus | Analog Filter ON DNF=0  |  22.5 | MHz    |
| f(I2CCLK) | I2CCLK frequency | Fast-mode Plus | Analog Filter OFF DNF=1 |    16 | MHz    |

The SDA and SCL I/O requirements are met with the following restrictions: the SDA and SCL I/O pins are not "true" open-drain. When configured as open-drain, the PMOS connected between the I/O pin and VDD is disabled, but is still present.

![Image](DS_stm32f745ie_artifacts/image_000206_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000207_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

The 20mA output drive requirement in Fast-mode Plus is not supported. This limits the maximum load Cload supported in Fm+, which is given by these formulas:

- Tr(SDA/SCL)=0.8473xRpxCload
- Rp(min)= (VDD-VOL(max))/IOL(max)

Where Rp is the I2C lines pull-up. Refer to Section 6.3.17: I/O port characteristics for the I2C I/Os characteristics.

All I 2 C SDA and SCL I/Os embed an analog filter. Refer to the table below for the analog filter characteristics:

Table 76. I2C analog filter characteristics (1)

| Symbol   | Parameter                                                              | Min    | Max     | Unit   |
|----------|------------------------------------------------------------------------|--------|---------|--------|
| tAF      | Maximum pulse width of spikes that are suppressed by the analog filter | 50 (2) | 150 (3) | ns     |

1. Guaranteed by characterization results.

2. Spikes with widths below tAF(min) are filtered.

3. Spikes with widths above tAF(max) are not filtered

220

## SPI interface characteristics

Unless otherwise specified, the parameters given in Table 77 for the SPI interface are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 18, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output alternate function characteristics (NSS, SCK, MOSI, MISO for SPI).

Table 77. SPI dynamic characteristics (1)

| Symbol            | Parameter             | Conditions                                                 | Min     | Typ   | Max     | Unit   |
|-------------------|-----------------------|------------------------------------------------------------|---------|-------|---------|--------|
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master mode SPI1,4,5,6 2.7≤VDD≤3.6                         | -       | -     | 54 (2)  | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master mode SPI1,4,5,6 1.71≤VDD≤3.6                        | -       | -     | 27      | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master transmitter mode SPI1,4,5,6 1.71≤VDD≤3.6            | -       | -     | 54      | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Slave receiver mode SPI1,4,5,6 1.71≤VDD≤3.6                | -       | -     | 54      | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Slave mode transmitter/full duplex SPI1,4,5,6 2.7≤VDD≤3.6  | -       | -     | 50 (3)  | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Slave mode transmitter/full duplex SPI1,4,5,6 1.71≤VDD≤3.6 | -       | -     | 38 (3)  | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master & Slave mode SPI2,3 1.71≤VDD≤3.6                    | -       | -     | 27      | MHz    |
| tsu(NSS)          | NSS setup time        | Slave mode, SPI presc = 2                                  | 4*Tpclk | -     | -       | ns     |
| th(NSS)           | NSS hold time         | Slave mode, SPI presc = 2                                  | 2*Tpclk | -     | -       | ns     |
| tw(SCKH) tw(SCKL) | SCK high and low time | Master mode                                                | Tpclk-2 | Tpclk | Tpclk+2 | ns     |

![Image](DS_stm32f745ie_artifacts/image_000208_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Table 77. SPI dynamic characteristics (1) (continued)

| Symbol   | Parameter                | Conditions               | Min   | Typ   | Max   | Unit   |
|----------|--------------------------|--------------------------|-------|-------|-------|--------|
| tsu(MI)  | Data input setup time    | Master mode              | 5.5   | -     | -     | ns     |
| tsu(SI)  | Data input setup time    | Slave mode               | 4     | -     | -     | ns     |
| th(MI)   | Data input hold time     | Master mode              | 4     | -     | -     | ns     |
| th(SI)   | Data input hold time     | Slave mode               | 2     | -     | -     | ns     |
| ta(SO)   | Data output access time  | Slave mode               | 7     | -     | 21    | ns     |
| tdis(SO) | Data output disable time | Slave mode               | 5     | -     | 12    | ns     |
| tv(SO)   | Data output valid time   | Slave mode 2.7≤VDD≤3.6V  | -     | 6.5   | 10    | ns     |
| tv(SO)   | Data output valid time   | Slave mode 1.71≤VDD≤3.6V | -     | 6.5   | 13    | ns     |
| tv(MO)   | Data output valid time   | Master mode              | -     | 2     | 4     | ns     |
| th(SO)   | Data output hold time    | Slave mode 1.71≤VDD≤3.6V | 5.5   | -     | -     | ns     |
| th(MO)   | Data output hold time    | Master mode              | 0     | -     | -     | ns     |

1. Guaranteed by characterization results.

2. Excepting SPI1 with SCK IO pin mapped on PA5. In this configuration, Maximum achievable frequency is 40MHz.
3. Maximum Frequency of Slave Transmitter is determined by sum of Tv(SO) and Tsu(MI) intervals which has to fit into SCK level phase preceding the SCK sampling edge.This value can be achieved when it communicates with a Master having Tsu(MI)=0 while signal Duty(SCK)=50%.

Figure 46. SPI timing diagram - slave mode and CPHA = 0

![Image](DS_stm32f745ie_artifacts/image_000209_0b0f0646c26819640d471fca1612c2c55448a1f88c0144ec79f7238640489d03.png)

![Image](DS_stm32f745ie_artifacts/image_000210_8161c081732d879b1f8045770b213c6d737a2c50121761c63f323722561fd671.png)

220

Figure 47. SPI timing diagram - slave mode and CPHA = 1

![Image](DS_stm32f745ie_artifacts/image_000211_c01ded26dae17d024fc5815361096bf959d3db289945537670016526464e7b8a.png)

Figure 48. SPI timing diagram - master mode

![Image](DS_stm32f745ie_artifacts/image_000212_81f258f029be0e55071a91688c22b5a3f1b0bce21dc89802ce5d7117b02b812b.png)

## I 2 S interface characteristics

Unless otherwise specified, the parameters given in Table 78 for the I 2 S interface are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 18, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

![Image](DS_stm32f745ie_artifacts/image_000213_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output alternate function characteristics (CK, SD, WS).

Table 78. I 2 S dynamic characteristics (1)

| Symbol     | Parameter                      | Conditions                             | Min    | Max        | Unit   |
|------------|--------------------------------|----------------------------------------|--------|------------|--------|
| fMCK       | I2S Main clock output          | -                                      | 256x8K | 256xFs (2) | MHz    |
| fCK        | I2S clock frequency            | Master data: 32 bits                   | -      | 64xFs      | MHz    |
| fCK        | I2S clock frequency            | Slave data: 32 bits                    | -      | 64xFs      | MHz    |
| DCK        | I2S clock frequency duty cycle | Slave receiver                         | 30     | 70         | %      |
| tv(WS)     | WS valid time                  | Master mode                            | -      | 5          | ns     |
| th(WS)     | WS hold time                   | Master mode                            | 0      | -          | ns     |
| tsu(WS)    | WS setup time                  | Slave mode                             | 5      | -          | ns     |
| tsu(WS)    | WS setup time                  | Slave mode PCM short pulse mode (3)    | 3      | -          | ns     |
| th(WS)     | WS hold time                   | Slave mode                             | 0      | -          | ns     |
| th(WS)     | WS hold time                   | Slave mode PCM short pulse mode (3)    | 2      | -          | ns     |
| tsu(SD_MR) | Data input setup time          | Master receiver                        | 5      | -          | ns     |
| tsu(SD_SR) | Data input setup time          | Slave receiver                         | 1      | -          | ns     |
| th(SD_MR)  | Data input hold time           | Master receiver                        | 5      | -          | ns     |
| th(SD_SR)  | Data input hold time           | Slave receiver                         | 1.5    | -          | ns     |
| tv(SD_ST)  | Data output valid time         | Slave transmitter (after enable edge)  | -      | 16         | ns     |
| tv(SD_MT)  | Data output valid time         | Master transmitter (after enable edge) | -      | 3.5        | ns     |
| th(SD_ST)  | Data output hold time          | Slave transmitter (after enable edge)  | 5      | -          | ns     |
| th(SD_MT)  | Data output hold time          | Master transmitter (after enable edge) | 0      | -          | ns     |

1. Guaranteed by characterization results.

2. The maximum value of 256xFs is 45 MHz (APB1 maximum frequency).

3. Measurement done with respect to I2S\_CK rising edge.

## Note:

![Image](DS_stm32f745ie_artifacts/image_000214_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

Refer to RM0385 reference manual I2S section for more details on the sampling frequency (FS).

fMCK, fCK, and DCK values reflect only the digital peripheral behavior. The values of these parameters might be slightly impacted by the source clock precision. DCK depends mainly on the value of ODD bit. The digital contribution leads to a minimum value of (I2SDIV/(2*I2SDIV+ODD) and a maximum value of (I2SDIV+ODD)/(2*I2SDIV+ODD). FS maximum value is supported for each mode/condition.

220

## Figure 49. I 2 S target timing diagram (Philips protocol) (1)

![Image](DS_stm32f745ie_artifacts/image_000215_936234fd295bc36f78c55a76aded8160873f4fcde2db02782c4d2c0b9824ad76.png)

1. LSB transmit/receive of the previously transmitted byte. No LSB transmit/receive is sent before the first byte.
1. LSB transmit/receive of the previously transmitted byte. No LSB transmit/receive is sent before the first byte.

Figure 50. I 2 S controller timing diagram (Philips protocol) (1)

![Image](DS_stm32f745ie_artifacts/image_000216_d5511f7db699b7746ffba5a7a56b4552a55664d70b3826f46a40f8b44a0b16f7.png)

![Image](DS_stm32f745ie_artifacts/image_000217_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## SAI characteristics

Unless otherwise specified, the parameters given in Table 79 for SAI are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 18, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C=30 pF
- Measurement points are performed at CMOS levels: 0.5VDD

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output alternate function characteristics (SCK,SD,WS).

Table 79. SAI characteristics (1)

| Symbol              | Parameter                      | Conditions                             | Min      | Max        | Unit   |
|---------------------|--------------------------------|----------------------------------------|----------|------------|--------|
| fMCKL               | SAI Main clock output          | -                                      | 256 x 8K | 256xFs (2) | MHz    |
| FSCK                | SAI clock frequency            | Master data: 32 bits                   | -        | 128xFs     | MHz    |
| FSCK                | SAI clock frequency            | Slave data: 32 bits                    | -        | 128xFs     | MHz    |
| DSCK                | SAI clock frequency duty cycle | Slave receiver                         | 30       | 70         | %      |
| tv(FS)              | FS valid time                  | Master mode                            | 8        | 22         | ns     |
| tsu(FS)             | FS setup time                  | Slave mode                             | 2        | -          | ns     |
| th(FS)              | FS hold time                   | Master mode                            | 8        | -          | ns     |
| th(FS)              | FS hold time                   | Slave mode                             | 0        | -          | ns     |
| tsu(SD_MR)          | Data input setup time          | Master receiver                        | 5        | -          | ns     |
| tsu(SD_SR)          | Data input setup time          | Slave receiver                         | 3        | -          | ns     |
| th(SD_MR)           | Data input hold time           | Master receiver                        | 0        | -          | ns     |
| th(SD_SR)           | Data input hold time           | Slave receiver                         | 6        | -          | ns     |
| tv(SD_ST) th(SD_ST) | Data output valid time         | Slave transmitter (after enable edge)  | -        | 15         | ns     |
| tv(SD_MT)           | Data output valid time         | Master transmitter (after enable edge) | -        | 20         | ns     |
| th(SD_MT)           | Data output hold time          | Master transmitter (after enable edge) | 7        | -          | ns     |

1. Guaranteed by characterization results.

2. 256xFs maximum corresponds to 45 MHz (APB2 xaximum frequency)

![Image](DS_stm32f745ie_artifacts/image_000218_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

220

Figure 51. SAI master timing waveforms

![Image](DS_stm32f745ie_artifacts/image_000219_daa79a1680096e1e8309cf69ef2ec82c6ec41990cf9ff1d62a9a7216763483c5.png)

Figure 52. SAI slave timing waveforms

![Image](DS_stm32f745ie_artifacts/image_000220_7da54981c34b9c81c690e28916d94a2a73c7176be007c4e64738699076a8ad99.png)

![Image](DS_stm32f745ie_artifacts/image_000221_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## USB OTG full speed (FS) characteristics

This interface is present in both the USB OTG HS and USB OTG FS controllers.

Table 80. USB OTG full speed startup time

| Symbol       | Parameter                                   |   Max | Unit   |
|--------------|---------------------------------------------|-------|--------|
| tSTARTUP (1) | USB OTG full speed transceiver startup time |     1 | µs     |

1. Guaranteed by design.

Table 81. USB OTG full speed DC electrical characteristics

| Symbol                                           | Symbol                               | Conditions   | Min. (1)   | Typ.                     | Max. (1)                             | Unit                           | Parameter Input levels VDDUSB                |
|--------------------------------------------------|--------------------------------------|--------------|------------|--------------------------|--------------------------------------|--------------------------------|----------------------------------------------|
| USB OTG full speed transceiver operating voltage | -                                    | 3.0 (2)      | -          | 3.6                      | V                                    | VDI (3)                        | Differential input sensitivity               |
| USB OTG full speed transceiver operating voltage | I(USB_FS_DP/DM, USB_HS_DP/DM)        | 0.2          | -          | -                        | V                                    | Differential common mode range | VCM (3) Includes VDI range                   |
| USB OTG full speed transceiver operating voltage | 0.8                                  | -            | 2.5        | VSE (3)                  | Single ended receiver threshold      | -                              | VCM (3) Includes VDI range                   |
| USB OTG full speed transceiver operating voltage | 1.3                                  | -            | 2.0        | Output levels            | Static output level low              | RL of 1.5 kΩ to 3.6 V (4)      | VOL                                          |
| -                                                | -                                    | 0.3          | V          | Static output level high | RL of 15 kΩ to VSS (4)               | 2.8                            | VOH -                                        |
| -                                                | 3.6                                  | 17           | VIN = VDD  | PB14, PB15 21            | 24                                   | kΩ                             | RPD PA11, PA12, (USB_FS_DP/DM, USB_HS_DP/DM) |
| PA9, PB13 (OTG_FS_VBUS, OTG_HS_VBUS)             | PA9, PB13 (OTG_FS_VBUS, OTG_HS_VBUS) | 0.65         | 1.1        | 2.0                      | PA12, PB15 (USB_FS_DP, USB_HS_DP)    | VIN = VSS                      | 1.5                                          |
|                                                  |                                      | 1.8          | 1.1        | 2.1                      | PA9, PB13 (OTG_FS_VBUS, OTG_HS_VBUS) | VIN = VSS                      | 1.5                                          |
| 0.25                                             | 0.25                                 |              | 0.37 0.55  |                          |                                      |                                | 1.5                                          |

1. All the voltages are measured from the local ground potential.

2. The USB OTG full speed transceiver functionality is ensured down to 2.7 V but not the full USB full speed electrical characteristics which are degraded in the 2.7-to-3.0 V VDDUSB voltage range.

3. Guaranteed by design.

4. RL is the load connected on the USB OTG full speed drivers.

Note: When VBUS sensing feature is enabled, PA9 and PB13 should be left at their default state (floating input), not as alternate function. A typical 200 µA current consumption of the sensing block (current to voltage conversion to determine the different sessions) can be observed on PA9 and PB13 when the feature is enabled.

![Image](DS_stm32f745ie_artifacts/image_000222_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

220

Figure 53. USB OTG full speed timings: definition of data signal rise and fall time

![Image](DS_stm32f745ie_artifacts/image_000223_ed3da2195debf7200085f36ed5a60924a8dcf5084055c88bdac69b6bb0fbd41c.png)

Table 82. USB OTG full speed electrical characteristics (1)

| Driver characteristics - Symbol   | Driver characteristics - Parameter   | Driver characteristics - Conditions   |   Driver characteristics - Min |   Driver characteristics - Max | Driver characteristics - Unit   |
|-----------------------------------|--------------------------------------|---------------------------------------|--------------------------------|--------------------------------|---------------------------------|
| tr                                | Rise time (2)                        | CL = 50 pF                            |                              4 |                             20 | ns                              |
| tf                                | Fall time (2)                        | CL = 50 pF                            |                              4 |                             20 | ns                              |
| trfm                              | Rise/ fall time matching             | tr/tf                                 |                             90 |                            110 | %                               |
| VCRS                              | Output signal crossover voltage      | -                                     |                            1.3 |                            2.0 | V                               |
| ZDRV                              | Output driver impedance (3)          | Driving high or low                   |                             28 |                             44 | Ω                               |

1. Guaranteed by design.

2. Measured from 10% to 90% of the data signal. For more detailed informations, please refer to USB Specification - Chapter 7 (version 2.0).
3. No external termination series resistors are required on DP (D+) and DM (D-) pins since the matching impedance is included in the embedded driver.

## USB high speed (HS) characteristics

Unless otherwise specified, the parameters given in Table 85 for ULPI are derived from tests performed under the ambient temperature, fHCLK frequency summarized in Table 84 and VDD supply voltage conditions summarized in Table 83, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11, unless otherwise specified
- Capacitive load C = 20 pF, unless otherwise specified
- Measurement points are done at CMOS levels: 0.5VDD.

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output characteristics.

Table 83. USB HS DC electrical characteristics

| Symbol      | Symbol   | Parameter                    |   Min. (1) |   Max. (1) | Unit   |
|-------------|----------|------------------------------|------------|------------|--------|
| Input level | VDD      | USB OTG HS operating voltage |        1.7 |        3.6 | V      |

1. All the voltages are measured from the local ground potential.

![Image](DS_stm32f745ie_artifacts/image_000224_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000225_5cb86d2b4ac0b71804a48c3ab6bea8a4a3b99e9e82bc4ff399436ed0315313f3.png)

Table 84. USB HS clock timing parameters (1)

| Symbol      | Parameter                                                                          | Parameter                                                                          | Min    | Typ   | Max    | Unit   |
|-------------|------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|--------|-------|--------|--------|
| -           | fHCLK value to guarantee proper operation of USB HS interface                      | fHCLK value to guarantee proper operation of USB HS interface                      | 30     | -     | -      | MHz    |
| FSTART_8BIT | Frequency (first transition)                                                       | 8-bit ±10%                                                                         | 54     | 60    | 66     | MHz    |
| FSTEADY     | Frequency (steady state) ±500 ppm                                                  | Frequency (steady state) ±500 ppm                                                  | 59.97  | 60    | 60.03  | MHz    |
| DSTART_8BIT | Duty cycle (first transition)                                                      | 8-bit ±10%                                                                         | 40     | 50    | 60     | %      |
| DSTEADY     | Duty cycle (steady state) ±500 ppm                                                 | Duty cycle (steady state) ±500 ppm                                                 | 49.975 | 50    | 50.025 | %      |
| tSTEADY     | Time to reach the steady state frequency and duty cycle after the first transition | Time to reach the steady state frequency and duty cycle after the first transition | -      | -     | 1.4    | ms     |
| tSTART_DEV  | Clock startup time after the de-assertion of SuspendM                              | Peripheral                                                                         | -      | -     | 5.6    | ms     |
| tSTART_HOST | Clock startup time after the de-assertion of SuspendM                              | Host                                                                               | -      | -     | -      | ms     |
| tPREP       | PHY preparation time after the first transition of the input clock                 | PHY preparation time after the first transition of the input clock                 | -      | -     | -      | µs     |

1. Guaranteed by design.

Figure 54. ULPI timing diagram

![Image](DS_stm32f745ie_artifacts/image_000226_80ca6b50be66bdd774796663b0c94c2f453eced81213b077cfd3e5950e2fd80b.png)

220

Table 85. Dynamic characteristics: USB ULPI (1)

| Symbol   | Parameter                                  | Conditions                                             | Min.   | Typ.   | Max.   | Unit   |
|----------|--------------------------------------------|--------------------------------------------------------|--------|--------|--------|--------|
| tSC      | Control in (ULPI_DIR, ULPI_NXT) setup time | -                                                      | 3      | -      | -      | ns     |
| tHC      | Control in (ULPI_DIR, ULPI_NXT) hold time  | -                                                      | 1      | -      | -      |        |
| tSD      | Data in setup time                         | -                                                      | 1.5    | -      | -      |        |
| tHD      | Data in hold time                          | -                                                      | 0.5    | -      | -      |        |
| tDC/tDD  | Data/control output delay                  | 2.7 V < VDD < 3.6 V, CL = 20 pF and OSPEEDRy[1:0] = 11 | -      | 5.5    | 9      |        |
| tDC/tDD  | Data/control output delay                  | -                                                      | -      |        |        |        |
| tDC/tDD  | Data/control output delay                  | 1.7 V < VDD < 3.6 V, CL = 15 pF and OSPEEDRy[1:0] = 11 | -      | 5.5    | 11.5   |        |

1. Guaranteed by characterization results.

## Ethernet characteristics

Unless otherwise specified, the parameters given in Table 86, Table 87 and Table 88 for SMI, RMII and MII are derived from tests performed under the ambient temperature, fHCLK frequency summarized in Table 18 and VDD supply voltage conditions summarized in Table 86, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 20 pF
- Measurement points are done at CMOS levels: 0.5VDD.

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output characteristics.

Table 86 gives the list of Ethernet MAC signals for the SMI (station management interface) and Figure 55 shows the corresponding timing diagram.

Figure 55. Ethernet SMI timing diagram

![Image](DS_stm32f745ie_artifacts/image_000227_9bd6974642fff9793872cbe14436a3b82df9924bf4bc024b747c17c44f83473b.png)

![Image](DS_stm32f745ie_artifacts/image_000228_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000229_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

Table 86. Dynamics characteristics: Ethernet MAC signals for SMI (1)

| Symbol    | Parameter                |   Min | Typ   | Max   | Unit   |
|-----------|--------------------------|-------|-------|-------|--------|
| tMDC      | MDC cycle time(2.38 MHz) |   400 | 400   | 403   | ns     |
| Td(MDIO)  | Write data valid time    |    10 | 10.5  | 12.5  | ns     |
| tsu(MDIO) | Read data setup time     |  12.5 | -     | -     | ns     |
| th(MDIO)  | Read data hold time      |     0 | -     | -     | ns     |

1. Guaranteed by characterization results.

Table 87 gives the list of Ethernet MAC signals for the RMII and Figure 56 shows the corresponding timing diagram.

Figure 56. Ethernet RMII timing diagram

![Image](DS_stm32f745ie_artifacts/image_000230_845edb96329379a50d6073dfbc3edb7e299b7374e5c3784487889bcef647d7e3.png)

Table 87. Dynamics characteristics: Ethernet MAC signals for RMII (1)

| Symbol   | Parameter                        |   Min | Typ   | Max   | Unit   |
|----------|----------------------------------|-------|-------|-------|--------|
| tsu(RXD) | Receive data setup time          |     1 | -     | -     | ns     |
| tih(RXD) | Receive data hold time           |   1.5 | -     | -     | ns     |
| tsu(CRS) | Carrier sense setup time         |     1 | -     | -     | ns     |
| tih(CRS) | Carrier sense hold time          |     1 | -     | -     | ns     |
| td(TXEN) | Transmit enable valid delay time |     5 | 6     | 10.5  | ns     |
| td(TXD)  | Transmit data valid delay time   |     5 | 6     | 12    | ns     |

1. Guaranteed by characterization results.

220

Table 88 gives the list of Ethernet MAC signals for MII and Figure 56 shows the corresponding timing diagram.

Figure 57. Ethernet MII timing diagram

![Image](DS_stm32f745ie_artifacts/image_000231_5324c69b44182421a0bbaf219aa977ac5290127e353566c33f62f5b697b2845e.png)

Table 88. Dynamics characteristics: Ethernet MAC signals for MII (1)

| Symbol   | Parameter                        |   Min | Typ   | Max   | Unit   |
|----------|----------------------------------|-------|-------|-------|--------|
| tsu(RXD) | Receive data setup time          |     3 | -     | -     | ns     |
| tih(RXD) | Receive data hold time           |   1.5 | -     | -     | ns     |
| tsu(DV)  | Data valid setup time            |     0 | -     | -     | ns     |
| tih(DV)  | Data valid hold time             |   1.5 | -     | -     | ns     |
| tsu(ER)  | Error setup time                 |   1.5 | -     | -     | ns     |
| tih(ER)  | Error hold time                  |   0.5 | -     | -     | ns     |
| td(TXEN) | Transmit enable valid delay time |   6.5 | 7     | 13.5  | ns     |
| td(TXD)  | Transmit data valid delay time   |   6.5 | 7     | 13.5  | ns     |

1. Guaranteed by characterization results.

## CAN (controller area network) interface

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output alternate function characteristics (CANx\_TX and CANx\_RX).

![Image](DS_stm32f745ie_artifacts/image_000232_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 6.3.27 FMC characteristics

Unless otherwise specified, the parameters given in Table 89 to Table 102 for the FMC interface are derived from tests performed under the ambient temperature, fHCLK frequency and VDD supply voltage conditions summarized in Table 18, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output characteristics.

## Asynchronous waveforms and timings

Figure 58 through Figure 61 represent asynchronous waveforms and Table 89 through Table 96 provide the corresponding timings. The results shown in these tables are obtained with the following FMC configuration:

- AddressSetupTime = 0x1
- AddressHoldTime = 0x1
- DataSetupTime = 0x1 (except for asynchronous NWAIT mode , DataSetupTime = 0x5)
- BusTurnAroundDuration = 0x0
- Capcitive load CL = 30 pF

In all timing tables, the THCLK is the HCLK clock period

![Image](DS_stm32f745ie_artifacts/image_000233_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

220

Figure 58. Asynchronous non-multiplexed SRAM/PSRAM/NOR read waveforms

![Image](DS_stm32f745ie_artifacts/image_000234_02912c5b08923ee7de917f00a7923d9cccac777db025f2df6cc016925bdac602.png)

1. Mode 2/B, C and D only. In Mode 1, FMC\_NADV is not used.

![Image](DS_stm32f745ie_artifacts/image_000235_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

![Image](DS_stm32f745ie_artifacts/image_000236_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 89. Asynchronous non-multiplexed SRAM/PSRAM/NOR read timings (1)

| Symbol        | Parameter                             | Min         | Max         | Unit   |
|---------------|---------------------------------------|-------------|-------------|--------|
| tw(NE)        | FMC_NE low time                       | 2THCLK- 0.5 | 2 THCLK+1.5 | ns     |
| tv(NOE_NE)    | FMC_NEx low to FMC_NOE low            | 0           | 1           | ns     |
| tw(NOE)       | FMC_NOE low time                      | 2THCLK- 1   | 2THCLK+ 1   | ns     |
| th(NE_NOE)    | FMC_NOE high to FMC_NE high hold time | 0           | -           | ns     |
| tv(A_NE)      | FMC_NEx low to FMC_A valid            | -           | 0.5         | ns     |
| th(A_NOE)     | Address hold time after FMC_NOE high  | 0           | -           | ns     |
| tv(BL_NE)     | FMC_NEx low to FMC_BL valid           | -           | 0.5         | ns     |
| th(BL_NOE)    | FMC_BL hold time after FMC_NOE high   | 0           | -           | ns     |
| tsu(Data_NE)  | Data to FMC_NEx high setup time       | THCLK - 2   | -           | ns     |
| tsu(Data_NOE) | Data to FMC_NOEx high setup time      | THCLK -2    | -           | ns     |
| th(Data_NOE)  | Data hold time after FMC_NOE high     | 0           | -           | ns     |
| th(Data_NE)   | Data hold time after FMC_NEx high     | 0           | -           | ns     |
| tv(NADV_NE)   | FMC_NEx low to FMC_NADV low           | -           | 0           | ns     |
| tw(NADV)      | FMC_NADV low time                     | -           | THCLK +1    | ns     |

1. CL = 30 pF.

## Table 90. Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT timings (1)

| Symbol        | Parameter                                 | Min         | Max       | Unit   |
|---------------|-------------------------------------------|-------------|-----------|--------|
| tw(NE)        | FMC_NE low time                           | 7THCLK -1   | 7THCLK    | ns     |
| tw(NOE)       | FMC_NWE low time                          | 5THCLK -1   | 5THCLK +1 | ns     |
| tw(NWAIT)     | FMC_NWAIT low time                        | THCLK -0.5  |           | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 5THCLK +1.5 | -         | ns     |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4THCLK+1    | -         | ns     |

1. Guaranteed by characterization results.

220

Figure 59. Asynchronous non-multiplexed SRAM/PSRAM/NOR write waveforms

![Image](DS_stm32f745ie_artifacts/image_000237_5636d48bd6e004164e3608c2cbc55cb12f3c02fba23bf969767eb2f5b483d03f.png)

1. Mode 2/B, C and D only. In Mode 1, FMC\_NADV is not used.

Table 91. Asynchronous non-multiplexed SRAM/PSRAM/NOR write timings (1)

| Symbol       | Parameter                             | Min        | Max        | Unit   |
|--------------|---------------------------------------|------------|------------|--------|
| tw(NE)       | FMC_NE low time                       | 3THCLK-0.5 | 3THCLK+1.5 | ns     |
| tv(NWE_NE)   | FMC_NEx low to FMC_NWE low            | THCLK-0.5  | THCLK+ 1   | ns     |
| tw(NWE)      | FMC_NWE low time                      | THCLK-0.5  | THCLK+ 1   | ns     |
| th(NE_NWE)   | FMC_NWE high to FMC_NE high hold time | THCLK -0.5 | -          | ns     |
| tv(A_NE)     | FMC_NEx low to FMC_A valid            | -          | 0          | ns     |
| th(A_NWE)    | Address hold time after FMC_NWE high  | THCLK-0.5  | -          | ns     |
| tv(BL_NE)    | FMC_NEx low to FMC_BL valid           | -          | 0          | ns     |
| th(BL_NWE)   | FMC_BL hold time after FMC_NWE high   | THCLK-0.5  | -          | ns     |
| tv(Data_NE)  | Data to FMC_NEx low to Data valid     | -          | THCLK+ 3   | ns     |
| th(Data_NWE) | Data hold time after FMC_NWE high     | THCLK+0.5  | -          | ns     |
| tv(NADV_NE)  | FMC_NEx low to FMC_NADV low           | -          | 0          | ns     |
| tw(NADV)     | FMC_NADV low time                     | -          | THCLK+ 0.5 | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000238_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

![Image](DS_stm32f745ie_artifacts/image_000239_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 92. Asynchronous non-multiplexed SRAM/PSRAM/NOR write - NWAIT timings (1)

| Symbol        | Parameter                                 | Min        | Max        | Unit   |
|---------------|-------------------------------------------|------------|------------|--------|
| tw(NE)        | FMC_NE low time                           | 8THCLK-0.5 | 8THCLK+1.5 | ns     |
| tw(NWE)       | FMC_NWE low time                          | 6THCLK-0.5 | 6THCLK+1   | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 6THCLK-1   | -          | ns     |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4THCLK+2   | -          | ns     |

1. Guaranteed by characterization results.

Figure 60. Asynchronous multiplexed PSRAM/NOR read waveforms

![Image](DS_stm32f745ie_artifacts/image_000240_ac7ad7579a5cf6423779223c3a6a91bc6a5204e3fec62fa4da75b8219ee6931f.png)

220

Table 93. Asynchronous multiplexed PSRAM/NOR read timings (1)

| Symbol        | Parameter                                            | Min        | Max        | Unit   |
|---------------|------------------------------------------------------|------------|------------|--------|
| tw(NE)        | FMC_NE low time                                      | 3THCLK-0.5 | 3THCLK+1.5 |        |
| tv(NOE_NE)    | FMC_NEx low to FMC_NOE low                           | 2THCLK-1   | 2THCLK+0.5 |        |
| ttw(NOE)      | FMC_NOE low time                                     | THCLK-0.5  | THCLK+0.5  |        |
| th(NE_NOE)    | FMC_NOE high to FMC_NE high hold time                | 0          | -          |        |
| tv(A_NE)      | FMC_NEx low to FMC_A valid                           | -          | 0.5        |        |
| tv(NADV_NE)   | FMC_NEx low to FMC_NADV low                          | 0          | 0.5        |        |
| tw(NADV)      | FMC_NADV low time                                    | THCLK-0.5  | THCLK+1.5  |        |
| th(AD_NADV)   | FMC_AD(address) valid hold time after FMC_NADV high) | 0          | -          | ns     |
| th(A_NOE)     | Address hold time after FMC_NOE high                 | THCLK-0.5  | -          |        |
| th(BL_NOE)    | FMC_BL time after FMC_NOE high                       | 0          | -          |        |
| tv(BL_NE)     | FMC_NEx low to FMC_BL valid                          | -          | 0.5        |        |
| tsu(Data_NE)  | Data to FMC_NEx high setup time                      | THCLK-2    | -          |        |
| tsu(Data_NOE) | Data to FMC_NOE high setup time                      | THCLK-2    | -          |        |
| th(Data_NE)   | Data hold time after FMC_NEx high                    | 0          | -          |        |
| th(Data_NOE)  | Data hold time after FMC_NOE high                    | 0          | -          |        |

1. Guaranteed by characterization results.

Table 94. Asynchronous multiplexed PSRAM/NOR read-NWAIT timings (1)

| Symbol        | Parameter                                 | Min         | Max       | Unit   |
|---------------|-------------------------------------------|-------------|-----------|--------|
| tw(NE)        | FMC_NE low time                           | 8THCLK-1    | 8THCLK+2  | ns     |
| tw(NOE)       | FMC_NWE low time                          | 5THCLK-1    | 5THCLK +1 | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 5THCLK +1.5 | -         | ns     |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4THCLK+1    | -         | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000241_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000242_642b47188a6b1030f28caf4a18bc104aa09983e2a0f32a9931a80faa6f25285c.png)

Figure 61. Asynchronous multiplexed PSRAM/NOR write waveforms

![Image](DS_stm32f745ie_artifacts/image_000243_329ef72ff7e1e5b228ce6e531d10aec964699fef80d45e5e3b45395458f0b6d9.png)

Table 95. Asynchronous multiplexed PSRAM/NOR write timings (1)

| Symbol        | Parameter                                           | Min        | Max        | Unit   |
|---------------|-----------------------------------------------------|------------|------------|--------|
| tw(NE)        | FMC_NE low time                                     | 4THCLK-0.5 | 4THCLK+1.5 | ns     |
| tv(NWE_NE)    | FMC_NEx low to FMC_NWE low                          | THCLK-1    | THCLK+0.5  | ns     |
| tw(NWE)       | FMC_NWE low time                                    | 2THCLK-0.5 | 2THCLK+0.5 | ns     |
| th(NE_NWE)    | FMC_NWE high to FMC_NE high hold time               | THCLK      | -          | ns     |
| tv(A_NE)      | FMC_NEx low to FMC_A valid                          | -          | 0          | ns     |
| tv(NADV_NE)   | FMC_NEx low to FMC_NADV low                         | 0          | 0.5        | ns     |
| tw(NADV)      | FMC_NADV low time                                   | THCLK-0.5  | THCLK+ 1.5 | ns     |
| th(AD_NADV)   | FMC_AD(adress) valid hold time after FMC_NADV high) | THCLK-2    | -          | ns     |
| th(A_NWE)     | Address hold time after FMC_NWE high                | THCLK      | -          | ns     |
| th(BL_NWE)    | FMC_BL hold time after FMC_NWE high                 | THCLK-2    | -          | ns     |
| tv(BL_NE)     | FMC_NEx low to FMC_BL valid                         | -          | 0          | ns     |
| tv(Data_NADV) | FMC_NADV high to Data valid                         | -          | THCLK +2   | ns     |
| th(Data_NWE)  | Data hold time after FMC_NWE high                   | THCLK +0.5 | -          | ns     |

220

1. Guaranteed by characterization results.

Table 96. Asynchronous multiplexed PSRAM/NOR write-NWAIT timings (1)

| Symbol        | Parameter                                 | Min        | Max        | Unit   |
|---------------|-------------------------------------------|------------|------------|--------|
| tw(NE)        | FMC_NE low time                           | 9THCLK     | 9THCLK+1.5 |        |
| tw(NWE)       | FMC_NWE low time                          | 7THCLK-0.5 | 7THCLK+0.5 | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 6THCLK+2   | -          |        |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4THCLK-1   | -          |        |

1. Guaranteed by characterization results.

## Synchronous waveforms and timings

Figure 62 through Figure 65 represent synchronous waveforms and Table 97 through Table 100 provide the corresponding timings. The results shown in these tables are obtained with the following FMC configuration:

- BurstAccessMode = FMC\_BurstAccessMode\_Enable;
- MemoryType = FMC\_MemoryType\_CRAM;
- WriteBurst = FMC\_WriteBurst\_Enable;
- CLKDivision = 1;
- DataLatency = 1 for NOR flash; DataLatency = 0 for PSRAM
- CL = 30 pF on data and address lines. CL = 10 pF on FMC\_CLK unless otherwise specified.

In all timing tables, the THCLK is the HCLK clock period.

- For 2.7 V≤ VDD≤ 3.6 V, maximum FMC\_CLK = 108 MHz at CL=20 pF or 90 MHz at CL=30 pF (on FMC\_CLK).
- For 1.71 V≤ VDD&lt;2.7 V, maximum FMC\_CLK = 70 MHz at CL=10 pF (on FMC\_CLK).

![Image](DS_stm32f745ie_artifacts/image_000244_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

![Image](DS_stm32f745ie_artifacts/image_000245_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Figure 62. Synchronous multiplexed NOR/PSRAM read timings

![Image](DS_stm32f745ie_artifacts/image_000246_181db4fe70322dfdc7c2c57b06dcb01dd3e3effba50057fe0f25d4bc9a847290.png)

220

Table 97. Synchronous multiplexed NOR/PSRAM read timings (1)

| Symbol          | Parameter                                    | Min        | Max   | Unit   |
|-----------------|----------------------------------------------|------------|-------|--------|
| tw(CLK)         | FMC_CLK period                               | 2THCLK-0.5 | -     | ns     |
| td(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)          | -          | 2     | ns     |
| td(CLKH_NExH)   | FMC_CLK high to FMC_NEx high (x= 0…2)        | THCLK+0.5  | -     | ns     |
| td(CLKL-NADVL)  | FMC_CLK low to FMC_NADV low                  | -          | 1.5   | ns     |
| td(CLKL-NADVH)  | FMC_CLK low to FMC_NADV high                 | 0          | -     | ns     |
| td(CLKL-AV)     | FMC_CLK low to FMC_Ax valid (x=16…25)        | -          | 2     | ns     |
| td(CLKH-AIV)    | FMC_CLK high to FMC_Ax invalid (x=16…25)     | THCLK      | -     | ns     |
| td(CLKL-NOEL)   | FMC_CLK low to FMC_NOE low                   | -          | 2     | ns     |
| td(CLKH-NOEH)   | FMC_CLK high to FMC_NOE high                 | THCLK-0.5  | -     | ns     |
| td(CLKL-ADV)    | FMC_CLK low to FMC_AD[15:0] valid            | -          | 3     | ns     |
| td(CLKL-ADIV)   | FMC_CLK low to FMC_AD[15:0] invalid          | 0          | -     | ns     |
| tsu(ADV-CLKH)   | FMC_A/D[15:0] valid data before FMC_CLK high | 1.5        | -     | ns     |
| th(CLKH-ADV)    | FMC_A/D[15:0] valid data after FMC_CLK high  | 1          | -     | ns     |
| tsu(NWAIT-CLKH) | FMC_NWAIT valid before FMC_CLK high          | 2          | -     | ns     |
| th(CLKH-NWAIT)  | FMC_NWAIT valid after FMC_CLK high           | 3.5        | -     | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000247_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000248_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Figure 63. Synchronous multiplexed PSRAM write timings

![Image](DS_stm32f745ie_artifacts/image_000249_12df1921a065c23c2ed32692c701a3d559f4db54d9525bfee5cbe00543f25b31.png)

220

Table 98. Synchronous multiplexed PSRAM write timings (1)

| Symbol          | Parameter                                  | Min        | Max   | Unit   |
|-----------------|--------------------------------------------|------------|-------|--------|
| tw(CLK)         | FMC_CLK period                             | 2THCLK-0.5 | -     | ns     |
| td(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)        | -          | 1.5   | ns     |
| td(CLKH-NExH)   | FMC_CLK high to FMC_NEx high (x= 0…2)      | THCLK+0.5  | -     | ns     |
| td(CLKL-NADVL)  | FMC_CLK low to FMC_NADV low                | -          | 1.5   | ns     |
| td(CLKL-NADVH)  | FMC_CLK low to FMC_NADV high               | 0          | -     | ns     |
| td(CLKL-AV)     | FMC_CLK low to FMC_Ax valid (x=16…25)      | -          | 2     | ns     |
| td(CLKH-AIV)    | FMC_CLK high to FMC_Ax invalid (x=16…25)   | THCLK      | -     | ns     |
| td(CLKL-NWEL)   | FMC_CLK low to FMC_NWE low                 | -          | 1.5   | ns     |
| t(CLKH-NWEH)    | FMC_CLK high to FMC_NWE high               | THCLK-0.5  | -     | ns     |
| td(CLKL-ADV)    | FMC_CLK low to FMC_AD[15:0] valid          | -          | 3     | ns     |
| td(CLKL-ADIV)   | FMC_CLK low to FMC_AD[15:0] invalid        | 0          | -     | ns     |
| td(CLKL-DATA)   | FMC_A/D[15:0] valid data after FMC_CLK low | -          | 3.5   | ns     |
| td(CLKL-NBLL)   | FMC_CLK low to FMC_NBL low                 | 1          | -     | ns     |
| td(CLKH-NBLH)   | FMC_CLK high to FMC_NBL high               | THCLK+0.5  | -     | ns     |
| tsu(NWAIT-CLKH) | FMC_NWAIT valid before FMC_CLK high        | 2          | -     | ns     |
| th(CLKH-NWAIT)  | FMC_NWAIT valid after FMC_CLK high         | 3.5        | -     | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000250_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000251_5cb86d2b4ac0b71804a48c3ab6bea8a4a3b99e9e82bc4ff399436ed0315313f3.png)

Figure 64. Synchronous non-multiplexed NOR/PSRAM read timings

![Image](DS_stm32f745ie_artifacts/image_000252_7b67f199fc462804ba84c8960a615cd061d59907c623ea83f338d1d9fe134945.png)

Table 99. Synchronous non-multiplexed NOR/PSRAM read timings (1)

| Symbol         | Parameter                                  | Min       | Max   | Unit   |
|----------------|--------------------------------------------|-----------|-------|--------|
| tw(CLK)        | FMC_CLK period                             | 2THCLK-1  | -     |        |
| t(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)        | -         | 2.5   |        |
| td(CLKH-NExH)  | FMC_CLK high to FMC_NEx high (x= 0…2)      | THCLK+0.5 | -     |        |
| td(CLKL-NADVL) | FMC_CLK low to FMC_NADV low                | -         | 0     |        |
| td(CLKL-NADVH) | FMC_CLK low to FMC_NADV high               | 0         | -     |        |
| td(CLKL-AV)    | FMC_CLK low to FMC_Ax valid (x=16…25)      | -         | 2.5   |        |
| td(CLKH-AIV)   | FMC_CLK high to FMC_Ax invalid (x=16…25)   | THCLK     | -     | ns     |
| td(CLKL-NOEL)  | FMC_CLK low to FMC_NOE low                 | -         | 2     |        |
| td(CLKH-NOEH)  | FMC_CLK high to FMC_NOE high               | THCLK+0.5 | -     |        |
| tsu(DV-CLKH)   | FMC_D[15:0] valid data before FMC_CLK high | 1.5       | -     |        |
| th(CLKH-DV)    | FMC_D[15:0] valid data after FMC_CLK high  | 1         | -     |        |
| t(NWAIT-CLKH)  | FMC_NWAIT valid before FMC_CLK high        | 2         | -     |        |
| th(CLKH-NWAIT) | FMC_NWAIT valid after FMC_CLK high         | 3.5       | -     |        |

220

1. Guaranteed by characterization results.

Figure 65. Synchronous non-multiplexed PSRAM write timings

![Image](DS_stm32f745ie_artifacts/image_000253_b0507efd771f7550faa9529e21fc74dd3ef34666dccc51dd78b7cf6efb77d316.png)

![Image](DS_stm32f745ie_artifacts/image_000254_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

![Image](DS_stm32f745ie_artifacts/image_000255_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 100. Synchronous non-multiplexed PSRAM write timings (1)

| Symbol          | Parameter                                | Min       | Max   | Unit   |
|-----------------|------------------------------------------|-----------|-------|--------|
| t(CLK)          | FMC_CLK period                           | 2THCLK-1  | -     | ns     |
| td(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)      | -         | 2.5   | ns     |
| t(CLKH-NExH)    | FMC_CLK high to FMC_NEx high (x= 0…2)    | THCLK+0.5 | -     | ns     |
| td(CLKL-NADVL)  | FMC_CLK low to FMC_NADV low              | -         | 1.5   | ns     |
| td(CLKL-NADVH)  | FMC_CLK low to FMC_NADV high             | 0         | -     | ns     |
| td(CLKL-AV)     | FMC_CLK low to FMC_Ax valid (x=16…25)    | -         | 2.5   | ns     |
| td(CLKH-AIV)    | FMC_CLK high to FMC_Ax invalid (x=16…25) | 0         | -     | ns     |
| td(CLKL-NWEL)   | FMC_CLK low to FMC_NWE low               | -         | 1.5   | ns     |
| td(CLKH-NWEH)   | FMC_CLK high to FMC_NWE high             | THCLK+1   | -     | ns     |
| td(CLKL-Data)   | FMC_D[15:0] valid data after FMC_CLK low | -         | 3     | ns     |
| td(CLKL-NBLL)   | FMC_CLK low to FMC_NBL low               | 1.5       | -     | ns     |
| td(CLKH-NBLH)   | FMC_CLK high to FMC_NBL high             | THCLK+0.5 | -     | ns     |
| tsu(NWAIT-CLKH) | FMC_NWAIT valid before FMC_CLK high      | 2         | -     | ns     |
| th(CLKH-NWAIT)  | FMC_NWAIT valid after FMC_CLK high       | 3.5       | -     | ns     |

1. Guaranteed by characterization results.

## NAND controller waveforms and timings

Figure 66 through Figure 69 represent synchronous waveforms, and Table 101 and Table 102 provide the corresponding timings. The results shown in this table are obtained with the following FMC configuration:

- COM.FMC\_SetupTime = 0x01;
- COM.FMC\_WaitSetupTime = 0x03;
- COM.FMC\_HoldSetupTime = 0x02;
- COM.FMC\_HiZSetupTime = 0x01;
- ATT.FMC\_SetupTime = 0x01;
- ATT.FMC\_WaitSetupTime = 0x03;
- ATT.FMC\_HoldSetupTime = 0x02;
- ATT.FMC\_HiZSetupTime = 0x01;
- Bank = FMC\_Bank\_NAND;
- MemoryDataWidth = FMC\_MemoryDataWidth\_16b;
- ECC = FMC\_ECC\_Enable;
- ECCPageSize = FMC\_ECCPageSize\_512Bytes;
- TCLRSetupTime = 0;
- TARSetupTime = 0.

In all timing tables, the THCLK is the HCLK clock period.

220

Figure 66. NAND controller waveforms for read access

![Image](DS_stm32f745ie_artifacts/image_000256_5d4be0f14a4e759da2d417dfab2cf86937c4370ab7025df2e89dfe4d806f2140.png)

1. y = 7 or 15 depending on the NAND flash memory interface

Figure 67. NAND controller waveforms for write access

![Image](DS_stm32f745ie_artifacts/image_000257_c730968bd583d077652742359bb68042b593098431f9659fde792f1a6a59a716.png)

1. y = 7 or 15 depending on the NAND flash memory interface.

![Image](DS_stm32f745ie_artifacts/image_000258_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

![Image](DS_stm32f745ie_artifacts/image_000259_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Figure 68. NAND controller waveforms for common memory read access

![Image](DS_stm32f745ie_artifacts/image_000260_67cb793dd5c783cafa490512b771540f31e32dec53e39253e4691df382d7bf58.png)

Figure 69. NAND controller waveforms for common memory write access

![Image](DS_stm32f745ie_artifacts/image_000261_3ba8b87a1afb220fb7753c3ded8ab756fb8a93ea33626d2103bab1ca08f57d26.png)

Table 101. Switching characteristics for NAND flash read cycles (1)

| Symbol      | Parameter                                  | Min        | Max        | Unit   |
|-------------|--------------------------------------------|------------|------------|--------|
| tw(N0E)     | FMC_NOE low width                          | 4THCLK-0.5 | 4THCLK     |        |
| tsu(D-NOE)  | FMC_D[15-0] valid data before FMC_NOE high | 13         | -          |        |
| th(NOE-D)   | FMC_D[15-0] valid data after FMC_NOE high  | 3          | -          | ns     |
| td(ALE-NOE) | FMC_ALE valid before FMC_NOE low           | -          | 3THCLK-0.5 |        |
| th(NOE-ALE) | FMC_NWE high to FMC_ALE invalid            | 3THCLK-2   | -          |        |

1. Guaranteed by characterization results.

220

Table 102. Switching characteristics for NAND flash write cycles (1)

| Symbol      | Parameter                             | Min        | Max        | Unit   |
|-------------|---------------------------------------|------------|------------|--------|
| tw(NWE)     | FMC_NWE low width                     | 4THCLK-0.5 | 4THCLK     |        |
| tv(NWE-D)   | FMC_NWE low to FMC_D[15-0] valid      | 0          | -          |        |
| th(NWE-D)   | FMC_NWE high to FMC_D[15-0] invalid   | 3THCLK-1   | -          | ns     |
| td(D-NWE)   | FMC_D[15-0] valid before FMC_NWE high | 5THCLK-3   | -          |        |
| td(ALE-NWE) | FMC_ALE valid before FMC_NWE low      | -          | 3THCLK-0.5 |        |
| th(NWE-ALE) | FMC_NWE high to FMC_ALE invalid       | 3THCLK-2   | -          |        |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000262_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000263_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

## SDRAM waveforms and timings

- CL = 30 pF on data and address lines. CL = 10 pF on FMC\_SDCLK unless otherwise specified.

In all timing tables, the THCLK is the HCLK clock period.

- For 3.0 V≤ VDD≤ 3.6 V, maximum FMC\_SDCLK= 100 MHz at CL=20 pF (on FMC\_SDCLK).
- For 2.7 V≤ VDD≤ 3.6 V, maximum FMC\_SDCLK = 90 MHz at CL=30 pF (on FMC\_SDCLK).
- For 1.71 V≤ VDD&lt;1.9 V, maximum FMC\_SDCLK = 70 MHz at CL=10 pF (on FMC\_SDCLK).

Figure 70. SDRAM read access waveforms (CL = 1)

![Image](DS_stm32f745ie_artifacts/image_000264_81bbc21f5f17de4f36a1d447a1d1a50a6f023bd00c845b50ebfda3c4be1fbda0.png)

220

Table 103. SDRAM read timings (1)

| Symbol            | Parameter              | Min        | Max        | Unit   |
|-------------------|------------------------|------------|------------|--------|
| tw(SDCLK)         | FMC_SDCLK period       | 2THCLK-0.5 | 2THCLK+0.5 | ns     |
| tsu(SDCLKH _Data) | Data input setup time  | 3.5        | -          | ns     |
| th(SDCLKH_Data)   | Data input hold time   | 1.5        | -          | ns     |
| td(SDCLKL_Add)    | Address valid time     | -          | 4          | ns     |
| td(SDCLKL- SDNE)  | Chip select valid time | -          | 0.5        | ns     |
| th(SDCLKL_SDNE)   | Chip select hold time  | 0          | -          | ns     |
| td(SDCLKL_SDNRAS) | SDNRAS valid time      | -          | 0.5        | ns     |
| th(SDCLKL_SDNRAS) | SDNRAS hold time       | 0          | -          | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS valid time      | -          | 0.5        | ns     |
| th(SDCLKL_SDNCAS) | SDNCAS hold time       | 0          | -          | ns     |

1. Guaranteed by characterization results.

Table 104. LPSDR SDRAM read timings (1)

| Symbol            | Parameter              | Min        | Max        | Unit   |
|-------------------|------------------------|------------|------------|--------|
| tW(SDCLK)         | FMC_SDCLK period       | 2THCLK-0.5 | 2THCLK+0.5 | ns     |
| tsu(SDCLKH_Data)  | Data input setup time  | 3          | -          | ns     |
| th(SDCLKH_Data)   | Data input hold time   | 1.5        | -          | ns     |
| td(SDCLKL_Add)    | Address valid time     | -          | 3.5        | ns     |
| td(SDCLKL_SDNE)   | Chip select valid time | -          | 0.5        | ns     |
| th(SDCLKL_SDNE)   | Chip select hold time  | 0          | -          | ns     |
| td(SDCLKL_SDNRAS  | SDNRAS valid time      | -          | 0.5        | ns     |
| th(SDCLKL_SDNRAS) | SDNRAS hold time       | 0          | -          | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS valid time      | -          | 0.5        | ns     |
| th(SDCLKL_SDNCAS) | SDNCAS hold time       | 0          | -          | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000265_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000266_e711864e7fc332fe71c92a8329750ad7c87315e6162b6f07bac75e28778a5f74.png)

Figure 71. SDRAM write access waveforms

![Image](DS_stm32f745ie_artifacts/image_000267_2fa79a3b503ba9b3437210147f835a402ba8834077f70a802072cc06c8beb57f.png)

Table 105. SDRAM write timings (1)

| Symbol            | Parameter              | Min        | Max        | Unit   |
|-------------------|------------------------|------------|------------|--------|
| tw(SDCLK)         | FMC_SDCLK period       | 2THCLK-0.5 | 2THCLK+0.5 | ns     |
| td(SDCLKL _Data)  | Data output valid time | -          | 2          | ns     |
| th(SDCLKL _Data)  | Data output hold time  | 0.5        | -          | ns     |
| td(SDCLKL_Add)    | Address valid time     | -          | 4          | ns     |
| td(SDCLKL_SDNWE)  | SDNWE valid time       | -          | 0.5        | ns     |
| th(SDCLKL_SDNWE)  | SDNWE hold time        | 0          | -          | ns     |
| td(SDCLKL_ SDNE)  | Chip select valid time | -          | 0.5        | ns     |
| th(SDCLKL-_SDNE)  | Chip select hold time  | 0          | -          | ns     |
| td(SDCLKL_SDNRAS) | SDNRAS valid time      | -          | 0.5        | ns     |
| th(SDCLKL_SDNRAS) | SDNRAS hold time       | 0          | -          | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS valid time      | -          | 0.5        | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS hold time       | 0          | -          | ns     |

1. Guaranteed by characterization results.

220

Table 106. LPSDR SDRAM write timings (1)

| Symbol            | Parameter              | Min        | Max        | Unit   |
|-------------------|------------------------|------------|------------|--------|
| tw(SDCLK)         | FMC_SDCLK period       | 2THCLK-0.5 | 2THCLK+0.5 | ns     |
| td(SDCLKL _Data)  | Data output valid time | -          | 4          | ns     |
| th(SDCLKL _Data)  | Data output hold time  | 0          | -          | ns     |
| td(SDCLKL_Add)    | Address valid time     | -          | 3.5        | ns     |
| td(SDCLKL-SDNWE)  | SDNWE valid time       | -          | 0.5        | ns     |
| th(SDCLKL-SDNWE)  | SDNWE hold time        | 0          | -          | ns     |
| td(SDCLKL- SDNE)  | Chip select valid time | -          | 0.5        | ns     |
| th(SDCLKL- SDNE)  | Chip select hold time  | 0          | -          | ns     |
| td(SDCLKL-SDNRAS) | SDNRAS valid time      | -          | 0.5        | ns     |
| th(SDCLKL-SDNRAS) | SDNRAS hold time       | 0          | -          | ns     |
| td(SDCLKL-SDNCAS) | SDNCAS valid time      | -          | 0.5        | ns     |
| td(SDCLKL-SDNCAS) | SDNCAS hold time       | 0          | -          | ns     |

1. Guaranteed by characterization results.

## 6.3.28 Quad-SPI interface characteristics

Unless otherwise specified, the parameters given in Table 107 and Table 108 for Quad-SPI are derived from tests performed under the ambient temperature, fAHB frequency and VDD supply voltage conditions summarized in Table 18: General operating conditions, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 20 pF
- Measurement points are done at CMOS levels: 0.5 ₓ VDD

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output alternate function characteristics.

Table 107. Quad-SPI characteristics in SDR mode (1)

| Symbol     | Parameter                | Conditions                | Min   | Typ   |   Max | Unit   |
|------------|--------------------------|---------------------------|-------|-------|-------|--------|
| Fck1/t(CK) | Quad-SPI clock frequency | 2.7 V≤ VDD<3.6 V CL=20 pF | -     | -     |   108 | MHz    |
| Fck1/t(CK) | Quad-SPI clock frequency | 1.71 V<VDD<3.6 V CL=15 pF | -     | -     |   100 | MHz    |

![Image](DS_stm32f745ie_artifacts/image_000268_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000269_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 107. Quad-SPI characteristics (continued)in SDR mode (1) (continued)

| Symbol   | Parameter                        | Conditions       | Min        | Typ   | Max       | Unit   |
|----------|----------------------------------|------------------|------------|-------|-----------|--------|
| tw(CKH)  | Quad-SPI clock high and low time | -                | t(CK)/2 -1 | -     | t(CK)/2   | ns     |
| tw(CKL)  | Quad-SPI clock high and low time | -                | t(CK)/2    | -     | t(CK)/2+1 | ns     |
| ts(IN)   | Data input setup time            | -                | 1          | -     | -         | ns     |
| th(IN)   | Data input hold time             | -                | 3          | -     | -         | ns     |
| tv(OUT)  | Data output valid time           | 2.7 V<VDD<3.6 V  | -          | 1.5   | 3         | ns     |
| tv(OUT)  | Data output valid time           | 1.71 V<VDD<3.6 V | -          | 1.5   | 4         | ns     |
| th(OUT)  | Data output hold time            | -                | 0          | -     | -         | ns     |

1. Guaranteed by characterization results.

Table 108. Quad-SPI characteristics in DDR mode (1)

| Symbol             | Parameter                        | Conditions                | Min          | Typ           | Max           | Unit   |
|--------------------|----------------------------------|---------------------------|--------------|---------------|---------------|--------|
| Fck1/t(CK)         | Quad-SPI clock frequency         | 2.7 V<VDD<3.6 V CL=20 pF  | -            | -             | 80            | MHz    |
| Fck1/t(CK)         |                                  | 1.8 V<VDD<3.6 V CL=15 pF  | -            | -             | 80            | MHz    |
| Fck1/t(CK)         |                                  | 1.71 V<VDD<3.6 V CL=10 pF | -            | -             | 80            | MHz    |
| tw(CKH)            | Quad-SPI clock high and low time | -                         | t(CK)/2 -1   | -             | t(CK)/2       | ns     |
| tw(CKL)            | Quad-SPI clock high and low time | -                         | t(CK)/2      | -             | t(CK)/2+ 1    | ns     |
| ts(IN), tsf(IN)    | Data input setup time            | 2.7 V<VDD<3.6 V           | 1.5          | -             | -             | ns     |
| ts(IN), tsf(IN)    | Data input setup time            | 1.71 V<VDD<2 V            | 0.75         | -             | -             | ns     |
| thr(IN), thf(IN)   | Data input hold time             | 2.7 V<VDD<3.6 V           | 3.5          | -             | -             | ns     |
| thr(IN), thf(IN)   | Data input hold time             | 1.71 V<VDD<2 V            | 4.5          |               |               | ns     |
| tvr(OUT), tvf(OUT) | Data output valid time           | 2.7 V<VDD<3.6 V           | -            | 8             | 10.5          | ns     |
| tvr(OUT), tvf(OUT) | Data output valid time           | 1.71 V<VDD<3.6 V DHHC=0   | -            | 8             | 14.5          | ns     |
| tvr(OUT), tvf(OUT) | Data output valid time           | DHHC=1 Pres=1, 2...       | -            | Thclk/2 +1.75 | Thclk/2 +2.25 | ns     |
| thr(OUT), thf(OUT) | Data output hold time            | DHHC=0                    | 7.5          | -             | -             | ns     |
| thr(OUT), thf(OUT) | Data output hold time            | DHHC=1 Pres=1, 2...       | Thclk/2 +1.5 | -             | -             | ns     |

1. Guaranteed by characterization results.

220

Figure 72. Quad-SPI timing diagram - SDR mode

![Image](DS_stm32f745ie_artifacts/image_000270_f7326db17ce83f2ff59bb3508894e98d3a3048f91d104abe8b855022cbcf846d.png)

Figure 73. Quad-SPI timing diagram - DDR mode

![Image](DS_stm32f745ie_artifacts/image_000271_275499c4e00722ee84158a7481b91bfe643b72e275e2f826f28693db1a7afafe.png)

## 6.3.29 Camera interface (DCMI) timing specifications

Unless otherwise specified, the parameters given in Table 109 for DCMI are derived from tests performed under the ambient temperature, fHCLK frequency and VDD supply voltage summarized in Table 18, with the following configuration:

- DCMI\_PIXCLK polarity: falling
- DCMI\_VSYNC and DCMI\_HSYNC polarity: high
- Data formats: 14 bits

Table 109. DCMI characteristics (1)

| Symbol                | Parameter                              | Min   | Max   | Unit   |
|-----------------------|----------------------------------------|-------|-------|--------|
| -                     | Frequency ratio DCMI_PIXCLK/fHCLK      | -     | 0.4   |        |
| DCMI_PIXCLK           | Pixel clock input                      | -     | 54    | MHz    |
| DPixel                | Pixel clock input duty cycle           | 30    | 70    | %      |
| tsu(DATA)             | Data input setup time                  | 3.5   | -     | ns     |
| th(DATA)              | Data input hold time                   | 0     | -     | ns     |
| tsu(HSYNC) tsu(VSYNC) | DCMI_HSYNC/DCMI_VSYNC input setup time | 2.5   | -     | ns     |
| th(HSYNC) th(VSYNC)   | DCMI_HSYNC/DCMI_VSYNC input hold time  | 0     | -     | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f745ie_artifacts/image_000272_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

Figure 74. DCMI timing diagram

![Image](DS_stm32f745ie_artifacts/image_000273_52e0c3c609511e90ee7eacb8577e8a98a047a6467ed7a25ff6d5f7761e34e6e7.png)

## 6.3.30 LCD-TFT controller (LTDC) characteristics

Unless otherwise specified, the parameters given in Table 110 for LCD-TFT are derived from tests performed under the ambient temperature, fHCLK frequency and VDD supply voltage summarized in Table 18, with the following configuration:

- LCD\_CLK polarity: high
- LCD\_DE polarity : low
- LCD\_VSYNC and LCD\_HSYNC polarity: high
- Pixel formats: 24 bits

![Image](DS_stm32f745ie_artifacts/image_000274_e711864e7fc332fe71c92a8329750ad7c87315e6162b6f07bac75e28778a5f74.png)

Table 110. LTDC characteristics (1)

| Symbol            | Parameter                        | Min             | Max           | Unit   |
|-------------------|----------------------------------|-----------------|---------------|--------|
| fCLK              | LTDC clock output frequency      | -               | 83            | MHz    |
| DCLK              | LTDC clock output duty cycle     | 45              | 55            | %      |
| tw(CLKH) tw(CLKL) | Clock High time, low time        | tw(CLK)/2 - 0.5 | tw(CLK)/2+0.5 | ns     |
| tv(DATA)          | Data output valid time           | -               | 6             | ns     |
| th(DATA)          | Data output hold time            | 2               | -             | ns     |
| tv(HSYNC)         | HSYNC/VSYNC/DE output valid time | -               | 3             | ns     |
| tv(VSYNC)         | HSYNC/VSYNC/DE output valid time | -               | 3             | ns     |
| tv(DE)            | HSYNC/VSYNC/DE output valid time | -               | 3             | ns     |
| th(HSYNC)         | HSYNC/VSYNC/DE output hold time  | 0.5             | -             | ns     |
| th(VSYNC)         | HSYNC/VSYNC/DE output hold time  | 0.5             | -             | ns     |
| th(DE)            | HSYNC/VSYNC/DE output hold time  | 0.5             | -             | ns     |

1. Guaranteed by characterization results.

220

Figure 75. LCD-TFT horizontal timing diagram

![Image](DS_stm32f745ie_artifacts/image_000275_a9cd5da1366e30f0a42c47ef545d0c85315b23852163cfe42b0c955730c4edc3.png)

Figure 76. LCD-TFT vertical timing diagram

![Image](DS_stm32f745ie_artifacts/image_000276_e5d5890e5823b4cf753070c0f47f25de0a24c7c30abfe10fd5fb4ce7a4cf79a5.png)

![Image](DS_stm32f745ie_artifacts/image_000277_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 6.3.31 SD/SDIO MMC card host interface (SDMMC) characteristics

Unless otherwise specified, the parameters given in Table 111 for the SDIO/MMC interface are derived from tests performed under the ambient temperature, fPCLK2 frequency and VDD supply voltage conditions summarized in Table 18, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.17: I/O port characteristics for more details on the input/output characteristics.

Figure 77. SDIO high-speed mode

![Image](DS_stm32f745ie_artifacts/image_000278_571526a8862fcd46012fda2e4d99c2baf69255383fbe7748c7257d3a30a34c9c.png)

Figure 78. SD default mode

![Image](DS_stm32f745ie_artifacts/image_000279_607a21ba691d3724c7be7d2caeac882d6345ab187369b49f299517da58f2a8e8.png)

![Image](DS_stm32f745ie_artifacts/image_000280_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

220

Table 111. Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V (1)

| Symbol                                                  | Parameter                                               | Conditions                                              | Min                                                     | Typ                                                     | Max                                                     | Unit                                                    |
|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| fPP                                                     | Clock frequency in data transfer mode                   | -                                                       | 0                                                       | -                                                       | 50                                                      | MHz                                                     |
| -                                                       | SDMMC_CK/fPCLK2 frequency ratio                         | -                                                       | -                                                       | -                                                       | 8/3                                                     | -                                                       |
| tW(CKL)                                                 | Clock low time                                          | fpp =50 MHz                                             | 9.5                                                     | 10.5                                                    | -                                                       | ns                                                      |
| tW(CKH)                                                 | Clock high time                                         | fpp =50 MHz                                             | 8.5                                                     | 9.5                                                     | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  |
| tISU                                                    | Input setup time HS                                     | fpp =50 MHz                                             | 2.5                                                     | -                                                       | -                                                       | ns                                                      |
| tIH                                                     | Input hold time HS                                      | fpp =50 MHz                                             | 3                                                       | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode |
| tOV                                                     | Output valid time HS                                    | fpp =50 MHz                                             | -                                                       | 11.5                                                    | 12                                                      | ns                                                      |
| tOH                                                     | Output hold time HS                                     | fpp =50 MHz                                             | 10.5                                                    | -                                                       | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     |
| tISUD                                                   | Input setup time SD                                     | fpp =25 MHz                                             | 2                                                       | -                                                       | -                                                       | ns                                                      |
| tIHD                                                    | Input hold time SD                                      | fpp =25 MHz                                             | 4                                                       | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    |
| tOVD                                                    | Output valid default time SD                            | fpp =25 MHz                                             | -                                                       | 1.5                                                     | 2                                                       | ns                                                      |
| tOHD                                                    | Output hold default time SD                             | fpp =25 MHz                                             | 0.5                                                     | -                                                       | -                                                       | ns                                                      |

1. Guaranteed by characterization results,.

Table 112. Dynamic characteristics: eMMC characteristics, VDD=1.71V to 1.9V (1)(2)

| Symbol                                         | Parameter                                      | Conditions                                     | Min                                            | Typ                                            | Max                                            | Unit                                           |
|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|
| fPP                                            | Clock frequency in data transfer mode          | -                                              | 0                                              | -                                              | 50                                             | MHz                                            |
| -                                              | SDMMC_CK/fPCLK2 frequency ratio                | -                                              | -                                              | -                                              | 8/3                                            | -                                              |
| tW(CKL)                                        | Clock low time                                 | fpp =50 MHz                                    | 9.5                                            | 10.5                                           | -                                              | ns                                             |
| tW(CKH)                                        | Clock high time                                | fpp =50 MHz                                    | 8.5                                            | 9.5                                            | -                                              | ns                                             |
| CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  |
| tISU                                           | Input setup time HS                            | fpp =50 MHz                                    | 0.5                                            | -                                              | -                                              | ns                                             |
| tIH                                            | Input hold time HS                             | fpp =50 MHz                                    | 3.5                                            | -                                              | -                                              | ns                                             |
| CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode |
| tOV                                            | Output valid time HS                           | fpp =50 MHz                                    | -                                              | 12                                             | 12.5                                           | ns                                             |
| tOH                                            | Output hold time HS                            | fpp =50 MHz                                    | 11                                             | -                                              | -                                              | ns                                             |

1. Guaranteed by characterization results.

2. Cload = 20 pF.

![Image](DS_stm32f745ie_artifacts/image_000281_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 7 Package information

In order to meet environmental requirements, ST offers these devices in different grades of ECOPACK ® packages, depending on their level of environmental compliance. ECOPACK ® specifications, grade definitions and product status are available at: www.st.com. ECOPACK ® is an ST trademark.

## 7.1 Device marking

Refer to technical note "Reference device marking schematics for STM32 microcontrollers and microprocessors" (TN1433) available on www.st.com, for the location of pin 1 / ball A1 as well as the location and orientation of the marking areas versus pin 1 / ball A1.

Parts marked as "ES", "E" or accompanied by an engineering sample notification letter, are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

A WLCSP simplified marking example (if any) is provided in the corresponding package information subsection.

![Image](DS_stm32f745ie_artifacts/image_000282_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

244

## 7.2 LQFP100, 14 x 14 mm low-profile quad flat package information

Figure 79. LQFP100, 14 x 14 mm 100-pin low-profile quad flat package outline

![Image](DS_stm32f745ie_artifacts/image_000283_4f8c2b075a8bc62579eef135c363556ee4893c7196e22e0a50016f06bbdfd51a.png)

1. Drawing is not to scale.

Table 113. LQPF100, 14 x 14 mm 100-pin low-profile quad flat package mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | -                   | -                   | 1.600               | -                  | -                  | 0.0630             |
| A1       | 0.050               | -                   | 0.150               | 0.0020             | -                  | 0.0059             |
| A2       | 1.350               | 1.400               | 1.450               | 0.0531             | 0.0551             | 0.0571             |
| b        | 0.170               | 0.220               | 0.270               | 0.0067             | 0.0087             | 0.0106             |
| c        | 0.090               | -                   | 0.200               | 0.0035             | -                  | 0.0079             |
| D        | 15.800              | 16.000              | 16.200              | 0.6220             | 0.6299             | 0.6378             |
| D1       | 13.800              | 14.000              | 14.200              | 0.5433             | 0.5512             | 0.5591             |
| D3       | -                   | 12.000              | -                   | -                  | 0.4724             | -                  |
| E        | 15.800              | 16.000              | 16.200              | 0.6220             | 0.6299             | 0.6378             |

![Image](DS_stm32f745ie_artifacts/image_000284_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

![Image](DS_stm32f745ie_artifacts/image_000285_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 113. LQPF100, 14 x 14 mm 100-pin low-profile quad flat package mechanical data (continued)

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| E1       | 13.800              | 14.000              | 14.200              | 0.5433             | 0.5512             | 0.5591             |
| E3       | -                   | 12.000              | -                   | -                  | 0.4724             | -                  |
| e        | -                   | 0.500               | -                   | -                  | 0.0197             | -                  |
| L        | 0.450               | 0.600               | 0.750               | 0.0177             | 0.0236             | 0.0295             |
| L1       | -                   | 1.000               | -                   | -                  | 0.0394             | -                  |
| k        | 0°                  | 3.5°                | 7°                  | 0°                 | 3.5°               | 7°                 |
| ccc      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 80. LQFP100, 14 x 14 mm, 100-pin low-profile quad flat package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000286_134c38b6ea6d582779b2c0411f87c17e8399a9b2c913f443cd47f2acca054645.png)

1. Dimensions are expressed in millimeters.

244

## 7.3 TFBGA100, 8 x 8 x 0.8 mm thin fine-pitch ball grid array package information

Figure 81. TFBGA100, 8 × 8 × 0.8 mm thin fine-pitch ball grid array package outline

![Image](DS_stm32f745ie_artifacts/image_000287_0e65b1cf1f29e07e2517afc230fc0a73e26c7f86a798c89b57b8b59dc43d1e6f.png)

1. Drawing is not to scale.

Table 114. TFBGA100, 8 x 8 × 0.8 mm thin fine-pitch ball grid array package mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | -                   | -                   | 1.100               | -                  | -                  | 0.0433             |
| A1       | 0.150               | -                   | -                   | 0.0059             | -                  | -                  |
| A2       | -                   | 0.760               | -                   | -                  | 0.0299             | -                  |
| b        | 0.350               | 0.400               | 0.450               | 0.0138             | 0.0157             | 0.0177             |

![Image](DS_stm32f745ie_artifacts/image_000288_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

![Image](DS_stm32f745ie_artifacts/image_000289_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 114. TFBGA100, 8 x 8 × 0.8 mm thin fine-pitch ball grid array package mechanical data (continued)

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| D        | 7.850               | 8.000               | 8.150               | 0.3091             | 0.3150             | 0.3209             |
| D1       | -                   | 7.200               |                     | -                  | 0.2835             | -                  |
| E        | 7.850               | 8.000               | 8.150               | 0.3091             | 0.3150             | 0.3209             |
| E1       | -                   | 7.200               | -                   | -                  | 0.2835             | -                  |
| e        | -                   | 0.800               | -                   | -                  | 0.0315             | -                  |
| F        | -                   | 0.400               | -                   | -                  | 0.0157             | -                  |
| G        | -                   | 0.400               | -                   | -                  | 0.0157             | -                  |
| ddd      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| eee      | -                   | -                   | 0.150               | -                  | -                  | 0.0059             |
| fff      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
1. Dimensions are expressed in millimeters.

Figure 82. TFBGA100, 8 x 8 x 0.8 mm thin fine-pitch ball grid array package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000290_e6bbd304904bb7478f41dc14c350da2b19eb01fd516586f0ed6d8434b70c28f2.png)

244

Table 115. TFBGA100 recommended PCB design rules (0.8 mm pitch BGA)

| Dimension         | Recommended values                                              |
|-------------------|-----------------------------------------------------------------|
| Pitch             | 0.8                                                             |
| Dpad              | 0.400 mm                                                        |
| Dsm               | 0.470 mm typ (depends on the soldermask registration tolerance) |
| Stencil opening   | 0.400 mm                                                        |
| Stencil thickness | Between 0.100 mm and 0.125 mm                                   |
| Pad trace width   | 0.120 mm                                                        |

![Image](DS_stm32f745ie_artifacts/image_000291_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 7.4 WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package information

Figure 83. WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package outline

![Image](DS_stm32f745ie_artifacts/image_000292_97a365f6d64fe11e77c6acf82b9b475a3f744a3fd97da102739155e099971e25.png)

1. Drawing is not to scale.

Table 116. WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package mechanical data

| Symbol   | millimeters - Min   |   millimeters - Typ | millimeters - Max   | inches (1) - Min   |   inches (1) - Typ | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | 0.525               |               0.555 | 0.585               | 0.0207             |             0.0219 | 0.0230             |
| A1       | -                   |               0.175 | -                   | -                  |             0.0069 | -                  |

![Image](DS_stm32f745ie_artifacts/image_000293_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

244

Table 116. WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package mechanical data (continued)

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A2       | -                   | 0.380               | -                   | -                  | 0.0150             | -                  |
| A3 (2)   | -                   | 0.025               | -                   | -                  | 0.0010             | -                  |
| b (3)    | 0.220               | 0.250               | 0.280               | 0.0087             | 0.0098             | 0.0110             |
| D        | 4.504               | 4.539               | 4.574               | 0.1773             | 0.1787             | 0.1801             |
| E        | 5.814               | 5.849               | 5.884               | 0.2289             | 0.2303             | 0.2317             |
| e        | -                   | 0.400               | -                   | -                  | 0.0157             | -                  |
| e1       | -                   | 4.000               | -                   | -                  | 0.1575             | -                  |
| e2       | -                   | 4.800               | -                   | -                  | 0.1890             | -                  |
| F        | -                   | 0.2695              | -                   | -                  | 0.0106             | -                  |
| G        | -                   | 0.5245              | -                   | -                  | 0.0206             | -                  |
| aaa      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| bbb      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| ccc      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| ddd      | -                   | -                   | 0.050               | -                  | -                  | 0.0020             |
| eee      | -                   | -                   | 0.050               | -                  | -                  | 0.0020             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
2. Back side coating.
3. Dimension is measured at the maximum bump diameter parallel to primary datum Z.

Figure 84. WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000294_b96978d2867c124ae314b9aa6f148e2ac1b17d9a5e0fd3830ade9177e251d921.png)

![Image](DS_stm32f745ie_artifacts/image_000295_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

![Image](DS_stm32f745ie_artifacts/image_000296_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 117. WLCSP143 recommended PCB design rules

| Dimension         | Recommended values                                               |
|-------------------|------------------------------------------------------------------|
| Pitch             | 0.4                                                              |
| Dpad              | 0.225 mm                                                         |
| Dsm               | 0.290 mm typ. (depends on the soldermask registration tolerance) |
| Stencil opening   | 0.250 mm                                                         |
| Stencil thickness | 0.100 mm                                                         |

## Marking of engineering samples

The following figure gives an example of topside marking orientation versus ball A1 identifier location.

Figure 85. WLCSP143, 0.4 mm pitch wafer level chip scale package top view example

![Image](DS_stm32f745ie_artifacts/image_000297_4367c98ba7f0578ac057c111a43e36d48068c5d8c0e31b21c64a89bf4a93b9fa.png)

1. Parts marked as "ES", "E" or accompanied by an Engineering Sample notification letter, are not yet qualified and therefore not yet ready to be used in production and any consequences deriving from such usage will not be at ST charge. In no event, ST will be liable for any customer usage of these engineering samples in production. ST Quality has to be contacted prior to any decision to use these Engineering samples to run qualification activity.

244

## 7.5 LQFP144, 20 x 20 mm low-profile quad flat package information

Figure 86. LQFP144, 20 x 20 mm, 144-pin low-profile quad flat package outline

![Image](DS_stm32f745ie_artifacts/image_000298_533cf138f512e40a31c297801cad0a58a6f6833f795f50a16818b83678961be6.png)

1. Drawing is not to scale.

Table 118. LQFP144, 20 x 20 mm, 144-pin low-profile quad flat package mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   |   millimeters - Max | inches (1) - Min   | inches (1) - Typ   |   inches (1) - Max |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | -                   | -                   |               1.600 | -                  | -                  |             0.0630 |
| A1       | 0.050               | -                   |               0.150 | 0.0020             | -                  |             0.0059 |
| A2       | 1.350               | 1.400               |               1.450 | 0.0531             | 0.0551             |             0.0571 |
| b        | 0.170               | 0.220               |               0.270 | 0.0067             | 0.0087             |             0.0106 |
| c        | 0.090               | -                   |               0.200 | 0.0035             | -                  |             0.0079 |
| D        | 21.800              | 22.000              |              22.200 | 0.8583             | 0.8661             |              0.874 |

![Image](DS_stm32f745ie_artifacts/image_000299_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

![Image](DS_stm32f745ie_artifacts/image_000300_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 118. LQFP144, 20 x 20 mm, 144-pin low-profile quad flat package mechanical data (continued)

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| D1       | 19.800              | 20.000              | 20.200              | 0.7795             | 0.7874             | 0.7953             |
| D3       | -                   | 17.500              | -                   | -                  | 0.689              | -                  |
| E        | 21.800              | 22.000              | 22.200              | 0.8583             | 0.8661             | 0.8740             |
| E1       | 19.800              | 20.000              | 20.200              | 0.7795             | 0.7874             | 0.7953             |
| E3       | -                   | 17.500              | -                   | -                  | 0.6890             | -                  |
| e        | -                   | 0.500               | -                   | -                  | 0.0197             | -                  |
| L        | 0.450               | 0.600               | 0.750               | 0.0177             | 0.0236             | 0.0295             |
| L1       | -                   | 1.000               | -                   | -                  | 0.0394             | -                  |
| k        | 0°                  | 3.5°                | 7°                  | 0°                 | 3.5°               | 7°                 |
| ccc      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 87. LQFP144, 20 x 20 mm, 144-pin low-profile quad flat package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000301_af05680f71e75dc0e00c286250bdcb235a45e8fbf1aed979137a9c7e00e38ee2.png)

1. Dimensions are expressed in millimeters.

244

## 7.6 LQFP176, 24 x 24 mm low-profile quad flat package information

Figure 88. LQFP176, 24 x 24 mm, 176-pin low-profile quad flat package outline

![Image](DS_stm32f745ie_artifacts/image_000302_e40eaf9f12eb2a48275502a6d8067d354ddc3e767daad41e9dc96b81bc69949e.png)

1. Drawing is not to scale.

Table 119. LQFP176, 24 x 24 mm, 176-pin low-profile quad flat package mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   |   millimeters - Max | inches (1) - Min   | inches (1) - Typ   |   inches (1) - Max |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | -                   | -                   |               1.600 | -                  | -                  |             0.0630 |
| A1       | 0.050               | -                   |               0.150 | 0.0020             | -                  |             0.0059 |
| A2       | 1.350               | -                   |               1.450 | 0.0531             | -                  |             0.0060 |
| b        | 0.170               | -                   |               0.270 | 0.0067             | -                  |             0.0106 |
| C        | 0.090               | -                   |               0.200 | 0.0035             | -                  |             0.0079 |
| D        | 23.900              | -                   |              24.100 | 0.9409             | -                  |             0.9488 |

![Image](DS_stm32f745ie_artifacts/image_000303_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

![Image](DS_stm32f745ie_artifacts/image_000304_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 119. LQFP176, 24 x 24 mm, 176-pin low-profile quad flat package mechanical data (continued)

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| E        | 23.900              | -                   | 24.100              | 0.9409             | -                  | 0.9488             |
| e        | -                   | 0.500               | -                   | -                  | 0.0197             | -                  |
| HD       | 25.900              | -                   | 26.100              | 1.0200             | -                  | 1.0276             |
| HE       | 25.900              | -                   | 26.100              | 1.0200             | -                  | 1.0276             |
| L        | 0.450               | -                   | 0.750               | 0.0177             | -                  | 0.0295             |
| L1       | -                   | 1.000               | -                   | -                  | 0.0394             | -                  |
| ZD       | -                   | 1.250               | -                   | -                  | 0.0492             | -                  |
| ZE       | -                   | 1.250               | -                   | -                  | 0.0492             | -                  |
| ccc      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |
| k        | 0 °                 | -                   | 7 °                 | 0 °                | -                  | 7 °                |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

244

Figure 89. LQFP176, 24 x 24 mm, 176-pin low-profile quad flat package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000305_a1ade5df24397312c0b4ec10c0f92a4927659f1973e97d89a73fb8f0be185028.png)

1. Dimensions are expressed in millimeters.

![Image](DS_stm32f745ie_artifacts/image_000306_9a60017415485f7bb7190457a5b2d22d7b2fb54f77499fb1d844cec1193b39fa.png)

## 7.7 LQFP208, 28 x 28 mm low-profile quad flat package information

Figure 90. LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package outline

![Image](DS_stm32f745ie_artifacts/image_000307_b0954f7f540ac90237eec29d71b84561cb1cdb82e0411a6f909bfe5ebd15b8a5.png)

1. Drawing is not to scale.

Table 120. LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   |   millimeters - Max | inches (1) - Min   | inches (1) - Typ   |   inches (1) - Max |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | -                   | -                   |               1.600 | --                 | -                  |             0.0630 |
| A1       | 0.050               | -                   |               0.150 | 0.0020             | -                  |             0.0059 |
| A2       | 1.350               | 1.400               |               1.450 | 0.0531             | 0.0551             |             0.0571 |

![Image](DS_stm32f745ie_artifacts/image_000308_beee0a09032b14ade93f1b0fb191d274cf122fa51cc3e7fc4dca8a513a54700d.png)

244

Table 120. LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package mechanical data (continued)

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| b        | 0.170               | 0.220               | 0.270               | 0.0067             | 0.0087             | 0.0106             |
| c        | 0.090               | -                   | 0.200               | 0.0035             | -                  | 0.0079             |
| D        | 29.800              | 30.000              | 30.200              | 1.1732             | 1.1811             | 1.1890             |
| D1       | 27.800              | 28.000              | 28.200              | 1.0945             | 1.1024             | 1.1102             |
| D3       | -                   | 25.500              | -                   | -                  | 1.0039             | -                  |
| E        | 29.800              | 30.000              | 30.200              | 1.1732             | 1.1811             | 1.1890             |
| E1       | 27.800              | 28.000              | 28.200              | 1.0945             | 1.1024             | 1.1102             |
| E3       | -                   | 25.500              | -                   | -                  | 1.0039             | -                  |
| e        | -                   | 0.500               | -                   | -                  | 0.0197             | -                  |
| L        | 0.450               | 0.600               | 0.750               | 0.0177             | 0.0236             | 0.0295             |
| L1       | -                   | 1.000               | -                   | -                  | 0.0394             | -                  |
| k        | 0°                  | 3.5°                | 7.0°                | 0°                 | 3.5°               | 7.0°               |
| ccc      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

![Image](DS_stm32f745ie_artifacts/image_000309_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000310_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Figure 91. LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000311_7a986f32c5c0236685a56004033ad7d497f27a2920fb15c59d93696cd03f29bf.png)

1. Dimensions are expressed in millimeters.

244

## 7.8 UFBGA 176+25, 10 x 10 x 0.65 mm ultra thin-pitch ball grid array package information

Figure 92. UFBGA 176+25, 10 × 10 × 0.65 mm ultra thin fine-pitch ball grid array package outline

![Image](DS_stm32f745ie_artifacts/image_000312_7527adf3fc20640764510421c1e12117dbd3bd6d9cd86d75037bcb4fc0fb4007.png)

1. Drawing is not to scale.

Table 121. UFBGA 176+25, 10 × 10 × 0.65 mm ultra thin fine-pitch ball grid array package mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | 0.460               | 0.530               | 0.600               | 0.0181             | 0.0209             | 0.0236             |
| A1       | 0.050               | 0.080               | 0.110               | 0.002              | 0.0031             | 0.0043             |
| A2       | 0.400               | 0.450               | 0.500               | 0.0157             | 0.0177             | 0.0197             |
| b        | 0.230               | 0.280               | 0.330               | 0.0091             | 0.0110             | 0.0130             |
| D        | 9.950               | 10.000              | 10.050              | 0.3917             | 0.3937             | 0.3957             |
| E        | 9.950               | 10.000              | 10.050              | 0.3917             | 0.3937             | 0.3957             |
| e        | -                   | 0.650               | -                   | -                  | 0.0256             | -                  |
| F        | 0.400               | 0.450               | 0.500               | 0.0157             | 0.0177             | 0.0197             |
| ddd      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |
| eee      | -                   | -                   | 0.150               | -                  | -                  | 0.0059             |
| fff      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

![Image](DS_stm32f745ie_artifacts/image_000313_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

![Image](DS_stm32f745ie_artifacts/image_000314_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Figure 93. UFBGA176+25, 10 x 10 x 0.65 mm, ultra fine-pitch ball grid array package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000315_41bca453fb82ab3eb207e426b13a6c9bf63b7fccd8d8c181bc328dba607194d1.png)

Table 122. UFBGA176+25 recommended PCB design rules (0.65 mm pitch BGA)

| Dimension         | Recommended values                                                 |
|-------------------|--------------------------------------------------------------------|
| Pitch             | 0.65 mm                                                            |
| Dpad              | 0.300 mm                                                           |
| Dsm               | 0.400 mm typ. (depends on the soldermask reg- istration tolerance) |
| Stencil opening   | 0.300 mm                                                           |
| Stencil thickness | Between 0.100 mm and 0.125 mm                                      |
| Pad trace width   | 0.100 mm                                                           |

244

## 7.9 TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array package information

Figure 94. TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array package outline

![Image](DS_stm32f745ie_artifacts/image_000316_b3f326ec237e4d19c6f0062edd16fddbf5a8cc6228f1fa79fb80cc440a96f6b0.png)

1. Drawing is not to scale.

Table 123. TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array package mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | -                   | -                   | 1.100               | -                  | -                  | 0.0433             |
| A1       | 0.150               | -                   | -                   | 0.0059             | -                  | -                  |
| A2       | -                   | 0.760               | -                   | -                  | 0.0299             | -                  |
| b        | 0.350               | 0.400               | 0.450               | 0.0138             | 0.0157             | 0.0177             |
| D        | 12.850              | 13.000              | 13.150              | 0.5118             | 0.5118             | 0.5177             |
| D1       | -                   | 11.200              | -                   | -                  | 0.4409             | -                  |
| E        | 12.850              | 13.000              | 13.150              | 0.5118             | 0.5118             | 0.5177             |
| E1       | -                   | 11.200              | -                   | -                  | 0.4409             | -                  |
| e        | -                   | 0.800               | -                   | -                  | 0.0315             | -                  |
| F        | -                   | 0.900               | -                   | -                  | 0.0354             | -                  |

![Image](DS_stm32f745ie_artifacts/image_000317_472f379a59c03c70b63013ca1e0379168a2e7794a4068970d7c2d977e45a4c87.png)

![Image](DS_stm32f745ie_artifacts/image_000318_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 123. TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array package mechanical data (continued)

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| G        | -                   | 0.900               | -                   | -                  | 0.0354             | -                  |
| ddd      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| eee      | -                   | -                   | 0.150               | -                  | -                  | 0.0059             |
| fff      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 95. TFBGA216, 13 x 13 x 0.8 mm thin fine-pitch ball grid array package recommended footprint

![Image](DS_stm32f745ie_artifacts/image_000319_ae463ce0b7da71ed20a91a300f6f2ce0bbc64c6ecaed81987bdb852d7d73485a.png)

Table 124. TFBGA216 recommended PCB design rules (0.8 mm pitch BGA)

| Dimension         | Recommended values                                                 |
|-------------------|--------------------------------------------------------------------|
| Pitch             | 0.8                                                                |
| Dpad              | 0.400 mm                                                           |
| Dsm               | 0.470 mm typ. (depends on the soldermask reg- istration tolerance) |
| Stencil opening   | 0.400 mm                                                           |
| Stencil thickness | Between 0.100 mm and 0.125 mm                                      |
| Pad trace width   | 0.120 mm                                                           |

1.

244

## 7.10 Thermal characteristics

The maximum chip-junction temperature, TJ max, in degrees Celsius, may be calculated using the following equation:

TJ max = TA max + (PD max x ΘJA)

## Where:

- TA max is the maximum ambient temperature in °C,
- ΘJA is the package junction-to-ambient thermal resistance, in °C/W,
- PD max is the sum of PINT max and PI/O max (PD max = PINT max + PI/Omax),
- PINT max is the product of IDD and VDD, expressed in Watts. This is the maximum chip internal power.

PI/O max represents the maximum power dissipation on output pins where:

<!-- formula-not-decoded -->

taking into account the actual VOL / IOL and VOH / IOH of the I/Os at low and high level in the application.

Table 125. Package thermal characteristics

| Symbol   | Parameter                                                                 |   Value | Unit   |
|----------|---------------------------------------------------------------------------|---------|--------|
| ΘJA      | Thermal resistance junction-ambient LQFP100 - 14 × 14 mm / 0.5 mm pitch   |      43 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient TFBGA100 - 8 × 8 mm / 0.8 mm pitch    |      57 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient WLCSP143                              |    31.2 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP144 - 20 × 20 mm / 0.5 mm pitch   |      40 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP176 - 24 × 24 mm / 0.5 mm pitch   |      38 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP208 - 28 × 28 mm / 0.5 mm pitch   |      19 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient UFBGA176 - 10 × 10 mm / 0.65 mm pitch |      39 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient TFBGA216 - 13 × 13 mm / 0.8 mm pitch  |      29 | °C/W   |

## Reference document

JESD51-2 Integrated Circuits Thermal Test Method Environment Conditions - Natural Convection (Still Air). Available from www.jedec.org.

![Image](DS_stm32f745ie_artifacts/image_000320_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 8 Ordering information

Table 126. Ordering information scheme

![Image](DS_stm32f745ie_artifacts/image_000321_8c596f6753b6f3453b50bcc04961f300479f947a8a515bc16ef70cb01127df59.png)

xxx = programmed parts

TR = tape and reel

1. Not available for WLCSP packages.

For a list of available options (speed, package, etc.) or for further information on any aspect of this device, please contact your nearest ST sales office.

![Image](DS_stm32f745ie_artifacts/image_000322_41570f3536124420b88c7d10bff3b384555c73346a5b69655ee85f34789644e7.png)

244

## Appendix A Recommendations when using internal reset OFF

When the internal reset is OFF, the following integrated features are no longer supported:

- The integrated power-on reset (POR) / power-down reset (PDR) circuitry is disabled.
- The brownout reset (BOR) circuitry must be disabled.
- The embedded programmable voltage detector (PVD) is disabled.
- VBAT functionality is no more available and VBAT pin should be connected to VDD.
- The over-drive mode is not supported.

## A.1 Operating conditions

Table 127. Limitations depending on the operating power supply range

| Operating power supply range   | ADC operation                  | Maximum Flash memory access frequency with no wait states (fFlashmax)   | Maximum Flash memory access frequency with wait states (1)(2)   | I/O operation         | Possible Flash memory operations        |
|--------------------------------|--------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------|-----------------------|-----------------------------------------|
| VDD =1.7 to 2.1 V (3)          | Conversion time up to 1.2 Msps | 20 MHz                                                                  | 180 MHz with 8 wait states and over-drive OFF                   | - No I/O compensation | 8-bit erase and program operations only |

1. Applicable only when the code is executed from Flash memory. When the code is executed from RAM, no wait state is required.

2. Thanks to the ART accelerator on ITCM interface and L1-cache on AXI interface, the number of wait states given here does not impact the execution speed from the Flash memory since the ART accelerator or L1cache allows to achieve a performance equivalent to 0-wait state program execution.

3. VDD/VDDA minimum value of 1.7 V, with the use of an external power supply supervisor (refer to Section 3.17.1: Internal reset ON).

![Image](DS_stm32f745ie_artifacts/image_000323_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

## 9 Important security notice

The STMicroelectronics group of companies (ST) places a high value on product security, which is why the ST product(s) identified in this documentation may be certified by various security certification bodies and/or may implement our own security measures as set forth herein. However, no level of security certification and/or built-in security measures can guarantee that ST products are resistant to all forms of attacks. As such, it is the responsibility of each of ST's customers to determine if the level of security provided in an ST product meets the customer needs both in relation to the ST product alone, as well as when combined with other components and/or software for the customer end product or application. In particular, take note that:

- ST products may have been certified by one or more security certification bodies, such as Platform Security Architecture (www.psacertified.org) and/or Security Evaluation standard for IoT Platforms (www.trustcb.com). For details concerning whether the ST product(s) referenced herein have received security certification along with the level and current status of such certification, either visit the relevant certification standards website or go to the relevant product page on www.st.com for the most up to date information. As the status and/or level of security certification for an ST product can change from time to time, customers should re-check security certification status/level as needed. If an ST product is not shown to be certified under a particular security standard, customers should not assume it is certified.
- Certification bodies have the right to evaluate, grant and revoke security certification in relation to ST products. These certification bodies are therefore independently responsible for granting or revoking security certification for an ST product, and ST does not take any responsibility for mistakes, evaluations, assessments, testing, or other activity carried out by the certification body with respect to any ST product.
- Industry-based cryptographic algorithms (such as AES, DES, or MD5) and other open standard technologies which may be used in conjunction with an ST product are based on standards which were not developed by ST. ST does not take responsibility for any flaws in such cryptographic algorithms or open technologies or for any methods which have been or may be developed to bypass, decrypt or crack such algorithms or technologies.
- While robust security testing may be done, no level of certification can absolutely guarantee protections against all attacks, including, for example, against advanced attacks which have not been tested for, against new or unidentified forms of attack, or against any form of attack when using an ST product outside of its specification or intended use, or in conjunction with other components or software which are used by customer to create their end product or application. ST is not responsible for resistance against such attacks. As such, regardless of the incorporated security features and/or any information or support that may be provided by ST, each customer is solely responsible for determining if the level of attacks tested for meets their needs, both in relation to the ST product alone and when incorporated into a customer end product or application.
- All security features of ST products (inclusive of any hardware, software, documentation, and the like), including but not limited to any enhanced security features added by ST, are provided on an "AS IS" BASIS. AS SUCH, TO THE EXTENT PERMITTED BY APPLICABLE LAW, ST DISCLAIMS ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE, unless the applicable written and signed contract terms specifically provide otherwise.

![Image](DS_stm32f745ie_artifacts/image_000324_9acf3552a5795a70caf8ca2af377c866c39c777311e615e5e1342f4ea1360b53.png)

245

## Revision history

Table 128. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------------|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26-May-2015 |          1 | Initial release.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 20-Oct-2015 |          2 | Updated Table 55: ESD absolute maximum ratings adding packages. Updated note of Table 34: Typical and maximum current consumptions in Standby mode. Updated Figure 11: STM32F750V8 LQFP100 pinout replacing PB13 and PB14 by PE13 and PE14. Updated Table 53: EMS characteristics replacing 168 MHz by 216 MHz. Updated Section 3.9: Quad-SPI memory interface (QUADSPI) removing 'STM32F75xx'. Updated Section 3.22.2: General-purpose timers (TIMx) and Section 3.44: Embedded Trace Macrocell™ modifying STM32F756xx by STM32F74xxx. Updated Section 3.1: ARM® Cortex®-M7 with FPU modifying STM32F756xx family by STM32F745xx and STM32F746xx devices. Removed Table 86. Ethernet DC electrical characteristics. Updated all the notes removing 'not tested in production'. Updated Table 45: Main PLL characteristics, Table 46: PLLI2S characteristics and Table 47: PLLISAI characteristics fVCO_OUT output at min value '100' and VCO freq at 100 MHz. Updated Table 15: STM32F750x8 register boundary addresses replacing cortex-M4 by Cortex-M7. Updated Table 89: Dynamics characteristics: Ethernet MAC signals for MII td (TXEN) and td (TXD) min value at 6.5 ns. |
| 10-Dec-2015 |          3 | Updated Table 11: STM32F750x8 pin and ball definition additional functions column: WKUP1, 2, 3, 4, 5, 6 must be respectively PA0, PA2, PC1, PC13, PI8, PI11. Updated Table 64: ADC characteristics adding VREF- negative voltage reference. Update Table 16: Voltage characteristics adding table note 3. Updated Table 71: Temperature sensor calibration values memory addresses. Updated Table 74: Internal reference voltage calibration values memory addresses.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

![Image](DS_stm32f745ie_artifacts/image_000325_cd46c31f837402a570a7ed638bc0ffb89199a41ca920e54a28efceae03557f60.png)

![Image](DS_stm32f745ie_artifacts/image_000326_ff5d9298c36ff67c486a522b43fe9ecdb0205f26573929efe8a497016e037baa.png)

Table 128. Document revision history (continued)

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 18-Feb-2016 |          4 | Updated Table 54: EMI characteristics modifying 25/180 MHz by 25/200 MHz. Updated Figure 13: STM32F756ZxSTM32F74xZx WLCSP143 ballout. Added TFBGA100 8 x 8 mm package: - Updated Cover page. - Updated Section 1: Introduction. - Updated Table 4: STM32F750x8 features and peripheral counts. - Updated Table 6: Regulator ON/OFF and internal reset ON/OFF availability. - Updated Section 4: Pinouts and pin description adding Figure 12: STM32F756VxSTM32F74xVx TFBGA100 ballout and adding TFBGA100 ball description in Table 11: STM32F750x8 pin and ball definition. - Updated Table 19: General operating conditions. - Updated Table 55: ESD absolute maximum ratings. - Updated notes below Figure 38 and Figure 39. - Updated Section 7: Package information adding TFBGA100 package information and adding thermal resistance in Table 126: Package thermal characteristics. - Updated Table 11: STM32F750x8 pin and ball definition note 5. Updated Table 37: Peripheral current consumption peripheral consumption on APB1 and APB2. Updated Figure 13: STM32F750N8 TFBGA216 ballout. |
| 23-Jul-2025 |          5 | Updated: - Features - Chapter 1: Introduction - Table 2: STM32F745xx and STM32F746xx features and peripheral counts - Chapter 3.37: True Random number generator (RNG) - Section Table 10.: STM32F745xx and STM32F746xx pin and ball definition - Section Table 23.: Reset and power control block characteristics - Section 6.3.7: Supply current characteristics - Table 42: HSI oscillator characteristics - Table 53: EMI characteristics - Section 6.3.17: I/O port characteristics - Figure 39: I/O AC characteristics definition - Figure 41: ADC accuracy characteristics - Figure 42: Typical connection diagram using the ADC - Figure 66: NAND controller waveforms for read access - Figure 67: NAND controller waveforms for write access - Section 8: Ordering information                                                                                                                                                                                                                                                                                                             |

247

## IMPORTANT NOTICE - PLEASE READ CAREFULLY

STMicroelectronics NV and its subsidiaries ("ST") reserve the right to make changes, corrections, enhancements, modifications, and improvements to ST products and/or to this document at any time without notice. Purchasers should obtain the latest relevant information on ST products before placing orders. ST products are sold pursuant to ST's terms and conditions of sale in place at the time of order acknowledgement.

Purchasers are solely responsible for the choice, selection, and use of ST products and ST assumes no liability for application assistance or the design of Purchasers' products.

No license, express or implied, to any intellectual property right is granted by ST herein.

Resale of ST products with provisions different from the information set forth herein shall void any warranty granted by ST for such product.

ST and the ST logo are trademarks of ST. For additional information about ST trademarks, please refer to www.st.com/trademarks. All other product or service names are the property of their respective owners.

Information in this document supersedes and replaces information previously supplied in any prior versions of this document.

© 2025 STMicroelectronics - All rights reserved

![Image](DS_stm32f745ie_artifacts/image_000327_a1c7a23db0b25de4e8fa2c3c25807abf26bccc7bf8c0aac1e03313c150e2c1fa.png)
---

## Source notes
- Source: `ST/DS_stm32f745ie.pdf`
- Main text: Docling standard pipeline (layout, tables); figures in `DS_stm32f745ie_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
July 2025 DS10916 Rev 5 1/248
~~~~

### Supplement page 2

~~~~text
2/248 DS10916 Rev 5
~~~~

### Supplement page 3

~~~~text
DS10916 Rev 5 3/248
~~~~

### Supplement page 4

~~~~text
4/248 DS10916 Rev 5
~~~~

### Supplement page 5

~~~~text
DS10916 Rev 5 5/248
~~~~

### Supplement page 6

~~~~text
6/248 DS10916 Rev 5
~~~~

### Supplement page 7

~~~~text
DS10916 Rev 5 7/248
~~~~

### Supplement page 8

~~~~text
8/248 DS10916 Rev 5
~~~~

### Supplement page 9

~~~~text
DS10916 Rev 5 9/248
~~~~

### Supplement page 10

~~~~text
10/248 DS10916 Rev 5
~~~~

### Supplement page 11

~~~~text
DS10916 Rev 5 11/248
~~~~

### Supplement page 12

~~~~text
12/248 DS10916 Rev 5
~~~~

### Supplement page 13

~~~~text
DS10916 Rev 5 13/248
~~~~

### Supplement page 14

~~~~text
14/248 DS10916 Rev 5
~~~~

### Supplement page 15

~~~~text
DS10916 Rev 5 15/248
~~~~

### Supplement page 16

~~~~text
16/248 DS10916 Rev 5
~~~~

### Supplement page 17

~~~~text
DS10916 Rev 5 17/248
MSv37550V1
STM32F427xx / STM32F437xx
STM32F429xx / STM32F439xx
STM32F415xx / STM32F417xx
STM32F405xx / STM32F407xx
~~~~

### Supplement page 18

~~~~text
18/248 DS10916 Rev 5
MSv37552V1
EXT IT. WKUP168 AF
TX, RXbxCAN2
smcard
SCL, SDA, SMBA as AFI2C3/SMBUS
PUIXCLK, D[13:0]
US AR T 2MBpsTemperature sensor
IFIF
supervision
XTAL 32 kHz
AWU
PLL1,2,3
VDD Power managmt
AHB bus-matrix 8S7M
TIM92 channels as AF
smcard
bxCAN1
smcard
smcard
1 channel as AFTIM13
HCLKx
XTAL OSC
RX, TX as AFUART7
RX, TX as AFUART8
FIFOLCD-TFT
RTC_50HZ
ICTMTRACECK
NVICETM
AHB BUS-MATRIX 11S8M
HDMI_CEC as AFHDMI-CEC
SCL, SDA, SMBA as AFI2C4/SMBUSSAI2SD, SCK, FS, MCLK as AF
AHB2AXI
~~~~

### Supplement page 19

~~~~text
DS10916 Rev 5 19/248
~~~~

### Supplement page 20

~~~~text
20/248 DS10916 Rev 5
~~~~

### Supplement page 21

~~~~text
DS10916 Rev 5 21/248
MS34163V1
AHBperiph2
MemCtl
Periph1
DMA_MEM1
DMA_MEM2
~~~~

### Supplement page 22

~~~~text
22/248 DS10916 Rev 5
~~~~

### Supplement page 23

~~~~text
DS10916 Rev 5 23/248
~~~~

### Supplement page 24

~~~~text
24/248 DS10916 Rev 5
~~~~

### Supplement page 25

~~~~text
DS10916 Rev 5 25/248
~~~~

### Supplement page 26

~~~~text
26/248 DS10916 Rev 5
Power-on Power-downOperating mode
MS37591V1
MS37590V1
Power-on Power-downOperating mode
~~~~

### Supplement page 27

~~~~text
DS10916 Rev 5 27/248
MSv37553V1
~~~~

### Supplement page 28

~~~~text
28/248 DS10916 Rev 5
MS19009V7
~~~~

### Supplement page 29

~~~~text
DS10916 Rev 5 29/248
~~~~

### Supplement page 30

~~~~text
30/248 DS10916 Rev 5
ai18498V3
~~~~

### Supplement page 31

~~~~text
DS10916 Rev 5 31/248
ai18491f
ai18492e
~~~~

### Supplement page 32

~~~~text
32/248 DS10916 Rev 5
~~~~

### Supplement page 33

~~~~text
DS10916 Rev 5 33/248
~~~~

### Supplement page 34

~~~~text
34/248 DS10916 Rev 5
~~~~

### Supplement page 35

~~~~text
DS10916 Rev 5 35/248
~~~~

### Supplement page 36

~~~~text
36/248 DS10916 Rev 5
~~~~

### Supplement page 37

~~~~text
DS10916 Rev 5 37/248
~~~~

### Supplement page 38

~~~~text
38/248 DS10916 Rev 5
~~~~

### Supplement page 39

~~~~text
DS10916 Rev 5 39/248
~~~~

### Supplement page 40

~~~~text
40/248 DS10916 Rev 5
~~~~

### Supplement page 41

~~~~text
DS10916 Rev 5 41/248
~~~~

### Supplement page 42

~~~~text
42/248 DS10916 Rev 5
~~~~

### Supplement page 43

~~~~text
DS10916 Rev 5 43/248
~~~~

### Supplement page 44

~~~~text
44/248 DS10916 Rev 5
~~~~

### Supplement page 45

~~~~text
DS10916 Rev 5 45/248
~~~~

### Supplement page 46

~~~~text
46/248 DS10916 Rev 5
~~~~

### Supplement page 47

~~~~text
DS10916 Rev 5 47/248
MSv34171V2
BOOT0
~~~~

### Supplement page 48

~~~~text
48/248 DS10916 Rev 5
MSv40497V1
23456789101
BOOT0
~~~~

### Supplement page 49

~~~~text
DS10916 Rev 5 49/248
MSv40499V1
12 3 45 6 7 8 91011
PB8PB6PG15PG12PD7PD5PD2PC10VDD
PB9PB7PB3PG11PD4PD3PD0PC11PA14
BOOT0PB5PB4PG10VDDPD1PC12PA15VDD
PE5PE2VDDPA10PA11PA13VSSVCAP_2
PF1PE6VSSVDDPG9PC8PC9PA9PA12
PF4PF5PF7PG14VSSPD6PC7PC6PA8
PF10PF9VDDPG5PG4PG6PG3PG8VDDUSB
NRSTPC0VSSPD12PD13PD10VSSVSSPG7
PG1PE11PB14PD11PD15 PA0PA1PB1
VDDVDDVDDVDDPE10PB15PD14PG2
PA2PA7PB2PE7PE12PE15PD8VDD
PA5PC4PF11PF15PE8PE14PB10PB12PD9
PC5PB0PF12PG0PE9PE13PB11VCAP_1PB13
~~~~

### Supplement page 50

~~~~text
50/248 DS10916 Rev 5
BOOT0
PE 2 VDDPE 3 VSSPE 4
PF4 VDDUSBPF5 VSSVSS PG8
NR ST VDDPC0 VSSPC1 PD13
PD10VDD
ai18496c
~~~~

### Supplement page 51

~~~~text
DS10916 Rev 5 51/248
MS31878V2
BOOT0
~~~~

### Supplement page 52

~~~~text
52/248 DS10916 Rev 5
MS34170V1
25 LQFP20826
BOOT0
~~~~

### Supplement page 53

~~~~text
DS10916 Rev 5 53/248
ai18497d
APE3PE2PE1 PE0 PB8 PB5 PG14 PG13 PB4 PB3 PD7 PC12 PA15 PA14 PA13
BPE4PE5PE6 PB9 PB7 PB6 PG15 PG12 PG11 PG10 PD6 PD0 PC11 PC10 PA12
D PC13 PI8 PI9 PI4 BOOT0 VSS VSS VSS PD4 PD3 PD2 PH15 PI1 PA10
FPC15VSS VDD PH2 VSS VSS VSS VSS VSS VSS VCAP2 PC9 PA8
MVSSAPC0
PVREF+PA2 PA6 PA5 PC5 PF12 PF15 PE8 PE9 PE11 PE14 PB12 PB13 PD9 PD8
45678
~~~~

### Supplement page 54

~~~~text
54/248 DS10916 Rev 5
MSv41004V1
1234 5678 9101112131415
E PC14 PF1 PI12 PI9 PDR _ON BOOT0 VDD VDD VDD VDD VCAP_2 PH13 PH14 PI0 PA9
~~~~

### Supplement page 55

~~~~text
DS10916 Rev 5 55/248
~~~~

### Supplement page 56

~~~~text
56/248 DS10916 Rev 5
9B1E119F11010F1
~~~~

### Supplement page 57

~~~~text
DS10916 Rev 5 57/248
- - F1110E21616D2 PF0 I/OFT- I2C2_SDA, FMC_A0, EVENTOUT -
- - F1012H21818G2 PF2 I/OFT- I2C2_SMBA, FMC_A2, EVENTOUT -
11D2 - 17G32326H5 VDD S - - - -
--G1018K22427K2PF6I/OFT-
~~~~

### Supplement page 58

~~~~text
58/248 DS10916 Rev 5
- - H1120L32629L3 PF8 I/OFT-
12C1J1123G12932G1
16F2K1127M333 36M3 PC1 I/OFT(4)
17E2J1028M434 37M4 PC2 I/OFT(4)
~~~~

### Supplement page 59

~~~~text
DS10916 Rev 5 59/248
~~~~

### Supplement page 60

~~~~text
60/248 DS10916 Rev 5
~~~~

### Supplement page 61

~~~~text
DS10916 Rev 5 61/248
~~~~

### Supplement page 62

~~~~text
62/248 DS10916 Rev 5
- - - 51M861 72K7 VSS S - - - -
-- -52N86273L8VDDS-- - -
~~~~

### Supplement page 63

~~~~text
DS10916 Rev 5 63/248
-- --M118396P13PH6I/OFT-
~~~~

### Supplement page 64

~~~~text
64/248 DS10916 Rev 5
-- --N128497N13PH7I/OFT-
-- --M128598P14PH8I/OFT-
-- --M138699N14PH9I/OFT-
~~~~

### Supplement page 65

~~~~text
DS10916 Rev 5 65/248
~~~~

### Supplement page 66

~~~~text
66/248 DS10916 Rev 5
~~~~

### Supplement page 67

~~~~text
DS10916 Rev 5 67/248
~~~~

### Supplement page 68

~~~~text
68/248 DS10916 Rev 5
~~~~

### Supplement page 69

~~~~text
DS10916 Rev 5 69/248
~~~~

### Supplement page 70

~~~~text
70/248 DS10916 Rev 5
~~~~

### Supplement page 71

~~~~text
DS10916 Rev 5 71/248
~~~~

### Supplement page 72

~~~~text
72/248 DS10916 Rev 5
~~~~

### Supplement page 73

~~~~text
DS10916 Rev 5 73/248
~~~~

### Supplement page 74

~~~~text
74/248 DS10916 Rev 5
~~~~

### Supplement page 75

~~~~text
DS10916 Rev 5 75/248
~~~~

### Supplement page 76

~~~~text
76/248 DS10916 Rev 5
~~~~

### Supplement page 77

~~~~text
DS10916 Rev 5 77/248
~~~~

### Supplement page 78

~~~~text
78/248 DS10916 Rev 5
~~~~

### Supplement page 79

~~~~text
DS10916 Rev 5 79/248
~~~~

### Supplement page 80

~~~~text
80/248 DS10916 Rev 5
~~~~

### Supplement page 81

~~~~text
DS10916 Rev 5 81/248
~~~~

### Supplement page 82

~~~~text
82/248 DS10916 Rev 5
~~~~

### Supplement page 83

~~~~text
DS10916 Rev 5 83/248
~~~~

### Supplement page 84

~~~~text
84/248 DS10916 Rev 5
~~~~

### Supplement page 85

~~~~text
DS10916 Rev 5 85/248
~~~~

### Supplement page 86

~~~~text
86/248 DS10916 Rev 5
~~~~

### Supplement page 87

~~~~text
DS10916 Rev 5 87/248
~~~~

### Supplement page 88

~~~~text
88/248 DS10916 Rev 5
~~~~

### Supplement page 89

~~~~text
DS10916 Rev 5 89/248
~~~~

### Supplement page 90

~~~~text
90/248 DS10916 Rev 5
~~~~

### Supplement page 91

~~~~text
DS10916 Rev 5 109/248
MS34165V1
0x1FFF FFFF
0x2000 0000
0x2000 0000 - 0x2000 FFFF
0x2001 0000 - 0x2004 BFFF
0x2005 0000 - 0x3FFF FFFF
SRAM2 (16 KB) 0x2004 C000 - 0x2004 FFFF
0x1FFF 0000 - 0x1FFF 001F
0x0800 0000 - 0x080F FFFF
0x0030 0000 - 0x07FF FFFF
Reserved 0x1FFF 0020 - 0x1FFF FFFF
Reserved 0xE010 0000 - 0xFFFF FFFF
Reserved 0x0820 0000 - 0x1FFE FFFF
Flash memory on ITCM interface 0x0020 0000 - 0x002F FFFF
0x0011 0000 - 0x001F FFFF
0x0000 4000 - 0x000F FFFF
0x0010 0000 - 0x0010 EDBF
~~~~

### Supplement page 92

~~~~text
110/248 DS10916 Rev 5
~~~~

### Supplement page 93

~~~~text
DS10916 Rev 5 111/248
~~~~

### Supplement page 94

~~~~text
112/248 DS10916 Rev 5
~~~~

### Supplement page 95

~~~~text
DS10916 Rev 5 113/248
~~~~

### Supplement page 96

~~~~text
114/248 DS10916 Rev 5
~~~~

### Supplement page 97

~~~~text
DS10916 Rev 5 115/248
~~~~

### Supplement page 98

~~~~text
116/248 DS10916 Rev 5
~~~~

### Supplement page 99

~~~~text
DS10916 Rev 5 117/248
~~~~

### Supplement page 100

~~~~text
118/248 DS10916 Rev 5
MS19011V2
MS19010V2
~~~~

### Supplement page 101

~~~~text
DS10916 Rev 5 119/248
MSv35942V1
(OSC32K,RTC,
Level shifter
 PHY100 nF
~~~~

### Supplement page 102

~~~~text
120/248 DS10916 Rev 5
ai14126
~~~~

### Supplement page 103

~~~~text
DS10916 Rev 5 121/248
~~~~

### Supplement page 104

~~~~text
122/248 DS10916 Rev 5
~~~~

### Supplement page 105

~~~~text
DS10916 Rev 5 123/248
~~~~

### Supplement page 106

~~~~text
124/248 DS10916 Rev 5
MS19044V2
~~~~

### Supplement page 107

~~~~text
DS10916 Rev 5 125/248
~~~~

### Supplement page 108

~~~~text
126/248 DS10916 Rev 5
~~~~

### Supplement page 109

~~~~text
DS10916 Rev 5 127/248
~~~~

### Supplement page 110

~~~~text
128/248 DS10916 Rev 5
~~~~

### Supplement page 111

~~~~text
DS10916 Rev 5 129/248
~~~~

### Supplement page 112

~~~~text
130/248 DS10916 Rev 5
~~~~

### Supplement page 113

~~~~text
DS10916 Rev 5 131/248
~~~~

### Supplement page 114

~~~~text
132/248 DS10916 Rev 5
~~~~

### Supplement page 115

~~~~text
DS10916 Rev 5 133/248
~~~~

### Supplement page 116

~~~~text
134/248 DS10916 Rev 5
~~~~

### Supplement page 117

~~~~text
DS10916 Rev 5 135/248
~~~~

### Supplement page 118

~~~~text
136/248 DS10916 Rev 5
~~~~

### Supplement page 119

~~~~text
DS10916 Rev 5 137/248
020406080100120
MS37585V1
MS37586V1
~~~~

### Supplement page 120

~~~~text
138/248 DS10916 Rev 5
020406080100120
MS37587V1
MS37588V1
~~~~

### Supplement page 121

~~~~text
DS10916 Rev 5 139/248
MS37589V1
~~~~

### Supplement page 122

~~~~text
140/248 DS10916 Rev 5
20.20.1
80.60.3
~~~~

### Supplement page 123

~~~~text
DS10916 Rev 5 141/248
20.30.1
81.00.5
20.30.2
81.30.7
~~~~

### Supplement page 124

~~~~text
142/248 DS10916 Rev 5
~~~~

### Supplement page 125

~~~~text
DS10916 Rev 5 143/248
SPI2/I2S2(3) 32.92.8
DAC(4) 32.72.5
~~~~

### Supplement page 126

~~~~text
144/248 DS10916 Rev 5
~~~~

### Supplement page 127

~~~~text
DS10916 Rev 5 145/248
~~~~

### Supplement page 128

~~~~text
146/248 DS10916 Rev 5
~~~~

### Supplement page 129

~~~~text
DS10916 Rev 5 147/248
ai17528
THSE
~~~~

### Supplement page 130

~~~~text
148/248 DS10916 Rev 5
ai17529
OSC32_INExternal
TLSE
~~~~

### Supplement page 131

~~~~text
DS10916 Rev 5 149/248
ai17530
Bias
~~~~

### Supplement page 132

~~~~text
150/248 DS10916 Rev 5
ai17531a
Bias
~~~~

### Supplement page 133

~~~~text
DS10916 Rev 5 151/248
0.0%
MS37581V1
Normalized deviation (%)
~~~~

### Supplement page 134

~~~~text
152/248 DS10916 Rev 5
MS37554V1Temperature (°C)
-8.0%
-6.0%
0.0%
6.0%
8.0%
Normalized deviation (%)
fPLL_IN PLL input clock(1) -0.95(2) 12.10
~~~~

### Supplement page 135

~~~~text
DS10916 Rev 5 153/248
fPLLI2S_IN PLLI2S input clock(1) -0.95(2) 12.10
~~~~

### Supplement page 136

~~~~text
154/248 DS10916 Rev 5
fPLLSAI_IN PLLSAI input clock(1) -0.95(2) 12.10
~~~~

### Supplement page 137

~~~~text
DS10916 Rev 5 155/248
MODEPER round fPLL_IN 4fMod×()⁄[]=
MODEPER round 106 4103×()⁄[]250==
~~~~

### Supplement page 138

~~~~text
156/248 DS10916 Rev 5
INCSTEP round 215 1–()2 240××()100 5× 250×()⁄[]126md(quantitazed)%==
mdquantized% MODEPER INCSTEP× 100× 5×()215 1–()PLLN×()⁄=
mdquantized% 250 126× 100× 5×()215 1–()240×()⁄ 2.002%(peak)==
tmode 2xtmode
ai17291
~~~~

### Supplement page 139

~~~~text
DS10916 Rev 5 157/248
tmode 2xtmode
2xmd
ai17292b
mAWrite / Erase 16-bit mode, VDD = 2.1 V - 17 -
tprog Word programming time Program/erase parallelism (PSIZE) = x 8/16/32 -16100(2) µs
msProgram/erase parallelism (PSIZE) = x 16 - 250 600
msProgram/erase parallelism (PSIZE) = x 16 - 800 1400
~~~~

### Supplement page 140

~~~~text
158/248 DS10916 Rev 5
sProgram/erase parallelism (PSIZE) = x 16 -1.52.6
(PSIZE) = x 8 -816
sProgram/erase parallelism (PSIZE) = x 16 -5.611.2
-16100(2)
~~~~

### Supplement page 141

~~~~text
DS10916 Rev 5 159/248
~~~~

### Supplement page 142

~~~~text
160/248 DS10916 Rev 5
~~~~

### Supplement page 143

~~~~text
DS10916 Rev 5 161/248
~~~~

### Supplement page 144

~~~~text
162/248 DS10916 Rev 5
UnitNegative
~~~~

### Supplement page 145

~~~~text
DS10916 Rev 5 163/248
71014
71014
~~~~

### Supplement page 146

~~~~text
164/248 DS10916 Rev 5
MS33746V1
1.92
1.065
1.22
Tested in production  - CMOS requirement VIHmin = 0.7VDD
Tested in production  - CMOS requirement VILmax = 0.3VDD
Based on Design simulations, VILmax= 0.35VDD-0.04
VIHmin = 2V
TTL requirement VILmax
= 0.8V0.51
2.52
determined1.19
Based on Design simulations, VIHmin= 0.45VDD+0.3
~~~~

### Supplement page 147

~~~~text
DS10916 Rev 5 165/248
~~~~

### Supplement page 148

~~~~text
166/248 DS10916 Rev 5
~~~~

### Supplement page 149

~~~~text
DS10916 Rev 5 167/248
MS32132V4
Maximum frequency is achieved with a duty cycle at (45 - 55%) when loaded by the
~~~~

### Supplement page 150

~~~~text
168/248 DS10916 Rev 5
ai14132c
RPUNRST(2)
~~~~

### Supplement page 151

~~~~text
DS10916 Rev 5 169/248
~~~~

### Supplement page 152

~~~~text
170/248 DS10916 Rev 5
~~~~

### Supplement page 153

~~~~text
DS10916 Rev 5 171/248
--1.61.8mA
~~~~

### Supplement page 154

~~~~text
172/248 DS10916 Rev 5
~~~~

### Supplement page 155

~~~~text
DS10916 Rev 5 173/248
MSv19880V6
MSv67871V3
multiplexing
~~~~

### Supplement page 156

~~~~text
174/248 DS10916 Rev 5
ai17535b
ai17536c
~~~~

### Supplement page 157

~~~~text
DS10916 Rev 5 175/248
~~~~

### Supplement page 158

~~~~text
176/248 DS10916 Rev 5
-170240
-5075
~~~~

### Supplement page 159

~~~~text
DS10916 Rev 5 177/248
-280380µAWith no load, middle code (0x800) on the inputs
-475625µA
-6.510µs
~~~~

### Supplement page 160

~~~~text
178/248 DS10916 Rev 5
DAC_OUTx
ai17157V3
~~~~

### Supplement page 161

~~~~text
DS10916 Rev 5 179/248
~~~~

### Supplement page 162

~~~~text
180/248 DS10916 Rev 5
~~~~

### Supplement page 163

~~~~text
DS10916 Rev 5 181/248
MSv41658V2
SCK inputCPHA=0
~~~~

### Supplement page 164

~~~~text
182/248 DS10916 Rev 5
MSv41659V2
First bit IN Last bit INNext bits IN
MSv72626V1
First bit OUT Last bit OUTNext bits OUT
First bit IN Last bit INNext bits IN
~~~~

### Supplement page 165

~~~~text
DS10916 Rev 5 183/248
~~~~

### Supplement page 166

~~~~text
184/248 DS10916 Rev 5
SDtransmit
SDreceive
MSB receive Bitn receive LSB receive
MSB transmit Bitn transmit LSB transmit
MS46528V1
SDreceive
SDtransmit
MSB receive Bitn receive LSB receive
MSB transmit Bitn transmit LSB transmit
MS46529V1
~~~~

### Supplement page 167

~~~~text
DS10916 Rev 5 185/248
~~~~

### Supplement page 168

~~~~text
186/248 DS10916 Rev 5
MS32771V1
Slot n
Slot n+2
Slot n
MS32772V1
Slot n
Slot n+2
Slot n
~~~~

### Supplement page 169

~~~~text
DS10916 Rev 5 187/248
VVCM (3) Differential common mode range Includes VDI range 0.8 - 2.5
~~~~

### Supplement page 170

~~~~text
188/248 DS10916 Rev 5
CL = 50 pF 420ns
ai14137b
~~~~

### Supplement page 171

~~~~text
DS10916 Rev 5 189/248
tHDtSD
tHCtSC
ai17361c
~~~~

### Supplement page 172

~~~~text
190/248 DS10916 Rev 5
-5.59
5.5 11.51.7 V < VDD < 3.6 V,
MS31384V1
~~~~

### Supplement page 173

~~~~text
DS10916 Rev 5 191/248
ai15667b
~~~~

### Supplement page 174

~~~~text
192/248 DS10916 Rev 5
ai15668b
~~~~

### Supplement page 175

~~~~text
DS10916 Rev 5 193/248
~~~~

### Supplement page 176

~~~~text
194/248 DS10916 Rev 5
AddressFMC_A[25:0]
MS32753V1
~~~~

### Supplement page 177

~~~~text
DS10916 Rev 5 195/248
~~~~

### Supplement page 178

~~~~text
196/248 DS10916 Rev 5
AddressFMC_A[25:0]
MS32754V1
~~~~

### Supplement page 179

~~~~text
DS10916 Rev 5 197/248
AddressFMC_ A[25:16]
MS32755V1
~~~~

### Supplement page 180

~~~~text
198/248 DS10916 Rev 5
~~~~

### Supplement page 181

~~~~text
DS10916 Rev 5 199/248
AddressFMC_ A[25:16]
MS32756V1
~~~~

### Supplement page 182

~~~~text
200/248 DS10916 Rev 5
~~~~

### Supplement page 183

~~~~text
DS10916 Rev 5 201/248
(WAITCFG = 1b,
WAITPOL + 0b)
(WAITCFG = 0b,
WAITPOL + 0b)
MS32757V1
~~~~

### Supplement page 184

~~~~text
202/248 DS10916 Rev 5
~~~~

### Supplement page 185

~~~~text
DS10916 Rev 5 203/248
(WAITCFG = 0b,
 WAITPOL + 0b)
MS32758V1
~~~~

### Supplement page 186

~~~~text
204/248 DS10916 Rev 5
~~~~

### Supplement page 187

~~~~text
DS10916 Rev 5 205/248
(WAITCFG = 1b,
WAITPOL + 0b)
(WAITCFG = 0b,
WAITPOL + 0b)
MS32759V1
~~~~

### Supplement page 188

~~~~text
206/248 DS10916 Rev 5
MS32760V1
(WAITCFG = 0b, WAITPOL + 0b)
~~~~

### Supplement page 189

~~~~text
DS10916 Rev 5 207/248
~~~~

### Supplement page 190

~~~~text
208/248 DS10916 Rev 5
MS32767V1
FMC_NCEx
MS32768V1
FMC_NCEx
~~~~

### Supplement page 191

~~~~text
DS10916 Rev 5 209/248
MS32769V1
FMC_NCEx
MS32770V1
FMC_NCEx
~~~~

### Supplement page 192

~~~~text
210/248 DS10916 Rev 5
~~~~

### Supplement page 193

~~~~text
DS10916 Rev 5 211/248
MS32751V2
td(SDCLKL_AddR) td(SDCLKL_AddC) th(SDCLKL_AddR)
th(SDCLKL_AddC)
td(SDCLKL_SNDE)
Col2 Coli Coln
Data2 Datai DatanData1
th(SDCLKL_SNDE)
~~~~

### Supplement page 194

~~~~text
212/248 DS10916 Rev 5
~~~~

### Supplement page 195

~~~~text
DS10916 Rev 5 213/248
MS32752V2
td(SDCLKL_AddR) td(SDCLKL_AddC) th(SDCLKL_AddR)
th(SDCLKL_AddC)
td(SDCLKL_SNDE)
Col2 Coli Coln
Data2 Datai DatanData1
th(SDCLKL_SNDE)
~~~~

### Supplement page 196

~~~~text
214/248 DS10916 Rev 5
~~~~

### Supplement page 197

~~~~text
DS10916 Rev 5 215/248
~~~~

### Supplement page 198

~~~~text
216/248 DS10916 Rev 5
MSv36878V1
MSv36879V1
~~~~

### Supplement page 199

~~~~text
DS10916 Rev 5 217/248
MS32414V2
time -3tv(VSYNC)
~~~~

### Supplement page 200

~~~~text
218/248 DS10916 Rev 5
MS32749V1
back porch
back porch
MS32750V1
back porch
back porch
~~~~

### Supplement page 201

~~~~text
DS10916 Rev 5 219/248
ai14888
~~~~

### Supplement page 202

~~~~text
220/248 DS10916 Rev 5
tOVD Output valid default time SD fpp =25 MHz -1.52
~~~~

### Supplement page 204

~~~~text
eIDENTIFICATION
GAUGE PLANE
SEATING PLANE
26100
~~~~

### Supplement page 205

~~~~text
5076 0.5
16.7 14.3
12.3
16.7
ai14906c
~~~~

### Supplement page 206

~~~~text
SEATING
PLANE
12345678910
index
A08Q_ME_V1
BOTTOM VIEW TOP VIEW
~~~~

### Supplement page 209

~~~~text
A033_ME_V1
e Bottom view
Rotated 90°
Seating
plane
~~~~

### Supplement page 210

~~~~text
A033_FP_V1
~~~~

### Supplement page 211

~~~~text
MS37557V1
ES32F746ZGY6
Product identification(1)
~~~~

### Supplement page 212

~~~~text
IDENTIFICATION
GAUGE PLANE
SEATING
PLANE
~~~~

### Supplement page 213

~~~~text
19.9 17.85
22.6
1.35
22.6
19.9
ai14905e
73108
~~~~

### Supplement page 214

~~~~text
gauge plane
IDENTIFICATION
Seating planeC
~~~~

### Supplement page 216

~~~~text
26.7
26.7
~~~~

### Supplement page 217

~~~~text
GAUGE PLANE
SEATING
PLANE
IDENTIFICATION
105156
~~~~

### Supplement page 219

~~~~text
MS30425V1
30.7
28.3
30.7
1.25
~~~~

### Supplement page 220

~~~~text
A0E7_ME_V6
Seating plane
A2 Cddd
BOTTOM VIEW
index
~~~~

### Supplement page 221

~~~~text
A0E7_FP_V1
~~~~

### Supplement page 222

~~~~text
A0L2_ME_V3
Seating plane
TOP VIEWBOTTOM VIEW
index area
~~~~

### Supplement page 223

~~~~text
A0L2_FP_V1
~~~~

### Supplement page 225

~~~~text
Device subfamily
~~~~

### Supplement page 227

~~~~text
DS10916 Rev 5 245/248
~~~~

### Supplement page 228

~~~~text
246/248 DS10916 Rev 5
~~~~

### Supplement page 229

~~~~text
DS10916 Rev 5 247/248
~~~~

### Supplement page 230

~~~~text
248/248 DS10916 Rev 5
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
This is information on a product in full production.
STM32F745xx
STM32F746xx
ARM®-based Cortex®-M7 32b MCU+FPU, 462DMIPS, up to 1MB Flash/320+16+ 4KB
RAM, USB OTG HS/FS, ethernet, 18 TIMs, 3 ADCs, 25 com itf, cam & LCD
Datasheet - production data
• Includes ST state-of-the-art patented
• Core: Arm® 32-bit Cortex®-M7 CPU with FPU,
adaptive real-time accelerator (ART
Accelerator™) and L1-cache: 4-Kbyte data
cache and 4-Kbyte instruction cache, allowing
0-wait state execution from embedded flash
memory and external memories, frequency up
to 216 MHz, MPU,
462 DMIPS/2.14 DMIPS/MHz (Dhrystone 2.1),
– Up to 1 Mbyte of flash memory
– 1024 bytes of OTP memory
– SRAM: 320 Kbytes (including 64 Kbytes of
data TCM RAM for critical real-time data) +
16 Kbytes of instruction TCM RAM (for
backup SRAM (available in the lowest
– Flexible external memory controller with up
to 32-bit data bus: SRAM, PSRAM,
SDRAM/LPSDR SDRAM, NOR/NAND
• Dual mode Quad-SPI
• LCD parallel interface, 8080/6800 modes
• LCD-TFT controller up to XGA resolution with
dedicated Chrom-ART Accelerator™ for
enhanced graphic content creation (DMA2D)
• Clock, reset and supply management
– 1.7 V to 3.6 V application supply and I/Os
– POR, PDR, PVD and BOR
– Dedicated USB power
– Internal 16 MHz factory-trimmed RC (1%
– 32 kHz oscillator for RTC with calibration
– Internal 32 kHz RC with calibration
–VBAT supply for RTC, 32×32-bit backup registers + 4 Kbytes of backup SRAM
• 3×12-bit, 2.4 MSPS ADC: up to 24 channels
• 2×12-bit D/A converters
• Up to 18 timers: up to thirteen 16-bit (1x low-
power 16-bit timer available in Stop mode) and
two 32-bit timers, each with up to 4
IC/OC/PWM or pulse counter and quadrature
(incremental) encoder input. All 15 timers
• General-purpose DMA: 16-stream DMA
– SWD & JTAG interfaces
–Cortex®-M7 Trace Macrocell™
– Up to 164 fast I/Os up to 108 MHz
– Up to 4× I2C interfaces (SMBus/PMBus)
ISO7816 interface, LIN, IrDA, modem
muxed simplex I2S for audio class
accuracy via internal audio PLL or external
– 2 x SAIs (serial audio interface)
– 2 × CANs (2.0B active) and SDMMC
– USB 2.0 full-speed device/host/OTG
controller with on-chip PHY
– USB 2.0 high-speed/full-speed
DMA, on-chip full-speed PHY and ULPI
supports IEEE 1588v2 hardware, MII/RMII
• 8- to 14-bit parallel camera interface up to
54 Mbyte/s
• RTC: subsecond accuracy, hardware calendar
• 96-bit unique ID
Reference Part number
STM32F745xx STM32F745IE, STM32F745VE, STM32F745VG, STM32F745ZE, STM32F745ZG, STM32F745IG
STM32F746xx
www.st.com
~~~~

### Count supplement page 2

~~~~text
Contents STM32F745xx STM32F746xx
Contents
1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
2 Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2.1 Full compatibility throughout the family  . . . . . . . . . . . . . . . . . . . . . . . . . . 15
3 Functional overview  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
3.1 Arm® Cortex®-M7 with FPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
3.2 Memory protection unit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
3.3 Embedded flash memory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
3.6 AXI-AHB bus matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
3.7 DMA controller (DMA)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
3.8 Flexible memory controller (FMC)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
3.9 Quad-SPI memory interface (QUADSPI) . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.10 LCD-TFT controller . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.11 Chrom-ART Accelerator™ (DMA2D)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.13 External interrupt/event controller (EXTI) . . . . . . . . . . . . . . . . . . . . . . . . . 24
3.15 Boot modes  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
3.17 Power supply supervisor  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
3.17.1 Internal reset ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
3.17.2 Internal reset OFF  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
3.18.3 Regulator ON/OFF and internal reset ON/OFF availability  . . . . . . . . . . 32
3.19 Real-time clock (RTC), backup SRAM and backup registers . . . . . . . . . . 32
~~~~

### Count supplement page 3

~~~~text
STM32F745xx STM32F746xx Contents
3.22.1 Advanced-control timers (TIM1, TIM8)  . . . . . . . . . . . . . . . . . . . . . . . . . 36
3.22.3 Basic timers TIM6 and TIM7  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
3.22.4 Low-power timer (LPTIM1)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
3.23 Inter-integrated circuit interface (I2C) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
3.25 Serial peripheral interface (SPI)/inter-integrated sound interfaces (I2S)  . 40
3.26 Serial audio interface (SAI)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
3.29 Audio and LCD PLL(PLLSAI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
3.31 Ethernet MAC interface with dedicated DMA and IEEE 1588 support . . . 42
3.32 Controller area network (bxCAN) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43
3.33 Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 43
3.35 High-definition multimedia interface (HDMI) - consumer
3.36 Digital camera interface (DCMI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
3.39 Analog-to-digital converters (ADCs) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
3.41 Digital-to-analog converter (DAC)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
3.42 Serial wire JTAG debug port (SWJ-DP) . . . . . . . . . . . . . . . . . . . . . . . . . . 46
4 Pinouts and pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
5 Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
~~~~

### Count supplement page 4

~~~~text
Contents STM32F745xx STM32F746xx
6.1.2 Typical values  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
6.1.3 Typical curves  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
6.1.4 Loading capacitor  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
6.1.7 Current consumption measurement  . . . . . . . . . . . . . . . . . . . . . . . . . . 120
6.3.2 VCAP1/VCAP2 external capacitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
6.3.5 Reset and power control block characteristics  . . . . . . . . . . . . . . . . . . 125
6.3.9 External clock source characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . 146
6.3.13 Memory characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 157
6.3.15 Absolute maximum ratings (electrical sensitivity)  . . . . . . . . . . . . . . . . 160
6.3.18 NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
~~~~

### Count supplement page 5

~~~~text
STM32F745xx STM32F746xx Contents
6.3.27 FMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 193
6.3.29 Camera interface (DCMI) timing specifications . . . . . . . . . . . . . . . . . . 216
6.3.30 LCD-TFT controller (LTDC) characteristics  . . . . . . . . . . . . . . . . . . . . . 217
6.3.31 SD/SDIO MMC card host interface (SDMMC) characteristics . . . . . . . 219
7 Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 221
7.2 LQFP100, 14 x 14 mm low-profile quad flat package information  . . . . . 222
7.3 TFBGA100, 8 x 8 x 0.8 mm thin fine-pitch ball grid array
package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 224
7.4 WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip
scale package information  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 227
7.5 LQFP144, 20 x 20 mm low-profile quad flat package information  . . . . . 230
7.6 LQFP176, 24 x 24 mm low-profile quad flat package information  . . . . . 232
7.7 LQFP208, 28 x 28 mm low-profile quad flat package information  . . . . . 235
7.8 UFBGA 176+25, 10 x 10 x 0.65 mm ultra thin-pitch ball grid
array package information  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 238
7.9 TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array
package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 240
8 Ordering information  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 243
Appendix A Recommendations when using internal reset OFF  . . . . . . . . . . . 244
Revision history  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 246
~~~~

### Count supplement page 6

~~~~text
List of tables STM32F745xx STM32F746xx
List of tables
Table 2. STM32F745xx and STM32F746xx features and peripheral counts . . . . . . . . . . . . . . . . . . 15
Table 4. Regulator ON/OFF and internal reset ON/OFF availability. . . . . . . . . . . . . . . . . . . . . . . . . 32
Table 7. I2C implementation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
Table 10. STM32F745xx and STM32F746xx pin and ball definition  . . . . . . . . . . . . . . . . . . . . . . . . . 55
Table 11. FMC pin definition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 75
Table 12. STM32F745xx and STM32F746xx alternate function mapping . . . . . . . . . . . . . . . . . . . . . 78
Table 13. STM32F745xx and STM32F746xx register boundary addresses. . . . . . . . . . . . . . . . . . . 110
Table 14. STM32F745xx and STM32F746xx register boundary addresses. . . . . . . . . . . . . . . . . . . 114
Table 15. Voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120
Table 20. VCAP1/VCAP2 operating conditions  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125
Table 23.  Reset and power control block characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
Table 25. Typical and maximum current consumption in Run mode, code with data processing
 running from ITCM RAM, regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128
Table 26. Typical and maximum current consumption in Run mode, code with data processing
 running from flash memory (ART ON except prefetch / L1-cache ON)
or SRAM on AXI (L1-cache ON), regulator ON  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129
Table 27. Typical and maximum current consumption in Run mode, code with data processing
 running from flash memory or SRAM on AXI (L1-cache disabled), regulator ON . . . . . . 130
Table 28. Typical and maximum current consumption in Run mode, code with data processing
 running from flash memory on ITCM interface (ART disabled), regulator ON. . . . . . . . . 131
Table 29. Typical and maximum current consumption in Run mode, code with data processing
 running from flash memory (ART ON except prefetch / L1-cache ON)
or SRAM on AXI (L1-cache ON), regulator OFF. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132
Table 31. Typical and maximum current consumption in Sleep mode, regulator OFF. . . . . . . . . . . 133
Table 40. HSE 4-26 MHz oscillator characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 148
Table 41. LSE oscillator characteristics (fLSE = 32.768 kHz) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 149
~~~~

### Count supplement page 7

~~~~text
STM32F745xx STM32F746xx List of tables
Table 49. Flash memory programming. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 157
Table 51. Flash memory endurance and data retention . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 159
Table 60. NRST pin characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
Table 65. ADC static accuracy at fADC = 30 MHz. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 171
Table 75. Minimum I2CCLK frequency in all I2C modes  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 178
Table 76. I2C analog filter characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 179
Table 78. I2S dynamic characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 183
Table 79. SAI characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 185
Table 80. USB OTG full speed startup time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 187
Table 85. Dynamic characteristics: USB ULPI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 190
Table 87. Dynamics characteristics: Ethernet MAC signals for RMII . . . . . . . . . . . . . . . . . . . . . . . . 191
Table 88. Dynamics characteristics: Ethernet MAC signals for MII  . . . . . . . . . . . . . . . . . . . . . . . . . 192
Table 89. Asynchronous non-multiplexed SRAM/PSRAM/NOR read timings . . . . . . . . . . . . . . . . . 195
Table 90. Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT timings . . . . . . . . . . 195
Table 92. Asynchronous non-multiplexed SRAM/PSRAM/NOR write - NWAIT timings. . . . . . . . . . 197
~~~~

### Count supplement page 8

~~~~text
List of tables STM32F745xx STM32F746xx
Table 94. Asynchronous multiplexed PSRAM/NOR read-NWAIT timings . . . . . . . . . . . . . . . . . . . . 198
Table 96. Asynchronous multiplexed PSRAM/NOR write-NWAIT timings . . . . . . . . . . . . . . . . . . . . 200
Table 108. Quad-SPI characteristics in DDR mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 215
Table 109. DCMI characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 216
Table 111. Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V . . . . . . . . . . . . . 220
Table 112. Dynamic characteristics: eMMC characteristics, VDD=1.71V to 1.9V . . . . . . . . . . . . . . . 220
Table 113. LQPF100, 14 x 14 mm 100-pin low-profile quad flat package mechanical data. . . . . . . . 222
Table 114. TFBGA100, 8 x 8 × 0.8 mm thin fine-pitch ball grid array
package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 224
Table 115. TFBGA100 recommended PCB design rules (0.8 mm pitch BGA). . . . . . . . . . . . . . . . . . 226
Table 116. WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale
 package mechanical data  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 227
mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 230
mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 232
Table 120. LQFP208, 28 x 28 mm, 208-pin low-profile quad flat package
mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 235
Table 121. UFBGA 176+25, 10 × 10 × 0.65 mm ultra thin fine-pitch ball grid array
package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 238
Table 122. UFBGA176+25 recommended PCB design rules (0.65 mm pitch BGA)  . . . . . . . . . . . . . 239
Table 123. TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array
package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 240
Table 124. TFBGA216 recommended PCB design rules (0.8 mm pitch BGA). . . . . . . . . . . . . . . . . . 241
Table 126. Ordering information scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 243
Table 128. Document revision history  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 246
~~~~

### Count supplement page 9

~~~~text
STM32F745xx STM32F746xx List of figures
List of figures
Figure 1. Compatible board design for LQFP100 package   . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
Figure 2. STM32F745xx and STM32F746xx block diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
Figure 3. STM32F745xx and STM32F746xx AXI-AHB bus matrix architecture   . . . . . . . . . . . . . . . 21
Figure 4. VDDUSB connected to VDD power supply  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
Figure 5. VDDUSB connected to external power supply . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
Figure 6. Power supply supervisor interconnection with internal reset OFF . . . . . . . . . . . . . . . . . . . 27
Figure 7. PDR_ON control with internal reset OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28
Figure 9. Startup in regulator OFF: slow VDD slope
- power-down reset risen after VCAP_1/VCAP_2 stabilization . . . . . . . . . . . . . . . . . . . . . . . . 31
Figure 10. Startup in regulator OFF mode: fast VDD slope
- power-down reset risen before VCAP_1/VCAP_2 stabilization  . . . . . . . . . . . . . . . . . . . . . . 31
Figure 15. STM32F74xIx LQFP176 pinout  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
Figure 32. Typical application with an 8 MHz crystal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 149
Figure 34. HSI deviation versus temperature  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 151
Figure 35. LSI deviation versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152
Figure 40. Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
~~~~

### Count supplement page 10

~~~~text
List of figures STM32F745xx STM32F746xx
Figure 45. 12-bit buffered /non-buffered DAC . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 178
Figure 46. SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 181
Figure 47. SPI timing diagram - slave mode and CPHA = 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 182
Figure 49. I2S target timing diagram (Philips protocol)(1)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 184
Figure 50. I2S controller timing diagram (Philips protocol)(1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 184
Figure 51. SAI master timing waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 186
Figure 52. SAI slave timing waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 186
Figure 53. USB OTG full speed timings: definition of data signal rise and fall time. . . . . . . . . . . . . . 188
Figure 54. ULPI timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 189
Figure 56. Ethernet RMII timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 191
Figure 57. Ethernet MII timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 192
Figure 60. Asynchronous multiplexed PSRAM/NOR read waveforms. . . . . . . . . . . . . . . . . . . . . . . . 197
Figure 68. NAND controller waveforms for common memory read access . . . . . . . . . . . . . . . . . . . . 209
Figure 74. DCMI timing diagram  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 217
Figure 75. LCD-TFT horizontal timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 218
Figure 76. LCD-TFT vertical timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 218
Figure 81. TFBGA100, 8 × 8 × 0.8 mm thin fine-pitch ball grid array
Figure 82. TFBGA100, 8 x 8 x 0.8 mm thin fine-pitch ball grid array
Figure 83. WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale
Figure 84. WLCSP143, 4.539x 5.849 mm, 0.4 mm pitch wafer level chip scale
Figure 85. WLCSP143, 0.4 mm pitch wafer level chip scale package
top view example  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 229
~~~~

### Count supplement page 11

~~~~text
STM32F745xx STM32F746xx List of figures
Figure 92. UFBGA 176+25, 10 × 10 × 0.65 mm ultra thin fine-pitch ball grid array
Figure 93. UFBGA176+25, 10 x 10 x 0.65 mm, ultra fine-pitch ball grid array
Figure 94. TFBGA216, 13 × 13 × 0.8 mm thin fine-pitch ball grid array
Figure 95. TFBGA216, 13 x 13 x 0.8 mm thin fine-pitch ball grid array
~~~~

### Count supplement page 12

~~~~text
Introduction STM32F745xx STM32F746xx
This datasheet provides the ordering information and mechanical device characteristics of
available from the STMicroelectronics website www.st.com.
For information on the Arm®(a) Cortex®-M7 core, refer to the Cortex®-M7 technical
For information on the device errata with respect to the datasheet and reference manual,
www.st.com.
~~~~

### Count supplement page 13

~~~~text
STM32F745xx STM32F746xx Description
2 Description
The STM32F745xx and STM32F746xx devices are based on the high-performance Arm®
features a single floating point unit (SFPU) precision which supports all Arm® single-
The STM32F745xx and STM32F746xx devices incorporate high-speed embedded
Data TCM RAM for critical real-time data), 16 Kbytes of instruction TCM RAM (for critical
extensive range of enhanced I/Os and peripherals connected to two APB buses, two AHB
buses, a 32-bit multi-AHB bus matrix and a multi layer AXI interconnect supporting internal
purpose 16-bit timers including two PWM timers for motor control and one low-power timer
• Up to four I2Cs
• Six SPIs, three I2Ss in duplex mode. To achieve the audio class accuracy, the I2S
ULPI),
• Two SAI serial audio interfaces
• LCD-TFT display controller
Advanced peripherals include an SDMMC interface, a flexible memory control (FMC)
The STM32F745xx and STM32F746xx devices operate in the –40 to +105 °C temperature
range from a 1.7 to 3.6 V power supply. A dedicated supply input for USB (OTG_FS and
The STM32F745xx and STM32F746xx devices offer devices in 8 packages ranging from
100 pins to 216 pins. The set of included peripherals changes with the device chosen.
~~~~

### Count supplement page 14

~~~~text
Description STM32F745xx STM32F746xx
These features make the STM32F745xx and STM32F746xx microcontrollers suitable for a
• Industrial applications: PLC, inverters, circuit breakers,
~~~~

### Count supplement page 15

~~~~text
STM32F745xx STM32F746xx Description
Table 2. STM32F745xx and STM32F746xx features and peripheral counts
Flash memory in Kbytes 512 1024 512 1024 512 1024 512 1024 512 1024 512 1024 512 1024 512 1024 512 1024 512 1024
FMC memory controller Yes(1)
SPI / I2S 4/3 (simplex)(2) 6/3 (simplex)(2)
I2C 4
FS Yes
SAI 2
LCD-TFT No Yes No Yes No Yes No Yes No Yes
~~~~

### Count supplement page 16

~~~~text
Description STM32F745xx STM32F746xx
Number of channels
Number of channels
1. For the LQFP100 package, only FMC Bank1 is available. Bank1 can only support a multiplexed NOR/PSRAM memory using the NE1 Chip Select.
2. The SPI1, SPI2 and SPI3 interfaces give the flexibility to work in an exclusive way in either the SPI mode or the I2S audio mode.
4. VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to Section 3.17.2: Internal reset OFF).
5. Not available for WLCSP packages.
Table 2. STM32F745xx and STM32F746xx features and peripheral counts (continued)
~~~~

### Count supplement page 17

~~~~text
STM32F745xx STM32F746xx Description
The STM32F745xx and STM32F746xx devices are fully pin-to-pin, compatible with the
The STM32F745xx and STM32F746xx LQFP144, LQFP176, LQFP208, TFBGA216,
PC3
VDD
VSSA
PA3
VSS
VDD
PA4
PA5
PA6
PA7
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
PC4
PB10
PB11
VCAP1
VDD
PE15
STM32F745xx / STM32F746xx  18
VSS
VDD
VSS
PA4
PA5
PA6
PA7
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
PC4
PB10
PB11
VCAP1
VDD
PE15
PC3
VSSA
PA0-WKUP
PA1
PA2
PA3
PA0-WKUP
PA1
PA2
~~~~

### Count supplement page 18

~~~~text
Description STM32F745xx STM32F746xx
Figure 2. STM32F745xx and STM32F746xx block diagram
1. The timers connected to APB2 are clocked from TIMxCLK up to 216 MHz, while the timers connected to APB1 are clocked
GPIO PORT A
AHB/APB2
EXT IT. WKUP168 AF
PA[15:0]
TIM1 / PWM
4 compl. chan. (TIM1_CH1[1:4]N),
4 chan. (TIM1_CH1[1:4]ETR,
BKIN as AF
USART1
RX, TX, CK,
CTS, RTS as AF
SPI1/I2S1
A P B 2 60 M Hz
APB1 30MHz
8 analog inputs common
VDDREF_ADC
UART4
MOSI/SD, SCK/CK
NSS/WS, MCK as AF
SPI3/I2S3
TX, RXbxCAN2
DAC_OUT1
as AF
WWDG
4 KB BKPSRAM
OSC32_IN
OSC32_OUT
VDDA, VSSA
NRST
irDA
16b
SDMMC1
D[7:0]
CMD, CK as AF
DMA2
SCL, SDA, SMBA as AFI2C3/SMBUS
FIFO
MII or RMII as AF
MDIO as AF
DP, DM
ULPI:CK, D[7:0], DIR, STP, NXT
ID, VBUS, SOF
DMA2
8 Streams
FIFO
SRAM1 240 KB
CLK, NE [3:0], A[23:0],
D[31:0], NOEN, NWEN,
NBL[3:0], SDCLKE[1:0], SDNE[1:0],
SDNWE, NL
NWAIT, INTR
HSYNC, VSYNC
PUIXCLK, D[13:0]
OTG FS
DM
ID, VBUS, SOF
FIFO
FIFO
US AR T 2MBpsTemperature sensor
ADC1
ADC2
ADC3
POR/PDR
Int
MAN G T
RC LS
IWDG
PCLKx
VDD = 1.7/1.8 to 3.6 V
VSS
VDD Power managmt
APB2   108 MHz (max)
LS
TIM14
TIM92 channels as AF
channels
FLASH 1MB
TIM2
TIM3
TIM4
TIM5
TIM12
FIFO
APB1   54 MHz (max)
SRAM2 16 KB
FIFO
DMA1
8 Streams
FIFO
PB[15:0]
PC[15:0]
PD[15:0]
PE[15:0]
PF[15:0]
PG[15:0]
PH[15:0]
PI[15:0]
GPIO PORT B
GPIO PORT C
GPIO PORT D
GPIO PORT E
GPIO PORT F
GPIO PORT G
GPIO PORT H
GPIO PORT I
TIM8 / PWM 16b
16b
TIM10 16b
TIM11 16b
irDA USART6
4 compl. chan.(TIM8_CH1[1:4]N),
4 chan. (TIM8_CH1[1:4], ETR,
BKIN as AF
1 channel as AF
1 channel as AF
RX, TX, CK,
CTS, RTS as AF
8 analog inputs common
to the ADC1 & 2
8 analog inputs for ADC3
DAC_OUT2
as AF
16b
16b
I2C1/SMBUS
SCL, SDA, SMBA as AF
SCL, SDA, SMBA as AF
SPI2/I2S2 MOSI/SD, SCK/CK
NSS/WS, MCK as AF
TX, RX
RX, TX as AF
RX, TX as AF
RX, TX as AF
CTS, RTS as AF
RX, TX as AF
CTS, RTS as AF
1 channel as AF
UART5
USART3
USART2
irDA
16b
16b
16b
1 channel as AFTIM13
2 channels as AF
32b
16b
16b
4 channels, ETR as AF
4 channels, ETR as AF
4 channels, ETR as AF
DMA1
AHB/APB1
LS
OSC_IN
OSC_OUT
XTAL OSC
4- 26MHz
FIFO
SPI4SCK, NSS as AF
SPI5SCK, NSS as AF
MOSI, MISO,
MOSI, MISO,
SPI6SCK, NSS as AF MOSI, MISO,
RX, TX as AFUART7
RX, TX as AFUART8
FIFO
PJ[15:0] GPIO PORT J
PK[7:0] GPIO PORT K
SAI1SD, SCK, FS, MCLK as AF
FIFO
NRAS, NCAS, NADV
LCD_R[7:0], LCD_G[7:0], LCD_B[7:0],
LCD_HSYNC, LCD_VSYNC, LCD_DE,
LCD_CLK
RTC_AF1
RTC_AF1
AXIM
AHBP
AHBS
DTCM
TRACED[3:0]
JTRST, JTDI,
JTCK/SWCLK
JTDO/SWD, JTDO
JTAG & SW
DTCM RAM 64KB
ITCM RAM 16KB
Quad-SPI CLK, CS,D[3:0]
VDDUSB = 3.0 to 3.6V
WKUP[4:0]
LPTIM1 16b
SPDIFRX SPDIFRX[3:0] as AF
SCL, SDA, SMBA as AFI2C4/SMBUSSAI2SD, SCK, FS, MCLK as AF
FIFO
External memory controller (FMC)
216MHz
 4KB
 4KB
@VDD
@VDD@VDDA
Digital filter
MOSI/SD, SCK/CK
NSS/WS, MCK as AF
~~~~

### Count supplement page 19

~~~~text
STM32F745xx STM32F746xx Functional overview
3 Functional overview
embedded systems. It was developed to provide a low-cost platform that meets the needs of
MCU implementation, with a reduced pin count and a low-power consumption, while
delivering an outstanding computational performance and low interrupt latency.
– 64-bit ITCM interface
– 2x32-bit DTCM interfaces
• Harvard instruction and data caches and AXI master (AXIM) interface.
• Dedicated low-latency AHB-Lite peripheral (AHBP) interface.
The processor supports a set of DSP instructions which allow efficient signal processing and
Its single precision FPU (floating point unit) speeds up the software development by using
Figure 2 shows the general block diagram of the STM32F745xx and STM32F746xx
prevent one task to accidentally corrupt the memory or resources used by any other active
task. This memory area is organized into up to 8 protected areas that can in turn be divided
up into 8 subareas. The protection area sizes are between 32 bytes and the whole 4
time operating system). If a program accesses a memory location that is prohibited by the
MPU, the RTOS can detect it and take action. In an RTOS environment, the kernel can
dynamically update the MPU area setting, based on the process to be executed.
The MPU is optional and can be bypassed for applications that do not need it.
~~~~

### Count supplement page 20

~~~~text
Functional overview STM32F745xx STM32F746xx
The STM32F745xx and STM32F746xx devices embed a flash memory of up to 1 Mbyte
configurable generator polynomial value and size.
or storage integrity. In the scope of the EN/IEC 60335-1 standard, they offer a mean of
of the software during runtime, to be compared with a reference signature generated at link-
– SRAM1 on AHB bus Matrix: 240 Kbytes
– SRAM2 on AHB bus  Matrix: 16 Kbytes
– DTCM-RAM on TCM interface (Tighly Coupled Memory interface): 64 Kbytes for
• Instruction RAM (ITCM-RAM) 16 Kbytes:
– It is mapped on TCM interface and reserved only for CPU Execution/Instruction
The Data TCM RAM is accessible by the GP-DMAs and peripherals DMAs through specific
AHB slave of the CPU.The TCM RAM instruction is reserved only for CPU. It is accessed at
CPU clock speed with 0-wait states.
This area is accessible only from the CPU. Its content is protected against possible
The STM32F745xx and STM32F746xx system architecture is based on 2 sub-systems:
Ethernet, USB HS, LCD-TFT, and DMA2D) and the slaves (flash memory, RAM,
FMC, Quad-SPI, AHB and APB peripherals) and ensures a seamless and an
~~~~

### Count supplement page 21

~~~~text
STM32F745xx STM32F746xx Functional overview
Figure 3. STM32F745xx and STM32F746xx AXI-AHB bus matrix architecture
1. The above figure has large wires for 64-bits bus and thin wires for 32-bits bus.
The devices feature two general-purpose dual-port DMAs (DMA1 and DMA2) with 8
support burst transfer and are designed to provide the maximum peripheral bandwidth
The two DMA controllers support circular buffer management, so that no specific code is
needed when the controller reaches the end of the buffer. The two DMA controllers also
SRAM1
240KB
16KB
FMC external
DTCM RAM
AXIM 16KB
64KB
APB1
APB2
AHBS
GP
GP
DMA_PI
DMA_P2
ETHERNET_M
USB_HS_M
LCD-TFT Chrom-ART
LCD-TFT_M
~~~~

### Count supplement page 22

~~~~text
Functional overview STM32F745xx STM32F746xx
trigger on each stream. Configuration is made by software and transfer sizes between
• SPI and I2S
• I2C
• SAI
3.8 Flexible memory controller (FMC)
The Flexible memory controller (FMC) includes three memory controllers:
The main features of the FMC controller are the following:
• 8-,16-,32-bit data bus width
• Independent Chip Select control for each memory bank
• Independent configuration for each memory bank
• The Maximum FMC_CLK/FMC_SDCLK frequency for synchronous accesses is
LCD parallel interface
The FMC can be configured to interface seamlessly with most graphic LCD controllers. It
~~~~

### Count supplement page 23

~~~~text
STM32F745xx STM32F746xx Functional overview
effective graphic applications using LCD modules with embedded controllers or high
The opcode and the frame format are fully programmable. Communication can be either in
• Flexible blending between two layers using alpha value (per pixel or constant)
blitting, row data copy and pixel format conversion. It supports the following functions:
• Rectangle copy with pixel format conversion
~~~~

### Count supplement page 24

~~~~text
Functional overview STM32F745xx STM32F746xx
and handle up to 97 maskable interrupt channels plus the 16 interrupt lines of the Cortex®-
• Interrupt entry vector table address passed directly to the core
This hardware block provides flexible interrupt management features with minimum interrupt
interrupt/event requests. Each line can be independently configured to select the trigger
maintains the status of the interrupt requests. The EXTI can detect an external line with a
pulse width shorter than the Internal APB2 clock period. Up to 168 GPIOs can be connected
switches back to the internal RC oscillator and a software interrupt is generated (if enabled).
example if an indirectly used external oscillator fails).
class performance. In this case, the I2S and SAI master clock can generate all standard
~~~~

### Count supplement page 25

~~~~text
STM32F745xx STM32F746xx Functional overview
3.15 Boot modes
At startup, the boot memory space is selected by the BOOT pin and BOOT_ADDx option
bytes, allowing to program any boot memory address from 0x0000 0000 to 0x3FFF FFFF
backup registers (through power switch) when VDD is not present.
• VDD = 1.7 to 3.6 Vexternal power supply for I/Os and the internal regulator (when
enabled), provided externally through VDD pins.
• VSSA, VDDA = 1.7 to 3.6 V: external analog power supplies for ADC, DAC, reset blocks,
RCs and PLL. VDDA and VSSA must be connected to VDD and VSS, respectively.
Note: VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to
• VDDUSB can be connected either to VDD or an external independent power supply (3.0
to 3.6V) for USB transceivers (refer to Figure 4 and Figure 5). For example, when
VDDUSB. When the VDDUSB is connected to a separated power supply, it is independent
from VDD or VDDA but it must be the last supply to be provided and the first to
disappear. The following conditions VDDUSB must be respected:
– During power-on phase (VDD < VDD_MIN), VDDUSB should be always lower than
VDD
– During power-down phase (VDD < VDD_MIN), VDDUSB should be always lower than
VDD
– In operating mode phase, VDDUSB could be lower or higher than VDD:
VDDUSB are operating between VDDUSB_MIN and VDDUSB_MAX.
only one USB transceiver is used in the application, the GPIOs associated to the
VDDUSB are operating between VDD_MIN and VDD_MAX.
~~~~

### Count supplement page 26

~~~~text
Functional overview STM32F745xx STM32F746xx
Figure 4. VDDUSB connected to VDD power supply
On packages embedding the PDR_ON pin, the power supply supervisor is enabled by
holding PDR_ON high. On the other packages, the power supply supervisor is always
The device has an integrated power-on reset (POR)/ power-down reset (PDR) circuitry
coupled with a Brownout reset (BOR) circuitry. At power-on, POR/PDR is always active and
VDD_MIN
VDD= VDDA = VDDUSB
VDD_MAX
VDD
VDDUSB_MIN
VDD_MIN
USB functional area
VDD =VDDA
functional
functional
~~~~

### Count supplement page 27

~~~~text
STM32F745xx STM32F746xx Functional overview
option bytes. The device remains in reset mode when VDD is below a specified threshold,
VPOR/PDR or VBOR, without the need for an external reset circuit.
the VDD/VDDA power supply and compares it to the VPVD threshold. An interrupt can be
generated when VDD/VDDA drops below the VPVD threshold and/or when VDD/VDDA is
This feature is available only on packages featuring the PDR_ON pin. The internal power-on
reset (POR) / power-down reset (PDR) circuitry is disabled through the PDR_ON pin.
An external power supply supervisor should monitor VDD and should maintain the device in
reset mode as long as VDD is below a specified threshold. PDR_ON should be connected to
VSS. Refer to Figure 6: Power supply supervisor interconnection with internal reset OFF.
The VDD specified threshold, below which the device must be maintained under reset, is
• The integrated power-on reset (POR) / power-down reset (PDR) circuitry is disabled
• VBAT functionality is no more available and VBAT pin should be connected to VDD.
PDR_ON signal when connected to VSS.
PDR not active : 1.7v< VDD<3.6v
signal (optional)
VDD
VSS
~~~~

### Count supplement page 28

~~~~text
Functional overview STM32F745xx STM32F746xx
On packages embedding the BYPASS_REG pin, the regulator is enabled by holding
BYPASS_REG low. On all other packages, the regulator is always enabled.
VDD
NRST
~~~~

### Count supplement page 29

~~~~text
STM32F745xx STM32F746xx Functional overview
Two external ceramic capacitors should be connected on VCAP_1 and VCAP_2 pin.
This feature is available only on packages featuring the BYPASS_REG pin. The regulator is
disabled by holding BYPASS_REG high. The regulator OFF mode allows to supply
externally a V12 voltage source through VCAP_1 and VCAP_2 pins.
be aligned with the targeted maximum frequency.The two 2.2 µF ceramic capacitors should
be replaced by two 100 nF decoupling capacitors.
supply supervisor should be used to monitor the V12 of the logic power domain. PA0 pin
2. The over-drive mode is not available when VDD = 1.7 to 2.1 V.
~~~~

### Count supplement page 30

~~~~text
Functional overview STM32F745xx STM32F746xx
• PA0 cannot be used as a GPIO pin since it allows to reset a part of the V12 logic power
domain which is not reset by the NRST pin.
• As long as PA0 is kept low, the debug mode cannot be used under power-on reset. As
a consequence, PA0 and NRST pins must be managed separately if the debug
• VDD should always be higher than VCAP_1 and VCAP_2 to avoid current injection
• If the time for VCAP_1 and VCAP_2 to reach V12 minimum value is faster than the time for
VDD to reach 1.7 V, then PA0 should be kept low to cover both conditions: until VCAP_1
and VCAP_2 reach V12 minimum value and until VDD reaches 1.7 V (see Figure 9).
than the time for VDD to reach 1.7 V, then PA0 could be asserted low externally (see
• If VCAP_1 and VCAP_2 go below V12 minimum value and VDD is higher than 1.7 V, then a
reset must be asserted on PA0 pin.
BYPASS_REG
PA0
VDD
NRST
VDD
Ext. reset controller active
~~~~

### Count supplement page 31

~~~~text
STM32F745xx STM32F746xx Functional overview
Figure 9. Startup in regulator OFF: slow VDD slope
Figure 10. Startup in regulator OFF mode: fast VDD slope
VDD
NRST
VDD
~~~~

### Count supplement page 32

~~~~text
Functional overview STM32F745xx STM32F746xx
• Calendar with subsecond, seconds, minutes, hours (12 or 24 format), week day, date,
• Digital calibration circuit with 0.95 ppm resolution, to compensate for quartz crystal
• Three anti-tamper detection pins with programmable filter.
from the VDD supply when present or from the VBAT pin.
• An external resonator or oscillator(LSE)
• The high-speed external clock (HSE) divided by 32.
VSS
BYPASS_REG set
to VSS
BYPASS_REG set
~~~~

### Count supplement page 33

~~~~text
STM32F745xx STM32F746xx Functional overview
The RTC is functional in VBAT mode and in all low-power modes when it is clocked by the
LSE. When clocked by the LSI, the RTC is not functional in VBAT mode, but is functional in
and the HSE crystal oscillators are disabled.
source can be one of the 16 external lines, the PVD output, the RTC alarm / wake-up /
voltage regulator is switched off so that the entire 1.2 V domain is powered off. The
a rising or falling edge on one of the 6 WKUP pins (PA0, PA2, PC1, PC13, PI8, PI11),
and the 1.2 V domain is controlled by an external power.
~~~~

### Count supplement page 34

~~~~text
Functional overview STM32F745xx STM32F746xx
Note: When the microcontroller is supplied from VBAT, external interrupts and RTC alarm/events
When PDR_ON pin is connected to VSS (Internal Reset OFF), the VBAT functionality is no
~~~~

### Count supplement page 35

~~~~text
STM32F745xx STM32F746xx Functional overview
type Timer Counter resolution Counter type Prescaler factor DMA request generation Capture/ compare channels Complem entary output Max interfac e clock (MHz) Max timer clock (MHz)(1)
Yes 0 No 54 108/216
~~~~

### Count supplement page 36

~~~~text
Functional overview STM32F745xx STM32F746xx
TIMx timers. If configured as 16-bit PWM generators, they have full modulation capability (0-
~~~~

### Count supplement page 37

~~~~text
STM32F745xx STM32F746xx Functional overview
• Maskable system interrupt generation when the counter reaches 0
~~~~

### Count supplement page 38

~~~~text
Functional overview STM32F745xx STM32F746xx
3.23 Inter-integrated circuit interface (I2C)
The devices embed four I2C. Refer to Table 7: I2C implementation for the features
The I2C bus interface handles communication between the microcontroller and the serial
I2C bus. It controls all I2C bus-specific sequencing, protocol, arbitration and timing.
The I2C peripheral supports:
• System Management Bus (SMBus) specification rev 2.0 compatibility:
– Hardware PEC (Packet Error Checking) generation and verification with ACK
• Power System Management Protocol (PMBusTM) specification rev 1.1 compatibility
~~~~

### Count supplement page 39

~~~~text
STM32F745xx STM32F746xx Functional overview
• A common programmable transmit and receive baud rate of up to 27 Mbit/s when
• Programmable data order with MSB-first or LSB-first shifting
• Swappable Tx/Rx pin configuration
• Smartcard mode ( T=0 and T=1 asynchronous protocols for Smartcards as defined in
~~~~

### Count supplement page 40

~~~~text
Functional overview STM32F745xx STM32F746xx
interfaces (I2S)
support NSS pulse mode, TI mode and Hardware CRC calculation. All SPIs can be served
Three standard I2S interfaces (multiplexed with SPI1, SPI2 and SPI3) are available. They
I2S interfaces is/are configured in master mode, the master clock can be output to the
block: I2S standards, LSB or MSB-justified, PCM/DSP, TDM, AC’97 and SPDIF output,
IrDA SIR ENDEC block X X
~~~~

### Count supplement page 41

~~~~text
STM32F745xx STM32F746xx Functional overview
The SPDIFRX peripheral, is designed to receive an S/PDIF flow compliant with IEC-60958
and IEC-61937. These standards support simple stereo streams up to high sample rate,
• Communication using DMA for control and user channel information
The devices feature an additional dedicated PLL for audio I2S and SAI applications. It allows
to achieve error-free I2S sampling clock accuracy without compromising on the CPU
The PLLI2S configuration can be modified to manage an I2S/SAI sample rate change
The audio PLL can be programmed with very low error to obtain sampling rates ranging
~~~~

### Count supplement page 42

~~~~text
Functional overview STM32F745xx STM32F746xx
The interface allows data transfer at up to 50 MHz, and is compliant with the SD Memory
card specification version 2.0.
The SDMMC card specification version 2.0 is also supported with two different databus
(MII) or a reduced medium-independent interface (RMII). The microcontroller requires an
fiber, etc.). The PHY is connected to the device MII port using 17 signals for MII or 9 signals
for RMII, and can be clocked using the 25 MHz (MII) from the microcontroller.
• Internal FIFOs to buffer transmit and receive frames. The transmit FIFO and the
receive FIFO are both 2 Kbytes.
(PTP V2) with the time stamp comparator connected to the TIM2 input
~~~~

### Count supplement page 43

~~~~text
STM32F745xx STM32F746xx Functional overview
The two CANs are compliant with the 2.0A and B (active) specifications with a bitrate up to 1
Mbit/s. They can receive and transmit standard frames with 11-bit identifiers as well as
transceivers. The USB OTG FS peripheral is compliant with the USB 2.0 specification and
with the OTG 2.0 specification. It has software-configurable endpoint setting and supports
• Software configurable to OTG1.3 and OTG2.0 modes of operation
• USB 2.0 LPM (Link Power Management) support
The USB OTG HS peripheral is compliant with the USB 2.0 specification and with the OTG
2.0 specification. It has software-configurable endpoint setting and supports
~~~~

### Count supplement page 44

~~~~text
Functional overview STM32F745xx STM32F746xx
• Software configurable to OTG1.3 and OTG2.0 modes of operation
• USB 2.0 LPM (Link Power Management) support
interface can sustain a data transfer rate up to 54 Mbyte/s at 54 MHz. It features:
~~~~

### Count supplement page 45

~~~~text
STM32F745xx STM32F746xx Functional overview
Additional logic functions embedded in the ADC interface allow:
3.41 Digital-to-analog converter (DAC)
~~~~

### Count supplement page 46

~~~~text
Functional overview STM32F745xx STM32F746xx
~~~~

### Count supplement page 47

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
4 Pinouts and pin description
2. The above figure shows the package top view.
PE2
PE3
PE4
PE5
PE6
PC14-OSC32_IN
PC15-OSC32_OUT
VSS
PH0-OSC_IN
PC0
PC1
PC2
PC3
VSSA
VSS
PC9
PC8
PC7
PC6
VSS
PA4
PB1
PB2
PE7
PE8
PE9
VSS
PD7
PD6
PD5
PD4
PD3
PD2
PD1
PD0
PC12
PC11
PC10
PC13-ANTI_TAMP
PH1-OSC_OUT
PA1
PA2
PA3
PA5
PA6
PA7
PC4
PB0
PC5
PE13
PE14
PE15
PB10
PB11
PE10
PE12
PE11
VSS
PD12
PD11
PD8
PB15
PB14
PB13
PB12
PD9
PD10
PD13
PD14
PD15
PA9
PA8
PA10
PA11
PA12
PA13
PA15
PA14
PE1
PE0
PB9
PB8
PB7
PB6
PB5
PB4
PB3
~~~~

### Count supplement page 48

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
1. The above figure shows the package top view.
B
E
F
G
H
J
PC14
PH1
PH0
PC15
VSS
PC13
VSS
PC2
PA1
PA2
PA3
PE2
PE4
PE3
PE5
PE6
PA5
PA6
PA7
PB9
PB8
PB1
PB7
PB6
PE9
PB4
PD5
PB3
PD2
PB11
PA15
PC11
PC12
PD1
PD0
PD14
PB13
PB12
PA14
PC10
PA9
PA8
PC9
PD10
PD9
PD8
PA13
PA12
PA11
PA10
PC7
PB14
PD13
PD12
PC0
VSSA
PC1
PC3
PA4
PC4
PB2
PE10
PE14
PD15
PC8
PD11
PC6
PB15
PC5 PE7 PE11 PE15
PE1
PE0
PB5
PD6
PD7
PD3
PD4
VSS VSS BYPASS -REG VCAP_2
PB0 PE8 PE12 PB10
PE13
~~~~

### Count supplement page 49

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
B
E
F
G
H
J
L
M
N
PE4
PC14
PC15
PF0
PF3
PF8
PH0
PC1
PA3
PE1
PE0
PE3
PC13
PF2
PF6
PH1
PC2
VSSA
PA4
PA6
PC3
PF13
PF14
PG13
~~~~

### Count supplement page 50

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
PE 1
PE 0
PB 9
PB 8
PB 7
PB 6
PB 5
PB 4
PB 3
PG15
VSS
PG14
PG13
PG12
PG11
PG10
PG9
PD7
PD6
VSS
PD5
PD4
PD3
PD2
PD1
PD0
PC12
PC11
PC10
PA 1 5
PA 1 4
PE 2 VDDPE 3 VSSPE 4
PE 5 PA 1 3
PE 6 PA 1 2
VBAT PA 1 1
PC13 PA 1 0
PC14 PA 9
PC15 PA 8
PF0 PC9
PF1 PC8
PF2 PC7
PF3 PC6
PF4 VDDUSBPF5 VSSVSS PG8
VDD PG7
PF6 PG6
PF7 PG5
PF8 PG4
PF9 PG3
PF10 PG2
PH0 PD15
PH1 PD14
NR ST VDDPC0 VSSPC1 PD13
PC2 PD12
PC3 PD11
VSSA
PD9
VREF+ PD8
VDDA PB 15
PA 0 PB 14
PA 1 PB 13
PA 2 PB 12
PA 3
VSS
PA 4
PA 5
PA 6
PA 7
PC4
PC5
PB 0
PB 1
PB 2
PF11
PF12
PF13
PF14
PF15
PG0
PG1
PE 7
PE 8
PE 9
VSS
PE 10
PE 11
PE 12
PE 13
PE 14
PE 15
PB 10
PB 11
VSS
~~~~

### Count supplement page 51

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
Figure 15. STM32F74xIx LQFP176 pinout
PE1
PE0
PB9
PB8
PB7
PB6
PB5
PB4
PB3
PG15
VSS
PG14
PG13
PG12
PG11
PG10
PG9
PD7
PD6
VSS
PD5
PD4
PD3
PD2
PD1
PD0
PC12
PC11
PC10
PI7
PI6
PE2
PE3
VSS
PE4
PE5
PA13
PE6
PA12
PA11
PI8
PA10
PC14
PA9
PC15
PA8
PF0
PC9
PF1
PC8
PF2
PC7
PF3
PC6
PF4
PF5
VSS
PG8
PG7
PF6
PG6
PF7
PG5
PF8
PG4
PF9
PG3
PF10
PG2
PH0
PD15
PH1
PD14
PC0
VSS
PC1
PD13
PC2
PD12
PC3
PD11
PD10
PD9
PD8
PB15
PB14
PA1
PB13
PA2
PB12
PA3
PA4
PA5
PA6
PA7
PC4
PC5
PB0
PB1
PB2
PF11
PF12
VSS
PF13
PF14
PF15
PG0
PG1
PE7
PE8
PE9
VSS
PE10
PE11
PE12
PE13
PE14
PE15
PB10
PB11
PI4
PA15
PA14
VSS
PI3
PI2
PI5
PH4
PH5
PH6
PH7
PH8
PH9
PH10
PH11 88
PI1
PI0
PH15
PH14
PH13
VSS
PH12
PC13
PI9
PI10
PI11
VSS
PH2
PH3
VSS
VSSA
~~~~

### Count supplement page 52

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
PI7
PI6
PI5
PI4
VSS
PE1
PE0
PB9
PB8
PB7
PB6
PB5
PB4
PB3
PG15
PK7
PK6
PK5
PK4
PK3
VSS
PG14
PG13
PG12
PG11
PG10
PG9
PJ15
PJ14
PJ13
PJ12
PD7
PD6
VSS
PD5
PD4
PD3
PD2
PD1
PD0
PC12
PC11
PC10
PA15
PA14
PI3
15 142
PE2
PE3
PE4
PE5
PE6
PI8
PC14
PC15
PI9
PI10
PI11
VSS
PF0
PF1
PF2
PI12
PI13
PI14
PF3
PF4
PF5
VSS
PF6
PF7
PF8
PF9
PF10
PH0
PH1
PC0
PC1
PC2
PC3
VSSA
PA1
PA2
PH2
PH3
PH4
PH5
PA3
VSS
PI2
PI1
PI0
PH15
PH14
PH13
VSS
PA13
PA12
PA11
PA10
PA9
PA8
PC9
PC8
PC7
PC6
VSS
PG8
PG7
PG6
PG5
PG4
PG3
PG2
PK2
PK1
PK0
VSS
PJ11
PJ10
PJ9
PJ8
PJ7
PJ6
PD15
PD14
VSS
PD13
PD12
PD11
PD10
PD9
PD8
PB15
PB14
PB13
PA4
PA5
PA6
PA7
PC4
PC5
VSS
PB0
PB1
PB2
PI15
PJ0
PJ1
PJ2
PJ3
PJ4
PF11
PF12
VSS
PF13
PF14
PF15
PG0
PG1
PE7
PE8
PE9
VSS
PE10
PE11
PE12
PE13
PE14
PE15
PB10
PB11
VSS
PJ5
PH6
PH7
PH8
PH9
PH10
PH11
PH12
PB12
~~~~

### Count supplement page 53

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
1 2 3 9 10 11 12 13 14 15
APE3PE2PE1 PE0 PB8 PB5 PG14 PG13 PB4 PB3 PD7 PC12 PA15 PA14 PA13
BPE4PE5PE6 PB9 PB7 PB6 PG15 PG12 PG11 PG10 PD6 PD0 PC11 PC10 PA12
C VBAT PI7 PI6 PI5 PDR_ONVDD VDD VDD VDD PG9 PD5 PD1 PI3 PI2 PA11
D PC13 PI8 PI9 PI4 BOOT0 VSS VSS VSS PD4 PD3 PD2 PH15 PI1 PA10
E PC14 PF0 PI10 PI11 PH13 PH14 PI0 PA9
FPC15VSS VDD PH2 VSS VSS VSS VSS VSS VSS VCAP2 PC9 PA8
G PH0 VSS VDD PH3 VSS VSS VSS VSS VSS VSS VDD PC8 PC7
H PH1 PF2 PF1 PH4 VSS VSS VSS VSS VSS VSS VDDUSB PG8 PC6
J NRST PF3 PH5 VSS VSS VSS VSS VSS VDD VDD PG7 PG6
K PF7 PF6
PF4
VDD VSS VSS VSS VSS VSS PH12 PG5 PG4 PG3
L PF10 PF9
PF5
REG PH11 PH10 PD15 PG2
PF8
PC1 PC2 PC3 PB2 PG1 VSS VSS VCAP_1 PH6 PH8 PH9 PD14 PD13
NVREF- PA0 PA4 PC4 PF13 PG0 VDD VDD VDD PE13 PH7 PD12 PD11 PD10
PVREF+PA2 PA6 PA5 PC5 PF12 PF15 PE8 PE9 PE11 PE14 PB12 PB13 PD9 PD8
R VDDA PA3 PA7 PB1 PB0 PF11 PF14 PE7 PE10 PE12 PE15 PB10 PB11 PB14 PB15
VSS
PA1
~~~~

### Count supplement page 54

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
A PE4 PE3 PE2 PG14 PE1 PE0 PB8 PB5 PB4 PB3 PD7 PC12 PA15 PA14 PA13
B PE5 PE6 PG13 PB9 PB7 PB6 PG15 PG11 PJ13 PJ12 PD6 PD0 PC11 PC10 PA12
C VBAT PI8 PI4 PK7 PK6 PK5 PG12 PG10 PJ14 PD5 PD3 PD1 PI3 PI2 PA11
D PC13 PF0 PI5 PI7 PI10 PI6 PK4 PK3 PG9 PJ15 PD4 PD2 PH15 PI1 PA10
E PC14 PF1 PI12 PI9 PDR _ON BOOT0 VDD VDD VDD VDD VCAP_2 PH13 PH14 PI0 PA9
F PC15 VSS PI11 VDD VDD VSS VSS VDD PK1 PK2 PC9 PA8
G PH0 PF2 PI13 PI15 VDD VSS VDDUSB PJ11 PK0 PC8 PC7
H PH1  PI14 PH4 VDD VSS VSS VDD PJ8 PJ10 PG8 PC6
J NRST PF4  PH5 PH3 VDD VSS VSS VDD PJ7 PJ9 PG7 PG6
K PF7 PF6 PF5  PH2 VDD VSS VSS VSS VSS VSS VDD PJ6 PD15 PB13 PD10
L PF10 PF9 PF8 PC3 BYPASS  -REG VSS VDD VDD VDD VDD VCAP_1 PD14 PB12 PD9 PD8
M VSSA PC0 PC1 PC2 PB2 PF12 PG1 PF15 PJ4 PD12 PD13 PG3 PG2 PJ5 PH12
N VREF- PA1 PA0 PA4 PC4 PF13 PG0 PJ3 PE8 PD11 PG5 PG4 PH7 PH9 PH11
VREF+ PA2 PA6 PA5 PC5 PF14 PJ2 PF11 PE9 PE11 PE14 PB10 PH6 PH8 PH10
PA3 PA7 PB1 PB0 PJ0 PJ1 PE7 PE10 PE12 PE15 PE13 PB11 PB14  PB15
PF3
P
R VDDA
~~~~

### Count supplement page 55

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
Pin name Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name
B Dedicated BOOT pin
Table 10. STM32F745xx and STM32F746xx pin and ball definition
1 A3 D8 1 A2 1 1 A3 PE2 I/O FT -
TRACECLK, SPI4_SCK,
ETH_MII_TXD3,
FMC_A23, EVENTOUT
2 B3 C10 2 A1 2 2 A2 PE3 I/O FT - TRACED0, SAI1_SD_B, FMC_A19, EVENTOUT -
3 C3 B11 3 B1 3 3 A1 PE4 I/O FT -
TRACED1, SPI4_NSS,
SAI1_FS_A, FMC_A20,
DCMI_D4, LCD_B0,
~~~~

### Count supplement page 56

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
4 D3 D9 4 B2 4 4 B1 PE5 I/O FT -
SPI4_MISO,
SAI1_SCK_A, FMC_A21,
5 E3 E8 5 B3 5 5 B2 PE6 I/O FT -
TIM9_CH2, SPI4_MOSI,
SAI2_MCK_B, FMC_A22,
-- -----F5VDDS-- - -
6B2C116C16 6C1 VBAT S-- - -
- - - - D2 7 7 C2 PI8 I/O FT
7A2D107D18 8D1 PC13I/OFT
8A1D118E19 9E1
OSC32_I
N(PC14)
(3) EVENTOUT OSC32_IN
15)
-- -----G5VDDS-- - -
- - - - D3 11 11 E4 PI9 I/O FT -
CAN1_RX, FMC_D30,
LCD_VSYNC,
- - - - E3 12 12 D5 PI10 I/O FT -
ETH_MII_RX_ER,
FMC_D31, LCD_HSYNC,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 57

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
- - - - E4 13 13 F3 PI11 I/O FT - OTG_HS_ULPI_DIR, EVENTOUT WKUP6
- - F1110E21616D2 PF0 I/OFT- I2C2_SDA, FMC_A0, EVENTOUT -
- - E9 11 H3 17 17 E2 PF1 I/O FT - I2C2_SCL, FMC_A1, EVENTOUT -
- - F1012H21818G2 PF2 I/OFT- I2C2_SMBA, FMC_A2, EVENTOUT -
- - - - - - 19 E3 PI12 I/O FT - LCD_HSYNC, EVENTOUT -
- - - - - - 20 G3 PI13 I/O FT - LCD_VSYNC, EVENTOUT -
- - - - - - 21 H3 PI14 I/O FT - LCD_CLK, EVENTOUT -
- - G11 13 J2 19 22 H2 PF3 I/O FT - FMC_A3, EVENTOUT ADC3_IN9
- - F9 14 J3 20 23 J2 PF4 I/O FT - FMC_A4, EVENTOUT ADC3_IN14
- - F8 15 K3 21 24 K3 PF5 I/O FT - FMC_A5, EVENTOUT ADC3_IN15
TIM10_CH1, SPI5_NSS,
SAI1_SD_B, UART7_Rx,
SAI1_MCLK_B,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 58

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
SPI5_MISO,
SAI1_SCK_B,
- - G8 21 L2 27 30 L2 PF9 I/O FT -
SPI5_MOSI, SAI1_FS_B,
OSC_IN(
I/O FT - EVENTOUT OSC_IN(4)
13 D1 H10 24 H1 30 33 H1
OSC_OU
T(PH1)
14 E1 H9 25 J1 31 34 J1 NRST I/O RS T -- -
SAI2_FS_B,
OTG_HS_ULPI_STP,
FMC_SDNWE, LCD_R5,
SPI2_MOSI/I2S2_SD,
SAI1_SD_A, ETH_MDC,
SPI2_MISO,
FMC_SDNE0,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 59

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
OTG_HS_ULPI_NXT,
ETH_MII_TX_CLK,
FMC_SDCKE0,
19 G1 K10 31 M1 37 40 M1 VSSA S - - - -
UART4_TX, SAI2_SD_B,
ETH_MII_CRS,
SAI2_MCK_B,
ETH_MII_RX_CLK/ETH_
RMII_REF_CLK,
ETH_MDIO, LCD_R1,
ETH_MII_CRS,
FMC_SDCKE0, LCD_R0,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 60

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
FMC_SDNE0, LCD_R1,
I2C2_SDA, SPI5_NSS,
FMC_SDNWE,
OTG_HS_ULPI_D0,
-E6N11-L448-L5BYPASS _REG IFT- - -
SPI1_NSS/I2S1_WS,
SPI3_NSS/I2S3_WS,
DCMI_HSYNC,
DCMI_PIXCLK, LCD_G2,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 61

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
ETH_MII_RX_DV/ETH_R
MII_CRS_DV,
FMC_SDNWE,
II_RXD0, FMC_SDNE0,
II_RXD1, FMC_SDCKE0,
OTG_HS_ULPI_D1,
OTG_HS_ULPI_D2,
QUADSPI_CLK,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 62

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
FMC_SDNRAS,
- - N7 50 P6 60 71 M6 PF12 I/O FT - FMC_A6, EVENTOUT -
- - K6 53 N6 63 74 N6 PF13 I/O FT - I2C4_SMBA, FMC_A7, EVENTOUT -
- - L6 54 R7 64 75 P6 PF14 I/O FT - I2C4_SCL, FMC_A8, EVENTOUT -
- - M6 55 P7 65 76 M8 PF15 I/O FT - I2C4_SDA, FMC_A9, EVENTOUT -
- - N6 56 N7 66 77 N7 PG0 I/O FT - FMC_A10, EVENTOUT -
- - K5 57 M7 67 78 M7 PG1 I/O FT - FMC_A11, EVENTOUT -
FMC_D4, EVENTOUT
FMC_D5, EVENTOUT
FMC_D6, EVENTOUT
FMC_D7, EVENTOUT
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 63

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
TIM1_CH2, SPI4_NSS,
SAI2_SD_B, FMC_D8,
SAI2_SCK_B, FMC_D9,
SAI2_FS_B, FMC_D10,
SAI2_MCK_B, FMC_D11,
LCD_CLK, EVENTOUT
45 H7 L3 68 R11 78 89 R11 PE15 I/O FT - TIM1_BKIN, FMC_D12, LCD_R7, EVENTOUT -
OTG_HS_ULPI_D3,
ETH_MII_RX_ER,
ETH_MII_TX_EN/ETH_R
FMC_SDNE1, DCMI_D8,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 64

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
FMC_SDCKE1,
I2C3_SDA, FMC_D16,
DCMI_HSYNC, LCD_R2,
TIM12_CH2, FMC_D17,
DCMI_D0, LCD_R3,
FMC_D18, DCMI_D1,
FMC_D19, DCMI_D2,
FMC_D20, DCMI_D3,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 65

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
FMC_D13, EVENTOUT
56 J9 M1 78 P14 97 109 L14 PD9 I/O FT - USART3_RX, FMC_D14, EVENTOUT -
57 H9 H4 79 N15 98 110 K15 PD10 I/O FT - USART3_CK, FMC_D15, LCD_B3, EVENTOUT -
FMC_A16/FMC_CLE,
FMC_A17/FMC_ALE,
SAI2_SCK_A, FMC_A18,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 66

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
61 H8 J2 85 M14 104 116 L12 PD14 I/O FT - TIM4_CH3, UART8_CTS, FMC_D0, EVENTOUT -
62 G8 K1 86 L14 105 117 K13 PD15 I/O FT - TIM4_CH4, UART8_RTS, FMC_D1, EVENTOUT -
- - J1 87 L15 106 129 M13 PG2 I/O FT - FMC_A12, EVENTOUT -
- - G3 88 K15 107 130 M12 PG3 I/O FT - FMC_A13, EVENTOUT -
- - G5 89 K14 108 131 N12 PG4 I/O FT - FMC_A14/FMC_BA0, EVENTOUT -
- - G6 90 K13 109 132 N11 PG5 I/O FT - FMC_A15/FMC_BA1, EVENTOUT -
USART6_CK, FMC_INT,
DCMI_D13, LCD_CLK,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 67

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
FMC_SDCLK,
- - D2 94 G12 113 136 G10 VSS S - - - -
SDMMC1_D6, DCMI_D0,
SDMMC1_D7, DCMI_D1,
SDMMC1_D0, DCMI_D2,
SDMMC1_D1, DCMI_D3,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 68

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
OTG_FS_ID, DCMI_D1,
71 B10 E1 104 B15 123 146 B15 PA12 I/O FT -
73 E7 D1 106 F13 125 148 E11 VCAP_2 S - - - -
74 E5 D2 107 F12 126 149 F10 VSS S - - - -
FMC_D21, LCD_G2,
TIM8_CH2N, FMC_D22,
TIM8_CH3N, FMC_D23,
FMC_D24, DCMI_D13,
FMC_D25, DCMI_D8,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 69

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
FMC_D26, DCMI_D9,
FMC_D27, DCMI_D10,
- - A1 - C9 136 158 E10 VDD S - - - -
78 B9 A2 111 B14 139 161 B14 PC10 I/O FT -
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 70

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
81 D8 B3 114 B12 142 164 B12 PD0 I/O FT - CAN1_RX, FMC_D2, EVENTOUT -
82 E8 C4 115 C12 143 165 C12 PD1 I/O FT - CAN1_TX, FMC_D3, EVENTOUT -
FMC_CLK, DCMI_D5,
85 D7 B5 118 D10 146 168 D11 PD4 I/O FT - USART2_RTS, FMC_NOE, EVENTOUT -
86 B6 A4 119 C11 147 169 C10 PD5 I/O FT - USART2_TX, FMC_NWE, EVENTOUT -
FMC_NWAIT, DCMI_D10,
FMC_NE1, EVENTOUT
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 71

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
FMC_NE2/FMC_NCE,
FMC_NE3, DCMI_D2,
ETH_MII_TX_EN/ETH_R
FMC_NE4, LCD_B1,
II_TXD0, FMC_A24,
II_TXD1, FMC_A25,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 72

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
FMC_SDNCAS,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 73

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 74

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
      - These I/Os must not be used as a current source (e.g. to drive an LED).
register description sections in the STM32F75xxx and STM32F74xxx reference manual.
Note: For the UFBGA176 package, the balls “F6, F7, F8, F9, F10, G6, G7, G8, G9, G10, H6, H7,
Table 10. STM32F745xx and STM32F746xx pin and ball definition (continued)
~~~~

### Count supplement page 75

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
Pin name NOR/PSRAM/SR AM NOR/PSRAM Mux NAND16 SDRAM
PF1 A1 - - A1
PD11 A16 A16 CLE -
PD12 A17 A17 ALE -
PD15 D1 DA1 D1 D1
~~~~

### Count supplement page 76

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
PD3 CLK CLK - -
PD4 NOE NOE NOE -
PD5 NWE NWE NWE -
PD6 NWAIT NWAIT NWAIT -
PB7 NADV NADV - -
Pin name NOR/PSRAM/SR AM NOR/PSRAM Mux NAND16 SDRAM
~~~~

### Count supplement page 77

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
PF11 - - - SDNRAS
PG15 - - - SDNCAS
Pin name NOR/PSRAM/SR AM NOR/PSRAM Mux NAND16 SDRAM
~~~~

### Count supplement page 78

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
Table 12. STM32F745xx and STM32F746xx alternate function mapping
ART6/UA
CAN1/2/T
TIM8_ET
R ---USART2 _CTS UART4_ TX - SAI2_SD_ B ETH_MII_ CRS ---EVEN TOUT
RX_CLK/
PA3 - TIM2_C H4 TIM5_C H4 TIM9_CH 2 ---USART2 _RX --OTG_HS_ ULPI_D0 ETH_MII_ COL --LCD_B5EVEN TOUT
_CK --- -OTG_HS _SOF DCMI_H SYNC LCD_VS YNC EVEN TOUT
PA6 - TIM1_B KIN TIM3_C H1 TIM8_BKI N - SPI1_MI SO -- -TIM13_C H1 ---DCMI_PI XCLK LCD_G2 EVEN TOUT
PA7 - TIM1_C H1N TIM3_C H2 TIM8_CH 1N - SPI1_M OSI/I2S1 _SD -- -TIM14_C H1 - ETH_MII_ RX_DV/E TH_RMII_ CRS_DV FMC_SD NWE --EVEN TOUT
PA8 MCO1 TIM1_C H1 - TIM8_BKI N2 I2C3_SC L --USART1 _CK --OTG_FS_ SOF - - - LCD_R6 EVEN TOUT
PA11 - TIM1_C H4 -- ---USART1 _CTS - CAN1_R X OTG_FS_ DM - - - LCD_R4 EVEN TOUT
~~~~

### Count supplement page 79

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
PA12 - TIM1_ET R -- ---USART1 _RTS SAI2_FS _B CAN1_T X OTG_FS_ DP - - - LCD_R5 EVEN TOUT
PB0 - TIM1_C H2N TIM3_C H3 TIM8_CH 2N ----UART4_ CTS LCD_R3 OTG_HS_ ULPI_D1 ETH_MII_ RXD2 ---EVEN TOUT
PB2 - - - - - - SAI1_SD _A SPI3_MO SI/I2S3_ SD QUADSP I_CLK - - ---EVEN TOUT
JTDO/T
PB4 NJTRST - TIM3_C H1 --SPI1_MI SO SPI3_MI SO SPI2_NS S/I2S2_ WS - - - - ---EVEN TOUT
PB5 - - TIM3_C H2 - I2C1_SM BA SPI1_M OSI/I2S1 _SD SPI3_M OSI/I2S3 _SD --CAN2_R X OTG_HS_ ULPI_D7 ETH_PPS _OUT FMC_SD CKE1 DCMI_D 10 - EVEN TOUT
PB6 - - TIM4_C H1 HDMI- CEC I2C1_SC L --USART1 _TX - CAN2_T X QUADSPI _BK1_NC S - FMC_SD NE1 DCMI_D 5 - EVEN TOUT
PB8 - - TIM4_C H3 TIM10_C H1 I2C1_SC L -- - -CAN1_R X ETH_MII_ TXD3 SDMMC 1_D4 DCMI_D 6 LCD_B6 EVEN TOUT
Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)
ART6/UA
~~~~

### Count supplement page 80

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
PB10 - TIM2_C H3 --I2C2_SC L SPI2_SC K/I2S2_ CK - USART3 _TX --OTG_HS_ ULPI_D3 ETH_MII_ RX_ER - - LCD_G4 EVEN TOUT
TX_EN/E
TH_RMII_
PB12 - TIM1_B KIN --I2C2_SM BA SPI2_NS S/I2S2_ WS - USART3 _CK - CAN2_R X OTG_HS_ ULPI_D5 ETH_MII_ TXD0/ET H_RMII_T XD0 OTG_HS _ID --EVEN TOUT
PB13 - TIM1_C H1N -- - SPI2_SC K/I2S2_ CK - USART3 _CTS - CAN2_T X OTG_HS_ ULPI_D6 ETH_MII_ TXD1/ET H_RMII_T XD1 ---EVEN TOUT
PB14 - TIM1_C H2N - TIM8_CH 2N - SPI2_MI SO - USART3 _RTS - TIM12_C H1 --OTG_HS _DM --EVEN TOUT
PB15 RTC_R EFIN TIM1_C H3N - TIM8_CH 3N - SPI2_M OSI/I2S2 _SD -- -TIM12_C H2 --OTG_HS _DP --EVEN TOUT
PC0--- - - -- -SAI2_FS _B - OTG_HS_ ULPI_ST P - FMC_SD NWE - LCD_R5 EVEN TOUT
PC1 TRACE D0 -- - - SPI2_M OSI/I2S2 _SD SAI1_SD _A ----ETH_MD C ---EVEN TOUT
PC2 - - - - - SPI2_MI SO ----OTG_HS_ ULPI_DIR ETH_MII_ TXD2 FMC_SD NE0 --EVEN TOUT
TX_CLK
Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)
ART6/UA
~~~~

### Count supplement page 81

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
H_RMII_
H_RMII_
PC9 MCO2 - TIM3_C H4 TIM8_ CH4 I2C3_SD A I2S_CKI N - UART5_ CTS - QUADSP I_BK1_IO 0 --SDMMC 1_D1 DCMI_D 3 - EVEN TOUT
Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)
ART6/UA
~~~~

### Count supplement page 82

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
PD4--- - - --USART2 _RTS --- -FMC_N OE --EVEN TOUT
PD7--- - - --USART2 _CK SPDIFRX _IN0 ---FMC_NE 1 --EVEN TOUT
PD10 - - - - - - - USART3 _CK --- -FMC_D1 5 -LCD_B3EVEN TOUT
PD11 - - - - I2C4_SM BA --USART3 _CTS - QUADSP I_BK1_IO 0 SAI2_SD_ A - FMC_A1 6/FMC_ CLE --EVEN TOUT
PD12 - - TIM4_C H1 LPTIM1_I N1 I2C4_SC L --USART3 _RTS - QUADSP I_BK1_IO 1 SAI2_FS_ A - FMC_A1 7/FMC_ ALE --EVEN TOUT
PD13 - - TIM4_C H2 LPTIM1_ OUT I2C4_SD A -- - - QUADSP I_BK1_IO 3 SAI2_SC K_A - FMC_A1 8 --EVEN TOUT
Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)
ART6/UA
~~~~

### Count supplement page 83

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
Port E
PE0 - - TIM4_ET R LPTIM1_E TR ----UART8_ Rx - SAI2_MC K_A - FMC_NB L0 DCMI_D 2 - EVEN TOUT
PE2 TRACE CLK -- - -SPI4_SC K SAI1_M CLK_A -- QUADSP I_BK1_IO 2 - ETH_MII_ TXD3 FMC_A2 3 --EVEN TOUT
PE3 TRACE D0 -- - - -SAI1_SD _B ---- -FMC_A1 9 --EVEN TOUT
PE12 - TIM1_C H3N -- -SPI4_SC K ----SAI2_SC K_B -FMC_D9-LCD_B4EVEN TOUT
Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)
~~~~

### Count supplement page 84

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
Port E
Port F
PF1 - - - - I2C2_SC L -- - - - - -FMC_A1--EVEN TOUT
PF7 - - - TIM11_CH 1 - SPI5_SC K SAI1_M CLK_B - UART7_T x QUADSP I_BK1_IO 2 - - ---EVEN TOUT
PF11 - - - - - SPI5_M OSI ----SAI2_SD_ B - FMC_SD NRAS DCMI_D 12 - EVEN TOUT
Table 12. STM32F745xx and STM32F746xx alternate function mapping (continued)
~~~~

### Count supplement page 85

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
Port F
Port G
PG0--- - - -- - - - - -FMC_A1 0 --EVEN TOUT
PG1--- - - -- - - - - -FMC_A1 1 --EVEN TOUT
PG2--- - - -- - - - - -FMC_A1 2 --EVEN TOUT
PG3--- - - -- - - - - -FMC_A1 3 --EVEN TOUT
FMC_A1
FMC_A1
PG9--- - - --SPDIFRX _IN3 USART6 _RX QUADSP I_BK2_IO 2 SAI2_FS_ B - FMC_NE 2/FMC_ NCE DCMI_V SYNC - EVEN TOUT
PG10 - - - - - - - - - LCD_G3 SAI2_SD_ B - FMC_NE 3 DCMI_D 2 LCD_B2 EVEN TOUT
~~~~

### Count supplement page 86

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
Port G
TX_EN/E
TH_RMII_
PG12 - - - LPTIM1_I N1 - SPI6_MI SO - SPDIFRX _IN1 USART6 _RTS LCD_B4 - - FMC_NE 4 -LCD_B1EVEN TOUT
H_RMII_T
PG14 TRACE D1 --LPTIM1_E TR - SPI6_M OSI --USART6 _TX QUADSP I_BK2_IO 3 - ETH_MII_ TXD1/ET H_RMII_T XD1 FMC_A2 5 -LCD_B0EVEN TOUT
PG15 - - - - - - - - USART6 _CTS ---FMC_SD NCAS DCMI_D 13 - EVEN TOUT
PH5 - - - - I2C2_SD A SPI5_NS S ----- -FMC_SD NWE --EVEN TOUT
~~~~

### Count supplement page 87

~~~~text
STM32F745xx STM32F746xx Pinouts and pin description
PH14 - - - TIM8_CH 2N ------- -FMC_D2 2 DCMI_D 4 LCD_G3 EVEN TOUT
~~~~

### Count supplement page 88

~~~~text
Pinouts and pin description STM32F745xx STM32F746xx
Port J
PJ0--- - - -- - - - - - --LCD_R1EVEN TOUT
PJ1--- - - -- - - - - - --LCD_R2EVEN TOUT
PJ2--- - - -- - - - - - --LCD_R3EVEN TOUT
PJ3--- - - -- - - - - - --LCD_R4EVEN TOUT
PJ4--- - - -- - - - - - --LCD_R5EVEN TOUT
PJ5--- - - -- - - - - - --LCD_R6EVEN TOUT
PJ6--- - - -- - - - - - --LCD_R7EVEN TOUT
~~~~

### Count supplement page 89

~~~~text
PJ7--- - - -- - - - - - --LCD_G0EVEN TOUT
PJ8--- - - -- - - - - - --LCD_G1EVEN TOUT
PJ9--- - - -- - - - - - --LCD_G2EVEN TOUT
PJ10---- ------- ---LCD_G3EVEN TOUT
PJ11---- ------- ---LCD_G4EVEN TOUT
~~~~

### Count supplement page 90

~~~~text
PK0--- - - -- - - - - - --LCD_G5EVEN TOUT
PK1--- - - -- - - - - - --LCD_G6EVEN TOUT
PK2--- - - -- - - - - - --LCD_G7EVEN TOUT
PK3--- - - -- - - - - - --LCD_B4EVEN TOUT
PK4--- - - -- - - - - - --LCD_B5EVEN TOUT
PK5--- - - -- - - - - - --LCD_B6EVEN TOUT
PK6--- - - -- - - - - - --LCD_B7EVEN TOUT
PK7--- - - -- - - - - - --LCD_DEEVEN TOUT
~~~~

### Count supplement page 91

~~~~text
Refer to the product line reference manual for details on the memory mapping as well as the
512-Mbyte
512-Mbyte
512-Mbyte
 FMC bank 3
0x0000 0000
0x1FFF FFFF
0x2000 0000
0x3FFF FFFF
0x4000 0000
0x5FFF FFFF
0x6000 0000
0x7FFF FFFF
0x8000 0000
0x9FFF FFFF
0xC000 0000
0xCFFF FFFF
0xD000 0000
0xDFFF FFFF
0xE000 0000
0xFFFF FFFF
Reserved
0x2000 0000 - 0x2000 FFFF
0x2001 0000 - 0x2004 BFFF
0x2005 0000 - 0x3FFF FFFF
0x4000 0000
Reserved
0x4000 7FFF
0x4000 8000 - 0x4000 FFFF
0x4001 0000
Reserved 0x5006 0C00 - 0x5FFF FFFF
AHB3 0x6000 0000 - 0xDFFF FFFF
0x5006 0BFF
0x5000 0000
0x4001 6BFF
0x4001 6C00 - 0x4001 FFFFReserved
0x4008 0000 - 0x4FFF FFFF
0x4007 FFFF
Reserved
0x0000 0000 - 0x0000 3FFF
Reserved
0x4002 0000
peripherals 0xE000 0000 - 0xE00F FFFF
512-Mbyte
~~~~

### Count supplement page 100

~~~~text
mean value plus or minus three times the standard deviation (mean±3σ).
~~~~

### Count supplement page 101

~~~~text
2. The two 2.2 µF ceramic capacitors should be replaced by two 100 nF decoupling capacitors when the voltage regulator is
3. The 4.7 µF ceramic capacitor must be connected to one of the VDD pin.
4. VDDA=VDD and VSSA=VSS.
Caution: Each power supply pair (VDD/VSS, VDDA/VSSA ...) must be decoupled with filtering ceramic
Wakeup logic
19 ×  100 nF
+ 1 × 4.7 μF
1.65 to 3.6V
+ 1 μF
100 nF
+ 1 μF
VCAP_1VCAP_22 × 2.2 μF
100 nF
 PHY100 nF
+ 1 μF
~~~~

### Count supplement page 103

~~~~text
sunk/sourced between two consecutive power supply pins referring to high pin count LQFP packages.
~~~~

### Count supplement page 106

~~~~text
1. Legend: ESR is the equivalent series resistance.
R Leak
~~~~

### Count supplement page 107

~~~~text
1. When bypassing the voltage regulator, the two 2.2 µF VCAP capacitors are not required and should be replaced by two 100 nF decoupling capacitors.
CEXT Capacitance of external capacitor 2.2 µF
~~~~

### Count supplement page 114

~~~~text
UnitTA= 25 °C TA= 85 °C TA= 105 °C
~~~~

### Count supplement page 115

~~~~text
UnitTA= 25 °C TA= 85 °C TA= 105 °C
~~~~

### Count supplement page 116

~~~~text
UnitVDD = 3.6 V
~~~~

### Count supplement page 117

~~~~text
UnitTA = 25 °C TA = 25 °C TA = 85 °C TA = 105 °C
~~~~

### Count supplement page 118

~~~~text
UnitTA =25 °C TA =85 °C TA =105 °C
~~~~

### Count supplement page 122

~~~~text
ISW is the current sunk by a switching I/O to charge/discharge the capacitive load
fSW is the I/O switching frequency
~~~~

### Count supplement page 128

~~~~text
fHSE_ext External user clock source frequency(1)
1-50MHz
VHSEH OSC_IN input pin high level voltage 0.7VDD -VDD
VHSEL OSC_IN input pin low level voltage VSS -0.3VDD
tw(HSE)
tw(HSE) OSC_IN high or low time(1)
IL OSC_IN Input leakage current VSS ≤ VIN ≤ VDD --±1µA
~~~~

### Count supplement page 129

~~~~text
fLSE_ext User External clock source frequency(1)
VLSEH OSC32_IN input pin high level voltage 0.7VDD -VDD V
VLSEL OSC32_IN input pin low level voltage VSS -0.3VDD
tw(LSE)
IL OSC32_IN Input leakage current VSS ≤ VIN ≤ VDD --±1µA
STM32F
tf(HSE) tW(HSE)
ttr(HSE) tW(HSE)
fHSE_ext
~~~~

### Count supplement page 130

~~~~text
High-speed external clock generated from a crystal/ceramic resonator
resonator oscillator. All the information given in this paragraph are based on
the application, the resonator and the load capacitors have to be placed as close as
RF Feedback resistor - - 200 - kΩ
tSU(HSE (3)
3. tSU(HSE) is the startup time measured from the moment it is enabled (by software) to a stabilized 8 MHz oscillation is reached. This value is based on characterization results. It is measured for a standard crystal
STM32F
tf(LSE) tW(LSE)
ttr(LSE) tW(LSE)
~~~~

### Count supplement page 131

~~~~text
For CL1 and CL2, it is recommended to use high-quality external ceramic capacitors
Oscillator Design on STM8AF/AL/S and STM32 MCUs/MPUs.” available from the ST
1. REXT value depends on the crystal characteristics.
STM32F
controlled
gain
~~~~

### Count supplement page 132

~~~~text
Oscillator Design on STM8AF/AL/S and STM32 MCUs/MPUs.” available from the ST
tSU (2) start-up time  VDD is stabilized - 2 - s
2. Guaranteed by characterization results. tSU is the start-up time measured from the moment it is enabled (by software) to a stabilized 32.768 kHz oscillation is reached. This value is measured for a standard
R F
STM32F
gain
~~~~

### Count supplement page 133

~~~~text
Figure 34. HSI deviation versus temperature
tsu(HSI) (2) HSI oscillator startup time - - 2.2 4 µs
Normalized deviation (%)
~~~~

### Count supplement page 134

~~~~text
tsu(LSI) (3)
~~~~

### Count supplement page 137

~~~~text
The frequency modulation period (MODEPER) is given by the equation below:
md Peak modulation depth 0.25 - 2 %
MODEPER * INCSTEP - - - 215 − 1-
MODEPER round fPLL_IN 4fMod×()⁄[]=
~~~~

### Count supplement page 138

~~~~text
With a modulation depth (md) = ±2 % (4 % peak to peak), and PLLN = 240 (in MHz):
F0 is fPLL_OUT nominal.
F0
~~~~

### Count supplement page 140

~~~~text
mstERASE128KB Sector (128 KB) erase time - 450 -
~~~~

### Count supplement page 141

~~~~text
Years1 kcycle(2) at TA = 105 °C 10
~~~~

### Count supplement page 144

~~~~text
CMOS and TTL compliant.
Injected current on BOOT pin − 0NA
Injected current on NRST pin − 0NA
Injected current on PA0, PC0 pins − 0NA
Injected current on any other FT pin − 5NA
~~~~

### Count supplement page 145

~~~~text
µAI/O FT input leakage current
~~~~

### Count supplement page 146

~~~~text
source up to ±20 mA (with a relaxed VOL/VOH) except PC13, PC14, PC15 and PI8 which
Tested in production  - CMOS requirement VIHmin = 0.7VDD
~~~~

### Count supplement page 147

~~~~text
VVOH (3)
VVOH (3) Output high level voltage for an I/O pin except PC14 IIO = -4 mA 1.7 V ≤ VDD ≤ 3.6V VDD −0.4(5) -
~~~~

### Count supplement page 148

~~~~text
3.6 V --100ns
~~~~

### Count supplement page 149

~~~~text
Pulse width of external signals
r(IO)outt f(IO)outt
~~~~

### Count supplement page 150

~~~~text
STM32F
~~~~

### Count supplement page 152

~~~~text
VAIN Conversion voltage range(3) -
RAIN (2) External input impedance See Equation 1 for details --50kΩ
RADC (2)(4) Sampling switch resistance - - - 6 kΩ
CADC (2) Internal sample and hold capacitor  --47pF
~~~~

### Count supplement page 153

~~~~text
4. RADC maximum value is given for VDD=1.7 V, and minimum value for VDD=3.3 V.
ET Total unadjusted error
EO Offset error ±2 ±3
EG Gain error ±1 ±3
ED Differential linearity error ±1 ±2
EL Integral linearity error ±2 ±3
EO Offset error ±1.5 ±2.5
EG Gain error ±1.5 ±4
ED Differential linearity error ±1 ±2
EL Integral linearity error ±1.5 ±3
RAIN k0.5–()
fADC CADC 2
()ln××
~~~~

### Count supplement page 154

~~~~text
dBSNR Signal-to-noise ratio 64 65 -
dBSNR Signal-to noise ratio 64 68 -
~~~~

### Count supplement page 155

~~~~text
2. Example of an actual transfer curve.
3. Ideal transfer curve.
4. End point correlation line.
5. ET = Total Unadjusted Error: maximum deviation between the actual and the ideal transfer curves. EO = Offset Error: deviation between the first actual transition and the first ideal one.
EG = Gain Error: deviation between the last ideal transition and the last actual one.
ED = Differential Linearity Error: maximum deviation between actual steps and the ideal one.
correlation line.
2. Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (roughly 5 pF). A high Cparasitic value downgrades conversion accuracy. To remedy this, fADC should be reduced.
EG = gain error: deviation between the last ideal
2n-1
(1/2n)*VREF+
2n-2
2n-3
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
Sample-and-hold ADC converter
~~~~

### Count supplement page 156

~~~~text
STM32F
STM32F
~~~~

### Count supplement page 158

~~~~text
VREF+ Reference supply voltage 1.7(1) -3.6VVREF+ ≤ VDDA
VSSA Ground 0- 0V -
RO (2) Impedance output with buffer OFF --15kΩ When the buffer is OFF, the Minimum resistive load between DAC_OUT and VSS to have a 1% accuracy is 1.5 MΩ
(0x1C7) to (0xE38) at VREF+ = 1.7 VDAC_OUT max(2) Higher DAC_OUT voltage with buffer ON --VDDA − 0.2 V
~~~~

### Count supplement page 159

~~~~text
--±3LSBGiven for the DAC in 10-bit at VREF+ = 3.6 V
--±12LSBGiven for the DAC in 12-bit at VREF+ = 3.6 V
-3 6µsCLOAD ≤  50 pF, RLOAD ≥ 5 kΩ
THD(4) Total Harmonic Distortion Buffer ON -- -dBCLOAD ≤  50 pF, RLOAD ≥ 5 kΩ
-- 1MS/sCLOAD ≤  50 pF, RLOAD ≥ 5 kΩ
~~~~

### Count supplement page 161

~~~~text
• Rp(min)= (VDD-VOL(max))/IOL(max)
Maximum pulse width of spikes
~~~~

### Count supplement page 162

~~~~text
• Measurement points are done at CMOS levels: 0.5VDD
tsu(NSS) NSS setup time Slave mode, SPI presc = 2 4*Tpclk - -
nsth(NSS) NSS hold time Slave mode, SPI presc = 2 2*Tpclk - -
tw(SCKH)
tw(SCKL) SCK high and low time Master mode Tpclk-2 Tpclk Tpclk+2
~~~~

### Count supplement page 163

~~~~text
Figure 46. SPI timing diagram - slave mode and CPHA = 0
tsu(MI)
tsu(SI) Slave mode 4 - -
th(MI)
th(SI) Slave mode 2 - -
tdis(SO) Data output disable time Slave mode 5 - 12
tv(SO)
tv(MO) Master mode - 2 4
th(SO) Data output hold time
th(MO) Master mode 0 - -
3. Maximum Frequency of Slave Transmitter is determined by sum of Tv(SO) and Tsu(MI) intervals which has to fit into SCK
Tsu(MI)=0 while signal Duty(SCK)=50%.
CPHA=0
CPOL=0
CPOL=1
tsu(SI) th(SI)
tw(SCKL)
tw(SCKH)
tc(SCK) th(NSS)
tdis(SO)
tsu(NSS)
ta(SO) tv(SO)
Next bits IN
First bit OUT Next bits OUT
th(SO)
~~~~

### Count supplement page 164

~~~~text
Figure 47. SPI timing diagram - slave mode and CPHA = 1
th(SI)
tw(SCKH)
tw(SCKL)
tsu(NSS)
ta(SO) tv(SO)
th(NSS)
tsu(SI)
CPHA=1
CPOL=0
CPHA=1
CPOL=1
First bit OUT Next bits OUT Last bit OUT
th(SO)
th(MI)
tw(SCKH)
tw(SCKL)
tsu(MI)
CPOL=0
CPOL=1
CPOL=0
CPOL=1
tv(MO) th(MO)
~~~~

### Count supplement page 165

~~~~text
tv(WS) WS valid time Master mode - 5 ns
th(WS) WS hold time Master mode 0 -
tsu(WS) WS setup time
th(WS) WS hold time
tsu(SD_MR)
tsu(SD_SR) Slave receiver 1 -
th(SD_MR)
th(SD_SR) Slave receiver 1.5 -
tv(SD_ST)
tv(SD_MT) Master transmitter (after enable edge) - 3.5
th(SD_ST)
th(SD_MT) Master transmitter (after enable edge) 0 -
~~~~

### Count supplement page 166

~~~~text
CPOL = 0
CPOL = 1
tw(CKH) tw(CKL)
tsu(WS) tv(SD_ST) th(SD_ST)
th(WS)
tsu(SD_SR) th(SD_SR)
CPOL = 0
CPOL = 1
tw(CKH)
tw(CKL)
tsu(SD_MR)
tv(SD_MT) th(SD_MT)
th(WS)
th(SD_MR)
tv(WS)
~~~~

### Count supplement page 167

~~~~text
tv(FS) FS valid time Master mode 8 22
tsu(FS) FS setup time Slave mode 2 -
th(FS) FS hold time
tsu(SD_MR)
tsu(SD_SR) Slave receiver 3 -
th(SD_MR)
th(SD_SR) Slave receiver 6 -
tv(SD_ST)
th(SD_ST) Data output valid time
tv(SD_MT) Master transmitter (after enable edge) -20
th(SD_MT) Data output hold time Master transmitter (after enable edge) 7-
~~~~

### Count supplement page 168

~~~~text
tv(FS)
th(FS)
tv(SD_MT) th(SD_MT)
tsu(SD_MR) th(SD_MR)
tsu(FS)
tw(CKH_X) th(FS)
tv(SD_ST) th(SD_ST)
tsu(SD_SR)
tw(CKL_X)
th(SD_SR)
~~~~

### Count supplement page 170

~~~~text
VCRS Output signal crossover voltage - 1.3 2.0 V
Cross over
~~~~

### Count supplement page 171

~~~~text
tSTEADY Time to reach the steady state frequency and duty cycle after the first transition --1.4ms
~~~~

### Count supplement page 172

~~~~text
ETH_MDIO(O)
ETH_MDIO(I)
tMDC
td(MDIO)
tsu(MDIO) th(MDIO)
~~~~

### Count supplement page 173

~~~~text
Td(MDIO) Write data valid time 10 10.5 12.5
tsu(MDIO) Read data setup time 12.5 - -
th(MDIO) Read data hold time 0 - -
tsu(RXD) Receive data setup time 1 - -
tih(RXD) Receive data hold time 1.5 - -
tsu(CRS) Carrier sense setup time 1 - -
tih(CRS) Carrier sense hold time 1 - -
td(TXEN) Transmit enable valid delay time 5 6 10.5
td(TXD) Transmit data valid delay time 5 6 12
RMII_TXD[1:0]
RMII_RXD[1:0]
RMII_CRS_DV
td(TXEN)
td(TXD)
tsu(RXD)
tsu(CRS)
tih(RXD)
tih(CRS)
~~~~

### Count supplement page 174

~~~~text
tsu(RXD) Receive data setup time 3 - -
tih(RXD) Receive data hold time 1.5 - -
tsu(DV) Data valid setup time 0 - -
tih(DV) Data valid hold time 1.5 - -
tsu(ER) Error setup time 1.5 - -
td(TXEN) Transmit enable valid delay time 6.5 7 13.5
td(TXD) Transmit data valid delay time 6.5 7 13.5
MII_RX_DV
td(TXEN)
td(TXD)
tsu(RXD)
tsu(ER)
tsu(DV)
~~~~

### Count supplement page 175

~~~~text
• DataSetupTime = 0x1 (except for asynchronous NWAIT mode , DataSetupTime = 0x5)
~~~~

### Count supplement page 176

~~~~text
1. Mode 2/B, C and D only. In Mode 1, FMC_NADV is not used.
FMC_NE
FMC_NBL[1:0]
tv(BL_NE)
t h(Data_NE)
FMC_NOE
tv(A_NE)
FMC_NWE
tsu(Data_NE)
tw(NE)
w(NOE)ttv(NOE_NE) t h(NE_NOE)
th(Data_NOE)
t h(A_NOE)
th(BL_NOE)
tsu(Data_NOE)
FMC_NADV (1)
t v(NADV_NE)
tw(NADV)
FMC_NWAIT
tsu(NWAIT_NE)
th(NE_NWAIT)
~~~~

### Count supplement page 177

~~~~text
tw(NE) FMC_NE low time 2THCLK− 0.5 2 THCLK+1.5
tv(NOE_NE) FMC_NEx low to FMC_NOE low 0 1
tw(NOE) FMC_NOE low time 2THCLK− 12THCLK+ 1
th(NE_NOE) FMC_NOE high to FMC_NE high hold time  0 -
tv(A_NE) FMC_NEx low to FMC_A valid - 0.5
th(A_NOE) Address hold time after FMC_NOE high 0 -
tv(BL_NE) FMC_NEx low to FMC_BL valid - 0.5
th(BL_NOE) FMC_BL hold time after FMC_NOE high  0 -
tsu(Data_NE) Data to FMC_NEx high setup time THCLK - 2 -
tsu(Data_NOE) Data to FMC_NOEx high setup time THCLK -2 -
th(Data_NOE) Data hold time after FMC_NOE high 0 -
th(Data_NE) Data hold time after FMC_NEx high 0 -
tv(NADV_NE) FMC_NEx low to FMC_NADV low - 0
tw(NADV) FMC_NADV low time - THCLK +1
Table 90. Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT timings(1)
tw(NE) FMC_NE low time 7THCLK −17THCLK
tw(NOE) FMC_NWE low time 5THCLK −15THCLK +1
tw(NWAIT) FMC_NWAIT low time THCLK −0.5
tsu(NWAIT_NE) FMC_NWAIT valid before FMC_NEx high 5THCLK +1.5 -
th(NE_NWAIT) FMC_NEx hold time after FMC_NWAIT invalid 4THCLK+1 -
~~~~

### Count supplement page 178

~~~~text
1. Mode 2/B, C and D only. In Mode 1, FMC_NADV is not used.
tw(NE) FMC_NE low time 3THCLK−0.5 3THCLK+1.5
tv(NWE_NE) FMC_NEx low to FMC_NWE low THCLK−0.5 THCLK+ 1
tw(NWE) FMC_NWE low time THCLK−0.5 THCLK+ 1
th(NE_NWE) FMC_NWE high to FMC_NE high hold time THCLK −0.5  -
tv(A_NE) FMC_NEx low to FMC_A valid  - 0
th(A_NWE) Address hold time after FMC_NWE high THCLK−0.5  -
tv(BL_NE) FMC_NEx low to FMC_BL valid  - 0
th(BL_NWE) FMC_BL hold time after FMC_NWE high THCLK−0.5  -
tv(Data_NE) Data to FMC_NEx low to Data valid  - THCLK+ 3
th(Data_NWE) Data hold time after FMC_NWE high THCLK+0.5  -
tv(NADV_NE) FMC_NEx low to FMC_NADV low  - 0
tw(NADV) FMC_NADV low time  - THCLK+ 0.5
NBL
FMC_NBL[1:0]
tv(BL_NE)
th(Data_NWE)
FMC_NOE
tv(A_NE)
tw(NWE)
FMC_NWE
tv(NWE_NE) th(NE_NWE)
th(A_NWE)
th(BL_NWE)
tv(Data_NE)
tw(NE)
FMC_NADV (1)
tv(NADV_NE)
tw(NADV)
th(NE_NWAIT)
~~~~

### Count supplement page 179

~~~~text
tw(NE) FMC_NE low time 8THCLK−0.5  8THCLK+1.5
tw(NWE) FMC_NWE low time 6THCLK−0.5 6THCLK+1
th(NE_NWAIT) FMC_NEx hold time after FMC_NWAIT invalid 4THCLK+2 -
NBL
FMC_ NBL[1:0]
FMC_ AD[15:0]
th(Data_NE)
FMC_NWE
FMC_NADV
tw(NADV)
th(AD_NADV)
FMC_NOE
tw(NE)
tw(NOE)
tv(NOE_NE) th(NE_NOE)
th(A_NOE)
th(BL_NOE)
tsu(Data_NOE) th(Data_NOE)
th(NE_NWAIT)
~~~~

### Count supplement page 180

~~~~text
tv(NOE_NE) FMC_NEx low to FMC_NOE low 2THCLK−12THCLK+0.5
th(NE_NOE) FMC_NOE high to FMC_NE high hold time  0  -
th(AD_NADV) FMC_AD(address) valid hold time after FMC_NADV high) 0 -
th(A_NOE) Address hold time after FMC_NOE high THCLK−0.5  -
th(BL_NOE) FMC_BL time after FMC_NOE high 0  -
th(Data_NE) Data hold time after FMC_NEx high 0 -
th(Data_NOE) Data hold time after FMC_NOE high 0 -
tw(NE) FMC_NE low time 8THCLK−18THCLK+2
nstw(NOE) FMC_NWE low time 5THCLK−15THCLK +1
~~~~

### Count supplement page 181

~~~~text
tv(NWE_NE) FMC_NEx low to FMC_NWE low THCLK−1THCLK+0.5
th(AD_NADV) FMC_AD(adress) valid hold time after FMC_NADV high) THCLK−2-
NBL
FMC_ NBL[1:0]
FMC_ AD[15:0]
th(AD_NADV)
~~~~

### Count supplement page 182

~~~~text
nstw(NWE) FMC_NWE low time 7THCLK–0.5 7THCLK+0.5
~~~~

### Count supplement page 183

~~~~text
BUSTURN = 0
td(CLKL-NExL) td(CLKH-NExH)
td(CLKL-NADVL)
td(CLKL-AV)
td(CLKL-NADVH)
td(CLKH-AIV)
td(CLKL-NOEL) td(CLKH-NOEH)
td(CLKL-ADV)
td(CLKL-ADIV)
tsu(ADV-CLKH)
th(CLKH-ADV)
tsu(ADV-CLKH) th(CLKH-ADV)
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
~~~~

### Count supplement page 184

~~~~text
td(CLKL-NExL) FMC_CLK low to FMC_NEx low (x=0..2)  - 2
td(CLKH_NExH) FMC_CLK high to FMC_NEx high (x= 0…2) THCLK+0.5  -
td(CLKL-NADVL) FMC_CLK low to FMC_NADV low  - 1.5
td(CLKL-NADVH) FMC_CLK low to FMC_NADV high 0  -
td(CLKL-AV) FMC_CLK low to FMC_Ax valid (x=16…25)  - 2
td(CLKH-AIV) FMC_CLK high to FMC_Ax invalid (x=16…25) THCLK  -
td(CLKL-NOEL) FMC_CLK low to FMC_NOE low  - 2
td(CLKH-NOEH) FMC_CLK high to FMC_NOE high THCLK−0.5  -
td(CLKL-ADV) FMC_CLK low to FMC_AD[15:0] valid  - 3
td(CLKL-ADIV) FMC_CLK low to FMC_AD[15:0] invalid 0  -
tsu(ADV-CLKH) FMC_A/D[15:0] valid data before FMC_CLK high 1.5  -
th(CLKH-ADV) FMC_A/D[15:0] valid data after FMC_CLK high 1  -
tsu(NWAIT-CLKH) FMC_NWAIT valid before FMC_CLK high 2 -
th(CLKH-NWAIT) FMC_NWAIT valid after FMC_CLK high 3.5 -
~~~~

### Count supplement page 185

~~~~text
BUSTURN = 0
td(CLKL-NExL) td(CLKH-NExH)
td(CLKL-NADVL)
td(CLKL-AV)
td(CLKL-NADVH)
td(CLKH-AIV)
td(CLKH-NWEH)td(CLKL-NWEL)
td(CLKH-NBLH)
td(CLKL-ADV)
td(CLKL-ADIV) td(CLKL-Data)
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
td(CLKL-Data)
FMC_NBL
~~~~

### Count supplement page 186

~~~~text
td(CLKL-NExL) FMC_CLK low to FMC_NEx low (x=0..2)  - 1.5
td(CLKH-NExH) FMC_CLK high to FMC_NEx high (x= 0…2) THCLK+0.5  -
td(CLKL-NADVL) FMC_CLK low to FMC_NADV low  - 1.5
td(CLKL-NADVH) FMC_CLK low to FMC_NADV high 0  -
td(CLKL-AV) FMC_CLK low to FMC_Ax valid (x=16…25)  - 2
td(CLKH-AIV) FMC_CLK high to FMC_Ax invalid (x=16…25) THCLK  -
td(CLKL-NWEL) FMC_CLK low to FMC_NWE low  - 1.5
t(CLKH-NWEH) FMC_CLK high to FMC_NWE high THCLK−0.5  -
td(CLKL-ADV) FMC_CLK low to FMC_AD[15:0] valid - 3
td(CLKL-ADIV) FMC_CLK low to FMC_AD[15:0] invalid  0  -
td(CLKL-DATA) FMC_A/D[15:0] valid data after FMC_CLK low  - 3.5
td(CLKL-NBLL) FMC_CLK low to FMC_NBL low 1  -
td(CLKH-NBLH) FMC_CLK high to FMC_NBL high THCLK+0.5 -
tsu(NWAIT-CLKH) FMC_NWAIT valid before FMC_CLK high 2 -
th(CLKH-NWAIT) FMC_NWAIT valid after FMC_CLK high 3.5 -
~~~~

### Count supplement page 187

~~~~text
td(CLKH-NExH) FMC_CLK high to FMC_NEx high (x= 0…2) THCLK+0.5  -
td(CLKL-NADVL) FMC_CLK low to FMC_NADV low  - 0
td(CLKL-NADVH) FMC_CLK low to FMC_NADV high  0  -
td(CLKL-AV) FMC_CLK low to FMC_Ax valid (x=16…25)  -  2.5
td(CLKH-AIV) FMC_CLK high to FMC_Ax invalid (x=16…25) THCLK  -
td(CLKH-NOEH) FMC_CLK high to FMC_NOE high THCLK+0.5  -
tsu(DV-CLKH) FMC_D[15:0] valid data before FMC_CLK high 1.5  -
th(CLKH-DV) FMC_D[15:0] valid data after FMC_CLK high 1  -
t(NWAIT-CLKH) FMC_NWAIT valid before FMC_CLK high 2 -
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
tsu(NWAITV-CLKH) t h(CLKH-NWAITV)
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
~~~~

### Count supplement page 188

~~~~text
tsu(NWAITV-CLKH)
th(CLKH-NWAITV)
FMC_NBL
~~~~

### Count supplement page 190

~~~~text
1. y = 7 or 15 depending on the NAND flash memory interface
1. y = 7 or 15 depending on the NAND flash memory interface.
FMC_NOE (NRE)
ALE (FMC_A17)
CLE (FMC_A16)
td(ALE-NOE) th(NOE-ALE)
FMC_NOE (NRE)
ALE (FMC_A17)
td(ALE-NWE) th(NWE-ALE)
~~~~

### Count supplement page 191

~~~~text
td(ALE-NOE) FMC_ALE valid before FMC_NOE low - 3THCLK−0.5
th(NOE-ALE) FMC_NWE high to FMC_ALE invalid 3THCLK−2-
~~~~

### Count supplement page 193

~~~~text
Row n Col1
FMC_SDNE[1:0]
td(SDCLKL_AddR) td(SDCLKL_AddC) th(SDCLKL_AddR)
th(SDCLKL_AddC)
td(SDCLKL_SNDE)
tsu(SDCLKH_Data) th(SDCLKH_Data)
th(SDCLKL_SNDE)
td(SDCLKL_NRAS)
td(SDCLKL_NCAS) th(SDCLKL_NCAS)
th(SDCLKL_NRAS)
~~~~

### Count supplement page 194

~~~~text
td(SDCLKL_Add) Address valid time - 4
td(SDCLKL- SDNE) Chip select valid time - 0.5
th(SDCLKL_SDNE) Chip select hold time 0 -
~~~~

### Count supplement page 195

~~~~text
Row n Col1
td(SDCLKL_NRAS)
td(SDCLKL_NCAS) th(SDCLKL_NCAS)
~~~~

### Count supplement page 197

~~~~text
tw(CKH) Quad-SPI clock high and
tw(CKL) t(CK)/2 - t(CK)/2+1
MHz1.8 V<VDD<3.6 V CL=15 pF --80
tw(CKH)
tw(CKL) t(CK)/2 - t(CK)/2+ 1
~~~~

### Count supplement page 198

~~~~text
• DCMI_PIXCLK polarity: falling
tsr(IN) thr(IN)
~~~~

### Count supplement page 199

~~~~text
Symbol ParameterMinMaxUnit
~~~~

### Count supplement page 200

~~~~text
Figure 75. LCD-TFT horizontal timing diagram
Figure 76. LCD-TFT vertical timing diagram
LCD_G[0:7]
tCLK
LCD_G[0:7]
tCLK
~~~~

### Count supplement page 201

~~~~text
tOVD tOHD
~~~~

### Count supplement page 203

~~~~text
and microprocessors” (TN1433) available on www.st.com, for the location of pin 1 / ball A1
as well as the location and orientation of the marking areas versus pin 1 / ball A1.
Parts marked as “ES”, “E” or accompanied by an engineering sample notification letter, are
~~~~

### Count supplement page 204

~~~~text
A1 0.050 - 0.150 0.0020 - 0.0059
E 15.800 16.000 16.200 0.6220 0.6299 0.6378
E1
E
ccc C
1L_ME_V5
~~~~

### Count supplement page 205

~~~~text
E1 13.800 14.000 14.200 0.5433 0.5512 0.5591
e - 0.500 - - 0.0197 -
ccc - - 0.080 - - 0.0031
~~~~

### Count supplement page 206

~~~~text
G
E
ddd C
(100 BALLS)b
eee
fff
CAB
E
Fe
Ge
identifier
A08Q_ME_V1
~~~~

### Count supplement page 207

~~~~text
E 7.850 8.000 8.150 0.3091 0.3150 0.3209
e - 0.800 - - 0.0315 -
G - 0.400 - - 0.0157 -
ddd - - 0.100 - - 0.0039
eee - - 0.150 - - 0.0059
fff - - 0.080 - - 0.0031
Dpad
Dsm
~~~~

### Count supplement page 208

~~~~text
Dpad 0.400 mm
Dsm 0.470 mm typ (depends on the soldermask  registration tolerance)
~~~~

### Count supplement page 209

~~~~text
A033_ME_V1
Bump side
Wafer back side
Detail A
Side view
Detail A
Bump
aaa
ccc
ddd
Z
Z
X Y
bbb
eee
~~~~

### Count supplement page 210

~~~~text
ccc - - 0.100 - - 0.0039
3. Dimension is measured at the maximum bump diameter parallel to primary datum Z.
A033_FP_V1
Dpad
Dsm
~~~~

### Count supplement page 211

~~~~text
The following figure gives an example of topside marking orientation versus ball A1 identifier
Dpad 0.225 mm
Dsm 0.290 mm typ. (depends on the soldermask registration tolerance)
WW
identifier
Y
Date code Revision code
~~~~

### Count supplement page 212

~~~~text
1A_ME_V3
~~~~

### Count supplement page 214

~~~~text
1T_ME_V2
E HE
HD
ZD
ZE
~~~~

### Count supplement page 215

~~~~text
k0 °-7 °0 °-7 °
~~~~

### Count supplement page 216

~~~~text
1T_FP_V1
~~~~

### Count supplement page 217

~~~~text
UH_ME_V2
~~~~

### Count supplement page 220

~~~~text
fff - - 0.080 - - 0.0031
Øb (176 + 25  balls)
BeeeØ M
identifier
~~~~

### Count supplement page 222

~~~~text
AA2
Y
Z
ddd Z
eee Z Y X
M Z
~~~~

### Count supplement page 224

~~~~text
PI/O max = Σ (VOL × IOL) + Σ((VDD – VOH) × IOH),
~~~~

### Count supplement page 225

~~~~text
For a list of available options (speed, package, etc.) or for further information on any aspect
Example: STM32 F 746 V G T 6 xxx
745= STM32F745xx, USB OTG FS/HS, camera interface Ethernet
746= STM32F746xx, USB OTG FS/HS, camera interface, Ethernet, LCD-TFT
H = TFBGA
6 = Industrial temperature range, –40 to 85 °C.
~~~~
