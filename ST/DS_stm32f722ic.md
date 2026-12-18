![Image](DS_stm32f722ic_artifacts/image_000000_992d7db1b655b910bf360593cb631ffb65d5c4f5080c5c7eabd666a40dfc0350.png)

## STM32F722xx STM32F723xx

Arm ® Cortex ® -M7 32b MCU+FPU, 462DMIPS, up to 512KB flash 256+16+4KB RAM, USB OTG HS/FS, 18 TIMs, 3 ADCs, 21 com IF

Datasheet - production data

LQFP64 (10 x 10 mm) LQFP100 (14 x 14 mm) LQFP144 (20 x 20 mm) LQFP176 (24 x 24 mm)

![Image](DS_stm32f722ic_artifacts/image_000001_4665cab26efec04493b07cc1b2ced6356ec716cdf39faf9f38be745f59b49ce8.png)

![Image](DS_stm32f722ic_artifacts/image_000002_4fe2c94a44210281e61dc12fef41060d2f360e3f6f6777ad209dbf983c1fe741.png)

VFQFPN68 (8 x 8 mm)

![Image](DS_stm32f722ic_artifacts/image_000003_abb829c7f85910f44c5da49ad9dcafd9a66496461013d22fe77bdd8e97d7e964.png)

UFBGA144 (7 x 7 mm) UFBGA176 (10 x 10 mm)

![Image](DS_stm32f722ic_artifacts/image_000004_8b80d5b9419b7a4d2856c5d5911ef8450874d3ed4d94d8c0a524d4a326acc407.png)

WLCSP100 (0.4 mm pitch)

- Sleep, Stop and Standby modes
- VBAT supply for RTC, 32×32 bit backup registers + 4 Kbytes of backup SRAM
- 3×12-bit, 2.4 MSPS ADC: up to 24 channels and 7.2 MSPS in triple interleaved mode
- 2×12-bit D/A converters
- Up to 18 timers: up to thirteen 16-bit (1x lowpower 16-bit timer available in Stop mode) and two 32-bit timers, each with up to 4 IC/OC/PWMs or pulse counter and quadrature (incremental) encoder inputs. All 15 timers running up to 216 MHz. 2x watchdogs, SysTick timer
- General-purpose DMA: 16-stream DMA controller with FIFOs and burst support
- Debug mode
- SWD and JTAG interfaces
- Cortex ® -M7 Trace Macrocell™
- Up to 140 I/O ports with interrupt capability
- Up to 136 fast I/Os up to 108 MHz
- Up to 138 5 V-tolerant I/Os
- Up to 21 communication interfaces
- Up to 3× I 2 C interfaces (SMBus/PMBus)
- Up to 4 USARTs/4 UARTs (27 Mbit/s, ISO7816 interface, LIN, IrDA, modem control)
- Up to 5 SPIs (up to 54 Mbit/s), 3 with muxed simplex I2Ss for audio class accuracy via internal audio PLL or external clock
- 2 x SAIs (serial audio interface)

## Features

- Includes ST state-of-the-art patented technology
- Core: Arm ® 32-bit Cortex ® -M7 CPU with FPU, adaptive real-time accelerator (ART Accelerator) and L1-cache: 8 Kbytes of data cache and 8 Kbytes of instruction cache, allowing 0-wait state execution from embedded flash memory and external memories, frequency up to 216 MHz, MPU, 462 DMIPS/2.14 DMIPS/MHz (Dhrystone 2.1) and DSP instructions.
- Memories
- Up to 512 Kbytes of flash memory with protection mechanisms (read and write protections, proprietary code readout protection (PCROP))
- 528 bytes of OTP memory
- SRAM: 256 Kbytes (including 64 Kbytes of data TCM RAM for critical real-time data) + 16 Kbytes of instruction TCM RAM (for critical real-time routines) + 4 Kbytes of backup SRAM (available in the lowest power modes)
- Flexible external memory controller with up to 32-bit data bus: SRAM, PSRAM, SDRAM/LPSDR SDRAM, NOR/NAND memories
- Dual mode Quad-SPI
- Clock, reset and supply management
- 1.7 V to 3.6 V application supply and I/Os
- POR, PDR, PVD and BOR
- Dedicated USB power
- 4-to-26 MHz crystal oscillator
- Internal 16 MHz factory-trimmed RC (1% accuracy)
- 32 kHz oscillator for RTC with calibration
- Internal 32 kHz RC with calibration
- Low-power
- 1 x CAN (2.0B active)

- 2 x SDMMCs
- Advanced connectivity
- USB 2.0 full-speed device/host/OTG controller with on-chip PHY
- USB 2.0 high-speed/full-speed device/host/OTG controller with dedicated DMA, on-chip full-speed PHY and on-chip
- Hi-speed PHY or ULPI depending on the part number
- True random number generator
- CRC calculation unit
- RTC: subsecond accuracy, hardware calendar
- 96-bit unique ID

## Table 1. Device summary

| Reference   | Part number                                                                                            |
|-------------|--------------------------------------------------------------------------------------------------------|
| STM32F722xx | STM32F722IC, STM32F722IE, STM32F722RC, STM32F722RE, STM32F722VC, STM32F722VE, STM32F722ZC, STM32F722ZE |
| STM32F723xx | STM32F723IC, STM32F723IE, STM32F723RC, STM32F723RE,STM32F723VC, STM32F723VE, STM32F723ZC, STM32F723ZE  |

![Image](DS_stm32f722ic_artifacts/image_000005_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## Contents

|   1 | Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              | . . . .                                                                                                                                                                  | . . . . . . . . 13        |
|-----|-------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
|   2 | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                          | . . . . . . 14            |
|     | 2.1                                                                                             | Full compatibility throughout the family . . . . . . . . . . . . . . . . .                                                                                               | . . . . . . . . . 16      |
|     | 2.2                                                                                             | STM32F723xx versus STM32F722xx LQFP100/ LQFP144/ LQFP176 packages . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                        | . . . . . . . . . 19      |
|   3 | Functional overview . .                                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . 22        |
|     | 3.1                                                                                             | Arm Cortex-M7 with FPU . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . 22      |
|     | 3.2                                                                                             | Memory protection unit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . 22      |
|     | 3.3                                                                                             | Embedded flash memory . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | . . . . . . . . . 23      |
|     | 3.4                                                                                             | CRC (cyclic redundancy check) calculation unit . . . . . . . . . .                                                                                                       | . . . . . . . . . 23      |
|     | 3.5                                                                                             | Embedded SRAM . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . 23      |
|     | 3.6                                                                                             | AXI-AHB bus matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . 24      |
|     | 3.7                                                                                             | DMA controller (DMA) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . . . . . . . . . 25      |
|     | 3.8                                                                                             | Flexible memory controller (FMC) . . . . . . . . . . . . . . . . . . . . .                                                                                               | . . . . . . . . . 25      |
|     | 3.9                                                                                             | Quad-SPI memory interface (QUADSPI) . . . . . . . . . . . . . . . .                                                                                                      | . . . . . . . . . 26      |
|     | 3.10                                                                                            | Nested vectored interrupt controller (NVIC) . . . . . . . . . . . . . .                                                                                                  | . . . . . . . . . 26      |
|     | 3.11                                                                                            | External interrupt/event controller (EXTI) . . . . . . . . . . . . . . . .                                                                                               | . . . . . . . . . 26      |
|     | 3.12                                                                                            | Clocks and startup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . . . . . . . . . 27      |
|     | 3.13                                                                                            | Boot modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . 27      |
|     | 3.14                                                                                            | Power supply schemes . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . 27      |
|     | 3.15                                                                                            | Power supply supervisor . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . . . . . . . . 30      |
|     |                                                                                                 | 3.15.1 Internal reset ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . . 30  |
|     |                                                                                                 | 3.15.2 Internal reset OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . . . . . . . . . . 30  |
|     | 3.16                                                                                            | Voltage regulator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . . . . . . . . 31      |
|     |                                                                                                 | 3.16.1 Regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . . . . . . . . . . 31  |
|     |                                                                                                 | 3.16.2 Regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . . 32  |
|     |                                                                                                 | 3.16.3 Regulator ON/OFF and internal reset ON/OFF availability                                                                                                           | . . . . . . . . . . 35    |
|     | 3.17                                                                                            |                                                                                                                                                                          | . . . . . . . . .         |
|     | 3.18                                                                                            | Real-time clock (RTC), backup SRAM and backup registers .                                                                                                                | 35                        |
|     | 3.19                                                                                            | Low-power modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . VBAT operation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . 36 . 37 |

![Image](DS_stm32f722ic_artifacts/image_000006_97b9f46a747e95acc8c246e2ac4fe67b3be42378adcc28812a0c8bffed50dd41.png)

6

4

5

6

| 3.20                                                               | Timers and watchdogs . . . . . . . . . .                                                                                                                | Timers and watchdogs . . . . . . . . . .                                                                                                                | Timers and watchdogs . . . . . . . . . .                                                                                                                | Timers and watchdogs . . . . . . . . . .                                                                                                                | Timers and watchdogs . . . . . . . . . .                                                                                                                | Timers and watchdogs . . . . . . . . . .                                                                                                                |
|--------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3.20                                                               | 3.20.1                                                                                                                                                  | . . . . . . . . . . . . . . . Advanced-control timers (TIM1, TIM8) . . . . . . . . . . . . . . . . . . . . . . . . . 38                                 | 37                                                                                                                                                      | . . . . . . . . . . . . . . . Advanced-control timers (TIM1, TIM8) . . . . . . . . . . . . . . . . . . . . . . . . . 38                                 | . . . . . . . . . . . . . . . Advanced-control timers (TIM1, TIM8) . . . . . . . . . . . . . . . . . . . . . . . . . 38                                 | .                                                                                                                                                       |
| 3.20                                                               | 3.20.2                                                                                                                                                  | General-purpose timers (TIMx) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | 39                                                                                                                                                      | General-purpose timers (TIMx) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | General-purpose timers (TIMx) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | General-purpose timers (TIMx) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             |
| 3.20                                                               | 3.20.3 Basic timers                                                                                                                                     | TIM6 and TIM7 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | 39                                                                                                                                                      | TIM6 and TIM7 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | TIM6 and TIM7 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . .                                                                                                                                                     |
| 3.20                                                               | 3.20.4                                                                                                                                                  | Low-power timer (LPTIM1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | 39                                                                                                                                                      | Low-power timer (LPTIM1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | Low-power timer (LPTIM1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | .                                                                                                                                                       |
| 3.20                                                               | 3.20.5 . . .                                                                                                                                            | Independent watchdog . . . . . . . . . . . . . . . .                                                                                                    | 40                                                                                                                                                      | Independent watchdog . . . . . . . . . . . . . . . .                                                                                                    | . . . . . . . . . . . . . . . .                                                                                                                         | . .                                                                                                                                                     |
| 3.20                                                               | 3.20.6 . . . . . .                                                                                                                                      | Window watchdog . . . . . . . . . . . . . . . . .                                                                                                       | 40                                                                                                                                                      | Window watchdog . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . . . . .                                                                                                                         | . .                                                                                                                                                     |
| 3.20                                                               | 3.20.7 . . . . . . . . . .                                                                                                                              | SysTick timer . . . . . . . . . . . . . . . . . .                                                                                                       | 40                                                                                                                                                      | SysTick timer . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . . . .                                                                                                                           | . .                                                                                                                                                     |
| 3.21                                                               | Inter-integrated circuit interface (I2C)                                                                                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | 40                                                                                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | .                                                                                                                                                       |
| 3.22                                                               |                                                                                                                                                         |                                                                                                                                                         |                                                                                                                                                         |                                                                                                                                                         |                                                                                                                                                         |                                                                                                                                                         |
| 3.23                                                               | Universal synchronous/asynchronous receiver transmitters (USART) . . 41 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I2S) . 42 | Universal synchronous/asynchronous receiver transmitters (USART) . . 41 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I2S) . 42 | Universal synchronous/asynchronous receiver transmitters (USART) . . 41 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I2S) . 42 | Universal synchronous/asynchronous receiver transmitters (USART) . . 41 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I2S) . 42 | Universal synchronous/asynchronous receiver transmitters (USART) . . 41 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I2S) . 42 | Universal synchronous/asynchronous receiver transmitters (USART) . . 41 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I2S) . 42 |
| 3.24                                                               | Serial audio interface (SAI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                   | Serial audio interface (SAI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                   | Serial audio interface (SAI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                   | Serial audio interface (SAI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                   | Serial audio interface (SAI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                   | Serial audio interface (SAI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                   |
| 3.25                                                               | Audio PLL (PLLI2S) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                 | Audio PLL (PLLI2S) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                 | Audio PLL (PLLI2S) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                 | Audio PLL (PLLI2S) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                 | Audio PLL (PLLI2S) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                 | Audio PLL (PLLI2S) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                 |
| 3.26                                                               | Audio PLL (PLLSAI) . . . . . . . . . .                                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43                                                                                            |
| 3.27                                                               | SD/SDIO/MMC card host interface (SDMMC)                                                                                                                 | . . . . . . . . . . . . . . . 43                                                                                                                        | . . . . . . . . . . . . . . . 43                                                                                                                        | . . . . . . . . . . . . . . . 43                                                                                                                        | . . . . . . . . . . . . . . . 43                                                                                                                        | .                                                                                                                                                       |
| 3.28                                                               | Controller area network (bxCAN)                                                                                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44                                                                                        |
| 3.29                                                               | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 44                                                                   | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 44                                                                   | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 44                                                                   | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 44                                                                   | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 44                                                                   | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 44                                                                   |
| 3.30                                                               | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . . . . . . . 44                                                                     | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . . . . . . . 44                                                                     | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . . . . . . . 44                                                                     | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . . . . . . . 44                                                                     | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . . . . . . . 44                                                                     | Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . . . . . . . 44                                                                     |
| 3.31                                                               | True random number generator (RNG) .                                                                                                                    | . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | 45                                                                                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       |
| 3.32                                                               | input/outputs (GPIOs) .                                                                                                                                 | . . . . .                                                                                                                                               | . . . . .                                                                                                                                               | . . . . .                                                                                                                                               | . . . . .                                                                                                                                               | . . . . .                                                                                                                                               |
|                                                                    | General-purpose                                                                                                                                         | . . . . . . . . . . . . . . . . . . . .                                                                                                                 | 45                                                                                                                                                      | 3.33                                                                                                                                                    |                                                                                                                                                         |                                                                                                                                                         |
| 3.34                                                               | Analog-to-digital converters (ADCs) .                                                                                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46 . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46 . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46 . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46 . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46 . . . . . . . . . . . . . . . . .                                                            |
| Digital-to-analog                                                  | Temperature sensor . . . . . . .                                                                                                                        | . . . . . . . . . . . . . . . . . 46                                                                                                                    | . . . . . . . . . . . . . . . . . 46                                                                                                                    | 3.35                                                                                                                                                    | . . . . . . . . . . . . . . . . . 46                                                                                                                    | . . . . . . . . . . . . . . . . . 46                                                                                                                    |
| 3.36                                                               | Serial-wire JTAG debug port                                                                                                                             | converter (DAC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46                                                                          | converter (DAC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46                                                                          | converter (DAC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46                                                                          | converter (DAC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46                                                                          | converter (DAC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46                                                                          |
|                                                                    | (SWJ-DP)                                                                                                                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . 47                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . 47                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . 47                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . 47                                                                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . 47                                                                                                  |
| 3.37                                                               | Embedded Trace Macrocell™ . .                                                                                                                           | . . . . . . . . . . . . . . . . 47                                                                                                                      | . . . . . . . . . . . . . . . . 47                                                                                                                      | . . . . . . . . . . . . . . . . 47                                                                                                                      | . . . . . . . . . . . . . . . . 47                                                                                                                      | . . . . . . . . . . . . . . . . 47                                                                                                                      |
| Pinouts and pin description                                        | . .                                                                                                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48                                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48                                                                                      |
| Memory mapping . . . . . . . . . . . . . . . . . . characteristics | . . . . . . . . Parameter conditions . .                                                                                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | 99                                                                                                                                                      | Electrical                                                                                                                                              | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 100                                                                                                                                                   |
| 6.1                                                                | . . . . . . .                                                                                                                                           | . . . . . . . . . 100                                                                                                                                   | . . . . . . . . . 100                                                                                                                                   | . . . . . . . . . 100                                                                                                                                   | . . . . . . . . . 100                                                                                                                                   | . . . . . . . . . 100                                                                                                                                   |
|                                                                    | 6.1.1 Minimum and maximum                                                                                                                               | . . . . . . . . . . . . . . . . .                                                                                                                       | 100                                                                                                                                                     | . . . . . . . . . . . . . . . . .                                                                                                                       | values . . . . . . . . . . . . .                                                                                                                        | .                                                                                                                                                       |
| Typical                                                            | 6.1.2 values . . . . . . . . . .                                                                                                                        | . . . . . . . . . . . . . . . . . . 100                                                                                                                 | . . . . . . . . . . . . . . . . . . 100                                                                                                                 | . . . . . . . . . . . . . . . . . . 100                                                                                                                 | . . . . . . . . . . . . . . . . . . 100                                                                                                                 | . . . . . . . . . . . . . . . . . . 100                                                                                                                 |
| Typical                                                            | 6.1.3 curves                                                                                                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100                                                               |

![Image](DS_stm32f722ic_artifacts/image_000007_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

![Image](DS_stm32f722ic_artifacts/image_000008_eec413928aec704ecf76803c94fd1dc6d99f2874c0fac448e48190b5e848f8e3.png)

|     | 6.1.4                            | Loading capacitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . 100   |
|-----|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
|     | 6.1.5                            | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                    | . . 100   |
|     | 6.1.6                            | Power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | . . 101   |
|     | 6.1.7                            | Current consumption measurement . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | . . 103   |
| 6.2 | Absolute maximum ratings . . .   | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . 103   |
| 6.3 | Operating conditions . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . 105     |
|     | 6.3.1                            | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . . 105   |
|     | 6.3.2                            | VCAP1/VCAP2 external capacitor . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . . 108   |
|     | 6.3.3                            | Operating conditions at power-up/power-down (regulator ON) . . . .                                                                                 | . . 109   |
|     | 6.3.4                            | Operating conditions at power-up/power-down (regulator OFF) . . .                                                                                  | . . 109   |
|     | 6.3.5                            | Reset and power control block characteristics . . . . . . . . . . . . . . . .                                                                      | . . 110   |
|     | 6.3.6                            | Over-drive switching characteristics . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . . 111   |
|     | 6.3.7                            | Supply current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . . 111   |
|     | 6.3.8                            | Wakeup time from low-power modes . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . 129   |
|     | 6.3.9                            | External clock source characteristics . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . . 130   |
|     | 6.3.10                           | Internal clock source characteristics . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . . 134   |
|     | 6.3.11                           | PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                    | . . 136   |
|     | 6.3.12                           | PLL spread spectrum clock generation (SSCG) characteristics . . .                                                                                  | . . 139   |
|     | 6.3.13                           | USB OTG HS PHY PLLs characteristics (on STM32F723xx devices)                                                                                       | 140       |
|     | 6.3.14                           | USB OTG HS PHY regulator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . 141   |
|     | 6.3.15                           | USB HS PHY external resistor characteristics (on STM32F723xx devices) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | . . 142   |
|     | 6.3.16                           | Memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . 142   |
|     | 6.3.17                           | EMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . 144   |
|     | 6.3.18                           | Absolute maximum ratings (electrical sensitivity) . . . . . . . . . . . . . .                                                                      | . . 145   |
|     | 6.3.19                           | I/O current injection characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . 146   |
|     | 6.3.20                           | I/O port characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                     | . . 147   |
|     | 6.3.21                           | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . 153   |
|     | 6.3.22                           | TIM timer characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                        | . . 154   |
|     | 6.3.23                           | RTC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . 154   |
|     | 6.3.24                           | 12-bit ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . 154   |
|     | 6.3.25                           | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . . 160   |
|     | 6.3.26                           | VBAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . 160   |
|     | 6.3.27                           | Reference voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . 160   |
|     | 6.3.28                           | DAC electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . . 161   |
|     | 6.3.29                           | Communications interfaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . 163   |

6

|          |                                                                                       | 6.3.30                                                                                | FMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . 176   |
|----------|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|---------------------|
|          |                                                                                       | 6.3.31                                                                                | Quad-SPI interface characteristics . . . . . . . . . . . . . . . . . . . .            | . . . . . . . 196   |
|          |                                                                                       | 6.3.32                                                                                | SD/SDIO MMC card host interface (SDMMC) characteristics                               | . . . . . . . 198   |
| 7        | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | .                                                                                     | . . . . . 201       |
|          | 7.1 . . . .                                                                           | Device marking . .                                                                    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                       | . . . . . . 201     |
|          | 7.2                                                                                   | LQFP64 package information (5W) . . . . . . . . .                                     | . . . . . . . . . . . . .                                                             | . . . . . . 202     |
|          | 7.3                                                                                   | VFQFPN68 package information (B029) . . . . . . . . . . . . . . . .                   | . .                                                                                   | . . . . . . 205     |
|          | 7.4                                                                                   | LQFP100-EP package information (OS_A) . . . . . . . . . . .                           | . . . . .                                                                             | . . . . . . 207     |
|          | 7.5                                                                                   | LQFP144 package information (1A) . . . . . .                                          | . . . . . . . . . . . . . . . .                                                       | . . . . . . 210     |
|          | 7.6                                                                                   | LQFP176 package information (1T) . . . .                                              | . . . . . . . . . . . . . . . . . .                                                   | . . . . . . 214     |
|          | 7.7                                                                                   | UFBGA144 package information (A0AS) . . . . . . . . . . . . . .                       | . . . .                                                                               | . . . . . . 218     |
|          | 7.8                                                                                   | UFBGA(176+25) package information (A0E7) . . . . . . .                                | . . . . . . .                                                                         | . . . . . . 220     |
|          | 7.9                                                                                   | WLCSP100 package information (A084) . . . . . . . .                                   | . . . . . . . . . .                                                                   | . . . . . . 222     |
|          | 7.10                                                                                  | Thermal characteristics . . .                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . .                               | . . . . . . 225     |
| 8        | Ordering information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | Ordering information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | .                                                                                     | . . . . . 226       |
| Appendix | A                                                                                     | Recommendations when using internal reset OFF . . . .                                 | . .                                                                                   | . . . . . 227       |
|          | A.1                                                                                   | Operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . .                                                                               | . . . . . . 227     |
| 9        | Important security notice . . . . . . . . . . . . . . . . . . . .                     | Important security notice . . . . . . . . . . . . . . . . . . . .                     | . . . . . . . . . .                                                                   | . . . . . 228       |
| 10       | Revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | Revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . .                                                                               | . . . . . 229       |

![Image](DS_stm32f722ic_artifacts/image_000009_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## List of tables

| Table 1.   | Device summary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                         | . . . . . 2         |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Table 2.   | STM32F722xx and STM32F723xx features and peripheral counts . . . . . . . . . . . . . .                                                                                                                                                                           | . . . . 15 .        |
| Table 3.   | Voltage regulator configuration mode versus device operating mode . . . . . . . . . . . .                                                                                                                                                                        | . . . 32            |
| Table 4.   | Regulator ON/OFF and internal reset ON/OFF availability . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                                | . . . . 35          |
| Table 5.   | Voltage regulator modes in Stop mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                       | . . . . 36          |
| Table 6.   | Timer feature comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                             | . . . . 37          |
| Table 7.   | I2C implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                         | . . . . 41          |
| Table 8.   | USART implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                               | . . . . 42          |
| Table 9.   | Legend/abbreviations used in the pinout table . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                        | . . . . 60          |
| Table 10.  | STM32F722xx and STM32F723xx pin and ball definition . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                                    | . . . . 61          |
| Table 11.  | FMC pin definition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                       | . . . . 82          |
| Table 12.  | STM32F722xx and STM32F723xx alternate function mapping . . . . . . . . . . . . . . . . .                                                                                                                                                                         | . . . . 85          |
| Table 13.  | Voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                          | . . . 103           |
| Table 14.  | Current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                          | . . . 104           |
| Table 15.  | Thermal characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                          | . . . 105           |
| Table 16.  | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                               | . . . 105           |
| Table 17.  | Limitations depending on the operating power supply range . . . . . . . . . . . . . . . . . . .                                                                                                                                                                  | . . . 107           |
| Table 18.  | VCAP1/VCAP2 operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                       | . . . 108           |
| Table 19.  | VCAP1 operating conditions in the LQFP64 package . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                                 | . . . 109           |
| Table 20.  | Operating conditions at power-up/power-down (regulator ON) . . . . . . . . . . . . . . . . .                                                                                                                                                                     | . . . 109           |
| Table 21.  | Operating conditions at power-up/power-down (regulator OFF) . . . . . . . . . . . . . . . . .                                                                                                                                                                    | . . . 109           |
| Table 22.  | Reset and power control block characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                          | . . . 110           |
| Table 23.  | Over-drive switching characteristics . .                                                                                                                                                                                                                         | . . . 111           |
| Table 24.  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . Typical and maximum current consumption in Run mode, code with data processing running from ITCM RAM, regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . 112           |
| Table 25.  | Typical and maximum current consumption in Run mode, code with data processing running from Flash memory (ART ON except prefetch / L1-cache ON) or SRAM on AXI (L1-cache ON), regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . .                 |                     |
| Table 26.  | . . Typical and maximum current consumption in Run mode, code with data processing running from Flash memory or SRAM on AXI (L1-cache disabled), regulator ON . .                                                                                                | . . . 113 . . . 114 |
| Table 27.  | Typical and maximum current consumption in Run mode, code with data processing running from Flash memory on ITCM interface (ART disabled), regulator ON . . . . .                                                                                                | . . . 115           |
| Table 28.  | Typical and maximum current consumption in Run mode, code with data processing running from Flash memory (ART ON except prefetch / L1-cache ON) or SRAM on AXI (L1-cache ON), regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . 116           |
| Table 29.  | Typical and maximum current consumption in Sleep mode, regulator ON . . . . . . . . .                                                                                                                                                                            | . . . 117           |
| Table 30.  | Typical and maximum current consumption in Sleep mode, regulator OFF . . . . . . . .                                                                                                                                                                             | . . . 117           |
| Table 31.  | Typical and maximum current consumptions in Stop mode . . . . . . . . . . . . . . . . . . . .                                                                                                                                                                    | . . . 118           |
| Table 32.  | Typical and maximum current consumptions in Standby mode . . . . . . . . . . . . . . . . .                                                                                                                                                                       | . . . 119           |
| Table 33.  | Typical and maximum current consumptions in VBAT mode . . . . . . . . . . . . . . . . . . . .                                                                                                                                                                    | . . . 120           |
| Table 34.  | Switching output I/O current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                       | . . . 124           |
| Table 35.  | Peripheral current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                 | . . . 126           |
| Table 36.  | USB OTG HS and USB OTG PHY HS current consumption . . . . . . . . . . . . . . . . . . .                                                                                                                                                                          | . . . 129           |
| Table 37.  | Low-power mode wakeup timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                      | . . . 129           |
| Table 38.  | High-speed external user clock characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                       | . . . 130           |
| Table 39.  | Low-speed external user clock characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                        | . . . 131           |
| Table 40.  | HSE 4-26 MHz oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                    | . . . 132           |
| Table 41.  | LSE oscillator characteristics (fLSE = 32.768 kHz) . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                         | . . . 133           |

![Image](DS_stm32f722ic_artifacts/image_000010_7e2b95f9ab4d152c83590236c626fba5bffd272b2d91a7fa711bcd6f896697e6.png)

9

| Table 42.           | HSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . 134                         |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| Table 43.           | LSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . 135                         |
| Table 44.           | Main PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                             | . . . . . . . . . . 136                         |
| Table 45.           | PLLI2S characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                             | . . . . . . . . . . 137                         |
| Table 46.           | PLLISAI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . 138                         |
| Table 47.           | SSCG parameters constraint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                   | . . . . . . . . . . 139                         |
| Table 48.           | USB OTG HS PLL1 characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                        | . . . . . . . . . . 140                         |
| Table 49.           | USB OTG HS PLL2 characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                        | . . . . . . . . . . 141                         |
| Table 50.           | USB OTG HS PHY regulator characteristics . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                             | . . . . . . . . . . 141                         |
| Table 51.           | USB HS PHY external resistor characteristics (on STM32F723xx devices) .                                                                                                                                              | . . . . . . . . . . 142                         |
| Table 52.           | Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . 142                         |
| Table 53.           | Flash memory programming . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                   | . . . . . . . . . . 142                         |
| Table 54.           | Flash memory programming with VPP . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . . 143                         |
| Table 55.           | Flash memory endurance and data retention . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                            | . . . . . . . . . . 143                         |
| Table 56.           | EMS characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . 144                         |
| Table 57.           | EMI characteristics for fHSE = 25 MHz and fHCLK = 250 MHz . . . . . . . . . .                                                                                                                                        | . . . . . . . . . . 145                         |
| Table 58.           | ESD absolute maximum ratings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                     | . . . . . . . . . . 146                         |
| Table 59.           | Electrical sensitivities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . . . . . . . 146                         |
| Table 60.           | . . . . . . . . . . . I/O current injection susceptibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . . . . . . . . . . 147                         |
| Table 61.           | I/O static characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                           | . . . . . . . . . . 147                         |
| Table 62.           | Output voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                 | . . . . . . . . . . 150                         |
| Table 63.           | I/O AC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                           | . . . . . . . . . . 151                         |
| Table 64.           | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . 153                         |
| Table 65. Table 66. | TIMx characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . RTC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . 154 . . . . . . . . . . 154 |
| Table 67.           | ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . 154                         |
| Table 68.           | ADC static accuracy at = 18 MHz . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                            | . . . . . . . . . . 156                         |
| Table 69.           | fADC ADC static accuracy at fADC = 30 MHz . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                  | . . . . . . . . . . 156                         |
| Table 70.           | ADC static accuracy at fADC = 36 MHz . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                       | . . . . . . . . . . 157                         |
| Table 71.           | ADC dynamic accuracy at fADC = 18 MHz - limited test conditions . . . . . . .                                                                                                                                        | . . . . . . . . . . 157                         |
| Table 72.           | ADC dynamic accuracy at fADC = 36 MHz - limited test conditions . . . . . . .                                                                                                                                        | . . . . . . . . . . 157                         |
| Table 73.           | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                     | . . . . . . . . . . 160                         |
| Table 74.           | Temperature sensor calibration values . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                      | . . . . . . . . . . 160                         |
| Table 75.           | VBAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                  | . . . . . . . . . . 160                         |
| Table 76.           | internal reference voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . 160                         |
| Table 77.           | Internal reference voltage calibration values . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                        | . . . . . . . . . . 161                         |
| Table 78.           | DAC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                            | . . . . . . . . . . 161                         |
| Table 79.           | Minimum I2CCLK frequency in all I2C modes . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                              | . . . . . . . . . . 164                         |
| Table 80.           | I2C analog filter characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . . . 164                         |
| Table 81.           | SPI dynamic characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                | . . . . . . . . . . 165                         |
| Table 82.           | I 2 S dynamic characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . . . 168                         |
| Table 83.           | SAI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                          | . . . . . . . . . . 170                         |
| Table 84.           | USB OTG full speed startup time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                    | . . . . . . . . . . 172                         |
| Table 85.           | USB OTG full speed DC electrical characteristics . . . . . . . . . . . . . . . . . . . .                                                                                                                             | . . . . . . . . . . 172                         |
| Table 86.           | USB OTG full speed electrical characteristics . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . . 173                         |
| Table 87.           | characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                          | . . . . . . . . . . 173                         |
| Table 88.           | USB HS DC electrical USB HS clock timing parameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | . . . . . . . . . . 174                         |
| Table 89.           | Dynamic characteristics: USB ULPI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                      | . . . . . . . . . . 175                         |
| Table 90.           | USB OTG high speed DC electrical characteristics . . . . . . . . . . . . . . . . . . .                                                                                                                               | . . . . . . . . . . 175                         |
| Table 91.           | USB OTG high speed electrical characteristics . . . . . . . . . . . . . . . . . . . . . .                                                                                                                            | . . . . . . . . . . 175                         |
| Table 92.           | USB FS PHY BCD electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                          | . . . . . . . . . . 176                         |
| Table 93.           | Asynchronous non-multiplexed SRAM/PSRAM/NOR read timings . . . . . . .                                                                                                                                               | . . . . . . . . . . 178                         |

![Image](DS_stm32f722ic_artifacts/image_000011_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

| Table 94.   | Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT timings .                                                                                                                   | . . . . . . . . . 178   |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| Table 95.   | Asynchronous non-multiplexed SRAM/PSRAM/NOR write timings . . . . . . . .                                                                                                            | . . . . . . . . . 179   |
| Table 96.   | Asynchronous non-multiplexed SRAM/PSRAM/NOR write - NWAIT timings .                                                                                                                  | . . . . . . . . . 180   |
| Table 97.   | Asynchronous multiplexed PSRAM/NOR read timings . . . . . . . . . . . . . . . . . .                                                                                                  | . . . . . . . . . 181   |
| Table 98.   | Asynchronous multiplexed PSRAM/NOR read-NWAIT timings . . . . . . . . . . .                                                                                                          | . . . . . . . . . 181   |
| Table 99.   | Asynchronous multiplexed PSRAM/NOR write timings . . . . . . . . . . . . . . . . .                                                                                                   | . . . . . . . . . 182   |
| Table 100.  | Asynchronous multiplexed PSRAM/NOR write-NWAIT timings . . . . . . . . . . .                                                                                                         | . . . . . . . . . 183   |
| Table 101.  | Synchronous multiplexed NOR/PSRAM read timings . . . . . . . . . . . . . . . . . .                                                                                                   | . . . . . . . . . 185   |
| Table 102.  | Synchronous multiplexed PSRAM write timings . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | . . . . . . . . . 187   |
| Table 103.  | Synchronous non-multiplexed NOR/PSRAM read timings . . . . . . . . . . . . . . .                                                                                                     | . . . . . . . . . 188   |
| Table 104.  | Synchronous non-multiplexed PSRAM write timings . . . . . . . . . . . . . . . . . . .                                                                                                | . . . . . . . . . 190   |
| Table 105.  | Switching characteristics for NAND Flash read cycles . . . . . . . . . . . . . . . . . .                                                                                             | . . . . . . . . . 191   |
| Table 106.  | Switching characteristics for NAND Flash write cycles . . . . . . . . . . . . . . . . . .                                                                                            | . . . . . . . . . 192   |
| Table 107.  | SDRAM read timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . 194   |
| Table 108.  | LPSDR SDRAM read timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . 194   |
| Table 109.  | SDRAM write timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                            | . . . . . . . . . 195   |
| Table 110.  | LPSDR SDRAM write timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . . . . . . . . 196   |
| Table 111.  | Quad-SPI characteristics in SDR mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . 196   |
| Table 112.  | Quad-SPI characteristics in DDR mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . 197   |
| Table 113.  | Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V . . . .                                                                                                          | . . . . . . . . . 199   |
| Table 114.  | Dynamic characteristics: eMMC characteristics, VDD=1.71V to 1.9V . . . . . .                                                                                                         | . . . . . . . . . 200   |
| Table 115.  | LQFP64 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . . . . . . . . . 203   |
| Table 116.  | VFQFPN68 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . 206   |
| Table 117.  | LQFP100-EP - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . 208   |
| Table 118.  | LQFP144 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . 211   |
| Table 119.  | LQFP176 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . 215   |
| Table 120.  | UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . 218   |
| Table 121.  | UFBGA144 recommended PCB design rules (0.50 mm pitch BGA) . . . . . . .                                                                                                              | . . . . . . . . . 219   |
| Table 122.  | UFBGA(176+25) - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . . . . . . . . . 220   |
| Table 123.  | UFBGA(176+25) - Example of PCB design rules (0.65 mm pitch BGA) . . . .                                                                                                              | . . . . . . . . . 221   |
| Table 124.  | WLCSP100 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . 223   |
| Table 125.  | WLCSP100 - Recommended PCB design rules . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | . . . . . . . . . 224   |
| Table 126.  | Package thermal characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . 225   |
| Table 127.  | Ordering information scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . 226   |
| Table 128.  | Limitations depending on the operating power supply range . . . . . . . . . . . . .                                                                                                  | . . . . . . . . . 227   |
| Table 129.  | Document revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                              | . . . . . . . . . 229   |

![Image](DS_stm32f722ic_artifacts/image_000012_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

9

## List of figures

| Figure 1.             | Compatible board design for LQFP100 package . . . . . . . . . . . . . . . . .                                                                                 | . . . . . . . . . . . . . . . 17                                |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Figure 2.             | Compatible board design for LQFP64 package . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . . . . . . 18                                |
| Figure 3.             | Compatible board design for LQFP100 package . . . . . . . . . . . . . . . . .                                                                                 | . . . . . . . . . . . . . . . 19                                |
| Figure 4.             | Compatible board design for LQFP144 package . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . . . . . . 19                                |
| Figure 5.             | Compatible board design for LQFP176 package . . . . . . . . . . . . . . . . .                                                                                 | . . . . . . . . . . . . . . . 20                                |
| Figure 6.             | STM32F722xx and STM32F723xx block diagram . . . . . . . . . . . . . . . .                                                                                     | . . . . . . . . . . . . . . . 21                                |
| Figure 7.             | STM32F722xx and STM32F723xx AXI-AHB bus matrix architecture (1)                                                                                               | . . . . . . . . . . . . . . 24                                  |
| Figure 8.             | VDDUSB connected to VDD power supply . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . . . . . . 29                                |
| Figure 9.             | VDDUSB connected to external power supply . . . . . . . . . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . 29                                |
| Figure 10.            | Power supply supervisor interconnection with internal reset OFF . . . .                                                                                       | . . . . . . . . . . . . . . . 30                                |
| Figure 11.            | PDR_ON control with internal reset OFF . . . . . . . . . . . . . . . . . . . . . . .                                                                          | . . . . . . . . . . . . . . . 31                                |
| Figure 12.            | Regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . . . . . . . . . . . . . . . 33                                |
| Figure 13.            | Startup in regulator OFF: slow VDD slope - power-down reset risen after VCAP_1/VCAP_2 stabilization . . . . . . . . .                                         | . . . . . . . . . . . . . . . 34                                |
| Figure 14.            | Startup in regulator OFF mode: fast VDD slope - power-down reset risen before VCAP_1/VCAP_2 stabilization . . . . . . .                                       | . . . . . . . . . . . . . . . 34                                |
| Figure 15.            | STM32F722xx LQFP64 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . 48                                |
| Figure 16.            | STM32F723xx VQFPN68 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                          | . . . . . . . . . . . . . . . 49                                |
| Figure 17.            | STM32F722xx LQFP100 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                        | . . . . . . . . . . . . . . . 50                                |
| Figure 18.            | STM32F723xx LQFP100 pinout (with OTG PHY HS) . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . . . . . . 51                                |
| Figure 19.            | STM32F723xx WLCSP100 ballout (with OTG PHY HS) . . . . . . . . . . .                                                                                          | . . . . . . . . . . . . . . . 52                                |
| Figure 20.            | STM32F722xx LQFP144 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                          | . . . . . . . . . . . . . . . 53                                |
| Figure 21.            | STM32F723xx LQFP144 pinout (with OTG PHY HS) . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . . . . . . 54                                |
| Figure 22.            | STM32F723xx UFBGA144 ballout (with OTG PHY HS) . . . . . . . . . . . .                                                                                        | . . . . . . . . . . . . . . . 55                                |
| Figure 23. Figure 24. | STM32F722xx LQFP176 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . STM32F723xx LQFP176 pinout (with OTG PHY HS) . . . . . . . . . . . . . | . . . . . . . . . . . . . . . 56 . . 57                         |
| Figure 25.            | STM32F722xx UFBGA176 ballout . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . . . . . . . . . . . . . 58                                  |
| Figure 26.            | . . . . . STM32F723xx UFBGA176 ballout (with OTG PHY HS) . . . . . . . . . . . .                                                                              | . . . . . . . . . . . . . . . . 59                              |
| Figure 27.            | Pin loading conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . 100                                 |
| Figure 28.            | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . . . . . . . . . . . . . 100                                 |
| Figure 29.            | STM32F722xx power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | . . . . . . . . . . . . . . 101                                 |
| Figure 30.            | STM32F723xx power supply scheme . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . . . . . . . . . . . . . . 102                                 |
| Figure 31.            | . . . Current consumption measurement scheme . . . . . . . . . . . . . . . . . . . .                                                                          | . . . . . . . . . . . . . . 103                                 |
| Figure 32.            | External capacitor CEXT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . . . . . . . . . . . . . . 108                                 |
| Figure 33.            | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in low drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . .                                     |
| Figure 34.            | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in medium low drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | 121 . . . . . . . . . . . . . . 121                             |
| Figure 35.            | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and                                                                                                     |                                                                 |
|                       | LSE in medium high drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . Typical VBAT current consumption (RTC ON/BKP SRAM OFF and            | . . . . . . . . . . . . . . 122                                 |
| Figure 36.            | LSE in high drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . . . . . . . . . . . . . . 122                                 |
| Figure 37.            | Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in high medium drive mode) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . . . . . 123                                 |
| Figure 38. 39.        | High-speed external clock source AC timing diagram . . . . . . . . . . . . . diagram . . . . . . . . . . . . . .                                              | . . . . . . . . . . . . . . 131 . . . . . . . . . . . . . . 132 |
| Figure Figure 40.     | Low-speed external clock source AC timing Typical application with an 8 MHz crystal . . . . . . . . . . . . . . . . . . . . . . .                             | . . . . . . . . . . . . . . 133                                 |
| Figure 41.            | Typical application with a 32.768 kHz crystal . . . . . . . . . . . . . . . . . . . .                                                                         | . . . . . . . . . . . . . . 134                                 |

![Image](DS_stm32f722ic_artifacts/image_000013_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

| Figure 42.            | ACCHSI versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . . . . . . . . . 135                         |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| Figure 43.            | LSI deviation versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . . . . . . . . . . 136                         |
| Figure 44.            | PLL output clock waveforms in center spread mode . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . 140                         |
| Figure 45.            | PLL output clock waveforms in down spread mode . . . . . . . . . . . . . . . . . . .                                                                                                       | . . . . . . . . . . 140                         |
| Figure 46.            | FT I/O input characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . 149                         |
| Figure 47.            | I/O AC characteristics definition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . . . . . . . . . . 152                         |
| Figure 48.            | Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | . . . . . . . . . . 153                         |
| Figure 49.            | ADC accuracy characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . . 158                         |
| Figure 50.            | Typical connection diagram when using the ADC with FT/TT pins featuring analog switch function . . . . . . . . . . . . . . . . . . . . . . . . .                                           | . . . . . . . . . . 158                         |
| Figure 51.            | Power supply and reference decoupling (VREF+ not connected to VDDA) . . .                                                                                                                  | . . . . . . . . . . 159                         |
| Figure 52.            | Power supply and reference decoupling (VREF+ connected to VDDA) . . . . . .                                                                                                                | . . . . . . . . . . 159                         |
| Figure 53.            | 12-bit buffered /non-buffered DAC . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . . . . . . . . . 163                         |
| Figure 54.            | SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . . . . . .                                                                                                     | . . . . . . . . . . 166                         |
| Figure 55.            | SPI timing diagram - slave mode and CPHA = 1 . . . . . . . . . . . . . . . . . . . . .                                                                                                     | . . . . . . . . . . 167                         |
| Figure 56.            | SPI timing diagram - master mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                               | . . . . . . . . . . 167                         |
| Figure 57.            | . . I 2 S slave timing diagram (Philips protocol) (1) . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . . . . . . . . . . 169                         |
| Figure 58.            | I 2 S master timing diagram (Philips protocol) (1) . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . . 169                         |
| Figure 59.            | SAI master timing waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . 171                         |
| Figure 60.            | SAI slave timing waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . . 171                         |
| Figure 61.            | . . USB OTG full speed timings: definition of data signal rise and fall time . . . .                                                                                                       | . . . . . . . . . . 173                         |
| Figure 62.            | ULPI timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . . . . . . . . . 174                         |
| Figure 63.            | Asynchronous non-multiplexed SRAM/PSRAM/NOR read waveforms . . . .                                                                                                                         | . . . . . . . . . . 177                         |
| Figure 64.            | Asynchronous non-multiplexed SRAM/PSRAM/NOR write waveforms . . . .                                                                                                                        | . . . . . . . . . . 179                         |
| Figure 65.            | Asynchronous multiplexed PSRAM/NOR read waveforms . . . . . . . . . . . . . .                                                                                                              | . . . . . . . . . . 180                         |
| Figure 66.            | Asynchronous multiplexed PSRAM/NOR write waveforms . . . . . . . . . . . . .                                                                                                               | . . . . . . . . . . 182                         |
| Figure 67.            | Synchronous multiplexed NOR/PSRAM read timings . . . . . . . . . . . . . . . . .                                                                                                           | . . . . . . . . . . 184                         |
| Figure 68.            | Synchronous multiplexed PSRAM write timings . . . . . . . . . . . . . . . . . . . .                                                                                                        | . . . . . . . . . . 186                         |
|                       | . . timings                                                                                                                                                                                | 188                                             |
| Figure 69.            | Synchronous non-multiplexed NOR/PSRAM read . . . . . . . . . . . . . . timings                                                                                                             | . . . . . . . . . .                             |
| Figure 70. Figure 71. | Synchronous non-multiplexed PSRAM write . . . . . . . . . . . . . . . . . . NAND controller waveforms for read access . . . . . . . . . . . . . . . . . . . . . . . .                      | . . . . . . . . . . 189 . . . . . . . . . . 191 |
| Figure 72.            | NAND controller waveforms for write access . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | . . . . . . . . . . 191                         |
| Figure 73.            | SDRAM read access waveforms (CL = 1) . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | . . . . . . . . . . 193                         |
| Figure 74.            | SDRAM write access waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | . . . . . . . . . . 195                         |
| Figure 75.            | Quad-SPI timing diagram - SDR mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                               | . . . . . . . . . . 198                         |
| Figure 76.            | Quad-SPI timing diagram - DDR mode . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | . . . . . . . . . . 198                         |
| Figure 77.            | SDIO high-speed mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . . 199                         |
| Figure 78.            | SD default mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . 199                         |
| Figure 79.            | LQFP64 - Outline (15) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . . . . . . . . . 202                         |
| Figure 80.            | VFQFPN68 - Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . . . . . . . . . 205                         |
| Figure 81.            | VFQFPN68 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . . 206                         |
| Figure 82.            | LQFP100-EP - Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . . . . . . . . . 207                         |
|                       | . LQFP100-EP - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . . . . . . . . . . 209                         |
| Figure 83.            | LQFP144 - Outline (15) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . . . . . . . . . . 210                         |
| Figure 84.            | LQFP144 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . . . . . . . . . 213                         |
| Figure 85.            | LQFP176 - Outline (15) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . . . . . . . . . . 214                         |
| Figure 86.            | LQFP176 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . . . . . . . . . 217                         |
| Figure 87.            | UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . 218                         |
| Figure 88.            | UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               | . . . . . . . . . . 219                         |
| Figure 89.            | UFBGA(176+25) - Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . . . . . . . . . 220                         |

![Image](DS_stm32f722ic_artifacts/image_000014_7e2b95f9ab4d152c83590236c626fba5bffd272b2d91a7fa711bcd6f896697e6.png)

12

| Figure 90.   | UFBGA(176+25) - Footprint example . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . . 221   |
|--------------|----------------------------------------------------------------------|-------------------------------------------------------------|
| Figure 91.   | WLCSP100 - Outline . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . 222   |
| Figure 92.   | WLCSP100 - Recommended footprint . . . . . . . . . . . .             | . . . . . . . . . . . . . . . . . . . . . . . . . . . 223   |
| Figure 93.   | WLCSP100 top view example . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . 224   |

![Image](DS_stm32f722ic_artifacts/image_000015_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 1 Introduction

This datasheet provides the ordering information and mechanical device characteristics of the STM32F722xx and STM32F723xx microcontrollers.

This document should be ready in conjunction with the STM32F72xxx and STM32F73xxx advanced Arm ® -based 32-bit MCUs reference manual (RM0431). The reference manual is available from the STMicroelectronics website www.st.com.

For information on the Arm ® Cortex ® -M7 core, refer to the Cortex ® -M7 technical reference manual available from the http://www.arm.com website.

![Image](DS_stm32f722ic_artifacts/image_000016_cf1628d8db7886e2387b9e603a8fb3fa55d5666f3bb445737df5a518b3febcff.png)

Note: Arm and Cortex are registered trademarks of Arm Limited (or its subsidiaries or affiliates) in the US and/or elsewhere.

The Arm word and logo are trademarks of Arm Limited (or its subsidiaries) in the US and/or elsewhere. All rights reserved.

For information on the device errata with respect to the datasheet and reference manual, refer to the STM32F72xxx and STM32F73xxx errata sheet (ES0360), available on the STMicroelectronics website www.st.com.

![Image](DS_stm32f722ic_artifacts/image_000017_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

47

## 2 Description

The STM32F722xx and STM32F723xx devices are based on the high-performance Arm ® Cortex ® -M7 32-bit RISC core operating at up to 216 MHz frequency. The Cortex ® -M7 core features a single floating point unit (SFPU) precision which supports Arm ® single-precision data-processing instructions and data types. It also implements a full set of DSP instructions and a memory protection unit (MPU) which enhances the application security.

The STM32F722xx and STM32F723xx devices incorporate high-speed embedded memories with a flash memory up to 512 Kbytes, 256 Kbytes of SRAM (including 64 Kbytes of data TCM RAM for critical real-time data), 16 Kbytes of instruction TCM RAM (for critical real-time routines), 4 Kbytes of backup SRAM available in the lowest power modes, and an extensive range of enhanced I/Os and peripherals connected to two APB buses, two AHB buses, a 32-bit multi-AHB bus matrix and a multi layer AXI interconnect supporting internal and external memories access.

All the devices offer three 12-bit ADCs, two DACs, a low-power RTC, thirteen generalpurpose 16-bit timers including two PWM timers for motor control, two general-purpose 32bit timers, a true random number generator (RNG). They also feature standard and advanced communication interfaces.

- Up to three I 2 Cs
- Five SPIs, three I 2 Ss in half duplex mode. To achieve the audio class accuracy, the I 2 S peripherals can be clocked via a dedicated internal audio PLL or via an external clock to allow synchronization.
- Four USARTs plus four UARTs
- An USB OTG full-speed and a USB OTG high-speed with full-speed capability (with the ULPI or with the integrated HS PHY depending on the part number)
- One CAN
- Two SAI serial audio interfaces
- Two SDMMC host interfaces

Advanced peripherals include two SDMMC interfaces, a flexible memory control (FMC) interface, a Quad-SPI flash memory interface.

The STM32F722xx and STM32F723xx devices operate in the -40 to +105 °C temperature range from a 1.7 to 3.6 V power supply. Dedicated supply inputs for the USB (OTG\_FS and OTG\_HS) and the SDMMC2 (clock, command and 4-bit data) are available on all the packages except LQFP100 and LQFP64 for a greater power supply choice.

The supply voltage can drop to 1.7 V with the use of an external power supply supervisor. A comprehensive set of power-saving mode allows the design of low-power applications.

The STM32F722xx and STM32F723xx devices offer devices in 7 packages ranging from 64 pins to 176 pins. The set of included peripherals changes with the device chosen.

![Image](DS_stm32f722ic_artifacts/image_000018_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

These features make the STM32F722xx and STM32F723xx microcontrollers suitable for a wide range of applications:

- Motor drive and application control,
- Medical equipment,
- Industrial applications: PLC, inverters, circuit breakers,
- Printers, and scanners,
- Alarm systems, video intercom, and HVAC,
- Home audio appliances,
- Mobile applications, Internet of Things,
- Wearable devices: smart watches.

The following table lists the peripherals available on each part number.

Table 2. STM32F722xx and STM32F723xx features and peripheral counts

| Peripherals - Flash memory in Kbytes   | Peripherals - Flash memory in Kbytes                         | STM32F72xRx - 256   | STM32F72xRx - 512   | STM32F72xVx - 256   | STM32F72xVx - 512   | STM32F72xZx - 256   | STM32F72xZx - 512   | STM32F72xIx - 256   | STM32F72xIx - 512   |
|----------------------------------------|--------------------------------------------------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|
|                                        | System                                                       | 256(176+16+64)      | 256(176+16+64)      | 256(176+16+64)      | 256(176+16+64)      | 256(176+16+64)      | 256(176+16+64)      | 256(176+16+64)      | 256(176+16+64)      |
|                                        | SRAM in Kbytes Instruction                                   | 16                  | 16                  | 16                  | 16                  | 16                  | 16                  | 16                  | 16                  |
|                                        | Backup                                                       | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   |
| FMC memory controller                  | FMC memory controller                                        | No                  | No                  | No                  | Yes (1)             | Yes (1)             | Yes (1)             | Yes (1)             | Yes (1)             |
| QUADSPI                                | QUADSPI                                                      | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 |
|                                        | General- purpose                                             | 10 (2)              | 10 (2)              | 10 (2)              | 10 (2)              | 10 (2)              | 10 (2)              | 10 (2)              | 10 (2)              |
|                                        | Timers Advanced- control                                     | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   |
|                                        | Basic                                                        | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   |
|                                        | Low-power                                                    | No 1                | No 1                | No 1                | No 1                | No 1                | No 1                | No 1                | No 1                |
| Random number generator                | Random number generator                                      | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 |
|                                        | SPI/I2S                                                      | 3/3 (simplex) (3)   | 3/3 (simplex) (3)   | 4/3 (simplex) (3)   | 4/3 (simplex) (3)   | 5/3 (simplex) (3)   | 5/3 (simplex) (3)   | 5/3 (simplex) (3)   | 5/3 (simplex) (3)   |
|                                        | I2C                                                          | 3                   | 3                   | 3                   | 3                   | 3                   | 3                   | 3                   | 3                   |
|                                        | USART/UART                                                   | 4/2 4/4             | 4/2 4/4             | 4/2 4/4             | 4/2 4/4             | 4/2 4/4             | 4/2 4/4             | 4/2 4/4             | 4/2 4/4             |
|                                        | USB OTG FS                                                   | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 |
|                                        | USB OTG HS (4)                                               | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 |
|                                        | Communication interfaces USB OTG PHY HS controller (USBPHYC) | Yes                 | No                  | Yes (11)            | Yes (11)            | Yes (11)            | Yes (11)            | Yes (11)            | Yes (11)            |
|                                        | CAN                                                          | 1                   | 1                   | 1                   | 1                   | 1                   | 1                   | 1                   | 1                   |
|                                        | SAI                                                          | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   | 2                   |
|                                        | SDMMC1                                                       | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 | Yes                 |
|                                        | SDMMC2                                                       | No Yes (5)(6)       | No Yes (5)(6)       | No Yes (5)(6)       | No Yes (5)(6)       | No Yes (5)(6)       | No Yes (5)(6)       | No Yes (5)(6)       | No Yes (5)(6)       |

![Image](DS_stm32f722ic_artifacts/image_000019_1541b7b58c317f86841d70a341b34d512ab8755653a2480889130b6ecb992f14.png)

47

Table 2. STM32F722xx and STM32F723xx features and peripheral counts (continued)

| Peripherals                   | STM32F72xRx                                             | STM32F72xRx                                             | STM32F72xVx                                             | STM32F72xZx                                             | STM32F72xIx                                             |
|-------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| GPIOs                         | 51                                                      | 50                                                      | 82 in STM32F722xx 79 in STM32F723xx                     | 114 in STM32F722xx 112 in STM32F723xx                   | 140 in STM32F722xx 138 in STM32F723xx                   |
| 12-bit ADC                    | 3                                                       | 3                                                       | 3                                                       | 3                                                       | 3                                                       |
| Number of channels            | 16                                                      | 16                                                      | 16                                                      | 24                                                      | 24                                                      |
| 12-bit DAC Number of channels | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   | Yes 2                                                   |
| Maximum CPU frequency         | 216 MHz (7)                                             | 216 MHz (7)                                             | 216 MHz (7)                                             | 216 MHz (7)                                             | 216 MHz (7)                                             |
| Operating voltage             | 1.7 to 3.6 V (8)                                        | 1.7 to 3.6 V (8)                                        | 1.7 to 3.6 V (8)                                        | 1.7 to 3.6 V (8)                                        | 1.7 to 3.6 V (8)                                        |
| Operating temperatures        | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (9) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (9) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (9) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (9) | Ambient temperatures: -40 to +85 °C /-40 to +105 °C (9) |
| Operating temperatures        | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   | Junction temperature: -40 to + 125 °C                   |
| Package                       | VFQFPN68 (11)                                           | LQFP64 (10)                                             | LQFP100 WLCSP100 (11)                                   | LQFP144 UFBGA144 (11)                                   | UFBGA176 LQFP176                                        |

1. For the LQFP100 package, only FMC Bank1 is available. Bank1 can only support a multiplexed NOR/PSRAM memory

using the NE1 Chip Select.

2. On the STM32F723xx device packages, except the 176-pin ones, the TIM12 is not available, so there are 9 generalpurpose timers.
3. The SPI1, SPI2 and SPI3 interfaces give the flexibility to work in an exclusive way in either the SPI mode or the I 2 S audio mode.
4. USB OTG HS with the ULPI on the STM32F722xx devices and with integrated HS PHY on the STM32F723xx devices.
5. The SDMMC2 supports a dedicated power rail for clock, command and data 0..4 lines, feature available starting from 144 pin package.
6. The SDMMC2 is not available on the STM32F723Vx devices.
7. 216 MHz maximum frequency for - 40°C to + 85°C ambient temperature range (200 MHz maximum frequency for - 40°C to + 105°C ambient temperature range).
8. VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to Section 3.15.2: Internal reset OFF).
9. Range -40° to +105°C is not available for WLCSP packages.
10. Available only on the STM32F722xx devices.
11. Available only on the STM32F723xx devices.

## 2.1 Full compatibility throughout the family

The STM32F722xx devices are fully pin-to-pin, compatible with the STM32F7x5xx, STM32F7x6xx, STM32F7x7xx devices.

The STM32F722xx devices are partially pin-to-pin, compatible with the STM32F4xxxx devices, allowing the user to try different peripherals, and reaching higher performances (higher frequency) for a greater degree of freedom during the development cycle.

Figure 1 and Figure 2 give compatible board designs between the STM32F722xx, with LQFP64 and LQFP100 packages, and STM32F4xx families.

![Image](DS_stm32f722ic_artifacts/image_000020_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000021_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 1. Compatible board design for LQFP100 package

![Image](DS_stm32f722ic_artifacts/image_000022_d8c4ca5de15eea5ef56388e0bdd0f0678f7d977bab0443c5c5fdef9a06680379.png)

47

Figure 2. Compatible board design for LQFP64 package

![Image](DS_stm32f722ic_artifacts/image_000023_967eff192a5e47a231e60bd1c2c8874de2a6da2779b8511aa07a3d8f38cfb6e7.png)

The STM32F722xx LQFP144, UFBGA176 and LQFP176 packages are fully pin to pin compatible with the STM32F4xx devices.

![Image](DS_stm32f722ic_artifacts/image_000024_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 2.2 STM32F723xx versus STM32F722xx LQFP100/ LQFP144/ LQFP176 packages

Figure 3. Compatible board design for LQFP100 package

![Image](DS_stm32f722ic_artifacts/image_000025_644b293b50ce55531240cb125f44bfa198450a16db0416cd5140d929510e4f14.png)

Figure 4. Compatible board design for LQFP144 package

![Image](DS_stm32f722ic_artifacts/image_000026_1d0a46b93ab75c5dc4fb1a250352bdb61a7b313b30a82abba2f05e8556c16a5c.png)

![Image](DS_stm32f722ic_artifacts/image_000027_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

47

Figure 5. Compatible board design for LQFP176 package

![Image](DS_stm32f722ic_artifacts/image_000028_62c2aa0491e20babc1de8c5c4904ce3c2e1a27d3602a6e4d53bdb02713827116.png)

Figure 6 shows the general block diagram of the device family.

![Image](DS_stm32f722ic_artifacts/image_000029_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 6. STM32F722xx and STM32F723xx block diagram

![Image](DS_stm32f722ic_artifacts/image_000030_ea1882bed1a530dc1418bc7ed1c644ae6cda0c0f508629b0eb2665dfb0f272d7.png)

1. The timers connected to APB2 are clocked from TIMxCLK up to 216 MHz, while the timers connected to APB1 are clocked from TIMxCLK either up to 108 MHz or 216 MHz depending on TIMPRE bit configuration in the RCC\_DCKCFGR register.
2. Available only on the STM32F723xx devices.
3. Available only on the STM32F723xx LQFP100 package.

![Image](DS_stm32f722ic_artifacts/image_000031_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

47

## 3 Functional overview

## 3.1 Arm Cortex-M7 with FPU

The Arm Cortex-M7 with FPU processor is the latest generation of Arm processors for embedded systems. It was developed to provide a low-cost platform that meets the needs of MCU implementation, with a reduced pin count and low-power consumption, while delivering outstanding computational performance and low interrupt latency.

The Cortex-M7 processor is a highly efficient high-performance featuring:

- Six-stage dual-issue pipeline
- Dynamic branch prediction
- Harvard caches (8 Kbytes of I-cache and 8 Kbytes of D-cache)
- 64-bit AXI4 interface
- 64-bit ITCM interface
- 2x32-bit DTCM interfaces

The processor supports the following memory interfaces:

- tightly-coupled memory (TCM) interface
- Harvard instruction and data caches and AXI master (AXIM) interface
- dedicated low-latency AHB-Lite peripheral (AHBP) interface

The processor supports a set of DSP instructions which allow efficient signal processing and complex algorithm execution.

It supports single precision FPU (floating point unit), speeds up software development by using metalanguage development tools, while avoiding saturation.

Figure 6 shows the general block diagram of the STM32F722xx and STM32F723xx family.

Note: Cortex-M7 with FPU core is binary compatible with the Cortex-M4 core.

## 3.2 Memory protection unit

The memory protection unit (MPU) is used to manage the CPU accesses to memory to prevent one task to accidentally corrupt the memory or resources used by any other active task. This memory area is organized into up to eight protected areas that can in turn be divided up into eight subareas. The protection area sizes are between 32 bytes and the whole 4 Gbytes of addressable memory.

The MPU is especially helpful for applications where some critical or certified code has to be protected against the misbehavior of other tasks. It is usually managed by an RTOS (real-time operating system). If a program accesses a memory location that is prohibited by the MPU, the RTOS can detect it and take action. In an RTOS environment, the kernel can dynamically update the MPU area setting, based on the process to be executed.

The MPU is optional and can be bypassed for applications that do not need it.

![Image](DS_stm32f722ic_artifacts/image_000032_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

## 3.3 Embedded flash memory

The STM32F722xx and STM32F723xx devices embed a flash memory of up to 512 Kbytes available for storing programs and data.

The flexible protections can be configured thanks to option bytes:

- Readout protection (RDP) to protect the whole memory. Three levels are available:
- Level 0: no readout protection
- Level 1: no access (read, erase, program) to the flash memory or backup SRAM can be performed while the debug feature is connected or while booting from RAM or system memory bootloader.
- Level 2: debug/chip read protection disabled
- Write protection (WRP): the protected area is protected against erasing and programming.
- Proprietary code readout protection (PCROP): flash memory user sectors (0 to 7) can be protected against D-bus read accesses by using the proprietary readout protection (PCROP). The protected area is execute-only.

## 3.4 CRC (cyclic redundancy check) calculation unit

The CRC (cyclic redundancy check) calculation unit is used to get a CRC code using a configurable generator polynomial value and size.

Among other applications, CRC-based techniques are used to verify data transmission or storage integrity. In the scope of the EN/IEC 60335-1 standard, they offer a means of verifying the flash memory integrity. The CRC calculation unit helps compute a signature of the software during runtime, to be compared with a reference signature generated at link-time and stored at a given memory location.

## 3.5 Embedded SRAM

All the devices feature:

- System SRAM up to 256 Kbytes:
- SRAM1 on AHB bus Matrix: 176 Kbytes
- SRAM2 on AHB bus Matrix: 16 Kbytes
- DTCM-RAM on TCM interface: 64 Kbytes for critical real-time data
- Instruction RAM (ITCM-RAM) 16 Kbytes:
- It is mapped on TCM interface and reserved only for CPU execution/instruction useful for critical real-time routines.

The data TCM RAM is accessible by the GP-DMAs and peripheral DMAs through the specific AHB slave of the CPU.The instruction TCM RAM is reserved only for CPU. It is accessed at CPU clock speed with 0 wait states.

- 4 Kbytes of backup SRAM

This area is accessible only from the CPU. Its content is protected against possible unwanted write accesses, and is retained in Standby or VBAT mode.

![Image](DS_stm32f722ic_artifacts/image_000033_3e4baf150dc86d89d5fc161e7028dc5123ed763a60ddb9dcd9e998aedce38b19.png)

47

## 3.6 AXI-AHB bus matrix

The STM32F722xx and STM32F723xx system architecture is based on two subsystems:

- an AXI-to-multi-AHB bridge converting AXI4 protocol to AHB-Lite protocol:
- 3x AXI-to-32-bit-AHB bridges connected to AHB bus matrix
- 1x AXI-to-64-bit-AHB bridge connected to the embedded flash memory
- a multi-AHB bus matrix
- The 32-bit multi-AHB bus matrix interconnects all the masters (CPU, DMAs, USB HS) and the slaves (flash memory, RAM, FMC, QUADSPI, AHB and APB peripherals), and ensures a seamless and efficient operation even when several high-speed peripherals work simultaneously.
1. The above figure has large wires for 64-bits bus and thin wires for 32-bits bus.

Figure 7. STM32F722xx and STM32F723xx AXI-AHB bus matrix architecture (1)

![Image](DS_stm32f722ic_artifacts/image_000034_51c3b0d77ee0df202cd5674a01141a20ff492fafeefe0d7c35490cc34c387e8a.png)

![Image](DS_stm32f722ic_artifacts/image_000035_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 3.7 DMA controller (DMA)

The devices feature two general-purpose dual-port DMAs (DMA1 and DMA2) with eight streams each. They are able to manage memory-to-memory, peripheral-to-memory and memory-to-peripheral transfers. They feature dedicated FIFOs for APB/AHB peripherals, support burst transfer and are designed to provide the maximum peripheral bandwidth (AHB/APB).

The two DMA controllers support a circular buffer management, so that no specific code is needed when the controller reaches the end of the buffer. The two DMA controllers also have a double buffering feature, which automates the use and switching of two memory buffers without requiring any special code.

Each stream is connected to dedicated hardware DMA requests, with support for software trigger on each stream. The configuration is made by software and transfer sizes between source and destination are independent.

The DMA can be used with the main peripherals:

- SPI and I2S
- I2C
- USART
- General-purpose, basic and advanced-control timers TIMx
- DAC
- SDMMC
- ADC
- SAI
- QUADSPI

## 3.8 Flexible memory controller (FMC)

The flexible memory controller (FMC) includes three memory controllers:

- NOR/PSRAM memory controller
- NAND/memory controller
- synchronous DRAM (SDRAM/mobile LPSDR SDRAM) controller

The main features of the FMC controller are the following:

- Interface with static-memory mapped devices including:
- Static random access memory (SRAM)
- NOR flash memory/oneNAND flash memory
- PSRAM (four memory banks)
- NAND flash memory with ECC hardware to check up to 8 Kbytes of data
- Interface with synchronous DRAM (SDRAM/Mobile LPSDR SDRAM) memories
- 8-, 16-, 32-bit data bus width
- Independent chip select control for each memory bank
- Independent configuration for each memory bank
- Write FIFO
- Read FIFO for SDRAM controller

![Image](DS_stm32f722ic_artifacts/image_000036_1541b7b58c317f86841d70a341b34d512ab8755653a2480889130b6ecb992f14.png)

47

- HCLK/2 maximum FMC\_CLK/FMC\_SDCLK frequency for synchronous accesses

## LCD parallel interface

The FMC can be configured to interface seamlessly with most graphic LCD controllers. It supports Intel ® 8080 and Motorola ® 6800 modes, and is flexible enough to adapt to specific LCD interfaces. This LCD parallel interface capability makes it easy to build cost-effective graphic applications using LCD modules, with embedded controllers or high performance solutions using external controllers with dedicated acceleration.

## 3.9 Quad-SPI memory interface (QUADSPI)

All the devices embed a Quad-SPI memory interface, which is a specialized communication interface targeting single, dual or quad-SPI flash memories. It can work in:

- Direct mode through registers
- External flash status register polling mode
- Memory-mapped mode

Up to 256 Mbytes of external flash are memory mapped, supporting 8-, 16-, and 32-bit access. The code execution is supported.

The opcode and the frame format are fully programmable. The communication can be either in single-data rate or dual-data rate.

## 3.10 Nested vectored interrupt controller (NVIC)

The devices embed a nested vectored interrupt controller able to manage 16 priority levels, and handle up to 110 maskable interrupt channels, plus the 16 interrupt lines of the Cortex-M7 with FPU core.

- Closely coupled NVIC gives low-latency interrupt processing
- Interrupt entry vector table address passed directly to the core
- Allows early processing of interrupts
- Processing of late arriving, higher-priority interrupts
- Support tail chaining
- Processor state automatically saved
- Interrupt entry restored on interrupt exit with no instruction overhead

This hardware block provides flexible interrupt management features with a minimum interrupt latency.

## 3.11 External interrupt/event controller (EXTI)

The external interrupt/event controller consists of 24 edge-detector lines used to generate interrupt/event requests. Each line can be independently configured to select the trigger event (rising edge, falling edge, both) and can be masked independently. A pending register maintains the status of the interrupt requests. The EXTI can detect an external line with a pulse width shorter than the Internal APB2 clock period. Up to 140 GPIOs in the STM32F722xx devices (138 GPIOs in the STM32F723xx devices) can be connected to the 16 external interrupt lines.

![Image](DS_stm32f722ic_artifacts/image_000037_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

## 3.12 Clocks and startup

On reset the 16 MHz internal HSI RC oscillator is selected as the default CPU clock. The 16 MHz internal RC oscillator is factory-trimmed to offer 1% accuracy. The application can then select as system clock either the RC oscillator or an external 4-26 MHz clock source. This clock can be monitored for failure. If a failure is detected, the system automatically switches back to the internal RC oscillator and a software interrupt is generated (if enabled). This clock source is input to a PLL thus allowing to increase the frequency up to 216 MHz. Similarly, a full interrupt management of the PLL clock entry is available when necessary (for example if an indirectly used external oscillator fails).

Several prescalers allow the configuration of the two AHB buses, the high-speed APB (APB2), and the low-speed APB (APB1) domains. The maximum frequency of the two AHB buses is 216 MHz, while the maximum frequency of the high-speed APB domains is 108 MHz. The maximum allowed frequency of the low-speed APB domain is 54 MHz.

The devices embed two dedicated PLLs (PLLI2S and PLLSAI) which allow audio class performance to be achieved. In this case, the I 2 S and SAI master clock can generate all standard sampling frequencies from 8 kHz to 192 kHz.

The STM32F723xx devices embed two PLLs inside the PHY HS controller: PLL1 and PLL2. The PLL1 allows an output of 60 MHz used as an input for PLL2 which itself allows the generation of 480 Mbps in the USB OTG High Speed mode.

The PLL1 has as input HSE clock.

## 3.13 Boot modes

At startup, the boot memory space is selected by the BOOT pin and BOOT\_ADDx option bytes, allowing any boot memory address to be programmed from 0x0000 0000 to 0x3FFF FFFF, which includes:

- all flash address space mapped on ITCM or AXIM interface
- all RAM address space: ITCM, DTCM RAMs, and SRAMs mapped on AXIM interface
- system memory bootloader

The bootloader is located in system memory. It is used to reprogram the flash memory through a serial interface.

## 3.14 Power supply schemes

- VDD = 1.7 to 3.6 V: external power supply for I/Os and the internal regulator (when enabled), provided externally through VDD pins.
- VSSA, VDDA = 1.7 to 3.6 V: external analog power supplies for ADC, DAC, reset blocks, RCs and PLL. VDDA and VSSA must be connected to VDD and VSS, respectively.
- VBAT = 1.65 to 3.6 V: power supply for RTC, external clock 32 kHz oscillator and backup registers (through power switch) when VDD is not present.

Note: The VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to Section 3.15.2: Internal reset OFF). Refer to Table 3: Voltage regulator configuration mode versus device operating mode to identify the packages supporting this option.

- The VDDSDMMC can be connected either to VDD or to an external independent power supply (1.8 to 3.6 V) for the SDMMC2 pins (clock, command, and 4-bit data).

![Image](DS_stm32f722ic_artifacts/image_000038_3e4baf150dc86d89d5fc161e7028dc5123ed763a60ddb9dcd9e998aedce38b19.png)

47

For example, when the device is powered at 1.8 V, an independent power supply 2.7 V can be connected to VDDSDMMC.When the VDDSDMMC is connected to a separated power supply, it is independent from VDD or VDDA, but it must be the last supply to be provided, and the first to disappear. The following conditions VDDSDMMC must be respected:

- During the power-on phase (VDD &lt; VDD\_MIN), VDDSDMMC must be always lower than VDD.
- During the power-down phase (VDD &lt; VDD\_MIN), VDDSDMMC must be always lower than VDD.
- The VDDSDMMC rising and falling time rate specifications must be respected.
- In the operating mode phase, VDDSDMMC can be lower or higher than VDD: All associated GPIOs powered by VDDSDMMC are operating between VDDSDMMC\_MIN and VDDSDMMC\_MAX.
- The VDDUSB can be connected either to VDD or to an external independent power supply (3.0 to 3.6 V) for USB transceivers (refer to Figure 8 and Figure 9). For example, when the device is powered at 1.8 V, an independent power supply 3.3 V can be connected to the VDDUSB. When the VDDUSB is connected to a separated power supply, it is independent from VDD or VDDA, but it must be the last supply to be provided, and the first to disappear. The following conditions VDDUSB must be respected:
- During the power-on phase (VDD &lt; VDD\_MIN), VDDUSB must be always lower than VDD.
- During the power-down phase (VDD &lt; VDD\_MIN), VDDUSB must be always lower than VDD.
- The VDDUSB rising and falling time rate specifications must be respected.
- In the operating mode phase, VDDUSB can be lower or higher than VDD: - If the USB (USB OTG\_HS/OTG\_FS) is used, the associated GPIOs powered

by VDDUSB are operating between VDDUSB\_MIN and VDDUSB\_MAX.

- The VDDUSB supplies both USB transceiver (USB OTG\_HS and USB OTG\_FS). If only one USB transceiver is used in the application, the GPIOs associated to the other USB transceiver are still supplied by VDDUSB.

- If the USB (USB OTG\_HS/OTG\_FS) is not used, the associated GPIOs powered by VDDUSB are operating between VDD\_MIN and VDD\_MAX.

![Image](DS_stm32f722ic_artifacts/image_000039_25e5a334ae1810e300554003fdaa687375b17620972012e8e92580197adae986.png)

![Image](DS_stm32f722ic_artifacts/image_000040_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 8. VDDUSB connected to VDD power supply

![Image](DS_stm32f722ic_artifacts/image_000041_ab0dc1e3f1af1bd2871abe14c78703ba7b52efc4d94eba3531113da5be4e8a09.png)

Figure 9. VDDUSB connected to external power supply

![Image](DS_stm32f722ic_artifacts/image_000042_b35a41004a0a69370a60a509ddb8fffd64ed107b2d837246d13f7004bebc05bc.png)

On the STM32F7x3xx devices, the USB OTG HS subsystem uses one or two additional power supply pins depending on the package:

- The VDD12OTGHS pin is the output of PHY HS regulator (1.2 V). An external capacitor of 2.2 µF must be connected on the VDD12OTGHS pin.
- On the LQFP100 only, a second power pin VDDPHYHS is used to supply the USB OTG PHY HS and associated GPIOs.The VDDPHYHS follows the same rules provided for the VDDUSB power pin.

47

## 3.15 Power supply supervisor

## 3.15.1 Internal reset ON

On packages embedding the PDR\_ON pin, the power supply supervisor is enabled by holding PDR\_ON high. On the other packages, the power supply supervisor is always enabled.

The device has an integrated power-on reset (POR)/power-down reset (PDR) circuitry coupled with a brownout reset (BOR) circuitry. At power-on, POR/PDR is always active, and ensures proper operation starting from 1.8 V. After the 1.8 V POR threshold level is reached, the option byte loading process starts, either to confirm or modify default BOR thresholds, or to disable BOR permanently. Three BOR thresholds are available through option bytes. The device remains in reset mode when VDD is below a specified threshold, VPOR/PDR or VBOR, without the need for an external reset circuit.

The device also features an embedded programmable voltage detector (PVD) that monitors the VDD/VDDA power supply, and compares it to the VPVD threshold. An interrupt can be generated when VDD/VDDA drops below the VPVD threshold, and/or when VDD/VDDA is higher than the VPVD threshold. The interrupt service routine can then generate a warning message and/or put the MCU into a safe state. The PVD is enabled by software.

## 3.15.2 Internal reset OFF

This feature is available only on packages featuring the PDR\_ON pin. The internal POR/PDR circuitry is disabled through the PDR\_ON pin.

An external power supply supervisor monitors VDD and NRST, and maintains the device in reset mode as long as VDD is below a specified threshold. PDR\_ON must be connected to VSS (see the figure below).

Figure 10. Power supply supervisor interconnection with internal reset OFF

![Image](DS_stm32f722ic_artifacts/image_000043_e93a76b5d24b08f821692608d411388e93875921fca57ca38c913edd7c36971e.png)

The VDD specified threshold, below which the device must be maintained under reset, is 1.7 V (see Figure 11).

A comprehensive set of power-saving mode allows design low-power applications.

![Image](DS_stm32f722ic_artifacts/image_000044_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

When the internal reset is OFF, the following integrated features are no more supported:

- The integrated POR/PDR circuitry is disabled.
- The BOR circuitry must be disabled.
- The embedded PVD is disabled.
- VBAT functionality is no more available, and VBAT pin must be connected to VDD.

All packages, except the LQFP100, disables the internal reset through the PDR\_ON signal when connected to VSS.

Figure 11. PDR\_ON control with internal reset OFF

![Image](DS_stm32f722ic_artifacts/image_000045_2355f2d22a40dc49705d4ba0192c22afa9c1f37b5f67967e43f70772ab168bcb.png)

## 3.16 Voltage regulator

The regulator has four operating modes:

- Regulator ON
- main regulator mode (MR)
- low-power regulator (LPR)
- power-down
- Regulator OFF

## 3.16.1 Regulator ON

On packages embedding the BYPASS\_REG pin, the regulator is enabled by holding BYPASS\_REG low. On all other packages, the regulator is always enabled.

![Image](DS_stm32f722ic_artifacts/image_000046_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

47

There are three power modes configured by software when the regulator is ON:

- MR mode used in Run/Sleep modes, or in Stop modes:
- In Run/Sleep modes

The MR mode is used either in the normal mode (default mode) or the over-drive mode (enabled by software). A different voltage scaling is provided to reach the best compromise between maximum frequency and dynamic power consumption. The over-drive mode allows operating at a higher frequency than the normal mode for a given voltage scaling.

- In Stop modes

The MR can be configured in two ways during stop mode:

- MR operates in normal mode (default mode of MR in Stop mode).
- MR operates in under-drive mode (reduced leakage mode).
- LPR is used in Stop mode:

The LP regulator mode is configured by software when entering Stop mode.

Like the MR mode, the LPR can be configured in two ways during stop mode:

- LPR operates in normal mode (default mode when LPR is ON).
- LPR operates in under-drive mode (reduced leakage mode).
- Power-down is used in Standby mode.

The power-down mode is activated only when entering in Standby mode. The regulator output is in high impedance, and the kernel circuitry is powered down, inducing zero consumption. The contents of the registers and SRAM are lost.

Refer to Table 3 for a summary of voltage regulator modes versus device operating modes.

VCAP\_1 and VCAP\_2 pins must be connected to 2 × 2.2 µF, ESR &lt; 2 Ω (or 1 × 4.7 µF, ESR between 0.1 Ω and 0.2 Ω if only the VCAP\_1 pin is provided (on LQFP64 package)).

All the packages have the regulator ON feature.

Table 3. Voltage regulator configuration mode versus device operating mode (1)

| Voltage regulator configuration   | Run mode   | Sleep mode   | Stop mode   | Standby mode   |
|-----------------------------------|------------|--------------|-------------|----------------|
| Normal mode                       | MR         | MR           | MR or LPR   | -              |
| Over-drive mode (2)               | MR         | MR           | -           | -              |
| Under-drive mode                  | -          | -            | MR or LPR   | -              |
| Power-down mode                   | -          | -            | -           | Yes            |

1. '-' means that the corresponding configuration is not available.

2. The over-drive mode is not available when VDD = 1.7 to 2.1 V.

## 3.16.2 Regulator OFF

This feature is available only on packages featuring the BYPASS\_REG pin. The regulator is disabled by holding BYPASS\_REG high. The regulator OFF mode supplies externally a V12 voltage source through VCAP\_1 and VCAP\_2 pins.

Since the internal voltage scaling is not managed internally, the external voltage value must be aligned with the targeted maximum frequency.The two 2.2 µF ceramic capacitors must be replaced by two 100 nF decoupling capacitors.

![Image](DS_stm32f722ic_artifacts/image_000047_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

When the regulator is OFF, there is no more internal monitoring on V12. An external power supply supervisor can be used to monitor the V12 of the logic power domain. The PA0 pin can be used for this purpose, and act as power-on reset on V12 power domain.

In regulator OFF mode, the following features are no more supported:

- PA0 cannot be used as a GPIO pin since it is used to reset a part of the V12 logic power domain which is not reset by the NRST pin.
- As long as PA0 is kept low, the debug mode cannot be used under power-on reset. As a consequence, PA0 and NRST pins must be managed separately if the debug connection under reset or pre-reset is required.
- The over-drive and under-drive modes are not available.
- The Standby mode is not available.

Figure 12. Regulator OFF

![Image](DS_stm32f722ic_artifacts/image_000048_2424a71c8f2a44ed7ad89866ac16649eaf939743f5cb525b9833e93368119f55.png)

The following conditions must be respected:

- VDD must always be higher than VCAP\_1 and VCAP\_2 to avoid current injection between power domains.
- If the time for VCAP\_1 and VCAP\_2 to reach V12 minimum value is faster than the time for VDD to reach 1.7 V, then PA0 must be kept low to cover both conditions: until VCAP\_1 and VCAP\_2 reach V12 minimum value and until VDD reaches 1.7 V (see Figure 13).
- Otherwise, if the time for VCAP\_1 and VCAP\_2 to reach V12 minimum value is slower than the time for VDD to reach 1.7 V, then PA0 can be asserted low externally (see Figure 14).
- If VCAP\_1 and VCAP\_2 go below V12 minimum value, and VDD is higher than 1.7 V, then a reset must be asserted on PA0 pin.

Note: The minimum value of V12 depends on the maximum frequency targeted in the application. On the LQFP64 pin package, the VCAP\_2 is not available.

![Image](DS_stm32f722ic_artifacts/image_000049_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

47

Figure 13. Startup in regulator OFF: slow VDD slope - power-down reset risen after VCAP\_1/VCAP\_2 stabilization

![Image](DS_stm32f722ic_artifacts/image_000050_d250f94f79f308c7909c0d609a0f32242754371b1773a284291c6f6923a775e1.png)

1. This figure is valid whatever the internal reset mode (ON or OFF).
1. This figure is valid whatever the internal reset mode (ON or OFF).

Figure 14. Startup in regulator OFF mode: fast VDD slope - power-down reset risen before VCAP\_1/VCAP\_2 stabilization

![Image](DS_stm32f722ic_artifacts/image_000051_8a57cd81e727270b502ff1eb36c9ae9739888fdb6dec34562f39fbec8ea42047.png)

![Image](DS_stm32f722ic_artifacts/image_000052_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 3.16.3 Regulator ON/OFF and internal reset ON/OFF availability

Table 4. Regulator ON/OFF and internal reset ON/OFF availability

| Package                     | Regulator ON              | Regulator OFF             | Internal reset ON     | Internal reset OFF    |
|-----------------------------|---------------------------|---------------------------|-----------------------|-----------------------|
| LQFP64, LQFP100             | Yes                       | No                        | Yes                   | No                    |
| LQFP144                     | Yes                       | No                        | Yes PDR_ON set to VDD | Yes PDR_ON set to VSS |
| LQFP176, UFBGA144, UFBGA176 | Yes BYPASS_REG set to VSS | Yes BYPASS_REG set to VDD | Yes PDR_ON set to VDD | Yes PDR_ON set to VSS |

## 3.17 Real-time clock (RTC), backup SRAM and backup registers

The RTC is an independent BCD timer/counter. It supports the following features:

- Calendar with subsecond, seconds, minutes, hours (12 or 24 format), week day, date, month, year, in BCD (binary-coded decimal) format
- Automatic correction for 28, 29 (leap year), 30, and 31 days of the month
- Two programmable alarms
- On-the-fly correction from 1 to 32767 RTC clock pulses. This can be used to synchronize it with a master clock.
- Reference clock detection: a more precise second source clock (50 or 60 Hz) can be used to enhance the calendar precision.
- Digital calibration circuit with 0.95 ppm resolution, to compensate for quartz crystal inaccuracy.
- Three anti-tamper detection pins with programmable filter
- Timestamp feature which can be used to save the calendar content. This function can be triggered by an event on the timestamp pin, or by a tamper event, or by a switch to VBAT mode.
- 17-bit auto-reload wakeup timer (WUT) for periodic events with programmable resolution and period

The RTC and the 32 backup registers are supplied through a switch that takes power either from the VDD supply when present or from the VBAT pin.

The backup registers are 32-bit registers used to store 128 bytes of user application data when VDD power is not present. They are not reset by a system or power reset, or when the device wakes up from Standby mode.

The RTC clock sources can be:

- a 32.768 kHz external crystal (LSE)
- an external resonator or oscillator (LSE)
- the internal low-power RC oscillator (LSI, with typical frequency of 32 kHz)
- the high-speed external clock (HSE) divided by 32

The RTC is functional in VBAT mode and in all low-power modes when it is clocked by the LSE. When clocked by the LSI, the RTC is not functional in VBAT mode, but is functional in all low-power modes.

![Image](DS_stm32f722ic_artifacts/image_000053_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

47

All the RTC events (alarm, wakeup timer, timestamp, or tamper) can generate an interrupt, and wake up the device from the low-power modes.

## 3.18 Low-power modes

The devices support three low-power modes to achieve the best compromise between low-power consumption, short startup time, and available wakeup sources:

## · Sleep mode

In Sleep mode, only the CPU is stopped. All peripherals continue to operate, and can wake up the CPU when an interrupt/event occurs.

## · Stop mode

The Stop mode achieves the lowest power consumption while retaining the contents of SRAM and registers. All clocks in the 1.2 V domain are stopped, the PLL, the HSI RC and the HSE crystal oscillators are disabled.

The voltage regulator can be put either in main regulator mode (MR) or in low-power mode (LPR). Both modes can be configured as follows (see Table 5: Voltage regulator modes in Stop mode):

- normal mode (default mode when MR or LPR is enabled)
- under-drive mode

The device can be woken up from the Stop mode by any of the EXTI lines (the EXTI line source can be one of the 16 external lines, the PVD output, the RTC alarm, wakeup, tamper, time stamp events, the USB OTG FS/HS wake up, and the LPTIM1 asynchronous interrupt).

Table 5. Voltage regulator modes in Stop mode

| Voltage regulator configuration   | Main regulator (MR)    | Low-power regulator (LPR)   |
|-----------------------------------|------------------------|-----------------------------|
| Normal mode                       | MR ON                  | LPR ON                      |
| Under-drive mode                  | MR in under-drive mode | LPR in under-drive mode     |

## · Standby mode

The Standby mode is used to achieve the lowest power consumption. The internal

voltage regulator is switched off, so that the entire 1.2 V domain is powered off. The PLL, the HSI RC, and the HSE crystal oscillators are also switched off. After entering Standby mode, the SRAM and register contents are lost except for

registers in the backup domain, and the backup SRAM when selected.

The device exits Standby mode when an external reset (NRST pin), an IWDG reset, a rising or falling edge on one of the six WKUP pins (PA0, PA2, PC1, PC13, PI8, PI11), or an RTC alarm, wakeup, tamper, time stamp event occurs.

The Standby mode is not supported when the embedded voltage regulator is bypassed, and the 1.2 V domain is controlled by an external power.

![Image](DS_stm32f722ic_artifacts/image_000054_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 3.19 VBAT operation

The VBAT pin is used to power the device VBAT domain from an external battery, an external super-capacitor, or from VDD when no external battery and an external super-capacitor are present.

The VBAT operation is activated when VDD is not present.

The VBAT pin supplies the RTC, the backup registers, and the backup SRAM.

Note: When the microcontroller is supplied from VBAT, external interrupts and RTC alarm/events do not exit it from VBAT operation.

When the PDR\_ON pin is connected to VSS (internal reset OFF), the VBAT functionality is no more available, and the VBAT pin must be connected to VDD.

## 3.20 Timers and watchdogs

The devices include two advanced-control timers, eight general-purpose timers, two basic timers, and two watchdog timers.

All timer counters can be frozen in debug mode.

Table 6 compares the features of the advanced-control, general-purpose and basic timers.

Table 6. Timer feature comparison

| Timer type        | Timer      | Counter resolution   | Counter type      | Prescaler factor                | DMA request generation   |   Capture/ compare channels | Complem entary output   |   Max interface clock (MHz) |   Max timer clock (MHz) (1) |
|-------------------|------------|----------------------|-------------------|---------------------------------|--------------------------|-----------------------------|-------------------------|-----------------------------|-----------------------------|
| Advanced -control | TIM1, TIM8 | 16-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | Yes                     |                         108 |                         216 |

![Image](DS_stm32f722ic_artifacts/image_000055_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

47

Table 6. Timer feature comparison (continued)

| Timer type      | Timer        | Counter resolution   | Counter type      | Prescaler factor                | DMA request generation   |   Capture/ compare channels | Complem entary output   |   Max interface clock (MHz) | Max timer clock (MHz) (1)   |
|-----------------|--------------|----------------------|-------------------|---------------------------------|--------------------------|-----------------------------|-------------------------|-----------------------------|-----------------------------|
| General purpose | TIM2, TIM5   | 32-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | No                      |                          54 | 108/216                     |
| General purpose | TIM3, TIM4   | 16-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | No                      |                          54 | 108/216                     |
| General purpose | TIM9         | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           2 | No                      |                         108 | 216                         |
| General purpose | TIM10, TIM11 | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           1 | No                      |                         108 | 216                         |
| General purpose | TIM12        | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           2 | No                      |                          54 | 108/216                     |
| General purpose | TIM13, TIM14 | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           1 | No                      |                          54 | 108/216                     |
| Basic           | TIM6, TIM7   | 16-bit               | Up                | Any integer between 1 and 65536 | Yes                      |                           0 | No                      |                          54 | 108/216                     |

1. The maximum timer clock is either 108 or 216 MHz, depending on TIMPRE bit configuration in the RCC\_DCKCFGR register.

## 3.20.1 Advanced-control timers (TIM1, TIM8)

The advanced-control timers (TIM1, TIM8) can be seen as three-phase PWM generators multiplexed on six channels. They have complementary PWM outputs with programmable inserted dead times. They can also be considered as complete general-purpose timers. Their four independent channels can be used for:

- input capture
- output compare
- PWM generation (edge- or center-aligned modes)
- one-pulse mode output

If configured as standard 16-bit timers, they have the same features as the general-purpose TIMx timers. If configured as 16-bit PWM generators, they have full modulation capability (0-100%).

![Image](DS_stm32f722ic_artifacts/image_000056_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

The advanced-control timer can work together with the TIMx timers via the timer Link feature for synchronization or event chaining.

The TIM1 and TIM8 support independent DMA request generation.

## 3.20.2 General-purpose timers (TIMx)

There are ten synchronizable general-purpose timers embedded in the STM32F722xx and STM32F723xx devices (see Table 6 for differences).

- TIM2, TIM3, TIM4, TIM5

The STM32F722xx and STM32F723xx include four full-featured general-purpose timers: TIM2, TIM5, TIM3, and TIM4.The TIM2 and TIM5 timers are based on a 32-bit auto-reload up/downcounter and a 16-bit prescaler. The TIM3 and TIM4 timers are based on a 16-bit auto-reload up/downcounter and a 16-bit prescaler. They all feature 4 independent channels for input capture/output compare, PWM or one-pulse mode output. This gives up to 16 input capture/output compare/PWM on the largest packages.

The TIM2, TIM3, TIM4, TIM5 general-purpose timers can work together, or with the other general-purpose timers and the advanced-control timers TIM1 and TIM8 via the timer link feature for synchronization or event chaining.

Any of these general-purpose timers can be used to generate PWM outputs.

TIM2, TIM3, TIM4, TIM5 all have independent DMA request generation. They are capable of handling quadrature (incremental) encoder signals and the digital outputs from 1 to 4 hall-effect sensors.

- TIM9, TIM10, TIM11, TIM12, TIM13, and TIM14

These timers are based on a 16-bit auto-reload upcounter and a 16-bit prescaler. TIM10, TIM11, TIM13, and TIM14 feature one independent channel, whereas TIM9 and TIM12 have two independent channels for input capture/output compare, PWM or one-pulse mode output. They can be synchronized with the TIM2, TIM3, TIM4, TIM5 full-featured general-purpose timers. They can also be used as simple time bases.

## 3.20.3 Basic timers TIM6 and TIM7

These timers are mainly used for the DAC trigger and waveform generation. They can also be used as a generic 16-bit time base.

The TIM6 and TIM7 support independent DMA request generation.

## 3.20.4 Low-power timer (LPTIM1)

The low-power timer has an independent clock and is running also in Stop mode if it is clocked by LSE, LSI or an external clock. It is able to wakeup the devices from Stop mode.

This low-power timer supports the following features:

- 16-bit up counter with 16-bit autoreload register
- 16-bit compare register
- Configurable output: pulse, PWM
- Continuous/one-shot mode
- Selectable software/hardware input trigger
- Selectable clock source:

![Image](DS_stm32f722ic_artifacts/image_000057_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

47

- Internal clock source: LSE, LSI, HSI, or APB clock
- External clock source over LPTIM input (working even with no internal clock source running, used by the pulse-counter application)
- Programmable digital glitch filter
- Encoder mode

## 3.20.5 Independent watchdog

The independent watchdog is based on a 12-bit downcounter and 8-bit prescaler. It is clocked from an independent 32 kHz internal RC and as it operates independently from the main clock, it can operate in Stop and Standby modes. It can be used either as a watchdog to reset the device when a problem occurs, or as a free-running timer for application timeout management. It is hardware- or software-configurable through the option bytes.

## 3.20.6 Window watchdog

The window watchdog is based on a 7-bit downcounter that can be set as free-running. It can be used as a watchdog to reset the device when a problem occurs. It is clocked from the main clock. It has an early warning interrupt capability and the counter can be frozen in debug mode.

## 3.20.7 SysTick timer

This timer is dedicated to real-time operating systems, but could also be used as a standard downcounter. It features:

- A 24-bit downcounter
- Auto-reload capability
- Maskable system interrupt generation when the counter reaches 0
- Programmable clock source

## 3.21 Inter-integrated circuit interface (I2C)

The devices embed three I2Cs. Refer to Table 7: I2C implementation for the features implementation.

The I 2 C bus interface handles communications between the microcontroller and the serial I 2 C bus. It controls all I 2 C bus-specific sequencing, protocol, arbitration and timing.

The I2C peripheral supports:

- I 2 C-bus specification and user manual rev. 5 compatibility:
- Controller and target modes, multicontroller capability
- Standard-mode (Sm), with a bitrate up to 100 kbit/s
- Fast-mode (Fm), with a bitrate up to 400 kbit/s
- Fast-mode Plus (Fm+), with a bitrate up to 1 Mbit/s and 20 mA output drive I/Os
- 7-bit and 10-bit addressing mode, multiple 7-bit slave addresses
- Programmable setup and hold times
- Optional clock stretching

![Image](DS_stm32f722ic_artifacts/image_000058_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

- System management bus (SMBus) specification rev 2.0 compatibility:
- Hardware PEC (packet error checking) generation and verification with ACK control
- Address resolution protocol (ARP) support
- SMBus alert
- Power system management protocol (PMBus TM ) specification rev 1.1 compatibility
- Independent clock: a choice of independent clock sources allowing the I 2 C communication speed to be independent from the PCLK reprogramming.
- Programmable analog and digital noise filters
- 1-byte buffer with DMA capability

Table 7. I2C implementation

| I2C features (1)                                             | I2C1   | I2C2   | I2C3   |
|--------------------------------------------------------------|--------|--------|--------|
| Standard-mode (up to 100 kbit/s)                             | X      | X      | X      |
| Fast-mode (up to 400 kbit/s)                                 | X      | X      | X      |
| Fast-mode Plus with 20 mA output drive I/Os (up to 1 Mbit/s) | X      | X      | X      |
| Programmable analog and digital noise filters                | X      | X      | X      |
| SMBus/PMBus hardware support                                 | X      | X      | X      |
| Independent clock                                            | X      | X      | X      |

1. X: supported.

## 3.22 Universal synchronous/asynchronous receiver transmitters (USART)

The devices embed USARTs. Refer to Table 8: USART implementation for the features implementation.

The universal synchronous asynchronous receiver transmitter (USART) offers a flexible means of full-duplex data exchange with external equipment requiring an industry standard NRZ asynchronous serial data format.

## The USART peripheral supports:

- Full-duplex asynchronous communications
- Configurable oversampling method by 16 or 8 to give flexibility between speed and clock tolerance
- Dual clock domain allowing convenient baud rate programming independent from the PCLK reprogramming
- A common programmable transmit and receive baud rate of up to 27 Mbit/s when USART clock source is system clock frequency (max is 216 MHz) and oversampling by eight is used.
- Auto baud rate detection
- Programmable data word length (7 or 8 or 9 bits) word length
- Programmable data order with MSB-first or LSB-first shifting
- Programmable parity (odd, even, no parity)

![Image](DS_stm32f722ic_artifacts/image_000059_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

47

- Configurable stop bits (1, 1.5, or 2 stop bits)
- Synchronous mode and clock output for synchronous communications
- Single-wire half-duplex communications
- Separate signal polarity control for transmission and reception
- Swappable Tx/Rx pin configuration
- Hardware flow control for modem and RS-485 transceiver
- Multiprocessor communications
- LIN master synchronous break send capability and LIN slave break detection capability
- IrDA SIR encoder decoder supporting 3/16 bit duration for normal mode
- Smartcard mode (T = 0 and T = 1 asynchronous protocols for Smartcards as defined in the ISO/IEC 7816-3 standard)
- Support for Modbus communication

Table 8 summarizes the implementation of all U(S)ARTs instances

Table 8. USART implementation

| Features (1) - Data length            | USART1/2/3/6 - 7, 8 and 9 bits   | UART4/5/7/8 - 7, 8 and 9 bits   |
|---------------------------------------|----------------------------------|---------------------------------|
| Hardware flow control for modem       | X                                | X                               |
| Continuous communication using DMA    | X                                | X                               |
| Multiprocessor communication          | X                                | X                               |
| Synchronous mode                      | X                                | -                               |
| Smartcard mode                        | X                                | -                               |
| Single-wire half-duplex communication | X                                | X                               |
| IrDA SIR ENDEC block                  | X                                | X                               |
| LIN mode                              | X                                | X                               |
| Dual clock domain                     | X                                | X                               |
| Receiver timeout interrupt            | X                                | X                               |
| Modbus communication                  | X                                | X                               |
| Auto baud rate detection              | X                                | X                               |
| Driver enable                         | X                                | X                               |

1. X: supported.

## 3.23 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I 2 S)

The devices feature up to five SPIs in slave and master modes in full-duplex and simplex communication modes. SPI1, SPI4, and SPI5 can communicate at up to 50 Mbit/s, SPI2 and SPI3 can communicate at up to 25 Mbit/s. The 3-bit prescaler gives 8 master mode frequencies and the frame is configurable from 4 to 16 bits. The SPI interfaces support the NSS pulse mode, TI mode and Hardware CRC calculation. All the SPIs can be served by the DMA controller.

![Image](DS_stm32f722ic_artifacts/image_000060_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

Three standard I 2 S interfaces (multiplexed with SPI1, SPI2 and SPI3) are available. They can be operated in master or slave mode, in simplex communication modes, and can be configured to operate with a 16-/32-bit resolution as an input or output channel. Audio sampling frequencies from 8 kHz up to 192 kHz are supported. When either or both of the I 2 S interfaces is/are configured in master mode, the master clock can be output to the external DAC/CODEC at 256 times the sampling frequency.

All I2Sx can be served by the DMA controller.

## 3.24 Serial audio interface (SAI)

The devices embed two serial audio interfaces.

The serial audio interface is based on two independent audio subblocks which can operate as transmitter or receiver with their FIFO. Many audio protocols are supported by each block: I 2 S standards, LSB or MSB-justified, PCM/DSP, TDM, AC'97 and SPDIF output, supporting audio sampling frequencies from 8 kHz up to 192 kHz. Both subblocks can be configured in master or in slave mode.

In master mode, the master clock can be output to the external DAC/CODEC at 256 times of the sampling frequency.

The two subblocks can be configured in synchronous mode when full-duplex mode is required.

SAI1 and SAI2 can be served by the DMA controller.

## 3.25 Audio PLL (PLLI2S)

The devices feature an additional dedicated PLL for audio I 2 S and SAI applications. It allows the achievement of an error-free I 2 S sampling clock accuracy without compromising on the CPU performance, while using USB peripherals.

The PLLI2S configuration can be modified to manage an I 2 S/SAI sample rate change without disabling the main PLL (PLL) used for CPU and USB interfaces.

The audio PLL can be programmed with very low error to obtain sampling rates ranging from 8 kHz to 192 lHz.

In addition to the audio PLL, a master clock input pin can be used to synchronize the I 2 S/SAI flow with an external PLL (or codec output).

## 3.26 Audio PLL (PLLSAI)

An additional PLL dedicated to audio is used for the SAI1 peripheral in case the PLLI2S is programmed to achieve another audio sampling frequency (49.152 MHz or 11.2896 MHz) and the audio application requires both sampling frequencies simultaneously.

## 3.27 SD/SDIO/MMC card host interface (SDMMC)

SDMMC host interfaces are available, that support MultiMediaCard System Specification Version 4.2 in three different databus modes: 1-bit (default), 4-bit and 8-bit.

![Image](DS_stm32f722ic_artifacts/image_000061_cfa1abb40427deab75be6983dabd9bbcda9a33df17c321c29a3c321ce5e73b65.png)

47

The interface allows data transfer at up to 50 MHz, and is compliant with the SD Memory Card Specification Version 2.0.

The SDMMC Card Specification Version 2.0 is also supported with two different databus modes: 1-bit (default) and 4-bit.

The current version supports only one SD/SDMMC/MMC4.2 card at any one time and a stack of MMC4.1 or previous.

The SDMMC can be served by the DMA controller

## 3.28 Controller area network (bxCAN)

The CAN is compliant with the 2.0A and B (active) specifications with a bit rate up to 1 Mbit/s. It can receive and transmit standard frames with 11-bit identifiers as well as extended frames with 29-bit identifiers. The CAN has three transmit mailboxes, two receive FIFOs with three stages and 28 shared scalable filter banks (all of them can be used even if one CAN is used). 256 bytes of SRAM are allocated to the CAN.

## 3.29 Universal serial bus on-the-go full-speed (OTG\_FS)

The devices embed an USB OTG full-speed device/host/OTG peripheral with integrated transceivers. The USB OTG FS peripheral is compliant with the USB 2.0 specification and with the OTG 2.0 specification. It has software-configurable endpoint setting and supports suspend/resume. The USB OTG controller requires a dedicated 48 MHz clock that is generated by a PLL connected to the HSE oscillator.

The major features are:

- Combined Rx and Tx FIFO size of 1.28 Kbytes with dynamic FIFO sizing
- Supports the session request protocol (SRP) and host negotiation protocol (HNP)
- 1 bidirectional control endpoint + 5 IN endpoints + 5 OUT endpoints
- 12 host channels with periodic OUT support
- Software configurable to OTG1.3 and OTG2.0 modes of operation
- USB 2.0 LPM (Link Power Management) support
- Internal FS OTG PHY support
- HNP/SNP/IP inside (no need for any external resistor)
- BCD support

For the OTG/Host modes, a power switch is needed in case bus-powered devices are connected

## 3.30 Universal serial bus on-the-go high-speed (OTG\_HS)

The devices embed an USB OTG high-speed (up to 480 Mbit/s) device/host/OTG peripheral. The USB OTG HS supports both full-speed and high-speed operations. It integrates the transceivers for full-speed operation (12 Mbit/s).

The STM32F722xx devices feature a UTMI low-pin interface (ULPI) for high-speed operation (480 Mbit/s). When using the USB OTG HS in HS mode, an external PHY device connected to the ULPI is required.

![Image](DS_stm32f722ic_artifacts/image_000062_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

The STM32F723xx devices feature an integrated PHY HS.

The USB OTG HS peripheral is compliant with the USB 2.0 specification and with the OTG 2.0 specification. It has a software-configurable endpoint setting and supports suspend/resume. The USB OTG controller requires a dedicated 48 MHz clock that is generated by a PLL connected to the HSE oscillator.

The major features are:

- Combined Rx and Tx FIFO size of 4 Kbytes with dynamic FIFO sizing
- Supports the session request protocol (SRP) and host negotiation protocol (HNP)
- 8 bidirectional endpoints
- 16 host channels with periodic OUT support
- Software configurable to OTG1.3 and OTG2.0 modes of operation
- USB 2.0 LPM (Link Power Management) support
- For STM32F722xx devices: External HS or HS OTG operation supporting ULPI in SDR mode. The OTG PHY is connected to the microcontroller ULPI port through 12 signals. It can be clocked using the 60 MHz output.
- For STM32F723xx devices: Internal HS OTG PHY support
- Internal USB DMA
- HNP/SNP/IP inside (no need for any external resistor)
- For OTG/Host modes, a power switch is needed in case bus-powered devices are connected

## Universal serial-bus controller on-the-go high-speed PHY controller (USBPHYC) only on STM32F723xx devices.

The USB HS PHY controller:

- Sets the PHYPLL1/2 values for the PHY HS.
- Sets the other controls on the PHY HS.
- Controls and monitors the USB PHY LDO.

## 3.31 True random number generator (RNG)

All the devices embed an RNG that delivers 32-bit random numbers generated by an integrated analog circuit.

The RNG is a true random number generator that provides full entropy outputs to the application as 32-bit samples. It is composed of a live entropy source (analog) and an internal conditioning component.

## 3.32 General-purpose input/outputs (GPIOs)

Each of the GPIO pins can be configured by software as output (push-pull or open-drain, with or without pull-up or pull-down), as input (floating, with or without pull-up or pull-down) or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog alternate functions. All GPIOs are high-current-capable and have speed selection to better manage internal noise, power consumption and electromagnetic emission.

![Image](DS_stm32f722ic_artifacts/image_000063_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

47

The I/O configuration can be locked if needed by following a specific sequence in order to avoid spurious writing to the I/Os registers.

A fast I/O handling allows a maximum I/O toggling up to 108 MHz.

## 3.33 Analog-to-digital converters (ADCs)

Three 12-bit analog-to-digital converters are embedded and each ADC shares up to 16 external channels, performing conversions in the single-shot or scan mode. In the scan mode, an automatic conversion is performed on a selected group of analog inputs.

Additional logic functions embedded in the ADC interface allow:

- Simultaneous sample and hold
- Interleaved sample and hold

The ADC can be served by the DMA controller. An analog watchdog feature allows very precise monitoring of the converted voltage of one, some or all selected channels. An interrupt is generated when the converted voltage is outside the programmed thresholds.

To synchronize A/D conversion and timers, the ADCs can be triggered by any of TIM1, TIM2, TIM3, TIM4, TIM5, or TIM8 timer.

## 3.34 Temperature sensor

The temperature sensor has to generate a voltage that varies linearly with the temperature. The conversion range is between 1.7 V and 3.6 V. The temperature sensor is internally connected to the same input channel as VBAT, ADC1\_IN18, which is used to convert the sensor output voltage into a digital value. When the temperature sensor and VBAT conversion are enabled at the same time, only VBAT conversion is performed.

As the offset of the temperature sensor varies from chip to chip due to process variation, the internal temperature sensor is mainly suitable for applications that detect temperature changes instead of absolute temperatures. If an accurate temperature reading is needed, then an external temperature sensor part must be used.

## 3.35 Digital-to-analog converter (DAC)

The two 12-bit buffered DAC channels can be used to convert two digital signals into two analog voltage signal outputs.

![Image](DS_stm32f722ic_artifacts/image_000064_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

This dual digital Interface supports the following features:

- Two DAC converters: one for each output channel
- 8-bit or 12-bit monotonic output
- Left or right data alignment in 12-bit mode
- Synchronized update capability
- Noise-wave generation
- Triangular-wave generation
- Dual DAC channel independent or simultaneous conversions
- DMA capability for each channel
- External triggers for conversion
- Input voltage reference VREF+

Eight DAC trigger inputs are used in the device. The DAC channels are triggered through the timer update outputs that are also connected to different DMA streams.

## 3.36 Serial-wire JTAG debug port (SWJ-DP)

The Arm SWJ-DP interface is embedded, and is a combined JTAG and serial-wire debug port that enables either a serial-wire debug, or a JTAG probe to be connected to the target.

The debug is performed using two pins only instead of five required by the JTAG (JTAG pins can be reused as GPIO with alternate function): JTAG TMS and TCK pins are shared with SWDIO and SWCLK, respectively, and a specific sequence on the TMS pin is used to switch between JTAG-DP and SW-DP.

## 3.37 Embedded Trace Macrocell™

The Arm Embedded Trace Macrocell provides a greater visibility of the instruction and data flow inside the CPU core by streaming compressed data at a very high rate from the STM32F722xx and STM32F723xx devices through a small number of ETM pins to an external hardware trace port analyser (TPA). The TPA is connected to a host computer using the USB or any other high-speed channel. The real-time instruction and data flow activity can be recorded and then formatted for display on the host computer that runs the debugger software. The TPA hardware is commercially available from common development tool vendors.

The Embedded Trace Macrocell operates with third party debugger software tools.

![Image](DS_stm32f722ic_artifacts/image_000065_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

47

## 4 Pinouts and pin description

Figure 15. STM32F722xx LQFP64 pinout

![Image](DS_stm32f722ic_artifacts/image_000066_61a04f0dc42e46dd323ad8e9d8133457c6530a7f66429471081c87bfa0940028.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000067_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000068_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 16. STM32F723xx VQFPN68 pinout

![Image](DS_stm32f722ic_artifacts/image_000069_62dd57c0a62a65bf4d6e5ca94a9c6785913dfc8af2bcd526e4602c6388b28c94.png)

1. The above figure shows the package top view.

98

Figure 17. STM32F722xx LQFP100 pinout

![Image](DS_stm32f722ic_artifacts/image_000070_1eedddf189754c6dc53342eebd7a536dcf06408c3feda3fee7d8501458570a9b.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000071_e3fd342653f8af5846167f34bc105e64e1c017ce8e2dc1ea41f9542b8c2674f1.png)

![Image](DS_stm32f722ic_artifacts/image_000072_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 18. STM32F723xx LQFP100 pinout (with OTG PHY HS)

![Image](DS_stm32f722ic_artifacts/image_000073_a31f94d55601891e7922deadf8c5a233c2b4dc4e7ead2875597a01cca661237e.png)

1. The above figure shows the package top view.

98

Figure 19. STM32F723xx WLCSP100 ballout (with OTG PHY HS)

![Image](DS_stm32f722ic_artifacts/image_000074_b45f2880aef6cd10e388f74423772cb8c430e17e3dc006b18947bc66220b9657.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000075_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 20. STM32F722xx LQFP144 pinout

![Image](DS_stm32f722ic_artifacts/image_000076_a931e1a5a7970d21541d50df99f5bde531ef4b8825fa15be8c3c949bbcef86fa.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000077_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

98

Figure 21. STM32F723xx LQFP144 pinout (with OTG PHY HS)

![Image](DS_stm32f722ic_artifacts/image_000078_1136145ac9551349b78ba135230a890b58283cebd013f244300301556365f03f.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000079_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

| 1                 | 2    | 3   | 4   | 5           | 6    | 7      | 8    | 9      | 10          | 11           | 12   |
|-------------------|------|-----|-----|-------------|------|--------|------|--------|-------------|--------------|------|
| PC13 A            | PE3  | PE2 | PE1 | PE0         | PB4  | PB3    | PD6  | PD7    | PA15        | PA14         | PA13 |
| B PC14- OSC32_IN  | PE4  | PE5 | PE6 | PB9         | PB5  | PG15   | PG12 | PD5    | PC11        | PC10         | PA12 |
| C PC15- OSC32_OUT | VBAT | PF0 | PF1 | PB8         | PB6  | PG14   | PG11 | PD4    | PC12        | VDDUSB       | PA11 |
| D PH0 - OSC_IN    | VSS  | VDD | PF2 | BOOT0       | PB7  | PG13   | PG10 | PD3    | PD1         | PA10         | PA9  |
| E PH1 - OSC_OUT   | PF3  | PF4 | PF5 | PDR_ON      | VSS  | VSS    | PG9  | PD2    | PD0         | PC9          | PA8  |
| F NRST            | PF7  | PF6 | VDD | VDD         | VDD  | VDD    | VDD  | VDD    | VDD         | PC8          | PC7  |
| G PF10            | PF9  | PF8 | VSS | VDD         | VDD  | VDD    | VSS  | VCAP_2 | VSS         | PG8          | PC6  |
| H PC0             | PC1  | PC2 | PC3 | BYPASS_ REG | VSS  | VCAP_1 | PE11 | PD11   | VDD12OTG HS | OTG_HS _REXT | PG5  |
| J VSSA            | PA0  | PA4 | PC4 | PB2         | PG1  | PE10   | PE12 | PD10   | PG4         | PG3          | PG2  |
| K VREF-           | PA1  | PA5 | PC5 | PF13        | PG0  | PE9    | PE13 | PD9    | PD13        | PD14         | PD15 |
| L VREF+           | PA2  | PA6 | PB0 | PF12        | PF15 | PE8    | PE14 | PD8    | PD12        | PB14         | PB15 |
| M VDDA            | PA3  | PA7 | PB1 | PF11        | PF14 | PE7    | PE15 | PB10   | PB11        | PB12         | PB13 |

Figure 22. STM32F723xx UFBGA144 ballout (with OTG PHY HS)

![Image](DS_stm32f722ic_artifacts/image_000080_c79df371f772bf3bdbc759a67179c75d5e0dc764e1d470c75725cf4f8cb777f9.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000081_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

98

Figure 23. STM32F722xx LQFP176 pinout

![Image](DS_stm32f722ic_artifacts/image_000082_621d6b09580e2fe80880fd33b82d54acc595b5c7e41419b3a1b5ad13dc3bad71.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000083_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 24. STM32F723xx LQFP176 pinout (with OTG PHY HS)

![Image](DS_stm32f722ic_artifacts/image_000084_21d028363223e061058753dbc01415759029d0d861b9aa4c59dc42a0b2fb1c4e.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000085_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

98

Figure 25. STM32F722xx UFBGA176 ballout

![Image](DS_stm32f722ic_artifacts/image_000086_adfc1441eebd07b0b2c3fc2b245a316b9f567aa85073144c498b7a19955e0994.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000087_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 26. STM32F723xx UFBGA176 ballout (with OTG PHY HS)

![Image](DS_stm32f722ic_artifacts/image_000088_3173012426488dbed9c278e60f4cc0872c152d7fb61561d0cb23aeb3f53b57d3.png)

1. The above figure shows the package top view.

![Image](DS_stm32f722ic_artifacts/image_000089_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

98

Table 9. Legend/abbreviations used in the pinout table

| Name                 | Abbreviation                                                                                                                          | Definition                                                                                                                            |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Pin name             | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name |
| Pin type             | S                                                                                                                                     | Supply pin                                                                                                                            |
| Pin type             | I                                                                                                                                     | Input only pin                                                                                                                        |
| Pin type             | I/O                                                                                                                                   | Input / output pin                                                                                                                    |
| I/O structure        | FT                                                                                                                                    | 5 V tolerant I/O                                                                                                                      |
| I/O structure        | FTf                                                                                                                                   | 5V tolerant I/O, I2C Fm+ option.                                                                                                      |
| I/O structure        | TTa                                                                                                                                   | 3.3 V tolerant I/O directly connected to ADC                                                                                          |
| I/O structure        | B                                                                                                                                     | Dedicated BOOT pin                                                                                                                    |
| I/O structure        | RST                                                                                                                                   | Bidirectional reset pin with weak pull-up resistor                                                                                    |
| Notes                | Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset                                      | Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset                                      |
| Alternate functions  | Functions selected through GPIOx_AFR registers                                                                                        | Functions selected through GPIOx_AFR registers                                                                                        |
| Additional functions | Functions directly selected/enabled through peripheral registers                                                                      | Functions directly selected/enabled through peripheral registers                                                                      |

![Image](DS_stm32f722ic_artifacts/image_000090_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000091_35e303dd6a99da8b354474d607af3c7b934129d24a1ac921e5c688c921f9b555.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition

|           | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin name (function after reset) (1)   | type   | structure   |         |                                                                                    | Additional               |
|-----------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|---------------------------------------|--------|-------------|---------|------------------------------------------------------------------------------------|--------------------------|
| LQFP64    | LQFP100                    | LQFP144                    | UFBGA176                   | LQFP176                    | VQFPN68 (2)                | LQFP100                    | WLCSP100                   | UFBGA176                   | UFBGA144                   | LQFP144                    | LQFP176                    | Pin name (function after reset) (1)   | type   | I/O         | Notes   | Alternate functions                                                                | functions                |
| -         | 1                          | 1                          | A2                         | 1                          | - (2)                      | 1                          | C9                         | A2                         | A3                         | 1                          | 1                          | PE2                                   | I/O    | FT          | -       | TRACECLK, SPI4_SCK, SAI1_MCLK_A, QUADSPI_BK1_IO2, FMC_A23, EVENTOUT                | -                        |
| DS11853 - | 2                          | 2                          | A1                         | 2                          | - (2)                      | 2                          | A10                        | A1                         | A2                         | 2                          | 2                          | PE3                                   | I/O    | FT          | -       | TRACED0, SAI1_SD_B, FMC_A19, EVENTOUT                                              | -                        |
| Rev 10 -  | 3                          | 3                          | B1                         | 3                          | - (2)                      | 3                          | D9                         | B1                         | B2                         | 3                          | 3                          | PE4                                   | I/O    | FT          | -       | TRACED1, SPI4_NSS, SAI1_FS_A, FMC_A20, EVENTOUT                                    | -                        |
| -         | 4                          | 4                          | B2                         | 4                          | - (2)                      | 4                          | E8                         | B2                         | B3                         | 4                          | 4                          | PE5                                   | I/O    | FT          | -       | TRACED2, TIM9_CH1, SPI4_MISO, SAI1_SCK_A, FMC_A21, EVENTOUT                        | -                        |
| -         | 5                          | 5                          | B3                         | 5                          | - (2)                      | 5                          | B10                        | B3                         | B4                         | 5                          | 5                          | PE6                                   | I/O    | FT          | -       | TRACED3, TIM1_BKIN2, TIM9_CH2, SPI4_MOSI, SAI1_SD_A, SAI2_MCK_B, FMC_A22, EVENTOUT | -                        |
| 1         | 6                          | 6                          | C1                         | 6                          | 1                          | 6                          | C10                        | C1                         | C2                         | 6                          | 6                          | VBAT                                  | S      | -           | -       | -                                                                                  | -                        |
| -         | -                          | -                          | D2                         | 7                          | -                          | -                          | -                          | D2                         | -                          | -                          | 7                          | PI8                                   | I/O    | FT          | (3) (4) | EVENTOUT                                                                           | RTC_TAMP2/ RTC_TS, WKUP5 |

| 62/231  DS11853 Rev 10  2 7 7 D1 8  2  7 D10 D1 A1 7 8  PC13  I/O FT (3)  (4)  EVENTOUT  RTC\_TAMP1/  RTC\_TS/  RTC\_OUT,  WKUP4  3 8 8 E1 9  3  8 E9 E1 B1 8 9  PC14-  OSC32\_IN  (PC14)  I/O FT  (3)  (4)  (6)  EVENTOUT  OSC32\_IN  4 9 9 F1 10 4  9 E10 F1 C1 9 10  PC15-  OSC32\_OUT  (PC15)  I/O FT  (3)  (4)  (6)  EVENTOUT  OSC32\_OUT  -  -  - D3 11 -  -  - D3 -  - 11  PI9  I/O FT - UART4\_RX, CAN1\_RX, FMC\_D30,  EVENTOUT  -  -  -  - E3 12 -  -  - E3 -  - 12  PI10  I/O FT -  FMC\_D31, EVENTOUT  -  -  -  - E4 13 -  -  - E4 -  - 13  PI11  I/O FT (5) OTG\_HS\_ULPI\_DIR, EVENTOUT WKUP6  -  -  - F2 14 -  -  - F2 -  - 14  VSS  S -  -  -  -  -  -  - F3 15 -  -  - F3 -  - 15  VDD  S -  -  -  -  -  - 10 E2 16 -  -  - E2 C3 10 16  PF0  I/O FTf  -  I2C2\_SDA, FMC\_A0, EVENTOUT  -  -  - 11 H3 17 -  -  - H3 C4 11 17  PF1  I/O FTf  -  I2C2\_SCL, FMC\_A1, EVENTOUT  -  -  - 12 H2 18 -  -  - H2 D4 12 18  PF2  I/O FT -  I2C2\_SMBA, FMC\_A2,  EVENTOUT  -  -  - 13 J2 19 -  -  -  J2 E2 13 19  PF3  I/O FT -  FMC\_A3, EVENTOUT  ADC3\_IN9  -  - 14 J3 20 -  -  -  J3 E3 14 20  PF4  I/O FT -  FMC\_A4, EVENTOUT  ADC3\_IN14  Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)  Pin number  Pin name  (function after  reset) (1)  Pin type  I/O structure  Notes  Alternate functions  Additional  functions  STM32F722xx  STM32F723xx  LQFP64  LQFP100  LQFP144  UFBGA176  LQFP176  VQFPN68 (2)  LQFP100  WLCSP100  UFBGA176  UFBGA144  LQFP144  LQFP176   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

![Image](DS_stm32f722ic_artifacts/image_000092_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|         | STM32F722xx   | STM32F722xx   | STM32F722xx   | STM32F722xx      | STM32F722xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin name (function after reset) (1)   | Pin type   | structure   | Notes   | Alternate functions                                                    | Additional   |
|---------|---------------|---------------|---------------|------------------|---------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|---------------------------------------|------------|-------------|---------|------------------------------------------------------------------------|--------------|
| LQFP64  |               | LQFP100       | LQFP144       | UFBGA176 LQFP176 | VQFPN68 (2)   | LQFP100                    | WLCSP100                   | UFBGA176                   | UFBGA144                   | LQFP144                    | LQFP176                    | Pin name (function after reset) (1)   | Pin type   | I/O         |         | Alternate functions                                                    | functions    |
| -       | -             | 15            |               | K3 21            | -             | -                          | -                          | K3                         | E4                         | 15                         | 21                         | PF5                                   | I/O        | FT          | -       | FMC_A5, EVENTOUT                                                       | ADC3_IN15    |
| -       |               | 10            | 16            | G2 22            | -             | 10                         | F9                         | G2                         | D2                         | 16                         | 22                         | VSS                                   | S          | -           | -       | -                                                                      | -            |
| -       |               | 11            | 17            | G3 23            | -             | 11                         | F10                        | G3                         | D3                         | 17                         | 23                         | VDD                                   | S          | -           | -       | -                                                                      | -            |
| DS11853 | -             | -             | 18            | K2 24            | -             | -                          | -                          | K2                         | F3                         | 18                         | 24                         | PF6                                   | I/O        | FT          | -       | TIM10_CH1, SPI5_NSS, SAI1_SD_B, UART7_RX, QUADSPI_BK1_IO3, EVENTOUT    | ADC3_IN4     |
| Rev 10  | -             | -             | 19            | K1 25            | -             | -                          | -                          | K1                         | F2                         | 19                         | 25                         | PF7                                   | I/O        | FT          | -       | TIM11_CH1, SPI5_SCK, SAI1_MCLK_B, UART7_TX, QUADSPI_BK1_IO2, EVENTOUT  | ADC3_IN5     |
| -       |               | -             | 20            | L3 26            | -             | -                          | -                          | L3                         | G3                         | 20                         | 26                         | PF8                                   | I/O        | FT          | -       | SPI5_MISO, SAI1_SCK_B, UART7_RTS, TIM13_CH1, QUADSPI_BK1_IO0, EVENTOUT | ADC3_IN6     |
| -       |               | -             | 21            | L2 27            | -             | -                          | -                          | L2                         | G2                         | 21                         | 27                         | PF9                                   | I/O        | FT          | -       | SPI5_MOSI, SAI1_FS_B, UART7_CTS, TIM14_CH1, QUADSPI_BK1_IO1, EVENTOUT  | ADC3_IN7     |
|         | -             | -             | 22            | L1 28            | -             | -                          | -                          | L1                         | G1                         | 22                         | 28                         | PF10                                  | I/O        | FT          | -       | EVENTOUT                                                               | ADC3_IN8     |
| 63/231  | 5             | 12            | 23            | G1 29            | 5             | 12                         | G10                        | G1                         | D1                         | 23                         | 29                         | PH0-OSC_IN                            | I/O        | FT          | (6)     | EVENTOUT                                                               | OSC_IN       |

|        |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                       |                                                          |                                                   |
|--------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|----------------------------------------------------------|---------------------------------------------------|
| 64/231 | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx | Table 10. STM32F722xx and STM32F723xx                    | Table 10. STM32F722xx and STM32F723xx             |
| 64/231 |                                       |                                       |                                       |                                       |                                       | Pin number                            | Pin number                            | Pin number                            | Pin number                            | Pin number                            | Pin number                            | Pin name (function after reset) (1)   | Pin type                              | structure                             | Notes                                 | Alternate functions                                      | Additional functions                              |
| 64/231 | LQFP64                                | LQFP100                               | STM32F722xx LQFP144                   | UFBGA176 LQFP176                      | VQFPN68 (2)                           | LQFP100                               | WLCSP100                              | STM32F723xx UFBGA176                  | UFBGA144                              | LQFP144                               | LQFP176                               | Pin name (function after reset) (1)   | Pin type                              | structure                             | Notes                                 | Alternate functions                                      | Additional functions                              |
| 64/231 | 6                                     | 13                                    | 24                                    | H1 30                                 | 6                                     | 13                                    | H10                                   | H1                                    | E1                                    | 24                                    | 30                                    | PH1-OSC_OUT                           | I/O                                   | FT                                    | (6)                                   | EVENTOUT                                                 | OSC_OUT                                           |
| 64/231 | 7                                     | 14                                    | 25                                    | J1 31                                 | 7                                     | 14                                    | G9                                    | J1                                    | F1                                    | 25                                    | 31                                    | NRST                                  | I/O                                   | RS T                                  | -                                     | -                                                        | -                                                 |
|        | 8                                     | 15                                    | 26                                    | M2 32                                 | 8                                     | 15                                    | F8                                    | M2                                    | H1                                    | 26                                    | 32                                    | PC0                                   | I/O                                   | FT                                    | (5)                                   | SAI2_FS_B, OTG_HS_ULPI_STP, FMC_SDNWE, EVENTOUT          | ADC1_IN10, ADC2_IN10, ADC3_IN10                   |
|        | DS11853 Rev 9                         | 16                                    | 27                                    | M3 33                                 | 9                                     | 16                                    | H9                                    | M3                                    | H2                                    | 27                                    | 33                                    | PC1                                   | I/O                                   | FT                                    | -                                     | TRACED0, SPI2_MOSI/I2S2_SD, SAI1_SD_A, EVENTOUT          | ADC1_IN11, ADC2_IN11, ADC3_IN11, RTC_TAMP3, WKUP3 |
|        | 10                                    | 17                                    | 28                                    | M4 34                                 | 10                                    | 17                                    | J10                                   | M4                                    | H3                                    | 28                                    | 34                                    | PC2                                   | I/O                                   | FT                                    | (5)                                   | SPI2_MISO, OTG_HS_ULPI_DIR, FMC_SDNE0, EVENTOUT          | ADC1_IN12, ADC2_IN12, ADC3_IN12                   |
|        | 11                                    | 18                                    | 29                                    | M5 35                                 | 11                                    | 18                                    | F7                                    | M5                                    | H4                                    | 29                                    | 35                                    | PC3                                   | I/O                                   | FT                                    | (5)                                   | SPI2_MOSI/I2S2_SD, OTG_HS_ULPI_NXT, FMC_SDCKE0, EVENTOUT | ADC1_IN13, ADC2_IN13, ADC3_IN13                   |
|        | -                                     | -                                     | 30                                    | - 36                                  | -                                     | -                                     | J7                                    | -                                     | F10                                   | 30                                    | 36                                    | VDD                                   | S                                     | -                                     | -                                     | -                                                        | -                                                 |
|        | 12                                    | 19                                    | 31                                    | M1                                    | 37                                    | 12                                    | 19 K10                                | M1                                    | J1                                    | 31                                    | 37                                    | VSSA                                  | S                                     | -                                     | -                                     | -                                                        | -                                                 |
|        | -                                     | -                                     | -                                     | N1                                    | - -                                   | -                                     | -                                     | N1                                    | K1                                    | -                                     | -                                     | VREF-                                 | S                                     | -                                     | -                                     | -                                                        | -                                                 |
|        | 13                                    | 20                                    | 32                                    | P1 38                                 | -                                     | 20                                    | J9                                    | P1                                    | L1                                    | 32                                    | 38                                    | VREF+                                 | S                                     | -                                     | -                                     | -                                                        | -                                                 |
|        | -                                     | 21                                    | 33                                    | R1                                    | 39                                    | 13                                    | 21 K9                                 | R1                                    | M1                                    | 33                                    | 39                                    | VDDA                                  | S                                     | -                                     | -                                     | -                                                        | -                                                 |

![Image](DS_stm32f722ic_artifacts/image_000093_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|                | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number   | Pin number   | Pin number   | Pin number           | Pin number   | Pin number   | Pin number   | Pin name                   | type   | structure   |       |                                                                                  | Additional                          |
|----------------|----------------------------|----------------------------|----------------------------|----------------------------|--------------|--------------|--------------|----------------------|--------------|--------------|--------------|----------------------------|--------|-------------|-------|----------------------------------------------------------------------------------|-------------------------------------|
| LQFP64         | LQFP100                    | LQFP144                    | UFBGA176                   | LQFP176                    | VQFPN68 (2)  | LQFP100      | WLCSP100     | STM32F723xx UFBGA176 | UFBGA144     | LQFP144      | LQFP176      | (function after reset) (1) | type   | I/O         | Notes | Alternate functions                                                              | functions                           |
| 14             | 22                         | 34                         | N3                         | 40                         | 14           | 22           | G8           | N3                   | J2           | 34           | 40           | PA0-WKUP                   | I/O    | FT          | (6)   | TIM2_CH1/TIM2_ETR, TIM5_CH1, TIM8_ETR, USART2_CTS, UART4_TX, SAI2_SD_B, EVENTOUT | ADC1_IN0, ADC2_IN0, ADC3_IN0, WKUP1 |
| DS11853 Rev 15 | 23                         | 35                         | N2                         | 41                         | 15           | 23           | J8           | N2                   | K2           | 35           | 41           | PA1                        | I/O    | FT          | -     | TIM2_CH2, TIM5_CH2, USART2_RTS, UART4_RX, QUADSPI_BK1_IO3, SAI2_MCK_B, EVENTOUT  | ADC1_IN1, ADC2_IN1, ADC3_IN1        |
| 10 16          | 24                         | 36                         | P2                         | 42                         | 16           | 24           | H8           | P2                   | L2           | 36           | 42           | PA2                        | I/O    | FT          | -     | TIM2_CH3, TIM5_CH3, TIM9_CH1, USART2_TX, SAI2_SCK_B, EVENTOUT                    | ADC1_IN2, ADC2_IN2, ADC3_IN2, WKUP2 |
| -              | -                          | -                          | F4                         | 43                         | -            | -            | -            | F4                   | -            | -            | 43           | PH2                        | I/O    | FT          | -     | LPTIM1_IN2, QUADSPI_BK2_IO0, SAI2_SCK_B, FMC_SDCKE0, EVENTOUT                    | -                                   |
| -              | -                          | -                          | G4                         | 44                         | -            | -            | -            | G4                   | -            | -            | 44           | PH3                        | I/O    | FT          | -     | QUADSPI_BK2_IO1, SAI2_MCK_B, FMC_SDNE0, EVENTOUT                                 | -                                   |
| -              | -                          | -                          | H4                         | 45                         | -            | -            | -            | H4                   | -            | -            | 45           | PH4                        | I/O    | FTf         | (5)   | I2C2_SCL, OTG_HS_ULPI_NXT, EVENTOUT                                              | -                                   |
| -              | -                          | -                          | J4                         | 46                         | -            | -            | -            | J4                   | -            | -            | 46           | PH5                        | I/O    | FTf         | -     | I2C2_SDA, SPI5_NSS, FMC_SDNWE, EVENTOUT                                          | -                                   |

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

| 66/231         | 66/231   | 66/231   | 66/231   | 66/231   | Pin number - STM32F722xx STM32F723xx   | Pin number - STM32F722xx STM32F723xx   | Pin number - STM32F722xx STM32F723xx   | Pin number - STM32F722xx STM32F723xx   | Pin number - STM32F722xx STM32F723xx   | Pin number - STM32F722xx STM32F723xx   | Pin name (function after (1)   | Pin type   | structure   | Notes   |                                                                          | Additional                   |
|----------------|----------|----------|----------|----------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|--------------------------------|------------|-------------|---------|--------------------------------------------------------------------------|------------------------------|
| LQFP64         | LQFP100  | LQFP144  | UFBGA176 | LQFP176  | VQFPN68 (2)                            | LQFP100                                | WLCSP100                               | UFBGA176                               | UFBGA144                               |                                        | Pin name (function after (1)   |            | I/O         |         | Alternate functions                                                      | functions                    |
| 17             |          | 37       |          |          | 17                                     | 25                                     | H7                                     |                                        |                                        | LQFP144                                | reset) LQFP176                 |            |             |         | TIM2_CH4, TIM5_CH4, TIM9_CH2, USART2_RX, OTG_HS_ULPI_D0,                 | ADC1_IN3, ADC2_IN3, ADC3_IN3 |
|                | 25       |          | R2       | 47       |                                        |                                        |                                        | R2                                     | M2                                     | 37 47                                  | PA3                            | I/O        | FT          | (5)     | EVENTOUT                                                                 |                              |
|                |          |          | -        | -        |                                        |                                        |                                        |                                        | G4                                     | -                                      |                                |            | -           |         | -                                                                        | -                            |
| 18             | 26       | 38       |          |          | 18                                     | 26                                     | K8 -                                   | - L4                                   | H5                                     | 38 - 48                                | VSS BYPASS_REG                 | S I        | FT          | - -     | -                                                                        | -                            |
| - 19           | - 27     | - 39     | L4 K4    | 48 49    | - 19                                   | - 27                                   | -                                      | K4                                     | F4                                     | 39 49                                  | VDD                            | S          | -           | -       | -                                                                        | -                            |
| DS11853 Rev 20 | 28       | 40       | N4       | 50       | 20                                     | 28                                     | G7                                     | N4                                     | J3                                     | 40 50                                  | PA4                            | I/O        | TTa         | -       | SPI1_NSS/I2S1_WS, SPI3_NSS/I2S3_WS, USART2_CK, OTG_HS_SOF, EVENTOUT      | ADC1_IN4, ADC2_IN4, DAC_OUT1 |
| 10 21          | 29       | 41       | P4       | 51       | 21                                     | 29                                     | F6                                     | P4                                     | K3                                     | 41 51                                  | PA5                            | I/O        | TTa         | (5)     | TIM2_CH1/TIM2_ETR, TIM8_CH1N, SPI1_SCK/I2S1_CK, OTG_HS_ULPI_CK, EVENTOUT | ADC1_IN5, ADC2_IN5, DAC_OUT2 |
|                | 30       | 42       | P3       | 52       | 22                                     | 30                                     | G6                                     | P3                                     | L3                                     | 42 52                                  | PA6                            | I/O        | FT          | -       | TIM1_BKIN, TIM3_CH1, TIM8_BKIN, SPI1_MISO, TIM13_CH1, EVENTOUT           | ADC1_IN6, ADC2_IN6           |
| 22             | 31       |          | R3       | 53       |                                        |                                        |                                        |                                        |                                        |                                        |                                | I/O        | FT          |         | TIM1_CH1N, TIM3_CH2, TIM8_CH1N, SPI1_MOSI/I2S1_SD, TIM14_CH1,            | ADC1_IN7, ADC2_IN7           |
| 23             |          | 43       |          |          | 23                                     | 31                                     | K7                                     | R3                                     | M3                                     | 43 53                                  | PA7                            |            |             | -       | FMC_SDNWE, EVENTOUT                                                      | ADC1_IN14, ADC2_IN14         |
| 24             | 32       | 44       | N5       | 54       | 24                                     | 32                                     | H6                                     | N5                                     | J4                                     | 44 54                                  | PC4                            | I/O        | FT          | -       | I2S1_MCK, FMC_SDNE0, EVENTOUT                                            |                              |
| -              |          | 33 45    | P5       | 55       | - (2)                                  | 33                                     | J6                                     | P5                                     | K4                                     | 45 55                                  | PC5                            | I/O        | FT          | -       | FMC_SDCKE0, EVENTOUT                                                     | ADC1_IN15, ADC2_IN15         |

![Image](DS_stm32f722ic_artifacts/image_000094_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|         | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number   | Pin name                   | type   | structure   |       |                                                                     | Additional         |
|---------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|--------------|----------------------------|--------|-------------|-------|---------------------------------------------------------------------|--------------------|
| LQFP64  | LQFP100                    | LQFP144                    | UFBGA176                   | LQFP176                    | VQFPN68 (2)                | LQFP100                    | WLCSP100                   | UFBGA176                   | UFBGA144                   | LQFP144                    | LQFP176      | (function after reset) (1) | type   | I/O         | Notes | Alternate functions                                                 | functions          |
| 25      | 34                         | 46                         | R5                         | 56                         | 25                         | 34                         | F5                         | R5                         | L4                         | 46                         | 56           | PB0                        | I/O    | FT          | (5)   | TIM1_CH2N, TIM3_CH3, TIM8_CH2N, UART4_CTS, OTG_HS_ULPI_D1, EVENTOUT | ADC1_IN8, ADC2_IN8 |
| 26      | 35                         | 47                         | R4                         | 57                         | 26                         | 35                         | G5                         | R4                         | M4                         | 47                         | 57           | PB1                        | I/O    | FT          | (5)   | TIM1_CH3N, TIM3_CH4, TIM8_CH3N, OTG_HS_ULPI_D2, EVENTOUT            | ADC1_IN9, ADC2_IN9 |
| DS11853 | 27 36                      | 48                         | M6                         | 58                         | 27                         | 36                         | K6                         | M6                         | J5                         | 48                         | 58           | PB2                        | I/O    | FT          | -     | SAI1_SD_A, SPI3_MOSI/I2S3_SD, QUADSPI_CLK, EVENTOUT                 | -                  |
| Rev -   | -                          | 49                         | R6                         | 59                         | -                          | -                          | -                          | R6                         | M5                         | 49                         | 59           | PF11                       | I/O    | FT          | -     | SPI5_MOSI, SAI2_SD_B, FMC_SDNRAS, EVENTOUT                          | -                  |
| 10 -    | -                          | 50                         | P6                         | 60                         | -                          | -                          | -                          | P6                         | L5                         | 50                         | 60           | PF12                       | I/O    | FT          | -     | FMC_A6, EVENTOUT                                                    | -                  |
| -       | -                          | 51                         | M8                         | 61                         | -                          | -                          | -                          | M8                         | -                          | 51                         | 61           | VSS                        | S      | -           | -     | -                                                                   | -                  |
| -       | -                          | 52                         | N8                         | 62                         | -                          | -                          | -                          | N8                         | G5                         | 52                         | 62           | VDD                        | S      | -           | -     | -                                                                   | -                  |
| -       | -                          | 53                         | N6                         | 63                         | -                          | -                          | -                          | N6                         | K5                         | 53                         | 63           | PF13                       | I/O    | FT          | -     | FMC_A7, EVENTOUT                                                    | -                  |
| -       | -                          | 54                         | R7                         | 64                         | -                          | -                          | -                          | R7                         | M6                         | 54                         | 64           | PF14                       | I/O    | FT          | -     | FMC_A8, EVENTOUT                                                    | -                  |
| -       | -                          | 55                         | P7                         | 65                         | -                          | -                          | -                          | P7                         | L6                         | 55                         | 65           | PF15                       | I/O    | FT          | -     | FMC_A9, EVENTOUT                                                    | -                  |
| -       | -                          | 56                         | N7                         | 66                         | -                          | -                          | -                          | N7                         | K6                         | 56                         | 66           | PG0                        | I/O    | FT          | -     | FMC_A10, EVENTOUT                                                   | -                  |
| -       | -                          | 57                         | M7                         | 67                         | -                          | -                          | -                          | M7                         | J6                         | 57                         | 67           | PG1                        | I/O    | FT          | -     | FMC_A11, EVENTOUT                                                   | -                  |
| -       | 37                         | 58                         | R8                         | 68                         | - (2)                      | 37                         | J5                         | R8                         | M7                         | 58                         | 68           | PE7                        | I/O    | FT          | -     | TIM1_ETR, UART7_Rx, QUADSPI_BK2_IO0, FMC_D4, EVENTOUT               | -                  |

| LQFP64    | 68/231 Table 10. STM32F722xx and STM32F723xx - LQFP100   |   68/231 Table 10. STM32F722xx and STM32F723xx - LQFP144 | 68/231 Table 10. STM32F722xx and STM32F723xx - UFBGA176   |   68/231 Table 10. STM32F722xx and STM32F723xx - LQFP176 | 68/231 Table 10. STM32F722xx and STM32F723xx - Pin number STM32F722xx STM32F723xx - VQFPN68 (2)   | 68/231 Table 10. STM32F722xx and STM32F723xx - Pin number STM32F722xx STM32F723xx - LQFP100   | 68/231 Table 10. STM32F722xx and STM32F723xx - Pin number STM32F722xx STM32F723xx - WLCSP100   | 68/231 Table 10. STM32F722xx and STM32F723xx - Pin number STM32F722xx STM32F723xx - UFBGA176   | 68/231 Table 10. STM32F722xx and STM32F723xx - Pin number STM32F722xx STM32F723xx - UFBGA144   | 68/231 Table 10. STM32F722xx and STM32F723xx - Pin number STM32F722xx STM32F723xx - LQFP144 LQFP176   | 68/231 Table 10. STM32F722xx and STM32F723xx - Pin name (function after reset) (1)   | 68/231 Table 10. STM32F722xx and STM32F723xx - type   | 68/231 Table 10. STM32F722xx and STM32F723xx - structure   | 68/231 Table 10. STM32F722xx and STM32F723xx - Notes   | 68/231 Table 10. STM32F722xx and STM32F723xx - Alternate functions   | 68/231 Table 10. STM32F722xx and STM32F723xx - Additional functions   |
|-----------|----------------------------------------------------------|----------------------------------------------------------|-----------------------------------------------------------|----------------------------------------------------------|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------------------|--------------------------------------------------------|----------------------------------------------------------------------|-----------------------------------------------------------------------|
| -         | 38                                                       |                                                       59 | P8                                                        |                                                       69 | - (2)                                                                                             | 38                                                                                            | H5                                                                                             | P8                                                                                             | L7                                                                                             | 59 69                                                                                                 | PE8                                                                                  | I/O                                                   | FT                                                         | -                                                      | TIM1_CH1N, UART7_Tx, QUADSPI_BK2_IO1, FMC_D5, EVENTOUT               | -                                                                     |
| -         | 39                                                       |                                                       60 | P9                                                        |                                                       70 | - (2)                                                                                             | 39                                                                                            | K5                                                                                             | P9                                                                                             | K7                                                                                             | 60 70                                                                                                 | PE9                                                                                  | I/O                                                   | FT                                                         | -                                                      | TIM1_CH1, UART7_RTS, QUADSPI_BK2_IO2, FMC_D6, EVENTOUT               | -                                                                     |
| -         | -                                                        |                                                       61 | M9                                                        |                                                       71 | -                                                                                                 | -                                                                                             | -                                                                                              | M9                                                                                             | H6                                                                                             | 61 71                                                                                                 | VSS                                                                                  | S                                                     | -                                                          | -                                                      | -                                                                    | -                                                                     |
| DS11853 - | -                                                        |                                                       62 | N9                                                        |                                                       72 | -                                                                                                 | -                                                                                             | -                                                                                              | N9                                                                                             | G6                                                                                             | 62 72                                                                                                 | VDD                                                                                  | S                                                     | -                                                          | -                                                      | -                                                                    | -                                                                     |
| Rev -     | 40                                                       |                                                       63 | R9                                                        |                                                       73 | - (2)                                                                                             | 40                                                                                            | E4                                                                                             | R9                                                                                             | J7                                                                                             | 63 73                                                                                                 | PE10                                                                                 | I/O                                                   | FT                                                         | -                                                      | TIM1_CH2N, UART7_CTS, QUADSPI_BK2_IO3, FMC_D7, EVENTOUT              | -                                                                     |
| 10 -      | 41                                                       |                                                       64 | P10                                                       |                                                       74 | - (2)                                                                                             | 41                                                                                            | G4                                                                                             | P10                                                                                            | H8                                                                                             | 64 74                                                                                                 | PE11                                                                                 | I/O                                                   | FT                                                         | -                                                      | TIM1_CH2, SPI4_NSS, SAI2_SD_B, FMC_D8, EVENTOUT                      | -                                                                     |
| -         | 42                                                       |                                                       65 | R10                                                       |                                                       75 | - (2)                                                                                             | 42                                                                                            | H4                                                                                             | R10                                                                                            | J8                                                                                             | 65 75                                                                                                 | PE12                                                                                 | I/O                                                   | FT                                                         | -                                                      | TIM1_CH3N, SPI4_SCK, SAI2_SCK_B, FMC_D9, EVENTOUT                    | -                                                                     |
| -         | 43                                                       |                                                       66 | N11                                                       |                                                       76 | - (2)                                                                                             | 43                                                                                            | J4                                                                                             | N11                                                                                            | K8                                                                                             | 66 76                                                                                                 | PE13                                                                                 | I/O                                                   | FT                                                         | -                                                      | TIM1_CH3, SPI4_MISO, SAI2_FS_B, FMC_D10, EVENTOUT                    | -                                                                     |
| -         | 44                                                       |                                                       67 | P11                                                       |                                                       77 | - (2)                                                                                             | 44                                                                                            | K4                                                                                             | P11                                                                                            | L8                                                                                             | 67 77                                                                                                 | PE14                                                                                 | I/O                                                   | FT                                                         | -                                                      | TIM1_CH4, SPI4_MOSI, SAI2_MCK_B, FMC_D11,, EVENTOUT                  | -                                                                     |
| -         | 45                                                       |                                                       68 | R11                                                       |                                                       78 | - (2)                                                                                             | 45                                                                                            | F4                                                                                             | R11                                                                                            | M8                                                                                             | 68 78                                                                                                 | PE15                                                                                 | I/O                                                   | FT                                                         | -                                                      | TIM1_BKIN, FMC_D12, EVENTOUT                                         | -                                                                     |

![Image](DS_stm32f722ic_artifacts/image_000095_dbdebe652fd636ccb2963bcd6bb8ef82859da69dca3a07ce10d97829ef1018c8.png)

![Image](DS_stm32f722ic_artifacts/image_000096_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

|         |         |         |          |         | STM32F722xx     | STM32F722xx          | STM32F722xx   | STM32F722xx                      | STM32F722xx   | STM32F722xx   | Pin name (function after reset) (1)   |                 | Pin type   | structure   |                  | Alternate functions                                                       | Additional   | STM32F722xx   |
|---------|---------|---------|----------|---------|-----------------|----------------------|---------------|----------------------------------|---------------|---------------|---------------------------------------|-----------------|------------|-------------|------------------|---------------------------------------------------------------------------|--------------|---------------|
| LQFP64  | LQFP100 | LQFP144 | UFBGA176 | LQFP176 | Pin VQFPN68 (2) | Table number LQFP100 | 10. WLCSP100  | STM32F722xx STM32F723xx UFBGA176 | UFBGA144      | and LQFP144   | LQFP176                               | STM32F723xx pin | Pin type   | ball I/O    | definition Notes | Alternate functions                                                       | functions    | STM32F722xx   |
| 28      | 46      | 69      | R12      | 79      | 28              | 46                   | G3            | R12                              | M9            | 69            | 79                                    | PB10            | I/O        | FTf         | (5)              | TIM2_CH3, I2C2_SCL, SPI2_SCK/I2S2_CK, USART3_TX, OTG_HS_ULPI_D3, EVENTOUT | -            | STM32F723xx   |
|         | 29 47   | 70      | R13      | 80      | 29              | 47                   | H3            | R13                              | M10           | 70            | 80                                    | PB11            | I/O        | FTf         | (5)              | TIM2_CH4, I2C2_SDA, USART3_RX, OTG_HS_ULPI_D4, EVENTOUT                   | -            |               |
| DS11853 | 30 48   | 71      | M10      | 81      | 30              | 48                   | J3            | M10                              | H7            | 71            | 81                                    | VCAP_1          | S          | -           | -                | -                                                                         | -            |               |
| 31      | 49      | -       | -        | -       | 31              | 49                   | K3            | -                                | -             | -             | -                                     | VSS             | S          | -           | -                | -                                                                         | -            |               |
| Rev     | 32 50   | 72      | N10      | 82      | 32              | 50                   | K2            | N10                              | G7            | 72            | 82                                    | VDD             | S          | -           | -                | -                                                                         | -            |               |
| 10 -    | -       | -       | M11      | 83      | -               | -                    | -             | M11                              | -             | -             | 83                                    | PH6             | I/O        | FT          | -                | I2C2_SMBA, SPI5_SCK, TIM12_CH1, FMC_SDNE1, EVENTOUT                       | -            |               |
| -       | -       | -       | N12      | 84      | -               | -                    | -             | N12                              | -             | -             | 84                                    | PH7             | I/O        | FTf         | -                | I2C3_SCL, SPI5_MISO, FMC_SDCKE1, EVENTOUT                                 | -            |               |
| -       | -       | -       | M12      | 85      | -               | -                    | -             | M12                              | -             | -             | 85                                    | PH8             | I/O        | FTf         | -                | I2C3_SDA, FMC_D16, EVENTOUT                                               | -            | Pinouts       |
| -       | -       | -       | M13      | 86      | -               | -                    | -             | M13                              | -             | -             | 86                                    | PH9             | I/O        | FT          | -                | I2C3_SMBA, TIM12_CH2, FMC_D17, EVENTOUT                                   | -            | and           |
| -       | -       | -       | L13      | 87      | -               | -                    | -             | L13                              | -             | -             | 87                                    | PH10            | I/O        | FT          | -                | TIM5_CH1, FMC_D18, EVENTOUT                                               | -            | pin           |
| -       | -       | -       | L12      | 88      | -               | -                    | -             | L12                              | -             | -             | 88                                    | PH11            | I/O        | FT          | -                | TIM5_CH2, FMC_D19, EVENTOUT                                               | -            |               |
| 69/231  | - -     | -       | K12      | 89      | -               | -                    | -             | K12                              | -             | -             | 89                                    | PH12            | I/O        | FT          | -                | TIM5_CH3, FMC_D20, EVENTOUT                                               | -            | description   |

|                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                           |                                                                                        |                                                                           |
|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|----------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)              | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) |
| 70/231                                                                    | 70/231                                                                    | 70/231                                                                    | 70/231                                                                    | 70/231                                                                    | 70/231                                                                    | Pin number                                                                | Pin number                                                                | Pin number                                                                | Pin number                                                                | Pin number                                                                | Pin number                                                                | Pin name (function after reset) (1)                                       | Pin type                                                                  | structure                                                                 | Notes                                                                     | Alternate functions                                                                    | Additional functions                                                      |
|                                                                           | STM32F722xx                                                               | STM32F722xx                                                               | STM32F722xx                                                               | STM32F722xx                                                               | STM32F722xx                                                               | STM32F723xx                                                               | STM32F723xx                                                               | STM32F723xx                                                               | STM32F723xx                                                               | STM32F723xx                                                               | STM32F723xx                                                               | Pin name (function after reset) (1)                                       | Pin type                                                                  | structure                                                                 | Notes                                                                     | Alternate functions                                                                    | Additional functions                                                      |
|                                                                           | LQFP64 LQFP100                                                            | LQFP144                                                                   |                                                                           | UFBGA176 LQFP176                                                          | VQFPN68 (2)                                                               | LQFP100                                                                   | WLCSP100                                                                  | UFBGA176                                                                  | UFBGA144                                                                  | LQFP144                                                                   | LQFP176                                                                   | Pin name (function after reset) (1)                                       | Pin type                                                                  | structure                                                                 | Notes                                                                     | Alternate functions                                                                    | Additional functions                                                      |
|                                                                           | - -                                                                       | -                                                                         | H12                                                                       | 90                                                                        | -                                                                         | -                                                                         | -                                                                         | H12                                                                       | -                                                                         | -                                                                         | 90                                                                        | VSS                                                                       | S                                                                         | -                                                                         | -                                                                         | -                                                                                      | -                                                                         |
|                                                                           | - -                                                                       | -                                                                         | J12                                                                       | 91                                                                        | -                                                                         | -                                                                         | K2                                                                        | J12                                                                       | -                                                                         | -                                                                         | 91                                                                        | VDD                                                                       | S                                                                         | -                                                                         | -                                                                         | -                                                                                      | -                                                                         |
|                                                                           | 33                                                                        | 51 73                                                                     | P12                                                                       | 92                                                                        | 33                                                                        | 51                                                                        | J2                                                                        | P12                                                                       | M11                                                                       | 73                                                                        | 92                                                                        | PB12                                                                      | I/O                                                                       | FT                                                                        | (5)                                                                       | TIM1_BKIN, I2C2_SMBA, SPI2_NSS/I2S2_WS, USART3_CK, OTG_HS_ULPI_D5, OTG_HS_ID, EVENTOUT | -                                                                         |
|                                                                           | DS11853 Rev 34                                                            | 52 74                                                                     | P13                                                                       | 93                                                                        | 34                                                                        | 52                                                                        | H2                                                                        | P13                                                                       | M12                                                                       | 74                                                                        | 93                                                                        | PB13                                                                      | I/O                                                                       | FT                                                                        | (5)                                                                       | TIM1_CH1N, SPI2_SCK/I2S2_CK, USART3_CTS, OTG_HS_ULPI_D6, EVENTOUT                      | OTG_HS_VBUS                                                               |
|                                                                           | -                                                                         | - -                                                                       | -                                                                         | -                                                                         | 35                                                                        | 53                                                                        | G2                                                                        | J15                                                                       | H11                                                                       | 75                                                                        | 94                                                                        | OTG_HS_REXT                                                               | -                                                                         | -                                                                         | -                                                                         | USB HS OTG PHY calibration resistor                                                    | USB HS OTG PHY calibration resistor                                       |
|                                                                           | -                                                                         | -                                                                         | - -                                                                       | -                                                                         | 36                                                                        | 54                                                                        | -                                                                         | -                                                                         | -                                                                         | -                                                                         | -                                                                         | VDDPHYHS                                                                  | -                                                                         | -                                                                         | -                                                                         | -                                                                                      | -                                                                         |
|                                                                           | -                                                                         | - -                                                                       | -                                                                         | -                                                                         | 37                                                                        | 55                                                                        | G1                                                                        | J14                                                                       | H10                                                                       | 76                                                                        | 95                                                                        | VDD12OTGHS                                                                | -                                                                         | -                                                                         | -                                                                         | -                                                                                      | -                                                                         |
|                                                                           | 35 53                                                                     | 75                                                                        | R14                                                                       | 94                                                                        | 38                                                                        | -                                                                         | -                                                                         | -                                                                         | -                                                                         | -                                                                         | -                                                                         | PB14                                                                      | I/O                                                                       | FT                                                                        | -                                                                         | TIM1_CH2N, TIM8_CH2N, SPI2_MISO, USART3_RTS, TIM12_CH1, SDMMC2_D0, OTG_HS_DM, EVENTOUT | -                                                                         |
|                                                                           | - -                                                                       | -                                                                         | -                                                                         | -                                                                         | -                                                                         | 56                                                                        | J1                                                                        | R14                                                                       | L11                                                                       | 77                                                                        | 96                                                                        | PB14                                                                      | I/O                                                                       | FT                                                                        | -                                                                         | OTG_HS_DM                                                                              | -                                                                         |

![Image](DS_stm32f722ic_artifacts/image_000097_20bd02e7905243800989e8e4dd36ca91fa61c8322e88b2dae14cfca16c1ac752.png)

![Image](DS_stm32f722ic_artifacts/image_000098_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

| Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - STM32F722xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - STM32F722xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - STM32F722xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - STM32F722xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - STM32F722xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Pin number - STM32F723xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Pin number - STM32F723xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Pin number - STM32F723xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Pin number - STM32F723xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Pin number - STM32F723xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Pin number - STM32F723xx   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Pin name (function after reset) (1)   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - type   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - structure   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Notes   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Alternate functions   | Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued) - Additional functions   | STM32F722xx     |
|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|-----------------|
| LQFP64 LQFP100                                                                            | LQFP144                                                                                   |                                                                                           | UFBGA176 LQFP176                                                                          | VQFPN68 (2)                                                                               | LQFP100                                                                                                | WLCSP100                                                                                               | UFBGA176                                                                                               | UFBGA144                                                                                               | LQFP144                                                                                                | LQFP176                                                                                                | Pin name (function after reset) (1)                                                                               | type                                                                               | I/O                                                                                     |                                                                                     | Alternate functions                                                                               | Additional functions                                                                               | STM32F723xx     |
| 36 54                                                                                     | 76                                                                                        | R15                                                                                       | 95                                                                                        | -                                                                                         | -                                                                                                      | -                                                                                                      | -                                                                                                      | -                                                                                                      | -                                                                                                      | -                                                                                                      | PB15                                                                                                              | I/O                                                                                | FT                                                                                      | -                                                                                   | RTC_REFIN, TIM1_CH3N, TIM8_CH3N, SPI2_MOSI/I2S2_SD, TIM12_CH2, SDMMC2_D1, OTG_HS_DP, EVENTOUT     | -                                                                                                  |                 |
| -                                                                                         | - -                                                                                       | -                                                                                         | -                                                                                         | 39                                                                                        | 57                                                                                                     | H1                                                                                                     | R15                                                                                                    | L12                                                                                                    | 78                                                                                                     | 97                                                                                                     | PB15                                                                                                              | I/O                                                                                | FT                                                                                      | -                                                                                   | OTG_HS_DP                                                                                         | -                                                                                                  |                 |
| DS11853 - 55                                                                              | 77                                                                                        | P15                                                                                       | 96                                                                                        | -                                                                                         | -                                                                                                      | -                                                                                                      | P15                                                                                                    | L9                                                                                                     | 79                                                                                                     | 98                                                                                                     | PD8                                                                                                               | I/O                                                                                | FT                                                                                      | -                                                                                   | USART3_TX, FMC_D13, EVENTOUT                                                                      | -                                                                                                  |                 |
| Rev 10 - 56                                                                               | 78                                                                                        | P14                                                                                       | 97                                                                                        | -                                                                                         | -                                                                                                      | -                                                                                                      | P14                                                                                                    | K9                                                                                                     | 80                                                                                                     | 99                                                                                                     | PD9                                                                                                               | I/O                                                                                | FT                                                                                      | -                                                                                   | USART3_RX, FMC_D14, EVENTOUT                                                                      | -                                                                                                  |                 |
| - 57                                                                                      | 79                                                                                        | N15                                                                                       | 98                                                                                        | -                                                                                         | -                                                                                                      | -                                                                                                      | N15                                                                                                    | J9                                                                                                     | 81                                                                                                     | 100                                                                                                    | PD10                                                                                                              | I/O                                                                                | FT                                                                                      | -                                                                                   | USART3_CK, FMC_D15, EVENTOUT                                                                      | -                                                                                                  |                 |
| - 58                                                                                      | 80                                                                                        | N14                                                                                       | 99                                                                                        | - (2)                                                                                     | 58                                                                                                     | F3                                                                                                     | N14                                                                                                    | H9                                                                                                     | 82                                                                                                     | 101                                                                                                    | PD11                                                                                                              | I/O                                                                                | FT                                                                                      | -                                                                                   | USART3_CTS, QUADSPI_BK1_IO0, SAI2_SD_A, FMC_A16/FMC_CLE, EVENTOUT                                 | -                                                                                                  |                 |
| - 59                                                                                      | 81                                                                                        | N13                                                                                       | 100                                                                                       | - (2)                                                                                     | 59                                                                                                     | F2                                                                                                     | N13                                                                                                    | L10                                                                                                    | 83                                                                                                     | 102                                                                                                    | PD12                                                                                                              | I/O                                                                                | FT                                                                                      | -                                                                                   | TIM4_CH1, LPTIM1_IN1, USART3_RTS, QUADSPI_BK1_IO1, SAI2_FS_A, FMC_A17/FMC_ALE, EVENTOUT           | -                                                                                                  | Pinouts and     |
| -                                                                                         | 60                                                                                        | 82 M15                                                                                    | 101                                                                                       | - (2)                                                                                     | 60                                                                                                     | E3                                                                                                     | M15                                                                                                    | K10                                                                                                    | 84                                                                                                     | 103                                                                                                    | PD13                                                                                                              | I/O                                                                                | FT                                                                                      | -                                                                                   | TIM4_CH2, LPTIM1_OUT, QUADSPI_BK1_IO3, SAI2_SCK_A, FMC_A18, EVENTOUT                              | -                                                                                                  | pin description |
| 71/231 -                                                                                  | -                                                                                         | 83 -                                                                                      | 102                                                                                       | -                                                                                         | -                                                                                                      | -                                                                                                      | -                                                                                                      | G8                                                                                                     | 85                                                                                                     | 104                                                                                                    | VSS                                                                                                               | S                                                                                  | -                                                                                       | -                                                                                   | -                                                                                                 | -                                                                                                  |                 |

![Image](DS_stm32f722ic_artifacts/image_000099_61de631424b1824242adce2db34af81dcc6892b86a043dc7c3b7719fd487abaf.png)

|                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                              |                                                                         |                                              |                                              |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|-------------------------------------------------------------------------|----------------------------------------------|----------------------------------------------|
| 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx                            | 72/231 Table 10. STM32F722xx and STM32F723xx | 72/231 Table 10. STM32F722xx and STM32F723xx |
|                                              |                                              |                                              |                                              |                                              | Pin number                                   | Pin number                                   | Pin number                                   | Pin number                                   | Pin number                                   | Pin name (function after reset) (1)          | Pin type                                     | structure                                    | Notes                                        | Alternate functions                                                     | pin Additional functions                     | Pinouts and                                  |
| STM32F722xx                                  | STM32F722xx                                  | STM32F722xx                                  | STM32F722xx                                  | STM32F722xx                                  | STM32F723xx                                  | STM32F723xx                                  | STM32F723xx                                  | STM32F723xx                                  | STM32F723xx                                  | Pin name (function after reset) (1)          | Pin type                                     |                                              |                                              | Alternate functions                                                     | pin Additional functions                     | Pinouts and                                  |
| LQFP64                                       | LQFP100                                      | LQFP144                                      | UFBGA176                                     | LQFP176                                      | VQFPN68 (2)                                  | LQFP100                                      | WLCSP100 UFBGA176                            | UFBGA144 LQFP144                             | LQFP176                                      | Pin name (function after reset) (1)          | Pin type                                     | ball I/O                                     | definition                                   | Alternate functions                                                     | pin Additional functions                     | Pinouts and                                  |
| -                                            | -                                            | 84                                           | J13                                          | 103 -                                        | -                                            |                                              | - J13                                        | F8                                           | 86 105                                       | VDD                                          | S                                            | -                                            | -                                            | -                                                                       | -                                            | description                                  |
| -                                            | 61                                           | 85                                           | M14                                          | 104 - (2)                                    | 61                                           |                                              | F1 M14                                       | K11 87                                       | 106                                          | PD14                                         | I/O                                          | FT                                           | -                                            | TIM4_CH3, UART8_CTS, FMC_D0, EVENTOUT                                   | -                                            |                                              |
| -                                            | 62                                           | 86                                           | L14                                          | 105 - (2)                                    | 62                                           |                                              | E2 L14                                       | K12 88                                       | 107                                          | PD15                                         | I/O                                          | FT                                           | -                                            | TIM4_CH4, UART8_RTS, FMC_D1, EVENTOUT                                   | -                                            |                                              |
| -                                            | -                                            | 87                                           | L15                                          | 106                                          | - -                                          |                                              | - L15                                        | J12 89                                       | 108                                          | PG2                                          | I/O                                          | FT                                           | -                                            | FMC_A12, EVENTOUT                                                       | -                                            |                                              |
| -                                            | -                                            | 88                                           | K15                                          | 107                                          | -                                            | -                                            | - K15                                        | J11 90                                       | 109                                          | PG3                                          | I/O                                          | FT                                           | -                                            | FMC_A13, EVENTOUT                                                       | -                                            |                                              |
| DS11853 -                                    | -                                            | 89                                           | K14                                          | 108                                          | -                                            | -                                            | - K14                                        | J10 91                                       | 110                                          | PG4                                          | I/O                                          | FT                                           | -                                            | FMC_A14/FMC_BA0, EVENTOUT                                               | -                                            |                                              |
| Rev -                                        | -                                            | 90                                           | K13                                          | 109                                          | - -                                          |                                              | - K13                                        | H12 92                                       | 111                                          | PG5                                          | I/O                                          | FT                                           | -                                            | FMC_A15/FMC_BA1, EVENTOUT                                               | -                                            |                                              |
| 10 -                                         | -                                            | 91                                           | J15                                          | 110                                          | -                                            | -                                            | - -                                          | - -                                          | -                                            | PG6                                          | I/O                                          | FT                                           | -                                            | EVENTOUT                                                                | -                                            |                                              |
| -                                            | -                                            | 92                                           | J14                                          | 111                                          | - -                                          |                                              | - -                                          | - -                                          | -                                            | PG7                                          | I/O                                          | FT                                           | -                                            | USART6_CK, FMC_INT, EVENTOUT                                            | -                                            |                                              |
| -                                            | -                                            | 93                                           | H14                                          | 112                                          | -                                            | -                                            | - H14                                        | G11                                          | 93 112                                       | PG8                                          | I/O                                          | FT                                           | -                                            | USART6_RTS, FMC_SDCLK, EVENTOUT                                         | -                                            |                                              |
| -                                            | -                                            | 94                                           | G12                                          | 113                                          | -                                            | -                                            | - G12                                        | - 94                                         | 113                                          | VSS                                          | S                                            | -                                            | -                                            | -                                                                       | -                                            | STM32F722xx                                  |
| -                                            | -                                            | -                                            | -                                            | -                                            | - -                                          |                                              | - -                                          | F10 -                                        | -                                            | VDD                                          | -                                            | -                                            | -                                            | -                                                                       | -                                            |                                              |
| -                                            | -                                            | 95                                           | H13                                          | 114                                          | - -                                          |                                              | K1 H13                                       | C11 95                                       | 114                                          | VDDUSB                                       | S                                            | -                                            | -                                            | -                                                                       | -                                            |                                              |
| 37                                           | 63                                           | 96                                           | H15                                          | 115                                          | 40 63                                        | E1                                           | H15                                          | G12 96                                       | 115                                          | PC6                                          | I/O                                          | FT                                           | -                                            | TIM3_CH1, TIM8_CH1, I2S2_MCK, USART6_TX, SDMMC2_D6, SDMMC1_D6, EVENTOUT | -                                            |                                              |
| 38                                           | 64                                           | 97                                           | G15                                          | 116                                          | 41                                           | 64                                           | D4 G15                                       | F12 97                                       | 116                                          | PC7                                          | I/O                                          | FT                                           | -                                            | TIM3_CH2, TIM8_CH2, I2S3_MCK, USART6_RX, SDMMC2_D7, SDMMC1_D7, EVENTOUT | -                                            | STM32F723xx                                  |

![Image](DS_stm32f722ic_artifacts/image_000100_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|         | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin name (function after reset) (1)   | type   | structure   | Notes   | Alternate functions                                                                           | Additional functions   |
|---------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|---------------------------------------|--------|-------------|---------|-----------------------------------------------------------------------------------------------|------------------------|
| LQFP64  | LQFP100                    |                            | LQFP144 UFBGA176           | LQFP176                    | VQFPN68 (2)                | LQFP100                    | WLCSP100                   | UFBGA176                   | UFBGA144                   | LQFP144 LQFP176            |                                       | Pin    | I/O         |         |                                                                                               |                        |
| 39      | 65                         | 98                         | G14                        | 117                        | 42                         | 65                         | D2                         | G14                        | F11                        | 98 117                     | PC8                                   | I/O    | FT          | -       | TRACED1, TIM3_CH3, TIM8_CH3, UART5_RTS, USART6_CK, SDMMC1_D0, EVENTOUT                        | -                      |
| 40      | 66                         | 99                         | F14                        | 118                        | 43                         | 66                         | D1                         | F14                        | E11                        | 99 118                     | PC9                                   | I/O    | FTf         | -       | MCO2, TIM3_CH4, TIM8_CH4, I2C3_SDA, I2S_CKIN, UART5_CTS, QUADSPI_BK1_IO0, SDMMC1_D1, EVENTOUT | -                      |
| DS11853 | 41                         | 67 100                     | F15                        | 119                        | 44                         | 67                         | D3                         | F15                        | E12                        | 100 119                    | PA8                                   | I/O    | FTf         | -       | MCO1, TIM1_CH1, TIM8_BKIN2, I2C3_SCL, USART1_CK, OTG_FS_SOF, EVENTOUT                         | -                      |
| Rev 10  | 42                         | 68 101                     | E15                        | 120                        | 45                         | 68                         | C3                         | E15                        | D12                        | 101 120                    | PA9                                   | I/O    | FT          | -       | TIM1_CH2, I2C3_SMBA, SPI2_SCK/I2S2_CK, USART1_TX, EVENTOUT                                    | OTG_FS_VBUS            |
| 43      | 69                         | 102                        | D15                        | 121                        | 46                         | 69                         | C2                         | D15                        | D11                        | 102 121                    | PA10                                  | I/O    | FT          | -       | TIM1_CH3, USART1_RX, OTG_FS_ID, EVENTOUT                                                      | -                      |
| 44      | 70                         | 103                        | C15                        | 122                        | 47                         | 70                         | C1                         | C15                        | C12                        | 103 122                    | PA11                                  | I/O    | FT          | -       | TIM1_CH4, USART1_CTS, CAN1_RX, OTG_FS_DM, EVENTOUT                                            | -                      |
| 45      | 71                         | 104                        | B15                        | 123                        | 48                         | 71                         | B2                         | B15                        | B12                        | 104 123                    | PA12                                  | I/O    | FT          | -       | TIM1_ETR, USART1_RTS, SAI2_FS_B, CAN1_TX, OTG_FS_DP, EVENTOUT                                 | -                      |
| 46      | 72                         | 105                        | A15                        | 124                        | 49                         | 72                         | B1                         | A15                        | A12                        | 105 124                    | PA13 (JTMS-SWDIO)                     | I/O    | FT          | -       | JTMS-SWDIO, EVENTOUT                                                                          | -                      |
| -       | 73                         | 106                        | F13                        | 125                        | -                          | 73                         | B3                         | F13                        | G9                         | 106 125                    | VCAP_2                                | S      | -           | -       | -                                                                                             | -                      |
|         | 47                         | 74 107                     | F12                        | 126                        | 50                         | 74                         | A2                         | F12                        | G10                        | 107 126                    | VSS                                   | S      | -           | -       | -                                                                                             | -                      |
| 73/231  | 48                         | 75                         | 108 G13                    | 127                        | 51                         | 75                         | A1                         | G13                        | F9                         | 108 127                    | VDD                                   | S      | -           | -       | -                                                                                             | -                      |

![Image](DS_stm32f722ic_artifacts/image_000101_38a410a2a58579f0c714db932c74553d8c2a87dd360dd7c04468cd5b32244559.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

| LQFP64   | 74/231 - LQFP100   | 74/231 - LQFP144   | 74/231 - UFBGA176   |   74/231 - LQFP176 | 74/231 - Pin number STM32F722xx STM32F723xx - VQFPN68 (2)   | 74/231 - Pin number STM32F722xx STM32F723xx - LQFP100   | 74/231 - Pin number STM32F722xx STM32F723xx - WLCSP100   | 74/231 - Pin number STM32F722xx STM32F723xx - UFBGA176   | 74/231 - Pin number STM32F722xx STM32F723xx - UFBGA144   | 74/231 - Pin number STM32F722xx STM32F723xx - LQFP144   | 74/231 - Pin name (function reset) (1) - LQFP176   | 74/231 - after    | 74/231 - Pin type   | 74/231 - structure   | 74/231 - Notes   | 74/231 - Alternate functions                                                     | 74/231 - Additional functions   |
|----------|--------------------|--------------------|---------------------|--------------------|-------------------------------------------------------------|---------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|---------------------------------------------------------|----------------------------------------------------|-------------------|---------------------|----------------------|------------------|----------------------------------------------------------------------------------|---------------------------------|
| -        | -                  | -                  | E12                 |                128 | -                                                           | -                                                       | -                                                        | E12                                                      | -                                                        | -                                                       | 128                                                | PH13              | I/O                 | FT                   | -                | TIM8_CH1N, UART4_TX, CAN1_TX, FMC_D21, EVENTOUT                                  | -                               |
| -        | -                  | -                  | E13                 |                129 | -                                                           | -                                                       | -                                                        | E13                                                      | -                                                        | -                                                       | 129                                                | PH14              | I/O                 | FT                   | -                | TIM8_CH2N, UART4_RX, CAN1_RX, FMC_D22, EVENTOUT                                  | -                               |
| -        | -                  | -                  | D13                 |                130 | -                                                           | -                                                       | -                                                        | D13                                                      | -                                                        | -                                                       | 130                                                | PH15              | I/O                 | FT                   | -                | TIM8_CH3N, FMC_D23, EVENTOUT                                                     | -                               |
| DS11853  | - -                | -                  | E14                 |                131 | -                                                           | -                                                       | -                                                        | E14                                                      | -                                                        | -                                                       | 131                                                | PI0               | I/O                 | FT                   | -                | TIM5_CH4, SPI2_NSS/I2S2_WS, FMC_D24, EVENTOUT                                    | -                               |
| Rev 10 - | -                  | -                  | D14                 |                132 | -                                                           | -                                                       | -                                                        | D14                                                      | -                                                        | -                                                       | 132                                                | PI1 I/O           |                     | FT                   | -                | TIM8_BKIN2, SPI2_SCK/I2S2_CK, FMC_D25, EVENTOUT                                  | -                               |
| -        | -                  | -                  | C14                 |                133 | -                                                           | -                                                       | -                                                        | C14                                                      | -                                                        | -                                                       | 133                                                | PI2               | I/O                 | FT                   | -                | TIM8_CH4, SPI2_MISO, FMC_D26, EVENTOUT                                           | -                               |
| -        | -                  | -                  | C13                 |                134 | -                                                           | -                                                       | -                                                        | C13                                                      | -                                                        | -                                                       | 134                                                | PI3               | I/O                 | FT                   | -                | TIM8_ETR, SPI2_MOSI/I2S2_SD, FMC_D27, EVENTOUT                                   | -                               |
| -        | -                  | -                  | D9                  |                135 | -                                                           | -                                                       | -                                                        | D9                                                       | -                                                        | -                                                       | 135                                                | VSS               | S                   | -                    | -                | -                                                                                | -                               |
| -        | -                  | -                  | C9                  |                136 | -                                                           | -                                                       | -                                                        | C9                                                       | -                                                        | -                                                       | 136 VDD                                            | S                 |                     | -                    | -                | -                                                                                | -                               |
| 49       | 76                 | 109                | A14                 |                137 | 52                                                          | 76                                                      | C4                                                       | A14                                                      | A11                                                      | 109                                                     | 137                                                | PA14 (JTCK-SWCLK) | I/O                 | FT                   | -                | JTCK-SWCLK, EVENTOUT                                                             | -                               |
| 50       | 77                 | 110                | A13                 |                138 |                                                             | 77                                                      | B4                                                       | A13                                                      | A10                                                      | 110                                                     | 138                                                | PA15 (JTDI)       | I/O                 | FT                   | -                | JTDI, TIM2_CH1/TIM2_ETR, SPI1_NSS/I2S1_WS, SPI3_NSS/I2S3_WS, UART4_RTS, EVENTOUT | -                               |

![Image](DS_stm32f722ic_artifacts/image_000102_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|            | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   | Pin number - STM32F723xx   |                                     | type   | structure   |       |                                                                             | Additional   |
|------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|-------------------------------------|--------|-------------|-------|-----------------------------------------------------------------------------|--------------|
| LQFP64     | LQFP100                    | LQFP144                    | UFBGA176                   | LQFP176                    | VQFPN68 (2)                | LQFP100                    | WLCSP100                   | UFBGA176                   | UFBGA144                   | LQFP144                    | LQFP176                    | Pin name (function after reset) (1) | type   | I/O         | Notes | Alternate functions                                                         | functions    |
| 51         | 78                         | 111                        | B14                        | 139                        | 53                         | 78                         | A3                         | B14                        | B11                        | 111                        | 139                        | PC10                                | I/O    | FT          | -     | SPI3_SCK/I2S3_CK, USART3_TX, UART4_TX, QUADSPI_BK1_IO1, SDMMC1_D2, EVENTOUT | -            |
| 52         | 79                         | 112                        | B13                        | 140                        | 54                         | 79                         | C5                         | B13                        | B10                        | 112                        | 140                        | PC11                                | I/O    | FT          | -     | SPI3_MISO, USART3_RX, UART4_RX, QUADSPI_BK2_NCS, SDMMC1_D3, EVENTOUT        | -            |
| DS11853 53 | 80                         | 113                        | A12                        | 141                        | 55                         | 80                         | D5                         | A12                        | C10                        | 113                        | 141                        | PC12                                | I/O    | FT          | -     | TRACED3, SPI3_MOSI/I2S3_SD, USART3_CK, UART5_TX, SDMMC1_CK, EVENTOUT        | -            |
| Rev -      | 81                         | 114                        | B12                        | 142                        | 56                         | 81                         | B5                         | B12                        | E10                        | 114                        | 142                        | PD0                                 | I/O    | FT          | -     | CAN1_RX, FMC_D2, EVENTOUT                                                   | -            |
| 10 -       | 82                         | 115                        | C12                        | 143                        | - (2)                      | 82                         | A4                         | C12                        | D10                        | 115                        | 143                        | PD1                                 | I/O    | FT          | -     | CAN1_TX, FMC_D3, EVENTOUT                                                   | -            |
| 54         | 83                         | 116                        | D12                        | 144                        | - (2)                      | 83                         | E5                         | D12                        | E9                         | 116                        | 144                        | PD2                                 | I/O    | FT          | -     | TRACED2, TIM3_ETR, UART5_RX, SDMMC1_CMD, EVENTOUT                           | -            |
| -          | 84                         | 117                        | D11                        | 145                        | 57                         | 84                         | C6                         | D11                        | D9                         | 117                        | 145                        | PD3                                 | I/O    | FT          | -     | SPI2_SCK/I2S2_CK, USART2_CTS, FMC_CLK, EVENTOUT                             | -            |
| -          | 85                         | 118                        | D10                        | 146                        | 58                         | 85                         | B6                         | D10                        | C9                         | 118                        | 146                        | PD4                                 | I/O    | FT          | -     | USART2_RTS, FMC_NOE, EVENTOUT                                               | -            |
| -          | 86                         | 119                        | C11                        | 147                        | - (2)                      | 86                         | A5                         | C11                        | B9                         | 119                        | 147                        | PD5                                 | I/O    | FT          | -     | USART2_TX, FMC_NWE, EVENTOUT                                                | -            |
| -          | -                          | 120                        | D8                         | 148                        | - (2)                      | -                          | -                          | D8                         | E7                         | 120                        | 148                        | VSS                                 | S      | -           | -     | -                                                                           | -            |
| -          | -                          | 121                        | C8                         | 149                        | -                          | -                          | -                          | C8                         | F7                         | 121                        | 149                        | VDDSDMMC                            | S      | -           | -     | -                                                                           | -            |

|          | 76/231   | 76/231   | 76/231   | 76/231   | 76/231 - Pin number STM32F722xx STM32F723xx   | 76/231 - Pin number STM32F722xx STM32F723xx   | 76/231 - Pin number STM32F722xx STM32F723xx   | 76/231 - Pin number STM32F722xx STM32F723xx   | 76/231 - Pin number STM32F722xx STM32F723xx   | 76/231 - Pin number STM32F722xx STM32F723xx   | 76/231 - Pin number STM32F722xx STM32F723xx   | 76/231 - Pin name (function after reset) (1)   | 76/231 - Pin type   | 76/231 - structure   | 76/231 - Notes   | 76/231 - Alternate functions                                                | 76/231 - Additional functions   |
|----------|----------|----------|----------|----------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|------------------------------------------------|---------------------|----------------------|------------------|-----------------------------------------------------------------------------|---------------------------------|
| LQFP64   | LQFP100  | LQFP144  | UFBGA176 | LQFP176  | VQFPN68 (2)                                   | Table LQFP100                                 | 10. WLCSP100                                  | STM32F722xx UFBGA176                          | UFBGA144                                      | and LQFP144                                   | LQFP176                                       | Pin name (function after reset) (1)            | Pin type            | ball I/O             | definition       | Alternate functions                                                         | Additional functions            |
| -        | 87       | 122      | B11      | 150      | -                                             | 87                                            | D6                                            | B11                                           | A8                                            | 122                                           | 150                                           | PD6                                            | I/O                 | FT                   | -                | SPI3_MOSI/I2S3_SD, SAI1_SD_A, USART2_RX, SDMMC2_CK, FMC_NWAIT, EVENTOUT     | -                               |
| -        | 88       | 123      | A11      | 151      | - (2)                                         | 88                                            | E6                                            | A11                                           | A9                                            | 123                                           | 151                                           | PD7                                            | I/O                 | FT                   | -                | USART2_CK SDMMC2_CMD, FMC_NE1, EVENTOUT                                     | -                               |
| DS11853  | - -      | 124      | C10      | 152      | - (2)                                         | -                                             | -                                             | C10                                           | E8                                            | 124                                           | 152                                           | PG9                                            | I/O                 | FT                   | -                | USART6_RX, QUADSPI_BK2_IO2, SAI2_FS_B, SDMMC2_D0, FMC_NE2/FMC_NCE, EVENTOUT | -                               |
| Rev 10 - | -        | 125      | B10      | 153      | -                                             | -                                             | -                                             | B10                                           | D8                                            | 125                                           | 153                                           | PG10                                           | I/O                 | FT                   | -                | SAI2_SD_B, SDMMC2_D1, FMC_NE3, EVENTOUT                                     | -                               |
| -        | -        | 126      | B9       | 154      | -                                             | -                                             | -                                             | B9                                            | C8                                            | 126                                           | 154                                           | PG11                                           | I/O                 | FT                   | -                | SDMMC2_D2, FMC_INT, EVENTOUT                                                | -                               |
| -        | -        | 127      | B8       | 155      | -                                             | -                                             | -                                             | B8                                            | B8                                            | 127                                           | 155                                           | PG12                                           | I/O                 | FT                   | -                | LPTIM1_IN1, USART6_RTS, SDMMC2_D3, FMC_NE4, EVENTOUT                        | -                               |

![Image](DS_stm32f722ic_artifacts/image_000103_508ac2618462b6ff30c2ea14ae31e7bdcc664d0c8219261694455a2f5eb54861.png)

![Image](DS_stm32f722ic_artifacts/image_000104_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

| LQFP64   | Pin number - STM32F722xx - LQFP100   |   Pin number - STM32F722xx - LQFP144 | Pin number - STM32F722xx - UFBGA176   |   Pin number - STM32F722xx - LQFP176 | Pin number - STM32F723xx - VQFPN68 (2)   | Pin number - STM32F723xx - LQFP100   | Pin number - STM32F723xx - WLCSP100   | Pin number - STM32F723xx - UFBGA176   | Pin number - STM32F723xx - UFBGA144   |   Pin number - STM32F723xx - LQFP144 |   Pin number - STM32F723xx - LQFP176 | Pin name (function after reset) (1) Pin   | type   | structure - I/O   | Notes   | Alternate functions                                                              | Additional functions   |
|----------|--------------------------------------|--------------------------------------|---------------------------------------|--------------------------------------|------------------------------------------|--------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|--------------------------------------|--------------------------------------|-------------------------------------------|--------|-------------------|---------|----------------------------------------------------------------------------------|------------------------|
| -        | -                                    |                                  128 | A8                                    |                                  156 | -                                        | -                                    | -                                     | A8                                    | D7                                    |                                  128 |                                  156 | PG13                                      | I/O    | FT                | -       | TRACED0, LPTIM1_OUT, USART6_CTS, FMC_A24, EVENTOUT                               | -                      |
| DS11853  | - -                                  |                                  129 | A7                                    |                                  157 | -                                        | -                                    | -                                     | A7                                    | C7                                    |                                  129 |                                  157 | PG14                                      | I/O    | FT                | -       | TRACED1, LPTIM1_ETR, USART6_TX, QUADSPI_BK2_IO3, FMC_A25, EVENTOUT               | -                      |
| -        | -                                    |                                  130 | D7                                    |                                  158 | -                                        | -                                    | -                                     | D7                                    | -                                     |                                  130 |                                  158 | VSS                                       | S      | -                 | -       | -                                                                                | -                      |
| Rev      | - -                                  |                                  131 | C7                                    |                                  159 | -                                        | -                                    | -                                     | C7                                    | F6                                    |                                  131 |                                  159 | VDD                                       | S      | -                 | -       | -                                                                                | -                      |
| 10 -     | -                                    |                                  132 | B7                                    |                                  160 | -                                        | -                                    | -                                     | B7                                    | B7                                    |                                  132 |                                  160 | PG15                                      | I/O    | FT                | -       | USART6_CTS, FMC_SDNCAS, EVENTOUT                                                 | -                      |
| 55       | 89                                   |                                  133 | A10                                   |                                  161 | -                                        | 89                                   | A6                                    | A10                                   | A7                                    |                                  133 |                                  161 | PB3 (JTDO/ TRACESWO)                      | I/O    | FT                | -       | JTDO/TRACESWO, TIM2_CH2, SPI1_SCK/I2S1_CK, SPI3_SCK/I2S3_CK, SDMMC2_D2, EVENTOUT | -                      |
| 56       | 90                                   |                                  134 | A9                                    |                                  162 | 59                                       | 90                                   | B7                                    | A9                                    | A6                                    |                                  134 |                                  162 | PB4 (NJTRST)                              | I/O    | FT                | -       | NJTRST, TIM3_CH1, SPI1_MISO, SPI3_MISO, SPI2_NSS/I2S2_WS, SDMMC2_D3, EVENTOUT    | -                      |

|                | 78/231 - STM32F722xx   | 78/231 - STM32F722xx   | 78/231 - STM32F722xx   | 78/231 - STM32F722xx   | 78/231 - STM32F722xx   | 78/231 - Pin number - STM32F723xx   | 78/231 - Pin number - STM32F723xx   | 78/231 - Pin number - STM32F723xx   | 78/231 - Pin number - STM32F723xx   | 78/231 - Pin number - STM32F723xx   | 78/231 - Pin name (function after reset) (1) LQFP176   | 78/231      | 78/231 - Pin type   | 78/231 - structure   | 78/231 - Notes   | 78/231 - Alternate functions                                                                    | 78/231 - Additional   | Pinouts             |
|----------------|------------------------|------------------------|------------------------|------------------------|------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|--------------------------------------------------------|-------------|---------------------|----------------------|------------------|-------------------------------------------------------------------------------------------------|-----------------------|---------------------|
| LQFP64         | LQFP100                | LQFP144                | UFBGA176               | LQFP176                | VQFPN68 (2)            | Table LQFP100                       | 10. WLCSP100                        | STM32F722xx UFBGA176                | UFBGA144                            | and LQFP144                         | Pin name (function after reset) (1) LQFP176            | STM32F723xx | Pin type            | ball I/O             | definition       | Alternate functions                                                                             | functions             | and pin description |
| 57             | 91                     | 135                    | A6                     | 163                    | 60                     | 91                                  | C7                                  | A6                                  | B6                                  | 135                                 | 163                                                    | PB5         | I/O                 | FT                   | (5)              | TIM3_CH2, I2C1_SMBA, SPI1_MOSI/I2S1_SD, SPI3_MOSI/I2S3_SD, OTG_HS_ULPI_D7, FMC_SDCKE1, EVENTOUT | -                     |                     |
| DS11853 Rev 58 | 92                     | 136                    | B6                     | 164                    | 61                     | 92                                  | D7                                  | B6                                  | C6                                  | 136                                 | 164                                                    | PB6         | I/O                 | FTf                  | -                | TIM4_CH1, I2C1_SCL, USART1_TX, QUAD SPI_BK1_NCS, FMC_SDNE1, EVENTOUT                            | -                     |                     |
| 59             | 93                     | 137                    | B5                     | 165                    | 62                     | 93                                  | B8                                  | B5                                  | D6                                  | 137                                 | 165                                                    | PB7         | I/O                 | FTf                  | -                | TIM4_CH2, I2C1_SDA, USART1_RX, FMC_NL, EVENTOUT                                                 | -                     |                     |
| 60             | 94                     | 138                    | D6                     | 166                    | 63                     | 94                                  | A7                                  | D6                                  | D5                                  | 138                                 | 166                                                    | BOOT        | I                   | B                    | -                | -                                                                                               | VPP                   |                     |
| 61             | 95                     | 139                    | A5                     | 167                    | 64                     | 95                                  | C8                                  | A5                                  | C5                                  | 139                                 | 167                                                    | PB8         | I/O                 | FTf                  | -                | TIM4_CH3, TIM10_CH1, I2C1_SCL, CAN1_RX, SDMMC2_D4, SDMMC1_D4, EVENTOUT                          | -                     | STM32F722xx         |
| 62             | 96                     | 140                    | B4                     | 168                    | 65                     | 96                                  | D8                                  | B4                                  | B5                                  | 140                                 | 168                                                    | PB9         | I/O                 | FTf                  | -                | TIM4_CH4, TIM11_CH1, I2C1_SDA, SPI2_NSS/I2S2_WS, CAN1_TX, SDMMC2_D5, SDMMC1_D5, EVENTOUT        | -                     | STM32F723xx         |

![Image](DS_stm32f722ic_artifacts/image_000105_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

DS11853 Rev 10

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|        | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number - STM32F722xx   | Pin number   | Pin number   | Pin number   | Pin number           | Pin number   | Pin number   | Pin number   |                                     |          |               |       |                                                                |                      |
|--------|----------------------------|----------------------------|----------------------------|----------------------------|--------------|--------------|--------------|----------------------|--------------|--------------|--------------|-------------------------------------|----------|---------------|-------|----------------------------------------------------------------|----------------------|
| LQFP64 | LQFP100                    | LQFP144                    | UFBGA176                   | LQFP176                    | VQFPN68 (2)  | LQFP100      | WLCSP100     | STM32F723xx UFBGA176 | UFBGA144     | LQFP144      | LQFP176      | Pin name (function after reset) (1) | Pin type | I/O structure | Notes | Alternate functions                                            | Additional functions |
| -      | 97                         | 141                        | A4                         | 169                        | 66           | 97           | E7           | A4                   | A5           | 141          | 169          | PE0                                 | I/O      | FT            | -     | TIM4_ETR, LPTIM1_ETR, UART8_Rx, SAI2_MCK_A, FMC_NBL0, EVENTOUT | -                    |
| -      | 98                         | 142                        | A3                         | 170                        | - (2)        | 98           | B9           | A3                   | A4           | 142          | 170          | PE1                                 | I/O      | FT            | -     | LPTIM1_IN2, UART8_Tx, FMC_NBL1, EVENTOUT                       | -                    |
| 63     | 99                         | -                          | D5                         | -                          | - (2)        | 99           | A8           | D5                   | E6           | -            | -            | VSS                                 | S        | -             | -     | -                                                              | -                    |
| -      | -                          | 143                        | C6                         | 171                        | 67           | -            | -            | C6                   | E5           | 143          | 171          | PDR_ON                              | S        | -             | -     | -                                                              | -                    |
| 64     | 100                        | 144                        | C5                         | 172                        | -            | 100          | A9           | C5                   | F5           | 144          | 172          | VDD                                 | S        | -             | -     | -                                                              | -                    |
| -      | -                          | -                          | D4                         | 173                        | 68           | -            | -            | D4                   | -            | -            | 173          | PI4                                 | I/O      | FT            | -     | TIM8_BKIN, SAI2_MCK_A, FMC_NBL2, EVENTOUT                      | -                    |
| -      | -                          | -                          | C4                         | 174                        | -            | -            | -            | C4                   | -            | -            | 174          | PI5                                 | I/O      | FT            | -     | TIM8_CH1, SAI2_SCK_A, FMC_NBL3, EVENTOUT                       | -                    |
| -      | -                          | -                          | C3                         | 175                        | -            | -            | -            | C3                   | -            | -            | 175          | PI6                                 | I/O      | FT            | -     | TIM8_CH2, SAI2_SD_A, FMC_D28, EVENTOUT                         | -                    |

![Image](DS_stm32f722ic_artifacts/image_000106_4d5b02ef182b52d0ad31860d56cd967d747c9cd96e21f5acabfb0130f2087303.png)

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|                   |                   |                   |                   |                   |                   |                   |                   |                   |                   |                   |                   |                                     |                   |                   |                   |                                        |                   |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------------------------|-------------------|-------------------|-------------------|----------------------------------------|-------------------|
| 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number                   | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number | 80/231 Pin number                      | 80/231 Pin number |
|                   | STM32F722xx       | STM32F722xx       | STM32F722xx       | STM32F722xx       | STM32F723xx       | STM32F723xx       | STM32F723xx       | STM32F723xx       | STM32F723xx       | STM32F723xx       | STM32F723xx       | Pin name (function after reset) (1) | Pin type          | structure         | Notes             | Alternate functions                    | Additional        |
|                   | LQFP64 LQFP100    | LQFP144           | UFBGA176          | LQFP176           | VQFPN68 (2)       | LQFP100           | WLCSP100          | UFBGA176          |                   | UFBGA144          | LQFP144 LQFP176   | Pin name (function after reset) (1) | Pin type          | I/O               |                   |                                        | functions         |
|                   | - -               | -                 | C2                | 176               | -                 | -                 | -                 | C2                | -                 | -                 | 176               | PI7                                 | I/O               | FT                | -                 | TIM8_CH3, SAI2_FS_A, FMC_D29, EVENTOUT | -                 |
|                   | - -               | -                 | F6                | -                 | -                 | -                 | -                 | F6                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               |                   | - F7              | -                 | -                 | -                 | -                 | F7                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | -                 | -                 | - F8              | -                 | -                 | -                 | -                 | F8                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | DS11853 - -       |                   | -                 | F9 -              | -                 | -                 | -                 | F9                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               |                   | - F10             | -                 | -                 | -                 | -                 | F10               | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | Rev - -           |                   | - G6              | -                 | -                 | -                 | -                 | G6                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | 10 - -            |                   | -                 | G7 -              | -                 | -                 | -                 | G7                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               |                   | - G8              | -                 | -                 | -                 | -                 | G8                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               | -                 | G9                | -                 | -                 | -                 | -                 | G9                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | -                 | -                 | -                 | G10 -             | -                 | -                 | -                 | G10               | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               | -                 | H6                | -                 | -                 | -                 | -                 | H6                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               | -                 |                   | H7 -              | -                 | -                 | -                 | H7                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               | -                 | H8                | -                 | -                 | -                 | -                 | H8                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               |                   | - H9              | -                 | -                 | -                 | -                 | H9                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | - -               |                   | -                 | H10 -             | -                 | -                 | -                 | H10               | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | -                 | -                 | - J6              | -                 | -                 | -                 | -                 | J6                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |
|                   | -                 | -                 | -                 | J7 -              | -                 | -                 | -                 | J7                | -                 | -                 | -                 | VSS                                 | S                 | -                 | -                 | -                                      | -                 |

![Image](DS_stm32f722ic_artifacts/image_000107_ad133f49501059759bcfe088a6a0e0dd41131f1626ce5f1d71e5d5fe3b045cb9.png)

DS11853 Rev 10

Table 10. STM32F722xx and STM32F723xx pin and ball definition (continued)

|        |         |         |          |         | STM32F722xx STM32F723xx   | STM32F722xx STM32F723xx   | STM32F722xx STM32F723xx   | STM32F722xx STM32F723xx   | STM32F722xx STM32F723xx   | STM32F722xx STM32F723xx      | Pin name after type   | structure   | Notes   |                     |                      |
|--------|---------|---------|----------|---------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|------------------------------|-----------------------|-------------|---------|---------------------|----------------------|
| LQFP64 | LQFP100 | LQFP144 | UFBGA176 | LQFP176 | Pin VQFPN68 (2)           | number LQFP100            | WLCSP100                  | UFBGA176                  | UFBGA144 LQFP144          | (function reset) (1) LQFP176 | Pin                   | structure   | Notes   | Alternate functions | Additional functions |
| -      | -       | -       | J8       | -       | -                         | -                         | -                         | J8                        | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |
| -      | -       | -       | J9       | -       | -                         | -                         | -                         | J9                        | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |
| -      | -       | -       | J10      | -       | -                         | -                         | -                         | J10                       | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |
| -      | -       | -       | K6       | -       | -                         | -                         | -                         | K6                        | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |
| -      | -       | -       | K7       | -       | -                         | -                         | -                         | K7                        | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |
| -      | -       | -       | K8       | -       | -                         | -                         | -                         | K8                        | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |
| -      | -       | -       | K9       | -       | -                         | -                         | -                         | K9                        | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |
| -      | -       | -       | K10      | -       | -                         | -                         | -                         | K10                       | - -                       | - VSS                        | S                     | -           | -       | -                   | -                    |

1. Function availability depends on the chosen device.

2. NC (not connected) pins are not bonded. To prevent additional current consumption during low-power modes, these pins must be configured in software as push-pull outputs and explicitly driven low by setting their corresponding output data register bits to 0.

The affected pins are: PE0, PE1, PE2, PE3, PE4, PE5, PE6, PE7, PE8, PE9, PE10, PE11, PE12, PE13, PE14, PE15, PC5, PD0, PD1, PD4, PD5, PD6, PD7, PD11, PD12, PD13, PD14, and PD15.

3. PC13, PC14, PC15 and PI8 are supplied through the power switch. Since the switch only sinks a limited amount of current (3 mA), the use of GPIOs PC13 to PC15 and PI8 in output mode is limited:
- The speed should not exceed 2 MHz with a maximum load of 30 pF.
- These I/Os must not be used as a current source (e.g. to drive an LED).
4. Main function after the first backup domain power-up. Later on, it depends on the contents of the RTC registers even after reset (because these registers are not reset by the main reset).
5. ULPI signals not available on the STM32F723xx devices.
6. If the device is in regulator OFF/internal reset ON mode (BYPASS\_REG pin is set to VDD), then PA0 is used as an internal reset (active low).

Table 11. FMC pin definition

| Pin name   | NOR/PSRAM/ SRAM   | NOR/PSRAM Mux   | NAND16   | SDRAM   |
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

![Image](DS_stm32f722ic_artifacts/image_000108_a2147765031310b52e51f076b36c1103314b8c83e8fc3fb77727cbc5f8840967.png)

![Image](DS_stm32f722ic_artifacts/image_000109_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

Table 11. FMC pin definition (continued)

| Pin name   | NOR/PSRAM/ SRAM   | NOR/PSRAM Mux   | NAND16   | SDRAM   |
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

98

Table 11. FMC pin definition (continued)

| Pin name   | NOR/PSRAM/ SRAM   | NOR/PSRAM Mux   | NAND16   | SDRAM   |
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

![Image](DS_stm32f722ic_artifacts/image_000110_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000111_8d87272da26221d8a52ac576891a1f17d84c701c72a8ade79b39d2b15819d8da.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping

|            | AF0                     | AF1       | AF2                               | AF3                      | AF4                                          | AF5                                              | AF6                                                            | AF7                                               | AF8                                              | AF9                                                 | AF10                     | AF11                                 | AF12           | AF13   | AF14   | AF15      |
|------------|-------------------------|-----------|-----------------------------------|--------------------------|----------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|----------------|--------|--------|-----------|
| Port       | SYS I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS | DCMI/ LCD/ DSI |        | LCD    | SYS       |
| PA0        | - TIM2_ CH1/ TIM2_ ETR  | TIM5_ CH1 | TIM8_ ETR                         | -                        | -                                            | -                                                | USART2_ CTS                                                    | UART4_ TX                                         | -                                                | SAI2_ SD_B                                          | -                        | -                                    | -              |        | -      | EVENT OUT |
| PA1        | - TIM2_ CH2             | TIM5_ CH2 | -                                 | -                        | -                                            | -                                                | USART2_ RTS                                                    | UART4_ RX                                         | QUADSPI_ BK1_IO3                                 | SAI2_ MCLK_B                                        | -                        | -                                    | -              |        | -      | EVENT OUT |
| PA2        | - TIM2_ CH3             | TIM5_ CH3 | TIM9_ CH1                         | -                        | -                                            | -                                                | USART2_ TX                                                     | SAI2_ SCK_B                                       | -                                                | -                                                   | -                        | -                                    | -              |        | -      | EVENT OUT |
| PA3        | - TIM2_ CH4             | TIM5_ CH4 | TIM9_ CH2                         | -                        | -                                            | -                                                | USART2_ RX                                                     | -                                                 | -                                                | OTG_HS_ ULPI_D0                                     | -                        | -                                    | -              |        | -      | EVENT OUT |
| Port A PA4 | - -                     | -         | -                                 | -                        | SPI1_ NSS/ I2S1_WS                           | SPI3_ NSS/ I2S3_WS                               | USART2_ CK                                                     | -                                                 | -                                                | -                                                   | -                        | OTG_ HS_ SOF                         | -              |        | -      | EVENT OUT |
| PA5        | - TIM2_ CH1/ TIM2_ ETR  | -         | TIM8_ CH1N                        | -                        | SPI1_ SCK/ I2S1_CK                           | -                                                | -                                                              | -                                                 | -                                                | OTG_HS_ ULPI_CK                                     | -                        | -                                    | -              |        | -      | EVENT OUT |
| PA6        | - TIM1_ BKIN            | TIM3_ CH1 | TIM8_ BKIN                        | -                        | SPI1_ MISO                                   | -                                                | -                                                              | -                                                 | TIM13_ CH1                                       | -                                                   | -                        | -                                    | -              |        | -      | EVENT OUT |
| PA7        | - TIM1_ CH1N            | TIM3_ CH2 | TIM8_ CH1N                        | -                        | SPI1_ MOSI/ I2S1_SD                          | -                                                | -                                                              | -                                                 | TIM14_ CH1                                       | -                                                   | -                        | FMC_ SDNWE                           | -              |        | -      | EVENT OUT |
| PA8        | MCO1 TIM1_ CH1          | -         | TIM8_ BKIN2                       | I2C3_ SCL                | -                                            | -                                                | USART1_ CK                                                     | -                                                 | -                                                | OTG_FS_ SOF                                         | -                        | -                                    | -              |        | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000112_1ee97f81f357a91f5e700e13d4f9c230b543def28a414fc15696bff742e87427.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|           | AF0                       | AF1       | AF2                               | AF3                      | AF4                                          | AF5                                              | AF6                                                            | AF7                                               | AF8                                              | AF9                                                 | AF10                     | AF11                                 | AF12 AF13      | AF14   | AF15      |
|-----------|---------------------------|-----------|-----------------------------------|--------------------------|----------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|----------------|--------|-----------|
| Port      | SYS I2C4/ UART5/ TIM1/2   | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS | DCMI/ LCD/ DSI | LCD    | SYS       |
| PA9       | - TIM1_ CH2               | -         | -                                 | I2C3_ SMBA               | SPI2_ SCK/ I2S2_CK                           | -                                                | USART1_ TX                                                     | -                                                 | -                                                | -                                                   | -                        | -                                    | -              | -      | EVENT OUT |
| PA10      | - TIM1_ CH3               | -         | -                                 | -                        | -                                            | -                                                | USART1_ RX                                                     | -                                                 | -                                                | OTG_ FS_ID                                          | -                        | -                                    | -              | -      | EVENT OUT |
| PA11      | - TIM1_ CH4               | -         | -                                 | -                        | -                                            | -                                                | USART1_ CTS                                                    | -                                                 | CAN1_RX                                          | OTG_ FS_DM                                          | -                        | -                                    | -              | -      | EVENT OUT |
| A PA12    | - TIM1_ ETR               | -         | -                                 | -                        | -                                            | -                                                | USART1_ RTS                                                    | SAI2_ FS_B                                        | CAN1_TX                                          | OTG_ FS_DP                                          | -                        | -                                    | -              | -      | EVENT OUT |
| Port PA13 | JTMS- SWDI O -            | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | -                                    | -              | -      | EVENT OUT |
| PA14      | JTCK- SWCL K -            | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | -                                    | -              | -      | EVENT OUT |
| PA15      | JTDI TIM2_ CH1/ TIM2_ ETR | -         | -                                 | -                        | SPI1_ NSS/ I2S1_WS                           | SPI3_ NSS/ I2S3_WS                               | -                                                              | UART4_ RTS                                        | -                                                | -                                                   | -                        | -                                    | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000113_2bd578834027f798126e19340562d95ef563fb8f5b9045d6b3a050168adcef3c.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|          | AF0             | AF1                 | AF2                  | AF3                               | AF4                      | AF5                                                                                           | AF6                           | AF7                                                            | AF8                                               | AF9                                              | AF10                                                                         | AF11                                 | AF12        | AF13           | AF14   | AF15      |
|----------|-----------------|---------------------|----------------------|-----------------------------------|--------------------------|-----------------------------------------------------------------------------------------------|-------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|------------------------------------------------------------------------------|--------------------------------------|-------------|----------------|--------|-----------|
| Port     | SYS             | I2C4/ UART5/ TIM1/2 | TIM3/ 4/5            | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM |                               | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS |             | DCMI/ LCD/ DSI | LCD    | SYS       |
| PB0      | -               | TIM1_ CH2N          | TIM3_ CH3            | TIM8_ CH2N                        | -                        | -                                                                                             | -                             | -                                                              | UART4_ CTS                                        | -                                                | OTG_HS_ ULPI_D1                                                              | -                                    | -           | -              | -      | EVENT OUT |
| PB1      | -               | TIM1_ CH3N          | TIM3_ CH4 TIM8_ CH3N | -                                 | -                        |                                                                                               | -                             | -                                                              | -                                                 | - OTG_HS_ ULPI_D2                                | -                                                                            |                                      | -           | -              | -      | EVENT OUT |
| PB2      | -               | - -                 | -                    | -                                 |                          | -                                                                                             | SAI1_ SD_A                    | SPI3_ MOSI/ I2S3_SD -                                          |                                                   | QUADSPI_ CLK                                     | -                                                                            | -                                    | -           | -              | -      | EVENT OUT |
| PB3      | JTDO/ TRAC ESWO | TIM2_ CH2           | -                    | -                                 | -                        | SPI1_ SCK/ I2S1_CK                                                                            | SPI3_ SCK/ I2S3_CK            | - -                                                            |                                                   | -                                                | SDMMC2_ D2                                                                   | -                                    | - -         |                | -      | EVENT OUT |
| B PB4    | NJTR ST         | -                   | TIM3_ CH1            | -                                 | -                        | SPI1_ MISO                                                                                    | SPI3_ MISO SPI2_ NSS/ I2S2_WS | -                                                              |                                                   | -                                                | SDMMC2_ D3                                                                   | -                                    | - -         |                | -      | EVENT OUT |
| Port PB5 | -               | -                   | TIM3_ CH2            | -                                 | I2C1_SM BA               | SPI1_ MOSI/ I2S1_SD                                                                           | SPI3_ MOSI/ I2S3_SD           | -                                                              | -                                                 | -                                                | OTG_HS_ ULPI_D7                                                              | -                                    | FMC_S DCKE1 | -              | -      | EVENT OUT |
| PB6      | -               | - TIM4_ CH1         |                      | -                                 | I2C1_ SCL                | -                                                                                             | - USART1_                     | TX                                                             | -                                                 | -                                                | QUADSPI_ BK1_ NCS                                                            | -                                    | FMC_S DNE1  | -              | -      | EVENT OUT |
| PB7      | -               | -                   | TIM4_ CH2 -          | I2C1_ SDA                         |                          | -                                                                                             | - USART1_ RX                  |                                                                | -                                                 | -                                                | -                                                                            | -                                    | FMC_ NL     | -              | -      | EVENT OUT |
| PB8      | -               | - TIM4_ CH3         | TIM10_ CH1           | I2C1_ SCL                         | -                        |                                                                                               | -                             | -                                                              | -                                                 | CAN1_RX                                          | SDMMC2_ D4                                                                   | -                                    | SDMMC 1_D4  | -              | -      | EVENT OUT |
| PB9      | -               | - TIM4_ CH4         | TIM11_ CH1           | I2C1_ SDA                         | SPI2_ NSS/ I2S2_WS       | -                                                                                             |                               | -                                                              | -                                                 | CAN1_TX                                          | SDMMC2_ D5                                                                   | -                                    | SDMMC 1_D5  | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000114_1ee97f81f357a91f5e700e13d4f9c230b543def28a414fc15696bff742e87427.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|            | AF0                     | AF1        | AF2                               | AF3        | AF4                      | AF5                                                                                           | AF6        | AF7                                                      | AF8                                               | AF9                                              | AF10                                                | AF11                                                          | AF12        | AF13           | AF14   | AF15      |
|------------|-------------------------|------------|-----------------------------------|------------|--------------------------|-----------------------------------------------------------------------------------------------|------------|----------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|---------------------------------------------------------------|-------------|----------------|--------|-----------|
| Port       | SYS I2C4/ UART5/ TIM1/2 | TIM3/ 4/5  | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC |            | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPDIF      | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS |             | DCMI/ LCD/ DSI | LCD    | SYS       |
| PB10       | -                       | TIM2_ CH3  | -                                 | -          | I2C2_ SCL                | SPI2_ SCK/ I2S2_CK                                                                            | -          | USART3_ TX                                               | -                                                 | -                                                | OTG_HS_ ULPI_D3                                     | -                                                             | -           | -              | -      | EVENT OUT |
| PB11       | -                       | TIM2_ CH4  | -                                 | -          | I2C2_ SDA                | -                                                                                             | -          | USART3_ RX                                               | -                                                 | - OTG_HS_ ULPI_D4                                |                                                     | -                                                             | -           | -              | -      | EVENT OUT |
| B PB12     | -                       | TIM1_ BKIN | -                                 | -          | I2C2_ SMBA               | SPI2_ NSS/ I2S2_WS                                                                            | -          | USART3_ CK                                               | -                                                 | -                                                | OTG_HS_ ULPI_D5                                     | -                                                             | OTG_ HS_ID  | -              | -      | EVENT OUT |
| Port PB13  | -                       | TIM1_ CH1N | -                                 | -          | -                        | SPI2_ SCK/ I2S2_CK                                                                            | -          | USART3_ CTS                                              | -                                                 | -                                                | OTG_HS_ ULPI_D6                                     | -                                                             | -           | -              | -      | EVENT OUT |
| PB14       | -                       | TIM1_ CH2N | -                                 | TIM8_ CH2N | -                        | SPI2_ MISO                                                                                    | -          | USART3_ RTS                                              | -                                                 | TIM12_ CH1                                       | SDMMC2_ D0                                          | -                                                             | OTG_ HS_DM  | -              | -      | EVENT OUT |
| PB15       | RTC_ REFIN              | TIM1_ CH3N | -                                 | TIM8_ CH3N | -                        | SPI2_ MOSI/ I2S2_SD                                                                           | -          | -                                                        | -                                                 | TIM12_ CH2                                       | SDMMC2_ D1                                          | -                                                             | OTG_* HS_DP | -              | -      | EVENT OUT |
| PC0        | -                       | -          | -                                 | -          | -                        | -                                                                                             | -          | -                                                        | SAI2_ FS_B                                        | OTG_HS_ DBG[0]                                   | OTG_HS_ ULPI_STP                                    | -                                                             | FMC_S DNWE  | -              | -      | EVENT OUT |
| Port C PC1 | TRAC ED0                | -          | -                                 | -          | - SPI2_ MOSI/ I2S2_SD    |                                                                                               | SAI1_ SD_A | -                                                        | -                                                 | OTG_HS_ DBG[1]                                   | -                                                   | -                                                             | -           | -              | -      | EVENT OUT |
| PC2        | -                       | -          | -                                 | -          | -                        | SPI2_ MISO                                                                                    | -          | -                                                        | -                                                 | OTG_HS_ DBG[2]                                   | OTG_HS_ ULPI_DIR                                    | -                                                             | FMC_ SDNE0  | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000115_2d92d83eb10bbe54d29bd1b8a067866a002dfa1c32f5db662b77197edae5d686.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|          | AF0                     | AF1       | AF2                               | AF3       | AF4                      | AF5                                          | AF6                                              | AF7                                                            | AF8                                               | AF9                                              | AF10                                                | AF11                                            | AF12          | AF13           | AF14   | AF15      |
|----------|-------------------------|-----------|-----------------------------------|-----------|--------------------------|----------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|-------------------------------------------------|---------------|----------------|--------|-----------|
| Port     | SYS I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC |           | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH FMC/ SDMM C1/ OTG2_ FS | UART7/ MDIOS/ | DCMI/ LCD/ DSI | LCD    | SYS       |
| PC3      | - -                     | -         |                                   | -         | -                        | SPI2_ MOSI/ I2S2_SD                          | -                                                | -                                                              | -                                                 | OTG_HS_ DBG[3]                                   | OTG_HS_ ULPI_NXT                                    | -                                               | FMC_S DCKE0   | -              | -      | EVENT OUT |
| PC4      | -                       | -         | -                                 | -         | -                        | I2S1_ MCK                                    | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                                               | FMC_S DNE0    | -              | -      | EVENT OUT |
| PC5      | -                       | - -       |                                   | -         | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                                               | FMC_S DCKE0   | -              | -      | EVENT OUT |
| PC6      | -                       | -         | TIM3_ CH1                         | TIM8_ CH1 | -                        | I2S2_ MCK                                    | -                                                | -                                                              | USART6 _TX                                        | -                                                | SDMMC2_ D6                                          | -                                               | SDMMC 1_D6    | -              | -      | EVENT OUT |
| C PC7    | -                       | -         | TIM3_ CH2                         | TIM8_ CH2 | -                        | -                                            | I2S3_MC K                                        | -                                                              | USART6 _RX                                        | -                                                | SDMMC2_ D7                                          | -                                               | SDMMC 1_D7    | -              | -      | EVENT OUT |
| Port PC8 | TRAC ED1                | -         | TIM3_ CH3                         | TIM8_ CH3 | -                        | -                                            | -                                                | UART5_ RTS                                                     | USART6 _CK                                        | -                                                | -                                                   | -                                               | SDMMC 1_D0    | -              | -      | EVENT OUT |
| PC9      | MCO2                    | -         | TIM3_ CH4                         | TIM8_ CH4 | I2C3_ SDA                | I2S_CKIN                                     | -                                                | UART5_ CTS                                                     | -                                                 | QUADSPI_ BK1_IO0                                 | -                                                   | -                                               | SDMMC 1_D1    | -              | -      | EVENT OUT |
| PC10     | -                       | - -       | -                                 |           | -                        | -                                            | SPI3_ SCK/ I2S3_CK                               | USART3_ TX                                                     | UART4_ TX                                         | QUADSPI_ BK1_IO1                                 | -                                                   | -                                               | SDMMC 1_D2    | -              | -      | EVENT OUT |
| PC11     | -                       | - -       | -                                 |           | -                        | -                                            | SPI3_ MISO                                       | USART3_ RX                                                     | UART4_ RX                                         | QUADSPI_ BK2_NCS                                 | -                                                   | -                                               | SDMMC 1_D3    | -              | -      | EVENT OUT |
| PC12     | TRAC ED3                | - -       | -                                 |           | -                        | -                                            | SPI3_ MOSI/ I2S3_SD                              | USART3_ CK                                                     | UART5_ TX                                         | -                                                | -                                                   | -                                               | SDMMC 1_CK    | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000116_508ac2618462b6ff30c2ea14ae31e7bdcc664d0c8219261694455a2f5eb54861.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

| AF0           | AF1                 | AF2       | AF3                               | AF4                      |                                              | AF5 AF6                                          | AF7                                                            | AF8                                               | AF9                                              | AF10                                                | AF11                     | AF12                                 |                | AF13   | AF14 AF15   |
|---------------|---------------------|-----------|-----------------------------------|--------------------------|----------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|----------------|--------|-------------|
| Port SYS      | I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS | DCMI/ LCD/ DSI | LCD    | SYS         |
| PC13 -        | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | -                                    | -              | -      | EVENT OUT   |
| Port C PC14 - | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | -                                    | -              | -      | EVENT OUT   |
| PC15 -        | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | -                                    | -              | -      | EVENT OUT   |
| PD0 -         | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | CAN1_RX                                          | -                                                   | -                        | FMC_ D2                              | -              | -      | EVENT OUT   |
| PD1 -         | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | CAN1_TX                                          | -                                                   | -                        | FMC_ D3                              | -              | -      | EVENT OUT   |
| PD2 TRAC ED2  | -                   | TIM3_ ETR | -                                 | -                        | -                                            | -                                                | -                                                              | UART5_ RX                                         | -                                                | -                                                   | -                        | SDMMC 1_CMD                          | -              | -      | EVENT OUT   |
| Port D PD3 -  | -                   | -         | -                                 | -                        | SPI2_ SCK/ I2S2_CK                           | -                                                | USART2_ CTS                                                    | -                                                 | -                                                | -                                                   | -                        | FMC_ CLK                             | -              | -      | EVENT OUT   |
| PD4 -         | -                   | -         | -                                 | -                        | -                                            | -                                                | USART2_ RTS                                                    | -                                                 | -                                                | -                                                   | -                        | FMC_ NOE                             | -              | -      | EVENT OUT   |
| PD5 -         | -                   | -         | -                                 | -                        | -                                            | -                                                | USART2_ TX                                                     | -                                                 | -                                                | -                                                   | -                        | FMC_ NWE                             | -              | -      | EVENT OUT   |
| PD6 -         | -                   | -         | -                                 | -                        | SPI3_ MOSI/ I2S3_SD                          | SAI1_ SD_A                                       | USART2_ RX                                                     | -                                                 | -                                                | -                                                   | SDMM C2_C K              | FMC_ NWAIT                           | -              | -      | EVENT OUT   |

![Image](DS_stm32f722ic_artifacts/image_000117_8d87272da26221d8a52ac576891a1f17d84c701c72a8ade79b39d2b15819d8da.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|             | AF0   | AF1                           | AF2         | AF3                               | AF4                                                                   | AF5                                              | AF6                                                            | AF7                                               | AF8 AF9                                          | AF10                                                                         | AF11                                 | AF12               | AF13           | AF14   | AF15      |
|-------------|-------|-------------------------------|-------------|-----------------------------------|-----------------------------------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|------------------------------------------------------------------------------|--------------------------------------|--------------------|----------------|--------|-----------|
| Port        | SYS   | I2C4/ UART5/ TIM1/2 TIM3/ 4/5 |             | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS |                    | DCMI/ LCD/ DSI | LCD    | SYS       |
| PD7         | -     | - -                           | -           | -                                 | -                                                                     | -                                                | USART2_ CK                                                     | -                                                 | -                                                | -                                                                            | SDMM C2_C MD                         | FMC_ NE1           | -              | -      | EVENT OUT |
| PD8         | -     | - -                           | -           | -                                 | -                                                                     | -                                                | USART3_ TX                                                     | -                                                 | -                                                | -                                                                            | -                                    | FMC_ D13           | -              | -      | EVENT OUT |
| PD9         | -     | - -                           | -           | -                                 | -                                                                     | -                                                | USART3_ RX                                                     | -                                                 | -                                                | -                                                                            | -                                    | FMC_ D14           | -              | -      | EVENT OUT |
| PD10        | -     | - -                           | -           | -                                 | -                                                                     | -                                                | USART3_ CK                                                     | -                                                 | -                                                | -                                                                            | -                                    | FMC_ D15           | -              | -      | EVENT OUT |
| Port D PD11 | -     | - -                           | -           | -                                 | -                                                                     | -                                                | USART3_ CTS                                                    | -                                                 | QUADSPI_ BK1_IO0                                 | SAI2_ SD_A                                                                   | -                                    | FMC_ A16/ FMC_ CLE | -              | -      | EVENT OUT |
| PD12        | -     | - TIM4_ CH1                   | LPTIM1 _IN1 | -                                 | -                                                                     | -                                                | USART3_ RTS                                                    | -                                                 | QUADSPI_ BK1_IO1                                 | SAI2_ FS_A                                                                   | -                                    | FMC_ A17/ FMC_ ALE | -              | -      | EVENT OUT |
| PD13        | -     | - TIM4_ CH2                   | LPTIM1 _OUT | -                                 | -                                                                     | -                                                | -                                                              | -                                                 | QUADSPI_ BK1_IO3                                 | SAI2_ SCK_A                                                                  | -                                    | FMC_ A18           | -              | -      | EVENT OUT |
| PD14        | -     | - TIM4_ CH3                   | -           | -                                 | -                                                                     | -                                                | -                                                              | UART8_ CTS                                        | -                                                | -                                                                            | -                                    | FMC_ D0            | -              | -      | EVENT OUT |
| PD15        | -     | - TIM4_ CH4                   | -           | -                                 | -                                                                     | -                                                | -                                                              | UART8_ RTS                                        | -                                                | -                                                                            | -                                    | FMC_ D1            | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000118_1ee97f81f357a91f5e700e13d4f9c230b543def28a414fc15696bff742e87427.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|            | AF0          | AF1                 | AF2       | AF3                               | AF4                      | AF5 AF6                                                                                       | AF7                                                            | AF8                                               | AF9                                              | AF10                                                | AF11                                                   | AF12      | AF13           | AF14   | AF15      |
|------------|--------------|---------------------|-----------|-----------------------------------|--------------------------|-----------------------------------------------------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------------------------------------|-----------|----------------|--------|-----------|
| Port       | SYS          | I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH FMC/ SDMM C1/ MDIOS/ OTG2_ FS | UART7/    | DCMI/ LCD/ DSI | LCD    | SYS       |
| PE0        | -            | -                   | TIM4_ ETR | LPTIM1 _ETR                       | -                        | - -                                                                                           | -                                                              | UART8_ RX                                         | -                                                | SAI2_ MCLK_A                                        | -                                                      | FMC_ NBL0 | -              | -      | EVENT OUT |
| PE1        | -            | -                   | -         | LPTIM1 _IN2                       | -                        | - -                                                                                           | -                                                              | UART8_ TX                                         | -                                                | -                                                   | -                                                      | FMC_ NBL1 | -              | -      | EVENT OUT |
| PE2        | TRAC ECLK    | - -                 |           | -                                 | - SPI4_ SCK              | SAI1_ MCLK_A                                                                                  | -                                                              | -                                                 | QUADSPI_ BK1_IO2                                 | -                                                   | -                                                      | FMC_ A23  | -              | -      | EVENT OUT |
| PE3        | TRAC ED0     | -                   | -         | -                                 | -                        | - SAI1_ SD_B                                                                                  | -                                                              | -                                                 | -                                                | -                                                   | -                                                      | FMC_ A19  | -              | -      | EVENT OUT |
| PE4        | TRAC ED1     | - -                 | -         |                                   | -                        | SPI4_ NSS SAI1_ FS_A                                                                          | -                                                              | -                                                 | -                                                | -                                                   | -                                                      | FMC_ A20  | -              | -      | EVENT OUT |
| Port E PE5 | TRAC ED2     | -                   | - CH1     | TIM9_                             | - SPI4_ MISO             | SAI1_ SCK_A                                                                                   | -                                                              | -                                                 | -                                                | -                                                   | -                                                      | FMC_ A21  | -              | -      | EVENT OUT |
| PE6        | TRAC ED3     | TIM1_ BKIN2 -       | TIM9_ CH2 |                                   | - SPI4_ MOSI             | SAI1_ SD_A                                                                                    | -                                                              | -                                                 | -                                                | SAI2_ MCLK_B                                        | -                                                      | FMC_ A22  | -              | -      | EVENT OUT |
| PE7        | -            | TIM1_ ETR -         | -         | -                                 | -                        | -                                                                                             | -                                                              | UART7_ RX                                         | -                                                | QUADSPI_ BK2_IO0                                    | -                                                      | FMC_ D4   | -              | -      | EVENT OUT |
| PE8        | - TIM1_ CH1N | -                   | -         | -                                 | -                        | -                                                                                             | -                                                              | UART7_ TX                                         | -                                                | QUADSPI_ BK2_IO1                                    | -                                                      | FMC_ D5   | -              | -      | EVENT OUT |
| PE9        | -            | TIM1_ CH1 -         | -         | -                                 | -                        | -                                                                                             | -                                                              | UART7_ RTS                                        | -                                                | QUADSPI_ BK2_IO2                                    | -                                                      | FMC_ D6   | -              | -      | EVENT OUT |
| PE10       | -            | TIM1_ CH2N -        | -         | -                                 | -                        | -                                                                                             | -                                                              | UART7_ CTS                                        | -                                                | QUADSPI_ BK2_IO3                                    | -                                                      | FMC_ D7   | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000119_b238e082758f992367269f7dcdc1f7c2e3c7a627bd9819e6fa3423cc41dc813c.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

| AF0           | AF1                 | AF2       | AF3                               | AF4                      | AF5                                          | AF6                                              | AF7                                                            | AF8                                               | AF9                                              | AF10                                                | AF11                     | AF12                                 |                | AF13   | AF14   | AF15      |
|---------------|---------------------|-----------|-----------------------------------|--------------------------|----------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|----------------|--------|--------|-----------|
| Port SYS      | I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS | DCMI/ LCD/ DSI |        | LCD    | SYS       |
| PE11 -        | TIM1_ CH2           | -         | -                                 | -                        | SPI4_ NSS                                    | -                                                | -                                                              | -                                                 | -                                                | SAI2_ SD_B                                          | -                        | FMC_ D8                              | -              |        | -      | EVENT OUT |
| PE12 -        | TIM1_ CH3N          | -         | -                                 | -                        | SPI4_ SCK                                    | -                                                | -                                                              | -                                                 | -                                                | SAI2_ SCK_B                                         | -                        | FMC_ D9                              | -              |        | -      | EVENT OUT |
| Port E PE13 - | TIM1_ CH3           | -         | -                                 | -                        | SPI4_ MISO                                   | -                                                | -                                                              | -                                                 | -                                                | SAI2_ FS_B                                          | -                        | FMC_ D10                             | -              |        | -      | EVENT OUT |
| PE14 -        | TIM1_ CH4           | -         | -                                 | -                        | SPI4_ MOSI                                   | -                                                | -                                                              | -                                                 | -                                                | SAI2_ MCLK_B                                        | -                        | FMC_ D11                             | -              |        | -      | EVENT OUT |
| PE15 -        | TIM1_ BKIN          | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | FMC_ D12                             | -              |        | -      | EVENT OUT |
| PF0 -         | -                   | -         | -                                 | I2C2_ SDA                | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | FMC_ A0                              | -              |        | -      | EVENT OUT |
| PF1 -         | -                   | -         | -                                 | I2C2_ SCL                | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | FMC_ A1                              | -              |        | -      | EVENT OUT |
| PF2 -         | -                   | -         | -                                 | I2C2_ SMBA               | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | FMC_ A2                              | -              |        | -      | EVENT OUT |
| Port F PF3 -  | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | FMC_ A3                              | -              |        | -      | EVENT OUT |
| PF4 -         | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | FMC_ A4                              | -              |        | -      | EVENT OUT |
| PF5 -         | -                   | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        | FMC_ A5                              | -              |        | -      | EVENT OUT |
| PF6 -         | -                   | -         | TIM10_ CH1                        | -                        | SPI5_ NSS                                    | SAI1_ SD_B                                       | -                                                              | UART7_ RX                                         | QUADSPI_ BK1_IO3                                 | -                                                   | -                        | -                                    | -              |        | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000120_1ee97f81f357a91f5e700e13d4f9c230b543def28a414fc15696bff742e87427.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|             | AF0                     | AF1       | AF2                               | AF3                      | AF4                                          | AF5                                              | AF6                                                            | AF7                                               | AF8                                              | AF9                                                 | AF10                     | AF11                                 | AF12        | AF13   | AF14   | AF15      |
|-------------|-------------------------|-----------|-----------------------------------|--------------------------|----------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|-------------|--------|--------|-----------|
| Port        | SYS I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS | LCD/ DSI    | DCMI/  | LCD    | SYS       |
| PF7         | - -                     | -         | TIM11_ CH1                        | -                        | SPI5_ SCK                                    | SAI1_ MCLK_B                                     | -                                                              | UART7_ TX                                         | QUADSPI_ BK1_IO2                                 | -                                                   | -                        |                                      | -           | -      | -      | EVENT OUT |
| PF8         | - -                     | -         | -                                 | -                        | SPI5_ MISO                                   | SAI1_ SCK_B                                      | -                                                              | UART7_ RTS                                        | TIM13_ CH1                                       | QUADSPI_ BK1_IO0                                    | -                        |                                      | -           | -      | -      | EVENT OUT |
| PF9         | - -                     | -         | -                                 | -                        | SPI5_ MOSI                                   | SAI1_ FS_B                                       | -                                                              | UART7_ CTS                                        | TIM14_ CH1                                       | QUADSPI_ BK1_IO1                                    |                          | -                                    | -           | -      | -      | EVENT OUT |
| PF10        | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                |                                                     | -                        | -                                    | -           | -      | -      | EVENT OUT |
| Port F PF11 | - -                     | -         | -                                 | -                        |                                              | SPI5_ MOSI -                                     | -                                                              | -                                                 | -                                                | SAI2_ SD_B                                          | -                        |                                      | FMC_S DNRAS | -      | -      | EVENT OUT |
| PF12        | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   |                          | -                                    | FMC_ A6     | -      | -      | EVENT OUT |
| PF13        | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                |                                                     | -                        | -                                    | FMC_ A7     | -      | -      | EVENT OUT |
| PF14        | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   |                          | -                                    | FMC_ A8     | -      | -      | EVENT OUT |
| PF15        | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 |                                                  | -                                                   | -                        | -                                    | FMC_ A9     | -      | -      | EVENT OUT |
| PG0         | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        |                                      | FMC_ A10    | -      | -      | EVENT OUT |
| Port G PG1  | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                |                                                     | -                        | -                                    | FMC_ A11    | -      | -      | EVENT OUT |
| PG2         | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                |                                                     | -                        | -                                    | FMC_ A12    | -      | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000121_2bd578834027f798126e19340562d95ef563fb8f5b9045d6b3a050168adcef3c.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|          | AF0   | AF1                           | AF2                               | AF3   | AF4                      | AF5                                                                                           | AF6   | AF7                                                            | AF8                                               | AF9                                              | AF10                                                | AF11                                                          | AF12               | AF13           | AF14   | AF15      |
|----------|-------|-------------------------------|-----------------------------------|-------|--------------------------|-----------------------------------------------------------------------------------------------|-------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|---------------------------------------------------------------|--------------------|----------------|--------|-----------|
| Port     | SYS   | I2C4/ UART5/ TIM1/2 TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC |       | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM |       | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS |                    | DCMI/ LCD/ DSI | LCD    | SYS       |
| PG3      | -     | - -                           | -                                 |       | -                        | -                                                                                             | -     | -                                                              | -                                                 | -                                                | -                                                   | -                                                             | FMC_ A13           | -              | -      | EVENT OUT |
| PG4      | -     | - -                           | -                                 | -     |                          | -                                                                                             | -     | -                                                              | -                                                 | -                                                | -                                                   | -                                                             | FMC_ A14/ FMC_ BA0 | -              | -      | EVENT OUT |
| PG5      | -     | - -                           |                                   | -     | -                        | -                                                                                             | -     | -                                                              | -                                                 | -                                                | -                                                   | -                                                             | FMC_ A15/ FMC_ BA1 | -              | -      | EVENT OUT |
| G PG6    | -     | - -                           | -                                 |       | -                        | -                                                                                             | -     | -                                                              | -                                                 | -                                                | -                                                   | -                                                             | -                  | -              | -      | EVENT OUT |
| Port PG7 | -     | - -                           | -                                 |       | -                        | -                                                                                             | -     | -                                                              | USART6 _CK                                        | -                                                | -                                                   | -                                                             | FMC_ INT           | -              | -      | EVENT OUT |
| PG8      | -     | - -                           | -                                 |       | -                        | -                                                                                             | -     | -                                                              | USART6 _RTS                                       | -                                                | -                                                   | -                                                             | FMC_S DCLK         | -              | -      | EVENT OUT |
| PG9      | -     | - -                           | -                                 | -     |                          | -                                                                                             | -     | -                                                              | USART6 _RX                                        | QUADSPI_ BK2_IO2                                 | SAI2_ FS_B                                          | SDMM C2_D 0                                                   | FMC_ NE2/ FMC_ NCE | -              | -      | EVENT OUT |
| PG10     | -     | - -                           | -                                 | -     |                          | -                                                                                             | -     | -                                                              | -                                                 | -                                                | SAI2_ SD_B                                          | SDMM C2_D 1                                                   | FMC_ NE3           | -              | -      | EVENT OUT |
| PG11     | -     | - -                           | -                                 | -     | -                        |                                                                                               | -     | -                                                              | -                                                 | -                                                | SDMMC2_ D2                                          | -                                                             | FMC_ INT           | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000122_1ee97f81f357a91f5e700e13d4f9c230b543def28a414fc15696bff742e87427.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|            | AF0                     | AF1       | AF2                               | AF3                      | AF4                                          | AF5                                              | AF6                                                            | AF7                                               | AF8                                              | AF9                                                 | AF10                     | AF11                                 | AF12           | AF13   | AF14   | AF15      |
|------------|-------------------------|-----------|-----------------------------------|--------------------------|----------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|----------------|--------|--------|-----------|
| Port       | SYS I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS | DCMI/ LCD/ DSI |        | LCD    | SYS       |
| PG12       | - -                     | -         | LPTIM1 _IN1                       | -                        | -                                            | -                                                | -                                                              | USART6 _RTS                                       | -                                                | -                                                   | C2_ D3                   | SDMM                                 | FMC_ NE4       | -      |        | EVENT OUT |
| G PG13     | TRAC ED0 -              | -         | LPTIM1 _OUT                       | -                        | -                                            | -                                                | -                                                              | USART6 _CTS                                       | -                                                | -                                                   | -                        | FMC_ A24                             | -              |        | -      | EVENT OUT |
| Port PG14  | TRAC ED1 -              | -         | LPTIM1 _ETR                       | -                        | -                                            | -                                                | -                                                              | USART6 _TX                                        | QUADSPI_ BK2_IO3                                 | -                                                   | -                        |                                      | FMC_ A25       | -      | -      | EVENT OUT |
| PG15       | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | USART6 _CTS                                       | -                                                | -                                                   | -                        | FMC_S DNCAS                          | -              |        | -      | EVENT OUT |
| PH0        | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        |                                      | - -            |        | -      | EVENT OUT |
| PH1        | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        |                                      | - -            |        | -      | EVENT OUT |
| PH2        | - -                     | -         | LPTIM1 _IN2                       | -                        | -                                            | -                                                | -                                                              | -                                                 | QUADSPI_ BK2_IO0                                 | SAI2_ SCK_B                                         | -                        |                                      | FMC_S DCKE0 -  |        | -      | EVENT OUT |
| Port H PH3 | - -                     | -         | -                                 | -                        | -                                            | -                                                | -                                                              | -                                                 | QUADSPI_ BK2_IO1                                 | SAI2_ MCLK_B                                        | -                        | FMC_ SDNE0                           | -              |        | -      | EVENT OUT |
| PH4        | - -                     | -         | -                                 | I2C2_ SCL                | -                                            | -                                                | -                                                              | -                                                 | -                                                | OTG_HS_ ULPI_NXT                                    | -                        |                                      | -              | -      | -      | EVENT OUT |
| PH5        | - -                     | -         | -                                 | I2C2_ SDA                | SPI5_ NSS                                    | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        |                                      | FMC_ SDNWE     | -      | -      | EVENT OUT |
| PH6        | - -                     | -         | -                                 | I2C2_ SMBA               | SPI5_ SCK                                    | -                                                | -                                                              | -                                                 | TIM12_ CH1                                       | -                                                   | -                        |                                      | FMC_ SDNE1     | -      | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000123_2bd578834027f798126e19340562d95ef563fb8f5b9045d6b3a050168adcef3c.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|             | AF0                     | AF1       | AF2                               | AF3         | AF4                      | AF5                                                                                           | AF6   | AF7                                                            | AF8                                                                                                | AF9                                                 | AF10                     | AF11                                 | AF12        | AF13           | AF14   | AF15      |
|-------------|-------------------------|-----------|-----------------------------------|-------------|--------------------------|-----------------------------------------------------------------------------------------------|-------|----------------------------------------------------------------|----------------------------------------------------------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|-------------|----------------|--------|-----------|
| Port        | SYS I2C4/ UART5/ TIM1/2 | TIM3/ 4/5 | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC |             | I2C1/ 2/3/4/ USART1/ CEC | SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM |       | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS |             | DCMI/ LCD/ DSI | LCD    | SYS       |
| PH7         | -                       | -         | -                                 | -           | I2C3_ SCL                | SPI5_ MISO                                                                                    | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_S DCKE1 | -              | -      | EVENT OUT |
| PH8         | -                       | -         | -                                 | -           | I2C3_ SDA                | -                                                                                             | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_ D16    | -              | -      | EVENT OUT |
| PH9         | -                       | -         | -                                 | -           | I2C3_ SMBA               | -                                                                                             | -     | -                                                              | -                                                                                                  | TIM12_ CH2                                          | -                        | -                                    | FMC_ D17    | -              | -      | EVENT OUT |
| PH10        | -                       | -         | TIM5_ CH1                         | -           | -                        | -                                                                                             | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_ D18    | -              | -      | EVENT OUT |
| Port H PH11 | -                       | -         | TIM5_ CH2                         | -           | -                        | -                                                                                             | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_ D19    | -              | -      | EVENT OUT |
| PH12        | -                       | -         | TIM5_ CH3                         | -           | -                        | -                                                                                             | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_ D20    | -              | -      | EVENT OUT |
| PH13        | -                       | -         | -                                 | TIM8_ CH1N  | -                        | -                                                                                             | -     | -                                                              | UART4_ TX                                                                                          | CAN1_TX                                             | -                        | -                                    | FMC_ D21    | -              | -      | EVENT OUT |
| PH14        | -                       | -         | -                                 | TIM8_ CH2N  | -                        | -                                                                                             | -     | -                                                              | UART4_ RX                                                                                          | CAN1_RX                                             | -                        | -                                    | FMC_ D22    | -              | -      | EVENT OUT |
| PH15        | -                       | -         | -                                 | TIM8_ CH3N  | -                        | -                                                                                             | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_ D23    | -              | -      | EVENT OUT |
| I PI0       | -                       | -         | TIM5_ CH4                         | -           | -                        | SPI2_ NSS/ I2S2_WS                                                                            | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_ D24    | -              | -      | EVENT OUT |
| Port PI1    | -                       | -         | -                                 | TIM8_ BKIN2 | -                        | SPI2_ SCK/ I2S2_CK                                                                            | -     | -                                                              | -                                                                                                  | -                                                   | -                        | -                                    | FMC_ D25    | -              | -      | EVENT OUT |

![Image](DS_stm32f722ic_artifacts/image_000124_508ac2618462b6ff30c2ea14ae31e7bdcc664d0c8219261694455a2f5eb54861.png)

Table 12. STM32F722xx and STM32F723xx alternate function mapping (continued)

|            | AF0   | AF1                 | AF2        | AF3                               | AF4                                                                   | AF5                                              | AF6                                                            | AF7                                               | AF8                                              | AF9                                                 | AF10                     | AF11                                 | AF12      | AF13           | AF14   | AF15      |
|------------|-------|---------------------|------------|-----------------------------------|-----------------------------------------------------------------------|--------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------|-----------------------------------------------------|--------------------------|--------------------------------------|-----------|----------------|--------|-----------|
| Port       | SYS   | I2C4/ UART5/ TIM1/2 | TIM3/ 4/5  | TIM8/9/ 10/11/ LPTIM1/ DFSDM/ CEC | I2C1/ 2/3/4/ USART1/ CEC SPI1/ I2S1/ SPI2/ I2S2/ SPI3/ I2S3/ SPI4/5/6 | SPI2/ I2S2/ SPI3/ I2S3/ SAI1/ I2C4/ UART4/ DFSDM | SPI2/ I2S2/ SPI3/ I2S3/ SPI6/ USART 1/2/3/ UART5/ DFSDM/ SPDIF | SPI6/ SAI2/ USART6/ UART4/ 5/7/8/ OTG1_ FS/ SPDIF | CAN1/2/ TIM12/ 13/14/ QUADSPI/ FMC/ OTG2_HS/ LCD | SAI2/ QUADSPI/ SDMMC2/ DFSDM/ OTG2_HS/ OTG1_FS/ LCD | I2C4/ CAN3/ SDMM C2/ ETH | UART7/ FMC/ SDMM C1/ MDIOS/ OTG2_ FS |           | DCMI/ LCD/ DSI | LCD    | SYS       |
| PI2        | -     | - -                 | TIM8_ CH4  | -                                 | SPI2_ MISO                                                            | -                                                | -                                                              | -                                                 | -                                                | -                                                   |                          | -                                    | FMC_ D26  | -              | -      | EVENT OUT |
| PI3        | -     | - -                 | TIM8_ ETR  | -                                 | SPI2_ MOSI/ I2S2_SD                                                   | -                                                | -                                                              | -                                                 | -                                                | -                                                   |                          | -                                    | FMC_ D27  | -              | -      | EVENT OUT |
| PI4        | -     | - -                 | TIM8_ BKIN | -                                 | -                                                                     | -                                                | -                                                              | -                                                 | -                                                |                                                     | SAI2_ MCLK_A             | -                                    | FMC_ NBL2 | -              | -      | EVENT OUT |
| PI5        | -     | - -                 | TIM8_      | CH1 -                             | -                                                                     | -                                                | -                                                              | -                                                 | -                                                |                                                     | SAI2_ SCK_A              | -                                    | FMC_ NBL3 | -              | -      | EVENT OUT |
| Port I PI6 | -     | - -                 | TIM8_ CH2  | -                                 | -                                                                     | -                                                | -                                                              | -                                                 | -                                                | SAI2_ SD_A                                          |                          | -                                    | FMC_ D28  | -              | -      | EVENT OUT |
| PI7        | -     | - -                 | TIM8_ CH3  | -                                 | -                                                                     | -                                                | -                                                              | -                                                 |                                                  | -                                                   | SAI2_ FS_A               | -                                    | FMC_ D29  | -              | -      | EVENT OUT |
| PI8        | -     | - -                 | -          | -                                 | -                                                                     | -                                                | -                                                              | -                                                 | -                                                | -                                                   | -                        |                                      | - -       |                | -      | EVENT OUT |
| PI9        | -     | - -                 | -          | -                                 | -                                                                     | -                                                | -                                                              | UART4_ RX                                         | CAN1_RX                                          | -                                                   | -                        |                                      | FMC_ D30  | -              | -      | EVENT OUT |
| PI10       | -     | - -                 | -          | -                                 | -                                                                     | -                                                | -                                                              | -                                                 | -                                                | -                                                   |                          | -                                    | FMC_ D31  | -              | -      | EVENT OUT |
| PI11       | -     | - -                 | -          | -                                 | -                                                                     | -                                                | -                                                              | -                                                 | -                                                | OTG_HS_ ULPI_DIR                                    |                          | -                                    | -         | -              | -      | EVENT OUT |

## 5 Memory mapping

Refer to the product line reference manual for details on the memory mapping as well as the boundary addresses for all peripherals.

![Image](DS_stm32f722ic_artifacts/image_000125_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

99

## 6 Electrical characteristics

## 6.1 Parameter conditions

Unless otherwise specified, all voltages are referenced to VSS.

## 6.1.1 Minimum and maximum values

Unless otherwise specified the minimum and maximum values are guaranteed in the worst conditions of ambient temperature, supply voltage and frequencies by tests in production on 100% of the devices with an ambient temperature at TA = 25 °C and TA = TAmax (given by the selected temperature range).

Data based on characterization results, design simulation and/or technology characteristics are indicated in the table footnotes. Based on characterization, the minimum and maximum values refer to sample tests and represent the mean value plus or minus three times the standard deviation (mean±3σ).

## 6.1.2 Typical values

Unless otherwise specified, typical data are based on TA = 25 °C, VDD = 3.3 V (for the 1.7 V ≤ VDD ≤ 3.6 V voltage range). They are given only as design guidelines and are not tested.

Typical ADC accuracy values are determined by characterization of a batch of samples from a standard diffusion lot over the full temperature range, where 95% of the devices have an error less than or equal to the value indicated (mean±2σ).

## 6.1.3 Typical curves

Unless otherwise specified, all typical curves are given only as design guidelines and are not tested.

## 6.1.4 Loading capacitor

The loading conditions used for pin parameter measurement are shown in Figure 27.

## 6.1.5 Pin input voltage

The input voltage measurement on a pin of the device is described in Figure 28.

![Image](DS_stm32f722ic_artifacts/image_000126_f1b649dbe96dd38bef5f7ce022015222a8d626f1abe02f8f26874b3b8545f316.png)

![Image](DS_stm32f722ic_artifacts/image_000127_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 6.1.6 Power supply scheme

Figure 29. STM32F722xx power supply scheme

![Image](DS_stm32f722ic_artifacts/image_000128_4b9dfbb2af02857bb1adf9b4beeaa820f4573539fe82be91262272b4db8f598d.png)

1. The two 2.2 µF ceramic capacitors must be replaced by two 100 nF decoupling capacitors when the voltage regulator is OFF.
2. The 4.7 µF ceramic capacitor must be connected to one of the VDD pin.
3. VDDA = VDD and VSSA = VSS.

![Image](DS_stm32f722ic_artifacts/image_000129_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

200

Figure 30. STM32F723xx power supply scheme

![Image](DS_stm32f722ic_artifacts/image_000130_5c16bf209f536a1a777d339e3696a64f68fdabdd8e6d7417cf04f18df13613b9.png)

1. In all the packages (except LQFP100), the VDDUSB allows supplying the PHY FS in PA11/PA12 and the PHY HS on PB14/PB15. In the LQFP100, the PHY HS on PB14/PB15 is supplied by VDDPHYHS.

![Image](DS_stm32f722ic_artifacts/image_000131_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

2. The two 2.2 µF ceramic capacitors must be replaced by two 100 nF decoupling capacitors when the voltage regulator is OFF.
3. The 4.7 µF ceramic capacitor must be connected to one of the VDD pin.
4. VDDA = VDD and VSSA = VSS.

Caution: Each power supply pair (such as VDD/VSS or VDDA/VSSA) must be decoupled with filtering ceramic capacitors as shown above. These capacitors must be placed as close as possible to, or below, the appropriate pins on the underside of the PCB to ensure good operation of the device. It is not recommended to remove filtering capacitors to reduce PCB size or cost. This may cause incorrect operation of the device.

## 6.1.7 Current consumption measurement

Figure 31. Current consumption measurement scheme

![Image](DS_stm32f722ic_artifacts/image_000132_66c964316ac482d26ab6d910b26c5b983b9fc619383b17b2c2378185cd693ba1.png)

## 6.2 Absolute maximum ratings

Stresses above the absolute maximum ratings listed in Table 13: Voltage characteristics, Table 14: Current characteristics, and Table 15: Thermal characteristics may cause permanent damage to the device. These are stress ratings only and functional operation of the device at these conditions is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability. The device mission profile (application conditions) is compliant with JEDEC JESD47 Qualification Standard. Extended mission profiles are available on demand.

Table 13. Voltage characteristics

| Symbol   | Ratings                                                                                       | Min       | Max     | Unit   |
|----------|-----------------------------------------------------------------------------------------------|-----------|---------|--------|
| VDD-VSS  | External main supply voltage (including VDDA, VDD, VBAT, VDDUSB , V DDPHYHS and VDDSDMMC) (1) | - 0.3     | 4.0     |        |
| VIN      | Input voltage on FT pins (2)                                                                  | VSS - 0.3 | VDD+4.0 |        |
| VIN      | Input voltage on TTa pins                                                                     | VSS - 0.3 | 4.0     | V      |
| VIN      | Input voltage on any other pin                                                                | VSS - 0.3 | 4.0     |        |
| VIN      | Input voltage on BOOT pin                                                                     | VSS       | 9.0     |        |

![Image](DS_stm32f722ic_artifacts/image_000133_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

200

Table 13. Voltage characteristics (continued)

| Symbol                | Ratings                                              | Min                                                                   | Max                                                                   | Unit   |
|-----------------------|------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|--------|
| &#124;ΔVDDx&#124;     | Variations between different VDD power pins          | -                                                                     | 50                                                                    | mV     |
| &#124;VSSX -VSS&#124; | Variations between all the different ground pins (3) | -                                                                     | 50                                                                    | mV     |
| VESD(HBM)             | Electrostatic discharge voltage (human body model)   | see Section 6.3.18: Absolute maximum ratings (electrical sensitivity) | see Section 6.3.18: Absolute maximum ratings (electrical sensitivity) | -      |

1. All main power (VDD, VDDA, VDDSDMMC, VDDPHYHS, VDDUSB) and ground (VSS, VSSA) pins must always be connected to the external power supply, in the permitted range.

2. VIN maximum value must always be respected. Refer to Table 14 for the values of the maximum allowed injected current.

3. Include VREF- pin.
4. A positive injection is induced by VIN &gt; VDDA while a negative injection is induced by VIN &lt; VSS. IINJ(PIN) must never be exceeded. Refer to Table 13: Voltage characteristics for the values of the maximum allowed input voltage.
5. When several inputs are submitted to a current injection, the maximum ΣIINJ(PIN) is the absolute sum of the positive and negative injected currents (instantaneous values).

Table 14. Current characteristics

| Symbol         | Ratings                                                              | Max.   | Unit   |
|----------------|----------------------------------------------------------------------|--------|--------|
| ΣIVDD          | Total current into sum of all VDD_x power lines (source) (1)         | 300    | mA     |
| Σ IVSS         | Total current out of sum of all VSS_x ground lines (sink) (1)        | - 300  | mA     |
| Σ IVDDUSB      | Total current into VDDUSB power line (source)                        | 25     | mA     |
| Σ IVDDSDMMC    | Total current into VDDSDMMC power line (source)                      | 60     | mA     |
| IVDD           | Maximum current into each VDD_x power line (source) (1)              | 100    | mA     |
| IVDDSDMMC      | Maximum current into VDDSDMMC power line (source): PG[12:9], PD[7:6] | 100    | mA     |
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

![Image](DS_stm32f722ic_artifacts/image_000134_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 15. Thermal characteristics

| Symbol   | Ratings                      | Value        | Unit   |
|----------|------------------------------|--------------|--------|
| TSTG     | Storage temperature range    | - 65 to +150 | °C     |
| TJ       | Maximum junction temperature | 125          | °C     |

## 6.3 Operating conditions

## 6.3.1 General operating conditions

Table 16. General operating conditions

| Symbol   | Parameter                     | Conditions (1)                                                                        |                                                                                       |   Min | Typ   | Max     | Unit   |
|----------|-------------------------------|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|-------|-------|---------|--------|
| fHCLK    | Internal AHB clock frequency  | Power scale 3 (VOS[1:0] bits in PWR_CR register = 0x01), regulator ON, over-drive OFF | Power scale 3 (VOS[1:0] bits in PWR_CR register = 0x01), regulator ON, over-drive OFF |     0 | -     | 144     | MH z   |
| fHCLK    | Internal AHB clock frequency  | Power scale 2 (VOS[1:0] bits in PWR_CR register = 0x10), Regulator ON                 | Over- drive OFF                                                                       |     0 | -     | 168     | MH z   |
| fHCLK    | Internal AHB clock frequency  | Power scale 2 (VOS[1:0] bits in PWR_CR register = 0x10), Regulator ON                 | Over- drive ON                                                                        |     0 | -     | 180     | MH z   |
| fHCLK    | Internal AHB clock frequency  | Power scale 1 (VOS[1:0] bits in PWR_CR register= 0x11), Regulator ON                  | Over- drive OFF                                                                       |     0 | -     | 180     | MH z   |
| fHCLK    | Internal AHB clock frequency  | Power scale 1 (VOS[1:0] bits in PWR_CR register= 0x11), Regulator ON                  | Over- drive ON                                                                        |     0 | -     | 216 (2) | MH z   |
| fPCLK1   | Internal APB1 clock frequency | Over-drive OFF                                                                        | Over-drive OFF                                                                        |     0 | -     | 45      |        |
| fPCLK1   | Internal APB1 clock frequency | Over-drive ON                                                                         | Over-drive ON                                                                         |     0 | -     | 54      |        |
| fPCLK2   | Internal APB2 clock frequency | Over-drive OFF                                                                        | Over-drive OFF                                                                        |     0 | -     | 90      |        |
| fPCLK2   | Internal APB2 clock frequency | Over-drive ON                                                                         | Over-drive ON                                                                         |     0 | -     | 108     |        |

![Image](DS_stm32f722ic_artifacts/image_000135_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Table 16. General operating conditions (continued)

| Symbol    | Parameter                                                                                                | Conditions (1)                                                                                                                         | Min     | Typ   | Max       | Unit   |
|-----------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|---------|-------|-----------|--------|
| VDD       | Standard operating voltage                                                                               | -                                                                                                                                      | 1.7 (3) | -     | 3.6       |        |
| (4)(5)    | Analog operating voltage (ADC limited to 1.2 M samples)                                                  | (6)                                                                                                                                    | 1.7 (3) | -     | 2.4       |        |
| VDDA      | Analog operating voltage (ADC limited to 2.4 M samples)                                                  | Must be the same potential as VDD                                                                                                      | 2.4     | -     | 3.6       |        |
| VDDUSB    | USB supply voltage (supply voltage for PA11,PA12, PB14 and PB15 pins)                                    | USB not used                                                                                                                           | 1.7     | 3.3   | 3.6       | V      |
| VDDUSB    | USB supply voltage (supply voltage for PA11,PA12, PB14 and PB15 pins)                                    | USB used                                                                                                                               | 3.0     | -     | 3.6       | V      |
| VDDSPHYHS | USB PHY HS supply voltage in the STM32F723 LQFP100 (supply voltage for PB14 and PB15)                    | USB PHY HS not used                                                                                                                    | 1.7     | 3.3   | 3.6       |        |
| VDDSPHYHS | USB PHY HS supply voltage in the STM32F723 LQFP100 (supply voltage for PB14 and PB15)                    | USB PHY HS used                                                                                                                        | 3.0     | -     | 3.6       |        |
| VBAT      | Backup operating voltage                                                                                 | -                                                                                                                                      | 1.65    | -     | 3.6       |        |
| VDDSDMMC  | SDMMC2 supply voltage (supply voltage for PG[12:9] and PD6 pins)                                         | It can be different from VDD                                                                                                           | 1.7     | -     | 3.6       |        |
| V12       | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                               | Power scale 3 ((VOS[1:0] bits in PWR_CR register = 0x01), 144 MHz HCLK max frequency                                                   | 1.08    | 1.14  | 1.20      | V      |
| V12       | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                               | Power scale 2 ((VOS[1:0] bits in PWR_CR register = 0x10), 168 MHz HCLK max frequency with over-drive OFF or 180 MHz with over-drive ON | 1.20    | 1.26  | 1.32      |        |
| V12       | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                               | Power scale 1 ((VOS[1:0] bits in PWR_CR register = 0x11), 180 MHz HCLK max frequency with over-drive OFF or 216 MHz with over-drive ON | 1.26    | 1.32  | 1.40      |        |
| V12       | Regulator OFF: 1.2 V external voltage must be supplied from external regulator on VCAP_1/VCAP_2 pins (7) | Max frequency 144 MHz                                                                                                                  | 1.10    | 1.14  | 1.20      |        |
| V12       | Regulator OFF: 1.2 V external voltage must be supplied from external regulator on VCAP_1/VCAP_2 pins (7) | Max frequency 168MHz                                                                                                                   | 1.20    | 1.26  | 1.32      |        |
| V12       | Regulator OFF: 1.2 V external voltage must be supplied from external regulator on VCAP_1/VCAP_2 pins (7) | Max frequency 180 MHz                                                                                                                  | 1.26    | 1.32  | 1.38      |        |
| VIN       | Input voltage on RST and FT pins (8)                                                                     | 2 V ≤ VDD ≤ 3.6 V                                                                                                                      | - 0.3   | -     | 5.5       |        |
| VIN       | Input voltage on RST and FT pins (8)                                                                     | VDD ≤ 2 V                                                                                                                              | - 0.3   | -     | 5.2       |        |
| VIN       | Input voltage on TTa pins                                                                                | -                                                                                                                                      | - 0.3   | -     | VDDA+ 0.3 |        |
| VIN       | Input voltage on BOOT pin                                                                                | -                                                                                                                                      | 0       | -     | 9         |        |

![Image](DS_stm32f722ic_artifacts/image_000136_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 16. General operating conditions (continued)

| Symbol   | Parameter                                                                    | Conditions (1)             | Min   | Typ   |   Max | Unit   |
|----------|------------------------------------------------------------------------------|----------------------------|-------|-------|-------|--------|
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9) | LQFP64                     | -     | -     |   881 | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9) | LQFP100                    | -     | -     |  1117 | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9) | WLCSP100                   | -     | -     |   558 | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9) | LQFP144                    | -     | -     |  1587 | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9) | LQFP176                    | -     | -     |  1869 | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9) | UFBGA144                   | -     | -     |   476 | mW     |
| PD       | Power dissipation at TA = 85 °C for suffix 6 or TA = 105 °C for suffix 7 (9) | UFBGA176                   | -     | -     |   485 | mW     |
| TA       | Ambient temperature for 6 suffix version                                     | Maximum power dissipation  | - 40  | -     |    85 | °C     |
| TA       | Ambient temperature for 6 suffix version                                     | Low power dissipation (10) | - 40  | -     |   105 | °C     |
| TA       | Ambient temperature for 7 suffix version                                     | Maximum power dissipation  | - 40  | -     |   105 | °C     |
| TA       | Ambient temperature for 7 suffix version                                     | Low power dissipation (10) | - 40  | -     |   125 | °C     |
| TJ       | Junction temperature range                                                   | 6 suffix version           | - 40  | -     |   105 | °C     |
| TJ       | Junction temperature range                                                   | 7 suffix version           | - 40  | -     |   125 | °C     |

1. The over-drive mode is not supported at the voltage ranges from 1.7 to 2.1 V.
2. 216 MHz maximum frequency for 6 suffix version (200 MHz maximum frequency for 7 suffix version).
3. VDD/VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).
4. When the ADC is used, refer to Table 67: ADC characteristics.
5. If VREF+ pin is present, it must respect the following condition: VDDA - VREF+ &lt; 1.2 V.
6. It is recommended to power VDD and VDDA from the same source. A maximum difference of 300 mV between VDD and VDDA can be tolerated during power-up and power-down operation.
7. The over-drive mode is not supported when the internal regulator is OFF.
8. To sustain a voltage higher than VDD + 0.3, the internal pull-up and pull-Down resistors must be disabled.
9. If TA is lower, higher PD values are allowed as long as TJ does not exceed TJmax.
10. In low power dissipation state, TA can be extended to this range as long as TJ does not exceed TJmax.

Table 17. Limitations depending on the operating power supply range

| Operating power supply range   | ADC operation                  | Maximum Flash memory access frequency with no wait states (fFlashmax)   | Maximum HCLK frequency vs Flash memory wait states (1)(2)   | I/O operation       | Possible Flash memory operations        |
|--------------------------------|--------------------------------|-------------------------------------------------------------------------|-------------------------------------------------------------|---------------------|-----------------------------------------|
| VDD =1.7 to 2.1 V (3)          | Conversion time up to 1.2 Msps | 20 MHz                                                                  | 180 MHz with 8 wait states and over-drive OFF               | No I/O compensation | 8-bit erase and program operations only |
| VDD = 2.1 to 2.4 V             | Conversion time up to 1.2 Msps | 22 MHz                                                                  | 216 MHz with 9 wait states and over-drive ON                | No I/O compensation | 16-bit erase and program operations     |

![Image](DS_stm32f722ic_artifacts/image_000137_e06bfd5908730a1b9ab7d4bea3099ccc2677cf349ed588e11635e16774418ae2.png)

200

Table 17. Limitations depending on the operating power supply range (continued)

| Operating power supply range   | ADC operation                  | Maximum Flash memory access frequency with no wait states (fFlashmax)   | Maximum HCLK frequency vs Flash memory wait states (1)(2)   | I/O operation          | Possible Flash memory operations    |
|--------------------------------|--------------------------------|-------------------------------------------------------------------------|-------------------------------------------------------------|------------------------|-------------------------------------|
| VDD = 2.4 to 2.7 V             | Conversion time up to 2.4 Msps | 24 MHz                                                                  | 216 MHz with 8 wait states and over-drive ON                | I/O compensation works | 16-bit erase and program operations |
| VDD = 2.7 to 3.6 V (4)         | Conversion time up to 2.4 Msps | 30 MHz                                                                  | 216 MHz with 7 wait states and over-drive ON                | I/O compensation works | 32-bit erase and program operations |

1. Applicable only when the code is executed from Flash memory. When the code is executed from RAM, no wait state is required.

2. Thanks to the ART accelerator on ITCM interface and L1-cache on AXI interface, the number of wait states given here does not impact the execution speed from Flash memory since the ART accelerator or L1-cache is used to achieve a performance equivalent to 0-wait state program execution.
3. VDD/VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).
4. The voltage range for USB full speed PHYs can drop down to 2.7 V. However the electrical characteristics of D- and D+ pins are degraded between 2.7 and 3 V.

## 6.3.2 VCAP1/VCAP2 external capacitor

Stabilization for the main regulator is achieved by connecting an external capacitor CEXT to the VCAP1/VCAP2 pins. CEXT is specified in Table 18.

Note:

The VCAP2 pin is not available on the LQFP64 package.

Figure 32. External capacitor CEXT

![Image](DS_stm32f722ic_artifacts/image_000138_9d5f1bbff02a54a95cdfa351bb13e2f973e814641d5a9386ff990e9283da113e.png)

1. Legend: ESR is the equivalent series resistance.

Table 18. VCAP1/VCAP2 operating conditions (1)

| Symbol   | Parameter                         | Conditions   |
|----------|-----------------------------------|--------------|
| CEXT     | Capacitance of external capacitor | 2.2 µF       |
| ESR      | ESR of external capacitor         | < 2 Ω        |

1. When bypassing the voltage regulator, the two 2.2 µF VCAP capacitors are not required and should be replaced by two 100 nF decoupling capacitors.

![Image](DS_stm32f722ic_artifacts/image_000139_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 19. VCAP1 operating conditions in the LQFP64 package (1)

| Symbol   | Parameter                         | Conditions              |
|----------|-----------------------------------|-------------------------|
| CEXT     | Capacitance of external capacitor | 4.7 µF                  |
| ESR      | ESR of external capacitor         | between 0.1 Ω and 0.2 Ω |

1. When bypassing the voltage regulator, the 4.7 µF VCAP capacitor is not required and should be replaced by two 100 nF decoupling capacitors.

## 6.3.3 Operating conditions at power-up/power-down (regulator ON)

Subject to general operating conditions for TA.

Table 20. Operating conditions at power-up/power-down (regulator ON)

| Symbol   | Parameter          |   Min | Max   | Unit   |
|----------|--------------------|-------|-------|--------|
| tVDD     | VDD rise time rate |    20 | ∞     | µs/V   |
| tVDD     | VDD fall time rate |    20 | ∞     | µs/V   |

## 6.3.4 Operating conditions at power-up/power-down (regulator OFF)

Subject to general operating conditions for TA.

Table 21. Operating conditions at power-up/power-down (regulator OFF) (1)

| Symbol   | Parameter                        | Conditions   |   Min | Max   | Unit   |
|----------|----------------------------------|--------------|-------|-------|--------|
| tVDD     | VDD rise time rate               | Power-up     |    20 | ∞     | µs/V   |
| tVDD     | VDD fall time rate               | Power-down   |    20 | ∞     | µs/V   |
| tVCAP    | VCAP_1 and VCAP_2 rise time rate | Power-up     |    20 | ∞     | µs/V   |
| tVCAP    | VCAP_1 and VCAP_2 fall time rate | Power-down   |    20 | ∞     | µs/V   |

1. To reset the internal logic at power-down, a reset must be applied on pin PA0 when VDD reaches below 1.08 V.

![Image](DS_stm32f722ic_artifacts/image_000140_1d7fe85bae6c15b82bc5b15b6522eb6753c209964e89fa204ec6e5b901bf4728.png)

200

## 6.3.5 Reset and power control block characteristics

The parameters given in Table 22 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 16.

Table 22. Reset and power control block characteristics

| Symbol           | Parameter                                     | Conditions                  | Min   |   Typ | Max   | Unit   |
|------------------|-----------------------------------------------|-----------------------------|-------|-------|-------|--------|
| VPVD             | Programmable voltage detector level selection | PLS[2:0]=000 (rising edge)  | 2.09  |  2.14 | 2.19  | V      |
| VPVD             |                                               | PLS[2:0]=000 (falling edge) | 1.98  |  2.04 | 2.08  | V      |
| VPVD             |                                               | PLS[2:0]=001 (rising edge)  | 2.23  |  2.30 | 2.37  | V      |
| VPVD             |                                               | PLS[2:0]=001 (falling edge) | 2.13  |  2.19 | 2.25  | V      |
| VPVD             |                                               | PLS[2:0]=010 (rising edge)  | 2.39  |  2.45 | 2.51  | V      |
| VPVD             |                                               | PLS[2:0]=010 (falling edge) | 2.29  |  2.35 | 2.39  | V      |
| VPVD             |                                               | PLS[2:0]=011 (rising edge)  | 2.54  |  2.60 | 2.65  | V      |
| VPVD             |                                               | PLS[2:0]=011 (falling edge) | 2.44  |  2.51 | 2.56  | V      |
| VPVD             |                                               | PLS[2:0]=100 (rising edge)  | 2.70  |  2.76 | 2.82  | V      |
| VPVD             |                                               | PLS[2:0]=100 (falling edge) | 2.59  |  2.66 | 2.71  | V      |
| VPVD             |                                               | PLS[2:0]=101 (rising edge)  | 2.86  |  2.93 | 2.99  | V      |
| VPVD             |                                               | PLS[2:0]=101 (falling edge) | 2.75  |  2.84 | 2.92  | V      |
| VPVD             |                                               | PLS[2:0]=110 (rising edge)  | 2.96  |  3.03 | 3.10  | V      |
| VPVD             |                                               | PLS[2:0]=110 (falling edge) | 2.85  |  2.93 | 2.99  | V      |
| VPVD             |                                               | PLS[2:0]=111 (rising edge)  | 3.07  |  3.14 | 3.21  | V      |
| VPVD             |                                               | PLS[2:0]=111 (falling edge) | 2.95  |  3.03 | 3.09  | V      |
| VPVDhyst (1)     | PVD hysteresis                                | -                           | -     |   100 | -     | mV     |
| VPOR/PDR         | Power-on/power-down reset threshold           | Falling edge                | 1.60  |  1.68 | 1.76  | V      |
| VPOR/PDR         |                                               | Rising edge                 | 1.64  |  1.72 | 1.80  | V      |
| VPDRhyst (1)     | PDR hysteresis                                | -                           | -     |    40 | -     | mV     |
| VBOR1            | Brownout level 1                              | Falling edge                | 2.13  |  2.19 | 2.24  | V      |
| VBOR1            | threshold                                     | Rising edge                 | 2.23  |  2.29 | 2.33  | V      |
| VBOR2            | Brownout level 2                              | Falling edge                | 2.44  |  2.50 | 2.56  | V      |
| VBOR2            | threshold                                     | Rising edge                 | 2.53  |  2.59 | 2.63  | V      |
| VBOR3            | Brownout level 3 threshold                    | Falling edge                | 2.75  |  2.83 | 2.88  | V      |
| VBOR3            |                                               | Rising edge                 | 2.85  |  2.92 | 2.97  | V      |
| VBORhyst (1)     | BOR hysteresis                                | -                           | -     |   100 | -     | mV     |
| TRSTTEMPO (1)(2) | POR reset temporization                       | -                           | 0.5   |   1.5 | 3.0   | ms     |

![Image](DS_stm32f722ic_artifacts/image_000141_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 22. Reset and power control block characteristics (continued)

| Symbol    | Parameter                                                                  | Conditions                                         | Min   | Typ   |   Max | Unit   |
|-----------|----------------------------------------------------------------------------|----------------------------------------------------|-------|-------|-------|--------|
| IRUSH (1) | InRush current on voltage regulator power- on (POR or wakeup from Standby) | -                                                  | -     | 160   |   250 | mA     |
| ERUSH (1) | InRush energy on voltage regulator power- on (POR or wakeup from Standby)  | VDD = 1.7 V, TA = 105 °C, IRUSH = 171 mA for 31 µs | -     | -     |   5.4 | µC     |

1. Guaranteed by design.

2. The reset temporization is measured from the power-on (POR reset or wakeup from VBAT) to the instant when first instruction is read by the user application code.

## 6.3.6 Over-drive switching characteristics

When the over-drive mode switches from enabled to disabled or disabled to enabled, the system clock is stalled during the internal voltage set-up.

The over-drive switching characteristics are given in Table 23. They are sbject to general operating conditions for TA.

Table 23. Over-drive switching characteristics (1)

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

The current consumption is measured as described in Figure 31: Current consumption measurement scheme.

All the run-mode current consumption measurements given in this section are performed with a reduced code that gives a consumption equivalent to CoreMark code.

![Image](DS_stm32f722ic_artifacts/image_000142_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

## Typical and maximum current consumption

The MCU is placed under the following conditions:

- All I/O pins are in input mode with a static value at VDD or VSS (no load).
- All peripherals are disabled except if it is explicitly mentioned.
- The Flash memory access time is adjusted both to fHCLK frequency and VDD range (see Table 17: Limitations depending on the operating power supply range).
- When the regulator is ON, the voltage scaling and over-drive mode are adjusted to fHCLK frequency as follows:
- Scale 3 for fHCLK ≤ 144 MHz
- Scale 2 for 144 MHz &lt; fHCLK ≤ 168 MHz
- Scale 1 for 168 MHz &lt; fHCLK ≤ 216 MHz. The over-drive is only ON at 216 MHz.
- When the regulator is OFF, the V12 is provided externally as described in Table 16: General operating conditions:
- The system clock is HCLK, fPCLK1 = fHCLK/4, and fPCLK2 = fHCLK/2.
- External clock frequency is 25 MHz and PLL is ON when fHCLK is higher than 25 MHz.
- The typical current consumption values are obtained for 1.7 V ≤ VDD ≤ 3.6 V voltage range and for TA= 25 °C unless otherwise specified.
- The maximum values are obtained for 1.7 V ≤ VDD ≤ 3.6 V voltage range and a maximum ambient temperature (TA) unless otherwise specified.
- For the voltage range 1.7 V ≤ VDD ≤ 3.6 V, the maximum frequency is 180 MHz.

Table 24. Typical and maximum current consumption in Run mode, code with data processing running from ITCM RAM, regulator ON

| Symbol   | Parameter                    | Conditions                     |   fHCLK (MHz) |   Typ | Max (1) - TA = 25 °C   | Max (1) - TA = 85 °C   | Max (1) - TA = 105 °C   | Unit   |
|----------|------------------------------|--------------------------------|---------------|-------|------------------------|------------------------|-------------------------|--------|
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           216 |   156 | 170 (4)                | 180 (4)                | 200                     | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           200 |   144 | 154                    | 164.6                  | 183                     | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           180 |   127 | 134 (4)                | 143 (4)                | 158 (4)                 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           168 |   113 | 119                    | 127.4                  | 141                     | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           144 |    86 | 96                     | 112.6                  | 126                     | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            60 |    41 | 44                     | 52.8                   | 65                      | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            25 |    22 | 24                     | 33.5                   | 45                      | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           216 |    99 | 110 (4)                | 119.6 (4)              | 138.5                   | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           200 |    92 | 102                    | 113.1                  | 132                     | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           180 |    81 | 90 (4)                 | 96.7 (4)               | 125 (4)                 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           168 |    72 | 78                     | 86.5                   | 100.1                   | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           144 |    55 | 61                     | 77.1                   | 90.8                    | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            60 |    24 | 25                     | 38.5                   | 50.3                    | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            25 |    12 | 13                     | 26.3                   | 38.1                    | mA     |

1. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000143_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.
3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.
4. Guaranteed by test in production.

## Table 25. Typical and maximum current consumption in Run mode, code with data processing running from Flash memory (ART ON except prefetch / L1-cache ON)

## or SRAM on AXI (L1-cache ON), regulator ON

| Symbol   | Parameter                    | Conditions                     |   fHCLK (MHz) |   Typ |   Max (1) - TA = 25 °C |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C | Unit   |
|----------|------------------------------|--------------------------------|---------------|-------|------------------------|------------------------|-------------------------|--------|
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           216 | 155.3 |                    164 |                  175.8 |                     185 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           200 | 144.7 |                  153.6 |                  165.2 |                     176 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           180 | 127.3 |                    135 |                  143.5 |                     154 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           168 | 113.1 |                  119.1 |                  127.8 |                     138 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           144 |  86.9 |                   91.6 |                   99.5 |                     110 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            60 |  41.2 |                   43.6 |                   53.1 |                      64 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            25 |  21.7 |                     24 |                   33.6 |                    43.8 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           216 |    90 |                    106 |                  120.4 |                     130 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           200 |    84 |                     99 |                  113.8 |                     124 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           180 |    74 |                   86.6 |                   97.3 |                     107 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           168 |    66 |                     76 |                     87 |                      97 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           144 |    51 |                     59 |                   68.2 |                      78 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            60 |    23 |                     27 |                   38.8 |                      49 | mA     |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            25 |    11 |                   13.6 |                   26.4 |                    36.8 | mA     |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f722ic_artifacts/image_000144_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Table 26. Typical and maximum current consumption in Run mode, code with data processing running from Flash memory or SRAM on AXI (L1-cache disabled), regulator ON

| Symbol   | Parameter                    | Conditions                     |   fHCLK (MHz) |   Typ |   Max (1) - TA= 25 °C |   Max (1) - TA=85 °C |   Max (1) - TA=105 °C |    |
|----------|------------------------------|--------------------------------|---------------|-------|-----------------------|----------------------|-----------------------|----|
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           216 | 129.3 |                 137.6 |                162.8 |                   173 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           200 |   122 |                   128 |                153.2 |                 163.3 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           180 |   108 |                   117 |                136.4 |                   146 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           168 |    99 |                 104.5 |                122.3 |                   132 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           144 |    80 |                  84.7 |                 99.3 |                 109.2 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            60 |    42 |                    45 |                 59.5 |                    70 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            25 |    23 |                  23.4 |                 37.8 |                    48 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           216 |  73.3 |                  82.3 |                107.4 |                   119 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           200 |    70 |                    77 |                101.8 |                 113.5 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           180 |    62 |                    71 |                 90.2 |                   101 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           168 |    59 |                  63.6 |                 81.4 |                  92.1 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           144 |    49 |                  53.3 |                 67.9 |                    79 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            60 |    26 |                    31 |                 45.1 |                    56 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            25 |    14 |                    16 |                 30.6 |                  41.2 | mA |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f722ic_artifacts/image_000145_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 27. Typical and maximum current consumption in Run mode, code with data processing running from Flash memory on ITCM interface (ART disabled), regulator ON

| Symbol   | Parameter                    | Conditions                     |   fHCLK (MHz) |   Typ |   Max (1) - TA= 25 °C |   Max (1) - TA=85 °C |   Max (1) - TA=105 °C |    |
|----------|------------------------------|--------------------------------|---------------|-------|-----------------------|----------------------|-----------------------|----|
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           216 |   138 |                   151 |                174.7 |                   184 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           200 |   133 |                   141 |                164.3 |                   174 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           180 |   110 |                   131 |                149.2 |                   159 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           168 |    99 |                   117 |                  134 |                   144 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |           144 |    79 |                    98 |                111.7 |                   121 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            60 |    49 |                    53 |                   64 |                    75 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals enabled (2)(3) |            25 |    27 |                    30 |                 38.3 |                    48 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           216 |    82 |                    96 |                119.5 |                   131 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           200 |    81 |                    89 |                113.1 |                   124 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           180 |    65 |                    85 |                103.1 |                   114 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           168 |    58 |                    76 |                 93.2 |                   104 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |           144 |    48 |                    67 |                 80.4 |                    91 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            60 |    33 |                    36 |                 49.7 |                    60 | mA |
| IDD      | Supply cur- rent in Run mode | All peripherals disabled (3)   |            25 |    18 |                    21 |                 31.1 |                    41 | mA |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f722ic_artifacts/image_000146_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Table 28. Typical and maximum current consumption in Run mode, code with data processing running from Flash memory (ART ON except prefetch / L1-cache ON) or SRAM on AXI (L1-cache ON), regulator OFF

| Symbol     | Parameter                                              | Conditions                     |   fHCLK - (MHz) |   Typ - IDD12 |   Typ - IDD |   Max (1) - TA= 25 °C - IDD12 |   Max (1) - TA= 25 °C - IDD |   Max (1) - TA= 85 °C - IDD12 |   Max (1) - TA= 85 °C - IDD |   Max (1) - TA= 105 °C - IDD12 |   Max (1) - TA= 105 °C - IDD | Unit   |
|------------|--------------------------------------------------------|--------------------------------|-----------------|---------------|-------------|-------------------------------|-----------------------------|-------------------------------|-----------------------------|--------------------------------|------------------------------|--------|
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals enabled (2)(3) |             180 |           112 |         1.4 |                           120 |                           2 |                         132.7 |                           2 |                            142 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals enabled (2)(3) |             168 |           110 |         1.4 |                         106.4 |                           2 |                         118.7 |                           2 |                            130 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals enabled (2)(3) |             144 |            78 |         1.3 |                          82.5 |                           2 |                          93.6 |                           2 |                            103 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals enabled (2)(3) |              60 |            37 |         1.1 |                          37.6 |                           2 |                          49.3 |                           2 |                             60 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals enabled (2)(3) |              25 |            19 |         1.1 |                          18.5 |                           2 |                          30.4 |                           2 |                             40 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals disabled (3)   |             180 |            74 |         1.4 |                            78 |                           2 |                          89.3 |                           2 |                             99 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals disabled (3)   |             168 |            64 |         1.4 |                            68 |                           2 |                          80.1 |                           2 |                             90 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals disabled (3)   |             144 |            51 |         1.3 |                            54 |                           2 |                          63.5 |                           2 |                             74 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals disabled (3)   |              60 |            22 |         1.1 |                            24 |                           2 |                          35.2 |                           2 |                             45 |                            2 | mA     |
| IDD12/ IDD | Supply cur- rent in Run mode from V12 and VDD supplies | All peripherals disabled (3)   |              25 |            10 |         1.2 |                            12 |                           2 |                          23.2 |                           2 |                             35 |                            2 | mA     |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f722ic_artifacts/image_000147_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 29. Typical and maximum current consumption in Sleep mode, regulator ON

| Symbol   | Parameter                      | Conditions                  |   fHCLK (MHz) |   Typ | Max (1) - TA= 25 °C   | Max (1) - TA=85 °C   | Unit - TA=105 °C   |    |
|----------|--------------------------------|-----------------------------|---------------|-------|-----------------------|----------------------|--------------------|----|
| IDD      | Supply cur- rent in Sleep mode | All peripherals enabled (2) |           216 |    82 | 96 (3)                | 109.3 (3)            | 128.3              | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals enabled (2) |           200 |    77 | 84                    | 103.4                | 122.6              | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals enabled (2) |           180 |    67 | 72 (3)                | 88.3 (3)             | 120 (3)            | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals enabled (2) |           168 |    60 | 64                    | 78.9                 | 92.7               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals enabled (2) |           144 |    46 | 49                    | 61.8                 | 73.6               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals enabled (2) |            60 |    24 | 26                    | 37.2                 | 49                 | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals enabled (2) |            25 |    14 | 16                    | 27                   | 38.8               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals disabled    |           216 |    24 | 28 (3)                | 42.9 (3)             | 62.2               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals disabled    |           200 |    22 | 26                    | 41.9                 | 61.2               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals disabled    |           180 |    19 | 21 (3)                | 33.2 (3)             | 48 (3)             | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals disabled    |           168 |    17 | 19                    | 30.1                 | 43.9               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals disabled    |           144 |    13 | 15                    | 24.6                 | 36.3               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals disabled    |            60 |     7 | 9                     | 20.5                 | 32.3               | mA |
| IDD      | Supply cur- rent in Sleep mode | All peripherals disabled    |            25 |     5 | 7                     | 18.8                 | 30.6               | mA |

1. Guaranteed by characterization results.

2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

3. Guaranteed by test in production.

Table 30. Typical and maximum current consumption in Sleep mode, regulator OFF

| Symbol     | Parameter                                            | Conditions                  |   fHCLK - (MHz) |   Typ - IDD12 |   Typ - IDD |   Max (1) - TA= 25 °C - IDD12 |   Max (1) - TA= 25 °C - IDD |   Max (1) - TA= 85 °C - IDD12 |   Max (1) - TA= 85 °C - IDD |   Max (1) - TA= 105 °C - IDD12 |   Max (1) - TA= 105 °C - IDD | Unit   |
|------------|------------------------------------------------------|-----------------------------|-----------------|---------------|-------------|-------------------------------|-----------------------------|-------------------------------|-----------------------------|--------------------------------|------------------------------|--------|
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals enabled (2) |             180 |            62 |         1.3 |                          67.5 |                           2 |                          84.4 |                           2 |                             95 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals enabled (2) |             168 |            55 |         1.3 |                          59.8 |                           2 |                          75.4 |                           2 |                             86 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals enabled (2) |             144 |            43 |         1.3 |                          46.3 |                           2 |                          59.6 |                           2 |                             70 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals enabled (2) |              60 |            22 |           1 |                            24 |                           2 |                          35.8 |                           2 |                             46 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals enabled (2) |              25 |            13 |           1 |                            15 |                           2 |                          25.8 |                           2 |                             36 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals disabled    |             180 |            17 |         1.3 |                            19 |                           2 |                          31.4 |                           2 |                             42 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals disabled    |             168 |            15 |         1.3 |                            17 |                           2 |                          28.4 |                           2 |                             40 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals disabled    |             144 |            12 |         1.2 |                            14 |                           2 |                          23.2 |                           2 |                             33 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals disabled    |              60 |             5 |           1 |                             6 |                           2 |                          19.3 |                           2 |                             29 |                            2 | mA     |
| IDD12/ IDD | Supply current in Run mode from V12 and VDD supplies | All peripherals disabled    |              25 |             3 |           1 |                             4 |                           2 |                          17.6 |                           2 |                             28 |                            2 | mA     |

![Image](DS_stm32f722ic_artifacts/image_000148_ba9c946a6f03bc1519d88111f4305d3b05e0d944f74ef88074253b105a4d1d65.png)

200

1. Guaranteed by characterization results.
2. When analog peripheral blocks such as ADCs, DACs, HSE, LSE, HSI, or LSI are ON, an additional power consumption should be considered.

Table 31. Typical and maximum current consumptions in Stop mode

| Symbol Parameter                |                                                                                   | Conditions                                                                                      |   Typ - TA = 25 °C |   Max (1) - VDD = 3.6 V - TA = 25 °C |   Max (1) - VDD = 3.6 V - TA = 85 °C |   Max (1) - VDD = 3.6 V - TA = 105 °C | Unit   |
|---------------------------------|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|--------------------|--------------------------------------|--------------------------------------|---------------------------------------|--------|
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in Run mode                           | Flash memory in Stop mode, all oscillators OFF, no IWDG                                         |               0.45 |                                    2 |                                   12 |                                    22 |        |
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in Run mode                           | Flash memory in Deep power down mode, all oscillators OFF                                       |                0.4 |                                    2 |                                   12 |                                    22 |        |
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in low-power mode                     | Flash memory in Stop mode, all oscillators OFF, no IWDG                                         |               0.32 |                                  1.5 |                                   10 |                                    18 |        |
| IDD_STOP_NM (normal mode)       | Supply current in Stop mode, main regulator in low-power mode                     | Flash memory in Deep power down mode, all oscillators OFF, no IWDG                              |               0.27 |                                  1.5 |                                   10 |                                    18 | mA     |
| IDD_STOP_UDM (under-drive mode) | Supply current in Stop mode, main regulator in low-voltage and under- drive modes | Regulator in Run mode, Flash memory in Deep power down mode, all oscillators OFF, no IWDG       |               0.15 |                                  0.8 |                                    5 |                                     7 |        |
| IDD_STOP_UDM (under-drive mode) | Supply current in Stop mode, main regulator in low-voltage and under- drive modes | Regulator in Low-power mode, Flash memory in Deep power down mode, all oscillators OFF, no IWDG |                0.1 |                                  0.7 |                                    4 |                                     7 |        |

1. Data based on characterization, tested in production.

![Image](DS_stm32f722ic_artifacts/image_000149_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 32. Typical and maximum current consumptions in Standby mode

| Symbol   | Parameter                      | Conditions                                                |   Typ (1) - TA = 25 °C - VDD = 1.7 V |   Typ (1) - TA = 25 °C - VDD= 2.4 V |   Typ (1) - TA = 25 °C - VDD = 3.3 V |   Max (2) - TA = 25 °C - VDD = 3.3 V |   Max (2) - TA = 85 °C - VDD = 3.3 V |   Max (2) - TA = 105 °C - VDD = 3.3 V | Unit   |
|----------|--------------------------------|-----------------------------------------------------------|--------------------------------------|-------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|---------------------------------------|--------|
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC and LSE OFF                          |                                 1.09 |                                1.13 |                                  1.4 |                                    4 |                                   27 |                                    55 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC and LSE OFF                           |                                 1.85 |                                1.88 |                                 2.17 |                                    5 |                                   30 |                                    60 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in low drive mode         |                                 1.65 |                                1.86 |                                 2.43 |                                    7 |                                   47 |                                  95.5 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in medium low drive mode  |                                 1.67 |                                1.88 |                                 2.46 |                                    7 |                                 47.5 |                                    97 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in medium high drive mode |                                  1.8 |                                2.01 |                                 2.61 |                                  7.5 |                                 50.5 |                                 102.5 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM OFF, RTC ON and LSE in high drive mode        |                                 1.92 |                                2.13 |                                 2.73 |                                    8 |                                   53 |                                   107 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in low drive mode          |                                 2.39 |                                 2.6 |                                 3.23 |                                    9 |                                   62 |                                   127 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in medium low drive mode   |                                 2.41 |                                2.64 |                                 3.25 |                                    9 |                                   63 |                                   128 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in medium high drive mode  |                                 2.67 |                                2.89 |                                 2.53 |                                   10 |                                   68 |                                   139 | µA     |
| IDD_STBY | Supply current in Standby mode | Backup SRAM ON, RTC ON and LSE in high drive mode         |                                 2.68 |                                 2.9 |                                 3.51 |                                   10 |                                   68 |                                   138 | µA     |

1. PDR is OFF for VDD=1.7V. When the PDR is OFF (internal reset OFF), the typical current consumption is reduced by additional 1.2 µA.

2. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000150_1d7fe85bae6c15b82bc5b15b6522eb6753c209964e89fa204ec6e5b901bf4728.png)

200

Table 33. Typical and maximum current consumptions in VBAT mode

| Symbol   | Parameter                   | Conditions (1)                                            |   Typ - TA =25 °C - VBAT = 1.7 V |   Typ - TA =25 °C - VBAT= 2.4 V |   Typ - TA =25 °C - VBAT= 3.3 V |   Max (2) - TA =85 °C - VBAT = 3.6 V |   Max (2) - Unit TA =105 °C - VBAT = 3.6 V |    |
|----------|-----------------------------|-----------------------------------------------------------|----------------------------------|---------------------------------|---------------------------------|--------------------------------------|--------------------------------------------|----|
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC and LSE OFF                          |                            0.035 |                           0.037 |                           0.043 |                                    4 |                                         10 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC and LSE OFF                           |                             0.69 |                            0.71 |                            0.73 |                                    9 |                                         20 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in low drive mode         |                             0.57 |                            0.74 |                            1.05 |                                   98 |                                        244 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in medium low drive mode  |                             0.59 |                            0.76 |                            1.08 |                                  101 |                                        251 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in medium high drive mode |                             0.69 |                            0.86 |                            1.19 |                                  111 |                                        277 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM OFF, RTC ON and LSE in high drive mode        |                              0.8 |                            0.98 |                            1.31 |                                  122 |                                        305 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in low drive mode          |                             1.22 |                            1.41 |                            1.74 |                                  162 |                                        405 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in Medium low drive mode   |                             1.25 |                            1.43 |                            1.78 |                                  166 |                                        414 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in Medium high drive mode  |                             1.46 |                            1.65 |                            2.01 |                                  187 |                                        468 | µA |
| IDD_VBAT | Supply current in VBAT mode | Backup SRAM ON, RTC ON and LSE in High drive mode         |                             1.46 |                            1.65 |                            2.01 |                                  187 |                                        468 | µA |

1. Crystal used: Abracon ABS07-120-32.768 kHz-T with a CL of 6 pF for typical values.

2. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000151_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 33. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in low drive mode)

![Image](DS_stm32f722ic_artifacts/image_000152_371316905f7c1a4137c9e51f88b6e181bd38c94edd4b559d605fb07524dc747f.png)

Figure 34. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in medium low drive mode)

![Image](DS_stm32f722ic_artifacts/image_000153_afbb1cf49babd9f314cd6e2fd4fac0fc9a30e60a0ef4f0f6d1803d4226aa9e34.png)

![Image](DS_stm32f722ic_artifacts/image_000154_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Figure 35. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in medium high drive mode)

![Image](DS_stm32f722ic_artifacts/image_000155_ac671873b713422dc2f9c3f54a714f8d314309f41df415e408b3e28551e00f94.png)

Figure 36. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in high drive mode)

![Image](DS_stm32f722ic_artifacts/image_000156_865084f8cc102de5c3a624f2f7ad1743340567811e78a33c07812ce58bbc7e24.png)

![Image](DS_stm32f722ic_artifacts/image_000157_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 37. Typical VBAT current consumption (RTC ON/BKP SRAM OFF and LSE in high medium drive mode)

![Image](DS_stm32f722ic_artifacts/image_000158_7f3887999825ef136fd1d2e47a14f83c1269fe75a83cf3b6e5cf61fbc1c70297.png)

## I/O system current consumption

The current consumption of the I/O system has two components: static and dynamic.

I/O static current consumption

All the I/Os used as input with pull-up or pull-down generate current consumption when the pin is externally held to the opposite level. The value of this current consumption can be simply computed by using the pull-up/pull-down resistors values given in Table 61: I/O static characteristics.

For the output pins, any internal or external pull-up or pull-down and external load must also be considered to estimate the current consumption.

Additional I/O current consumption is due to I/Os configured as inputs if an intermediate voltage level is externally applied. This current consumption is caused by the input Schmitt trigger circuits used to discriminate the input value. Unless this specific configuration is required by the application, this supply current consumption can be avoided by configuring these I/Os in analog mode. This is notably the case of ADC input pins which must be configured as analog inputs.

Caution: Any floating input pin can also settle to an intermediate voltage level or switch inadvertently, as a result of external electromagnetic noise. To avoid current consumption related to floating pins, they must either be configured in analog mode, or forced internally to a definite digital value. This can be done either by using pull-up/down resistors or by configuring the pins in output mode.

I/O dynamic current consumption

In addition to the internal peripheral current consumption (see Table 35: Peripheral current consumption), the I/Os used by an application also contribute to the current consumption. When an I/O pin switches, it uses the current from the MCU supply voltage to supply the I/O

![Image](DS_stm32f722ic_artifacts/image_000159_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

200

pin circuitry and to charge/discharge the capacitive load internal and external connected to the pin:

<!-- formula-not-decoded -->

## Where

ISW is the current sunk by a switching I/O to charge/discharge the capacitive load.

VDD is the MCU supply voltage.

fSW is the I/O switching frequency.

C is the total capacitance seen by the I/O pin: C = CINT+ CEXT.

The test pin is configured in push-pull output mode and is toggled by software at a fixed frequency.

Table 34. Switching output I/O current consumption (1)

| Symbol   | Parameter             | Conditions                        |   I/O toggling frequency (fsw) MHz |   Typ VDD = 3.3 V | Typ VDD = 1.8 V   | Unit   |
|----------|-----------------------|-----------------------------------|------------------------------------|-------------------|-------------------|--------|
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                  2 |               0.1 | 0.1               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                  8 |               0.4 | 0.2               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 25 |               1.1 | 0.7               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 50 |               2.4 | 1.3               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 60 |               3.1 | 1.6               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 84 |               4.3 | 2.4               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                 90 |               4.9 | 2.6               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                100 |               5.4 | 2.8               | mA     |
| IDDIO    | I/O switching current | CEXT = 0 pF C = CINT + CS + CEXT  |                                108 |               5.6 | -                 | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                  2 |               0.2 | 0.1               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                  8 |               0.6 | 0.3               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                 25 |               1.8 | 1.1               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                 50 |               3.1 | 2.3               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                 60 |               4.6 | 3.4               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                 84 |               9.7 | 3.6               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                 90 |             10.12 | 5.2               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                100 |             14.92 | 5.4               | mA     |
| IDDIO    | I/O switching current | CEXT = 10 pF C = CINT + CS + CEXT |                                108 |             18.11 | -                 | mA     |

![Image](DS_stm32f722ic_artifacts/image_000160_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 34. Switching output I/O current consumption (1) (continued)

| Symbol   | Parameter             | Conditions                        |   I/O toggling frequency (fsw) MHz |   Typ VDD = 3.3 V | Typ VDD = 1.8 V   | Unit   |
|----------|-----------------------|-----------------------------------|------------------------------------|-------------------|-------------------|--------|
| IDDIO    | I/O switching current | CEXT = 22 pF C = CINT + CS + CEXT |                                  2 |               0.3 | 0.1               | mA     |
| IDDIO    | I/O switching current | CEXT = 22 pF C = CINT + CS + CEXT |                                  8 |               1.0 | 0.5               | mA     |
| IDDIO    | I/O switching current | CEXT = 22 pF C = CINT + CS + CEXT |                                 25 |               3.5 | 1.6               | mA     |
| IDDIO    | I/O switching current | CEXT = 22 pF C = CINT + CS + CEXT |                                 50 |               5.9 | 4.2               | mA     |
| IDDIO    | I/O switching current | CEXT = 22 pF C = CINT + CS + CEXT |                                 60 |              10.0 | 4.4               | mA     |
| IDDIO    | I/O switching current | CEXT = 22 pF C = CINT + CS + CEXT |                                 84 |             19.12 | 5.8               | mA     |
| IDDIO    | I/O switching current | CEXT = 22 pF C = CINT + CS + CEXT |                                 90 |              19.6 | -                 | mA     |
| IDDIO    | I/O switching current | CEXT = 33 pF C = CINT + CS + CEXT |                                  2 |               0.3 | 0.2               | mA     |
| IDDIO    | I/O switching current | CEXT = 33 pF C = CINT + CS + CEXT |                                  8 |               1.3 | 0.7               | mA     |
| IDDIO    | I/O switching current | CEXT = 33 pF C = CINT + CS + CEXT |                                 25 |               3.5 | 2.3               | mA     |
| IDDIO    | I/O switching current | CEXT = 33 pF C = CINT + CS + CEXT |                                 50 |             10.26 | 5.19              | mA     |
| IDDIO    | I/O switching current | CEXT = 33 pF C = CINT + CS + CEXT |                                 60 |             16.53 | -                 | mA     |

1. CINT + CS, PCB board capacitance including the pad pin is estimated to15 pF.

## On-chip peripheral current consumption

The MCU is placed under the following conditions:

- At startup, all I/O pins are in analog input configuration.
- All peripherals are disabled unless otherwise mentioned.
- I/O compensation cell enabled
- The ART/L1-cache is ON.
- Scale 1 mode selected, internal digital voltage V12 = 1.32 V.
- HCLK is the system clock. fPCLK1 = fHCLK/4, and fPCLK2 = fHCLK/2.

The given value is calculated by measuring the difference of current consumption

- with all peripherals clocked off
- with only one peripheral clocked on
- fHCLK = 216 MHz (Scale 1 + over-drive ON), fHCLK = 168 MHz (Scale 2), fHCLK = 144 MHz (Scale 3)
- Ambient operating temperature is 25 °C and VDD=3.3 V.

![Image](DS_stm32f722ic_artifacts/image_000161_603b23453c87c703f985f8cda0783416f532d6347d46bb7a6b3841dc9ff82f00.png)

200

Table 35. Peripheral current consumption

|                      | Peripheral            | IDD(Typ) (1) - Scale 1   | IDD(Typ) (1) - Scale 2   | IDD(Typ) (1) - Scale 3   | Unit   |
|----------------------|-----------------------|--------------------------|--------------------------|--------------------------|--------|
|                      | GPIOA                 | 3.6                      | 3.4                      | 2.9                      | µA/MHz |
|                      | GPIOB                 | 3.7                      | 3.6                      | 3.1                      | µA/MHz |
|                      | GPIOC                 | 3.7                      | 3.4                      | 3.0                      | µA/MHz |
|                      | GPIOD                 | 3.7                      | 3.6                      | 3.0                      | µA/MHz |
|                      | GPIOE                 | 3.6                      | 3.4                      | 2.9                      | µA/MHz |
|                      | GPIOF                 | 3.5                      | 3.4                      | 2.9                      | µA/MHz |
|                      | AHB1 GPIOG            | 3.5                      | 3.3                      | 2.8                      | µA/MHz |
|                      | (up to 216 MHz) GPIOH | 3.5                      | 3.4                      | 2.9                      | µA/MHz |
|                      | GPIOI                 | 3.5                      | 3.3                      | 2.9                      | µA/MHz |
|                      | CRC                   | 1.2                      | 1.1                      | 0.9                      | µA/MHz |
|                      | BKPSRAM               | 0.8                      | 0.7                      | 0.6                      | µA/MHz |
|                      | DMA1                  | 3.07 x N + 8.7           | 2.98 x N + 8.4           | 2.52 x N + 7.02          | µA/MHz |
|                      | DMA2                  | 3.01 x N + 7.98          | 2.95 x N + 7.95          | 2.48 x N + 6.69          | µA/MHz |
|                      | OTG_HS+ULPI           | 54.4                     | 53.2                     | 44.6                     | µA/MHz |
| AHB2 (up to          | RNG                   | 1.9                      | 1.8                      | 1.6                      | µA/MHz |
| AHB2 (up to          | 216 MHz) USB_OTG_FS   | 28.7                     | 27.9                     | 23.5                     | µA/MHz |
| AHB3 (up to 216 MHz) | FMC                   | 16.2                     | 15.8                     | 13.3                     | µA/MHz |
| AHB3 (up to 216 MHz) | QSPI                  | 16.9                     | 16.3                     | 13.8                     | µA/MHz |
| Bus matrix (2)       | Bus matrix (2)        | 15.8                     | 12.8                     | 8.5                      | µA/MHz |

![Image](DS_stm32f722ic_artifacts/image_000162_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000163_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

Table 35. Peripheral current consumption (continued)

| Peripheral           |   IDD(Typ) (1) - Scale 1 |   IDD(Typ) (1) - Scale 2 |   IDD(Typ) (1) - Scale 3 | Unit   |
|----------------------|--------------------------|--------------------------|--------------------------|--------|
| TIM2                 |                     19.3 |                     18.2 |                     15.6 | µA/MHz |
| TIM3                 |                       15 |                       14 |                     12.2 |        |
| TIM4                 |                     15.7 |                     15.1 |                     12.8 |        |
| TIM5                 |                       18 |                     16.9 |                     14.4 |        |
| TIM6                 |                      3.7 |                      3.1 |                      2.8 |        |
| TIM7                 |                      3.5 |                      2.9 |                      2.5 |        |
| TIM12                |                      8.1 |                      7.8 |                      6.4 |        |
| TIM13                |                      6.1 |                      5.1 |                      4.7 |        |
| TIM14                |                      6.3 |                      5.6 |                      4.7 |        |
| LPTIM1               |                      9.4 |                      9.8 |                      8.3 |        |
| WWDG                 |                      2.4 |                      1.3 |                      1.4 |        |
| APB1 SPI2/I2S2 (3)   |                      6.7 |                        6 |                      5.3 |        |
| (up to SPI3/I2S3 (3) |                      4.8 |                      3.8 |                      3.3 |        |
| 54 MHz) USART2       |                     13.3 |                       12 |                     10.6 |        |
| USART3               |                     12.8 |                       12 |                     10.3 |        |
| UART4                |                     11.7 |                     10.7 |                      9.2 |        |
| UART5                |                     11.7 |                     10.2 |                      8.9 |        |
| I2C1                 |                     10.6 |                      9.6 |                      8.3 |        |
| I2C2                 |                     10.6 |                      9.6 |                      8.3 |        |
| I2C3                 |                     10.7 |                      9.8 |                      8.3 |        |
| CAN1                 |                      8.9 |                        8 |                      6.9 |        |
| PWR                  |                     11.3 |                     11.3 |                      8.9 |        |
| DAC (4)              |                      6.1 |                      5.1 |                      4.4 |        |
| UART7                |                     13.3 |                       12 |                     10.3 |        |
| UART8                |                     12.6 |                     11.6 |                      9.7 |        |

200

Table 35. Peripheral current consumption (continued)

| Peripheral                |   IDD(Typ) (1) - Scale 1 |   IDD(Typ) (1) - Scale 2 |   IDD(Typ) (1) - Scale 3 | Unit   |
|---------------------------|--------------------------|--------------------------|--------------------------|--------|
| TIM1                      |                     24.9 |                     23.8 |                       20 | µA/MHz |
| TIM8                      |                     24.5 |                     23.7 |                       20 | µA/MHz |
| USART1                    |                     12.4 |                     11.6 |                       10 | µA/MHz |
| USART6                    |                     12.3 |                     11.7 |                       10 | µA/MHz |
| ADC1 (5)                  |                      6.3 |                      5.8 |                      4.9 | µA/MHz |
| ADC2 (5)                  |                      6.3 |                      5.6 |                      4.9 | µA/MHz |
| ADC3 (5)                  |                      6.4 |                      5.8 |                        5 | µA/MHz |
| SDMMC1                    |                      9.1 |                      8.3 |                      7.1 | µA/MHz |
| SDMMC2                    |                        7 |                      7.2 |                        6 | µA/MHz |
| APB2 (up to SPI1/I2S1 (3) |                      3.2 |                      3.2 |                      2.6 | µA/MHz |
| 108 MHz) SPI4             |                      2.9 |                      2.9 |                      2.2 | µA/MHz |
| SYSCFG                    |                        1 |                        1 |                      0.7 | µA/MHz |
| TIM9                      |                      9.9 |                      9.1 |                      7.8 | µA/MHz |
| TIM10                     |                        7 |                      6.4 |                      5.6 | µA/MHz |
| TIM11                     |                      7.2 |                      6.8 |                      5.7 | µA/MHz |
| SPI5                      |                      4.8 |                      4.1 |                      3.6 | µA/MHz |
| SAI1                      |                      5.6 |                      4.9 |                      4.2 | µA/MHz |
| SAI2                      |                      5.4 |                      4.7 |                        4 | µA/MHz |
| USB PHY HS Controller     |                      8.3 |                      7.9 |                      6.7 | µA/MHz |

1. When the I/O compensation cell is ON, IDD typical value increases by 0.22 mA.
2. The BusMatrix is automatically active when at least one master is ON.
3. To enable an I2S peripheral, first set the I2SMOD bit and then the I2SE bit in the SPI\_I2SCFGR register.
4. When the DAC is ON and EN1/2 bits are set in DAC\_CR register, add an additional power consumption of 0.75 mA per DAC channel for the analog part.
5. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.73 mA per ADC for the analog part.

![Image](DS_stm32f722ic_artifacts/image_000164_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## USB OTG HS and USB OTG HS PHY current consumption (on STM32F723xx devices)

The MCU is placed under the following conditions:

- STM32 MCU is enumerated as a HID device.
- fHCLK = 216 MHz (Scale 1 + over-drive ON), fHCLK = 168 MHz (Scale 2), fHCLK = 144 MHz (Scale 3)

The given value is calculated by measuring the difference of current consumption in case:

- USB is configured but no transfer is done.
- USB is configured and there is a transmission on going.
- Ambient operating temperature is 25 °C, VDD = VDDUSB = 3.3 V.

Table 36. USB OTG HS and USB OTG PHY HS current consumption

| -                                                 |   IDD (Typ) - Scale 1 |   IDD (Typ) - Scale 2 |   IDD (Typ) - Scale 3 | Unit   |
|---------------------------------------------------|-----------------------|-----------------------|-----------------------|--------|
| USB OTG HS and USB OTG HS PHY current consumption |                 50.16 |                 44.92 |                 38.98 | mA     |

## 6.3.8 Wakeup time from low-power modes

The wakeup times given in Table 37 are measured starting from the wakeup event trigger up to the first instruction executed by the CPU:

- For Stop or Sleep modes: the wakeup event is WFE.
- WKUP (PA0) pin is used to wakeup from Standby, Stop and Sleep modes.

All timings are derived from tests performed under ambient temperature and VDD = 3.3 V.

Table 37. Low-power mode wakeup timings

| Symbol       | Parameter                                                 | Conditions                                                         |   Typ (1) |   Max (1) | Unit             |
|--------------|-----------------------------------------------------------|--------------------------------------------------------------------|-----------|-----------|------------------|
| tWUSLEEP (2) | Wakeup from Sleep mode                                    | -                                                                  |        13 |        13 | CPU clock cycles |
| tWUSTOP (2)  | Wakeup from Stop mode with MR/LP regulator in normal mode | Main regulator is ON                                               |        14 |      14.9 | µs               |
| tWUSTOP (2)  | Wakeup from Stop mode with MR/LP regulator in normal mode | Main regulator is ON and Flash memory in Deep power down mode      |     104.1 |     107.6 | µs               |
| tWUSTOP (2)  | Wakeup from Stop mode with MR/LP regulator in normal mode | Low power regulator is ON                                          |      21.4 |      24.2 | µs               |
| tWUSTOP (2)  | Wakeup from Stop mode with MR/LP regulator in normal mode | Low power regulator is ON and Flash memory in Deep power down mode |     111.5 |     116.5 | µs               |

![Image](DS_stm32f722ic_artifacts/image_000165_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Table 37. Low-power mode wakeup timings (continued)

| Symbol       | Parameter                                                      | Conditions                                                                     |   Typ (1) |   Max (1) | Unit   |
|--------------|----------------------------------------------------------------|--------------------------------------------------------------------------------|-----------|-----------|--------|
| tWUSTOP (2)  | Wakeup from Stop mode with MR/LP regulator in Under-drive mode | Main regulator in under-drive mode (Flash memory in Deep power-down mode)      |     107.4 |     113.2 | µs     |
| tWUSTOP (2)  | Wakeup from Stop mode with MR/LP regulator in Under-drive mode | Low power regulator in under-drive mode (Flash memory in Deep power-down mode) |     112.7 |       120 | µs     |
| tWUSTDBY (2) | Wakeup from Standby mode                                       | Exit Standby mode on rising edge                                               |       308 |       313 | µs     |
| tWUSTDBY (2) | Wakeup from Standby mode                                       | Exit Standby mode on falling edge                                              |       307 |       313 | µs     |

1. Guaranteed by characterization results.

2. The wakeup times are measured from the wakeup event to the point in which the application code reads the first

## 6.3.9 External clock source characteristics

## High-speed external user clock generated from an external source

In bypass mode the HSE oscillator is switched off and the input pin is a standard I/O. The external clock signal has to respect the Table 61: I/O static characteristics. However, the recommended clock input waveform is shown in Figure 38.

The characteristics given in Table 38 result from tests performed using an high-speed external clock source, and under ambient temperature and supply voltage conditions summarized in Table 16.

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

![Image](DS_stm32f722ic_artifacts/image_000166_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## Low-speed external user clock generated from an external source

In bypass mode the LSE oscillator is switched off and the input pin is a standard I/O. The external clock signal has to respect the Table 61: I/O static characteristics. However, the recommended clock input waveform is shown in Figure 39.

The characteristics given in Table 39 result from tests performed using an low-speed external clock source, and under ambient temperature and supply voltage conditions summarized in Table 16.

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

Figure 38. High-speed external clock source AC timing diagram

![Image](DS_stm32f722ic_artifacts/image_000167_27226512cf80cd3d1a22e41690a80e7f1eff29d1ebf567eb11f459ca1e849f11.png)

![Image](DS_stm32f722ic_artifacts/image_000168_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

200

Figure 39. Low-speed external clock source AC timing diagram

![Image](DS_stm32f722ic_artifacts/image_000169_ee6f76b5f3fe06ed7fb7866f0da79e3ccf1c999fef42d5755ba8a61cd84a2e7b.png)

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

![Image](DS_stm32f722ic_artifacts/image_000170_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

For CL1 and CL2, it is recommended to use high-quality external ceramic capacitors in the 5 pF to 25 pF range (typ.), designed for high-frequency applications, and selected to match the requirements of the crystal or resonator (see Figure 40). CL1 and CL2 are usually the same size. The crystal manufacturer typically specifies a load capacitance which is the series combination of CL1 and CL2. PCB and MCU pin capacitance must be included (10 pF can be used as a rough estimate of the combined pin and board capacitance) when sizing CL1 and CL2.

Note: For information on selecting the crystal, refer to the application note AN2867 "Oscillator design guide for ST microcontrollers" available from the ST website www.st.com.

Figure 40. Typical application with an 8 MHz crystal

![Image](DS_stm32f722ic_artifacts/image_000171_0a1a053523f7ae8c2cd7666e08cc67f277463743575316028a8d8c7ba74c2c62.png)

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

![Image](DS_stm32f722ic_artifacts/image_000172_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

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

Note: For information on selecting the crystal, refer to the application note AN2867 "Oscillator design guide for ST microcontrollers" available from the ST Microelectronics website www.st.com.

Figure 41. Typical application with a 32.768 kHz crystal

![Image](DS_stm32f722ic_artifacts/image_000173_51e4eb3686cd08d888ca252806f2f033c4059b3ca6867584265148feda67799f.png)

## 6.3.10 Internal clock source characteristics

The parameters given in Table 42 and Table 43 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 16.

## High-speed internal (HSI) RC oscillator

Table 42. HSI oscillator characteristics (1)

| Symbol   | Parameter                      | Conditions             | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------|------------------------|-------|-------|-------|--------|
| fHSI     | Frequency                      | -                      | -     | 16    | -     | MHz    |
| ACCHSI   | HSI user trimming step (2)     | -                      | -     | -     | 1     | %      |
| ACCHSI   | Accuracy of the HSI oscillator | TA = -40 to 105 °C (3) | - 8   | -     | 4.5   | %      |
| ACCHSI   | Accuracy of the HSI oscillator | TA = -10 to 85 °C (3)  | - 4   | -     | 4     | %      |
| ACCHSI   | Accuracy of the HSI oscillator | TA = 25 °C (4)         | - 1   | -     | 1     | %      |

![Image](DS_stm32f722ic_artifacts/image_000174_a08841a15888d8f55895790a91a0b0de49bd003674c50837eac883d6ad8aa80e.png)

![Image](DS_stm32f722ic_artifacts/image_000175_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Table 42. HSI oscillator characteristics (1) (continued)

| Symbol       | Parameter                        | Conditions   | Min   |   Typ |   Max | Unit   |
|--------------|----------------------------------|--------------|-------|-------|-------|--------|
| tsu(HSI) (2) | HSI oscillator startup time      | -            | -     |   2.2 |     4 | µs     |
| IDD(HSI) (2) | HSI oscillator power consumption | -            | -     |    60 |    80 | µA     |

1. VDD = 3.3 V, PLL OFF, TA = -40 to 105 °C unless otherwise specified.
2. Guaranteed by design.
3. Guaranteed by characterization results.
4. Factory calibrated, parts not soldered.
1. Guaranteed by characterization results.

Figure 42. ACCHSI versus temperature

![Image](DS_stm32f722ic_artifacts/image_000176_b8e6e5a9ce1439ce743579cf0e4c0c26cd8cfa7f1d77edc55b7b7c7a5b7ca3e4.png)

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

200

Figure 43. LSI deviation versus temperature

![Image](DS_stm32f722ic_artifacts/image_000177_dcfe0bd52cfd1b5a86d57d845951aa6ac35458f5e0d3644e8b59c8fae6488b67.png)

## 6.3.11 PLL characteristics

The parameters given in Table 44 and Table 45 are derived from tests performed under temperature and VDD supply voltage conditions summarized in Table 16.

Table 44. Main PLL characteristics

| Symbol     | Parameter                          | Conditions         | Min      | Typ   |   Max | Unit   |
|------------|------------------------------------|--------------------|----------|-------|-------|--------|
| fPLL_IN    | PLL input clock (1)                | -                  | 0.95 (2) | 1     |  2.10 | MHz    |
| fPLL_OUT   | PLL multiplier output clock        | -                  | 24       | -     |   216 | MHz    |
| fPLL48_OUT | 48 MHz PLL multiplier output clock | -                  | -        | 48    |    75 | MHz    |
| fVCO_OUT   | PLL VCO output                     | -                  | 100      | -     |   432 | MHz    |
| tLOCK      | PLL lock time                      | VCO freq = 100 MHz | 75       | -     |   200 | µs     |
| tLOCK      | PLL lock time                      | VCO freq = 432 MHz | 100      | -     |   300 | µs     |

![Image](DS_stm32f722ic_artifacts/image_000178_3412308800a96f66d5cdf09f831329015cf684ff684b99913c0f84e4cc7ed3dc.png)

Table 44. Main PLL characteristics (continued)

| Symbol        | Parameter                                 | Conditions                               | Conditions                               | Min       | Typ   | Max       | Unit   |
|---------------|-------------------------------------------|------------------------------------------|------------------------------------------|-----------|-------|-----------|--------|
| Jitter (3)    |                                           | System clock 216 MHz                     | RMS                                      | -         | 25    | -         | ps     |
| Jitter (3)    | Cycle-to-cycle jitter                     | System clock 216 MHz                     | peak to peak                             | -         | ±150  | -         | ps     |
| Jitter (3)    | Period Jitter                             | System clock 216 MHz                     | RMS                                      | -         | 15    | -         | ps     |
| Jitter (3)    |                                           | System clock 216 MHz                     | peak to peak                             | -         | ±200  | -         | ps     |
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

| Symbol       | Parameter                              | Conditions                                                     | Conditions                                                     | Min      | Typ   | Max   | Unit   |
|--------------|----------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|----------|-------|-------|--------|
| fPLLI2S_IN   | PLLI2S input clock (1)                 | -                                                              | -                                                              | 0.95 (2) | 1     | 2.10  | MHz    |
| fPLLI2SQ_OUT | PLLI2S multiplier output clock for SAI | -                                                              | -                                                              | -        | -     | 216   | MHz    |
| fPLLI2SR_OUT | PLLI2S multiplier output clock for I2S | -                                                              | -                                                              | -        | -     | 216   | MHz    |
| fVCO_OUT     | PLLI2S VCO output                      | -                                                              | -                                                              | 100      | -     | 432   | MHz    |
| tLOCK        | PLLI2S lock time                       | VCO freq = 100 MHz                                             | VCO freq = 100 MHz                                             | 75       | -     | 200   | µs     |
| tLOCK        | PLLI2S lock time                       | VCO freq = 432 MHz                                             | VCO freq = 432 MHz                                             | 100      | -     | 300   | µs     |
| Jitter (3)   | Master I2S clock jitter                | Cycle to cycle at 12.288 MHz on                                | RMS                                                            | -        | 90    | -     | ps     |
| Jitter (3)   | Master I2S clock jitter                | Cycle to cycle at 12.288 MHz on                                | 48KHz period, N=432, R=5 peak to peak                          | -        | ±280  | -     | ps     |
| Jitter (3)   | Master I2S clock jitter                | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | -        | 90    | -     | ps     |
| Jitter (3)   | WS I2S clock jitter                    | Cycle to cycle at 48 kHz on 1000 samples                       | Cycle to cycle at 48 kHz on 1000 samples                       | -        | 400   | -     | ps     |

![Image](DS_stm32f722ic_artifacts/image_000179_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

200

Table 45. PLLI2S characteristics (continued)

| Symbol           | Parameter                        | Conditions                            | Min       | Typ   | Max       | Unit   |
|------------------|----------------------------------|---------------------------------------|-----------|-------|-----------|--------|
| IDD(PLLI2S) (4)  | PLLI2S power consumption on VDD  | VCO freq = 100 MHz VCO freq = 432 MHz | 0.15 0.45 | -     | 0.40 0.75 | mA     |
| IDDA(PLLI2S) (4) | PLLI2S power consumption on VDDA | VCO freq = 100 MHz VCO freq = 432 MHz | 0.30 0.55 | -     | 0.40 0.85 | mA     |

1. Take care of using the appropriate division factor M to have the specified PLL input clock values.
2. Guaranteed by design.
3. Value given with main PLL running.
4. Guaranteed by characterization results.
1. Take care of using the appropriate division factor M to have the specified PLL input clock values.
2. Guaranteed by design.
3. Value given with main PLL running.
4. Guaranteed by characterization results.

Table 46. PLLISAI characteristics

| Symbol           | Parameter                                 | Conditions                                                     | Conditions                                                     | Min       | Typ   | Max       | Unit   |
|------------------|-------------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|-----------|-------|-----------|--------|
| fPLLSAI_IN       | PLLSAI input clock (1)                    | -                                                              | -                                                              | 0.95 (2)  | 1     | 2.10      | MHz    |
| fPLLSAIP_OUT     | PLLSAI multiplier output clock for 48 MHz | -                                                              | -                                                              | -         | 48    | 75        | MHz    |
| fPLLSAIQ_OUT     | PLLSAI multiplier output clock for SAI    | -                                                              | -                                                              | -         | -     | 216       | MHz    |
| fVCO_OUT         | PLLSAI VCO output                         | -                                                              | -                                                              | 100       | -     | 432       | MHz    |
| tLOCK            | PLLSAI lock time                          | VCO freq = 100 MHz                                             | VCO freq = 100 MHz                                             | 75        | -     | 200       | µs     |
| tLOCK            | PLLSAI lock time                          | VCO freq = 432 MHz                                             | VCO freq = 432 MHz                                             | 100       | -     | 300       | µs     |
| Jitter (3)       | Master SAI clock jitter                   | Cycle to cycle at 12.288 MHz on 48KHz period, N=432, R=5       | RMS                                                            | -         | 90    | -         | ps     |
| Jitter (3)       | Master SAI clock jitter                   | Cycle to cycle at 12.288 MHz on 48KHz period, N=432, R=5       | peak to peak                                                   | -         | ± 280 | -         | ps     |
| Jitter (3)       | Master SAI clock jitter                   | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | Average frequency of 12.288 MHz N = 432, R = 5 on 1000 samples | -         | 90    | -         | ps     |
| Jitter (3)       | FS clock jitter                           | Cycle to cycle at 48 KHz on 1000 samples                       | Cycle to cycle at 48 KHz on 1000 samples                       | -         | 400   | -         | ps     |
| IDD(PLLSAI) (4)  | PLLSAI power consumption on VDD           | VCO freq = 100 MHz VCO freq = 432 MHz                          | VCO freq = 100 MHz VCO freq = 432 MHz                          | 0.15 0.45 | -     | 0.40 0.75 | mA     |
| IDDA(PLLSAI) (4) | PLLSAI power consumption on VDDA          | VCO freq = 100 MHz VCO freq = 432 MHz                          | VCO freq = 100 MHz VCO freq = 432 MHz                          | 0.30 0.55 | -     | 0.40 0.85 | mA     |

![Image](DS_stm32f722ic_artifacts/image_000180_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 6.3.12 PLL spread spectrum clock generation (SSCG) characteristics

The spread spectrum clock generation (SSCG) feature is used to reduce electromagnetic interferences (see Table 57: EMI characteristics for fHSE = 25 MHz and fHCLK = 250 MHz). It is available only on the main PLL.

Table 47. SSCG parameters constraint

| Symbol            | Parameter             | Min   | Typ   | Max (1)   | Unit   |
|-------------------|-----------------------|-------|-------|-----------|--------|
| fMod              | Modulation frequency  | -     | -     | 10        | kHz    |
| md                | Peak modulation depth | 0.25  | -     | 2         | %      |
| MODEPER * INCSTEP | -                     | -     | -     | 2 15 - 1  | -      |

1. Guaranteed by design.

Equation 1

The frequency modulation period (MODEPER) is given by the equation below:

<!-- formula-not-decoded -->

fPLL\_IN and fMod must be expressed in Hz.

As an example:

If fPLL\_IN = 1 MHz, and fMOD = 1 kHz, the modulation depth (MODEPER) is given by equation 1:

<!-- formula-not-decoded -->

![Image](DS_stm32f722ic_artifacts/image_000181_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

Equation 2

Equation 2 calculates the increment step (INCSTEP):

<!-- formula-not-decoded -->

fVCO\_OUT must be expressed in MHz.

With a modulation depth (md) = ±2 % (4 % peak to peak), and PLLN = 240 (in MHz):

<!-- formula-not-decoded -->

An amplitude quantization error may be generated because the linear modulation profile is obtained by taking the quantized values (rounded to the nearest integer) of MODPER and INCSTEP. As a result, the achieved modulation depth is quantized. The percentage quantized modulation depth is given by the following formula:

<!-- formula-not-decoded -->

As a result:

<!-- formula-not-decoded -->

200

Figure 44 and Figure 45 show the main PLL output clock waveforms in center spread and down spread modes, where:

- F0 is fPLL\_OUT nominal.
- Tmode is the modulation period.
- md is the modulation depth.

Figure 44. PLL output clock waveforms in center spread mode

![Image](DS_stm32f722ic_artifacts/image_000182_887dd2904fbe85933847e8fcc9d70c8c10ebd043ab28df7ac922aebc21f95e53.png)

Figure 45. PLL output clock waveforms in down spread mode

![Image](DS_stm32f722ic_artifacts/image_000183_313a7cd8235d23e99ef8435d2df53cdccd86a70e5c93582311a16e759e9ee780.png)

## 6.3.13 USB OTG HS PHY PLLs characteristics (on STM32F723xx devices)

The parameters given in Table 48 are derived from tests performed under temperature and VDD supply voltage conditions summarized in Table 16.

Table 48. USB OTG HS PLL1 characteristics (1)

| Symbol     | Parameter                      | Conditions   | Min                  | Typ                  | Max                  | Unit   |
|------------|--------------------------------|--------------|----------------------|----------------------|----------------------|--------|
| fPLL1_IN   | PLL1 input clock               | -            | 12, 12.5, 16, 24, 25 | 12, 12.5, 16, 24, 25 | 12, 12.5, 16, 24, 25 | MHz    |
| fPLL1_OUT  | PLL1 output clock (2)          | -            | -                    | 60                   | -                    | MHz    |
| fVCO_OUT   | PLL1 VCO output                | -            | 600                  | -                    | 720                  | MHz    |
| tLOCK      | PLL1 lock time (2)             | -            | -                    | -                    | 22                   | µs     |
| IDD(PLL1)  | PLL1 digital power consumption | -            | -                    | -                    | 1.8                  | mA     |
| IDDA(PLL1) | PLL1 analog power consumption  | -            | -                    | -                    | 2.75                 | mA     |

![Image](DS_stm32f722ic_artifacts/image_000184_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

1. Guaranteed by design.
2. Based on test during characterization.
1. Guaranteed by design.
2. Based on test during characterization.

Table 49. USB OTG HS PLL2 characteristics (1)

| Symbol     | Parameter                      | Conditions   | Min   | Typ   | Max   | Unit   |
|------------|--------------------------------|--------------|-------|-------|-------|--------|
| fPLL2_IN   | PLL2 input clock               | -            | -     | 60    | -     | MHz    |
| fPLL2_OUT  | PLL2 output clock (2)          | -            | -     | 480   | -     | MHz    |
| fVCO_OUT   | PLL2 VCO output                | -            | -     | 480   | -     | MHz    |
| tLOCK      | PLL2 lock time (2)             | -            | -     | -     | 91    | µs     |
| IDD(PLL2)  | PLL2 digital power consumption | -            | -     | -     | 2.1   | mA     |
| IDDA(PLL2) | PLL2 analog power consumption  | -            | -     | -     | 1.5   | mA     |

## 6.3.14 USB OTG HS PHY regulator characteristics

The parameters given in Table 50 are derived from tests performed under temperature and VDD supply voltage conditions summarized in Table 16.

Table 50. USB OTG HS PHY regulator characteristics (1)

| Symbol      | Parameter                            | Conditions   |   Min |   Typ |   Max | Unit   |
|-------------|--------------------------------------|--------------|-------|-------|-------|--------|
| VDD12OTGHS  | 1.2 V internal voltage on VDD12OTGHS | -            |  1.18 |   1.2 |  1.24 | V      |
| CEXT        | External capacitor on VDD12OTGHS     | -            |   1.1 |   2.2 |   3.3 | µF     |
| IDDPHYHSREG | Regulator power consumption          | -            |   100 |   120 |   125 | µA     |

1. Based on test during characterization.

![Image](DS_stm32f722ic_artifacts/image_000185_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

## 6.3.15 USB HS PHY external resistor characteristics (on STM32F723xx devices)

Table 51. USB HS PHY external resistor characteristics (on STM32F723xx devices)

| Symbol   | Parameter                                                         | Conditions                   |   Min |   Typ |   Max | Unit   |
|----------|-------------------------------------------------------------------|------------------------------|-------|-------|-------|--------|
| REXT     | External calibration resistor connected (to GND) from OTG_HS_REXT | Required if using USB HS PHY |  2.97 |  3.00 |  3.03 | kΩ     |

## 6.3.16 Memory characteristics

## Flash memory

The characteristics are given at TA = -40 to 105 °C unless otherwise specified.

The devices are shipped to customers with the Flash memory erased.

Table 52. Flash memory characteristics

| Symbol   | Parameter      | Conditions                           | Min   |   Typ | Max   | Unit   |
|----------|----------------|--------------------------------------|-------|-------|-------|--------|
| IDD      | Supply current | Write/erase 8-bit mode, VDD = 1.7 V  | -     |   6.7 | -     | mA     |
| IDD      | Supply current | Write/erase 16-bit mode, VDD = 2.1 V | -     |   9.2 | -     | mA     |
| IDD      | Supply current | Write/erase 32-bit mode, VDD = 3.3 V | -     |  12.6 | -     | mA     |

Table 53. Flash memory programming

| Symbol      | Parameter                      | Conditions                                    | Min (1)   |   Typ | Max (1)   | Unit   |
|-------------|--------------------------------|-----------------------------------------------|-----------|-------|-----------|--------|
| tprog       | Word programming time          | Program/erase parallelism (PSIZE) = x 8/16/32 | -         |    16 | 100 (2)   | µs     |
| tERASE16KB  | Sector (16 Kbytes) erase time  | Program/erase parallelism (PSIZE) = x 8       | -         |   346 | 418       | ms     |
| tERASE16KB  | Sector (16 Kbytes) erase time  | Program/erase parallelism (PSIZE) = x 16      | -         |   252 | 312       | ms     |
| tERASE16KB  | Sector (16 Kbytes) erase time  | Program/erase parallelism (PSIZE) = x 32      | -         |   208 | 265       | ms     |
| tERASE128KB | Sector (128 Kbytes) erase time | Program/erase parallelism (PSIZE) = x 8       | -         |  1953 | 2500      | ms     |
| tERASE128KB | Sector (128 Kbytes) erase time | Program/erase parallelism (PSIZE) = x 16      | -         |  1252 | 1639      | ms     |
| tERASE128KB | Sector (128 Kbytes) erase time | Program/erase parallelism (PSIZE) = x 32      | -         |   927 | 1322      | ms     |
| tERASE64KB  | Sector (64 Kbytes) erase time  | Program/erase parallelism (PSIZE) = x 8       | -         |  1027 | 1298      | ms     |
| tERASE64KB  | Sector (64 Kbytes) erase time  | Program/erase parallelism (PSIZE) = x 16      | -         |   675 | 840       | ms     |
| tERASE64KB  | Sector (64 Kbytes) erase time  | Program/erase parallelism (PSIZE) = x 32      | -         |   505 | 682       | ms     |

![Image](DS_stm32f722ic_artifacts/image_000186_71ecf97177c64083519d11cff58d71ad3b31a75b433b41c2f347af0d9c308c1a.png)

![Image](DS_stm32f722ic_artifacts/image_000187_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Table 53. Flash memory programming (continued)

| Symbol   | Parameter           | Conditions                               | Min (1)   | Typ   |   Max (1) | Unit   |
|----------|---------------------|------------------------------------------|-----------|-------|-----------|--------|
| tME      | Mass erase time     | Program/erase parallelism (PSIZE) = x 8  | -         | 7718  |      9883 | ms     |
| tME      | Mass erase time     | Program/erase parallelism (PSIZE) = x 16 | -         | 4869  |      6379 | ms     |
| tME      | Mass erase time     | Program/erase parallelism (PSIZE) = x 32 | -         | 3503  |      5180 | ms     |
| Vprog    | Programming voltage | 32-bit program operation                 | 2.7       | -     |       3.6 | V      |
| Vprog    | Programming voltage | 16-bit program operation                 | 2.1       | -     |       3.6 | V      |
| Vprog    | Programming voltage | 8-bit program operation                  | 1.7       | -     |       3.6 | V      |

1. Guaranteed by characterization results.

2. The maximum programming time is measured after 10 K erase operations.

Table 54. Flash memory programming with VPP

| Symbol      | Parameter                                   | Conditions                               | Min (1)   | Typ   | Max (1)   | Unit   |
|-------------|---------------------------------------------|------------------------------------------|-----------|-------|-----------|--------|
| tprog       | Double word programming                     | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 16    | 100 (2)   | µs     |
| tERASE16KB  | Sector (16 Kbytes) erase time               | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 180   | -         | ms     |
| tERASE128KB | Sector (128 Kbytes) erase time              | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 900   | -         | ms     |
| tERASE64KB  | Sector (64 Kbytes) erase time               | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 450   | -         | ms     |
| tME         | Mass erase time                             | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         | 6.9   | -         | s      |
| Vprog       | Programming voltage                         | -                                        | 2.7       | -     | 3.6       | V      |
| VPP         | VPP voltage range                           | -                                        | 7         | -     | 9         | V      |
| IPP         | Minimum current sunk on the VPP pin         | -                                        | 10        | -     | -         | mA     |
| tVPP (3)    | Cumulative time during which VPP is applied | -                                        | -         | -     | 1         | hour   |

1. Guaranteed by design.

2. The maximum programming time is measured after 10 K erase operations.

3. VPP should only be connected during programming/erasing.

Table 55. Flash memory endurance and data retention

| Symbol   | Parameter   | Conditions (1)                                                                 |   Value Min (2) | Unit    |
|----------|-------------|--------------------------------------------------------------------------------|-----------------|---------|
| NEND     | Endurance   | TA = -40 to +85 °C (6 suffix versions) TA = -40 to +105 °C (7 suffix versions) |              10 | kcycles |

200

Table 55. Flash memory endurance and data retention (continued)

| Symbol   | Parameter      | Conditions (1)               |   Value Min (2) | Unit   |
|----------|----------------|------------------------------|-----------------|--------|
| tRET     | Data retention | 1 kcycle (3) at TA = 85 °C   |              30 | Years  |
| tRET     | Data retention | 1 kcycle (3) at TA = 105 °C  |              10 | Years  |
| tRET     | Data retention | 10 kcycles (3) at TA = 55 °C |              20 | Years  |

1. Tj can not go above 125°C (current consumption limitation).

2. Guaranteed by characterization results.
3. Cycling performed over the whole temperature range.

## 6.3.17 EMC characteristics

Susceptibility tests are performed on a sample basis during device characterization.

## Functional EMS (electromagnetic susceptibility)

While a simple application is executed on the device (toggling 2 LEDs through I/O ports). the device is stressed by two electromagnetic events until a failure occurs. The failure is indicated by the LEDs:

- Electrostatic discharge (ESD) (positive and negative) is applied to all device pins until a functional disturbance occurs. This test is compliant with the IEC 61000-4-2 standard.
- FTB: A burst of fast transient voltage (positive and negative) is applied to VDD and VSS through a 100 pF capacitor, until a functional disturbance occurs. This test is compliant with the IEC 61000-4-4 standard.

A device reset allows normal operations to be resumed.

The test results are given in Table 56. They are based on the EMS levels and classes defined in application note AN1709.

Table 56. EMS characteristics

| Symbol   | Parameter                                                                                                               | Conditions                                                           | Level/ Class   |
|----------|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|----------------|
| VFESD    | Voltage limits to be applied on any I/O pin to induce a functional disturbance                                          | VDD = 3.3 V, TA = +25 °C, fHCLK = 216 MHz, conforms to IEC 61000-4-2 | 2B             |
| VEFTB    | Fast transient voltage burst limits to be applied through 100 pF on VDD and VSS pins to induce a functional disturbance | VDD = 3.3 V, TA =+25 °C, fHCLK = 216 MHz, conforms to IEC 61000-4-2  | 5A             |

As a consequence, it is recommended to add a serial resistor (1 kΩ) located as close as possible to the MCU to the pins exposed to noise (connected to tracks longer than 50 mm on PCB).

![Image](DS_stm32f722ic_artifacts/image_000188_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## Designing hardened software to avoid noise problems

EMC characterization and optimization are performed at component level with a typical application environment and simplified MCU software. It should be noted that good EMC performance is highly dependent on the user application and the software in particular.

Therefore it is recommended that the user applies EMC software optimization and prequalification tests in relation with the EMC level requested for his application.

Software recommendations

The software flowchart must include the management of runaway conditions such as:

- Corrupted program counter
- Unexpected reset
- Critical Data corruption (control registers...)

## Prequalification trials

Most of the common failures (unexpected reset and program counter corruption) can be reproduced by manually forcing a low state on the NRST pin or the Oscillator pins for 1 second.

To complete these trials, ESD stress can be applied directly on the device, over the range of specification values. When unexpected behavior is detected, the software can be hardened to prevent unrecoverable errors occurring (see application note AN1015).

## Electromagnetic Interference (EMI)

The electromagnetic field emitted by the device are monitored while a simple application, executing EEMBC code, is running. This emission test is compliant with SAE IEC61967-2 standard which specifies the test board and the pin loading.

Table 57. EMI characteristics for fHSE = 25 MHz and fHCLK = 250 MHz

| Symbol   | Parameter   | Conditions                                                                                                                                  | Monitored frequency band   |   Max vs. [fHSE/fCPU] 25/200 MHz | Unit   |
|----------|-------------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|----------------------------------|--------|
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 ART/L1-cache OFF, over-drive ON, all peripheral clocks enabled, clock dithering disabled. | 0.1 MHz to 30 MHz          |                               23 | dBµV   |
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 ART/L1-cache OFF, over-drive ON, all peripheral clocks enabled, clock dithering disabled. | 30 MHz to 130 MHz          |                               20 | dBµV   |
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 ART/L1-cache OFF, over-drive ON, all peripheral clocks enabled, clock dithering disabled. | 130 MHz to 1 GHz           |                               34 | dBµV   |
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 ART/L1-cache OFF, over-drive ON, all peripheral clocks enabled, clock dithering disabled. | 1 GHz to 2 GHz             |                               24 | dBµV   |
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 ART/L1-cache OFF, over-drive ON, all peripheral clocks enabled, clock dithering disabled. | EMI Level                  |                                4 | -      |

## 6.3.18 Absolute maximum ratings (electrical sensitivity)

Based on three different tests (ESD, LU) using specific measurement methods, the device is stressed in order to determine its performance in terms of electrical sensitivity.

## Electrostatic discharge (ESD)

Electrostatic discharges (a positive then a negative pulse separated by 1 second) are applied to the pins of each sample according to each pin combination. The sample size

![Image](DS_stm32f722ic_artifacts/image_000189_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

200

depends on the number of supply pins in the device (3 parts × (n+1) supply pins). This test conforms to the ANSI/ESDA/JEDEC JS-001-2012 and ANSI/ESD S5.3.1-2009 standards.

Table 58. ESD absolute maximum ratings

| Symbol    | Ratings                                               | Conditions                                                                           |   Class |   Maximum value (1) | Unit   |
|-----------|-------------------------------------------------------|--------------------------------------------------------------------------------------|---------|---------------------|--------|
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = +25 °C conforming to ANSI/ESDA/JEDEC JS-001-2012                                |       2 |                2000 |        |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = +25 °C conforming to ANSI/ESD STM5.3.1-2009, all the packages excepted WLCSP100 |       3 |                 250 | V      |

1. Guaranteed by characterization results.

## Static latchup

Two complementary static tests are required on six parts to assess the latchup performance:

- A supply overvoltage is applied to each power supply pin
- A current injection is applied to each input, output and configurable I/O pin

These tests are compliant with EIA/JESD 78A IC latchup standard.

Table 59. Electrical sensitivities

| Symbol   | Parameter             | Conditions                         | Class      |
|----------|-----------------------|------------------------------------|------------|
| LU       | Static latch-up class | TA = +105 °C conforming to JESD78A | II level A |

## 6.3.19 I/O current injection characteristics

As a general rule, current injection to the I/O pins, due to external voltage below VSS or above VDD (for standard, 3V-capable I/O pins) should be avoided during normal product operation. However, in order to give an indication of the robustness of the microcontroller in cases when abnormal injection accidentally happens, susceptibility tests are performed on a sample basis during device characterization.

## Functional susceptibility to I/O current injection

While a simple application is executed on the device, the device is stressed by injecting current into the I/O pins programmed in floating input mode. While current is injected into the I/O pin, one at a time, the device is checked for functional failures.

The failure is indicated by an out of range parameter: ADC error above a certain limit (&gt;5 LSB TUE), out of conventional limits of induced leakage current on adjacent pins (out of -5 µA/+0 µA range), or other functional failure (for example reset, oscillator frequency deviation).

Negative induced leakage current is caused by negative injection and positive induced leakage current by positive injection.

The test results are given in Table 60.

![Image](DS_stm32f722ic_artifacts/image_000190_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 60. I/O current injection susceptibility

| Symbol   | Description                                                                                   |   Functional susceptibility - Negative injection | Functional susceptibility - Positive injection   | Unit   |
|----------|-----------------------------------------------------------------------------------------------|--------------------------------------------------|--------------------------------------------------|--------|
|          | Injected current on BOOT0, PDR_ON, BYPASS_REG, OTG_HS_REXT                                    |                                               -0 | 0                                                |        |
|          | Injected current on NRST                                                                      |                                               -0 | NA (1)                                           |        |
| IINJ     | Injected current on PF9, PF10, PH0_OSCIN, PH1_OSCOUT, PC0, PC1, PC2, PC3, PB14 (2) , PB15 (2) |                                               -0 | NA (1)                                           | mA     |
|          | Injected current on any other FT or FTf pins                                                  |                                               -5 | NA (1)                                           |        |
|          | Injected current on any other pins                                                            |                                               -5 | +5                                               |        |

1. Injection is not possible.

2. PB14 and PB15 in the STM32F723xx devices.

Note:

It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative currents.

## 6.3.20 I/O port characteristics

## General input/output characteristics

Unless otherwise specified, the parameters given in Table 61: I/O static characteristics are derived from tests performed under the conditions summarized in Table 16. All I/Os are CMOS and TTL compliant.

Note: For information on GPIO configuration, refer to the application note AN4899 "STM32 GPIO configuration for hardware settings and low-power consumption" available from www.st.com.

Table 61. I/O static characteristics

| Symbol   | Parameter                                         | Conditions                               | Min             | Typ   | Max              | Unit   |
|----------|---------------------------------------------------|------------------------------------------|-----------------|-------|------------------|--------|
| VIL      | FT, TTa and NRST I/O input low level voltage      | 1.7 V≤ VDD≤ 3.6 V                        | -               | -     | 0.35VDD-0.04 (1) | V      |
| VIL      | FT, TTa and NRST I/O input low level voltage      | 1.7 V≤ VDD≤ 3.6 V                        | -               | -     | 0.3VDD (2)       | V      |
| VIL      | BOOT I/O input low level voltage                  | 1.75 V≤ VDD ≤ 3.6 V, -40 °C≤ TA ≤ 105 °C | -               | -     | 0.1VDD+0.1 (1)   |        |
| VIL      | BOOT I/O input low level voltage                  | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 105 °C    | -               | -     | 0.1VDD+0.1 (1)   |        |
| VIH      | FT, TTa and NRST I/O input high level voltage (5) | 1.7 V≤ VDD≤ 3.6 V                        | 0.45VDD+0.3 (1) | -     | -                | V      |
| VIH      | FT, TTa and NRST I/O input high level voltage (5) | 1.7 V≤ VDD≤ 3.6 V                        | 0.7VDD (2)      | -     | -                | V      |
| VIH      | BOOT I/O input high level voltage                 | 1.75 V≤ VDD ≤ 3.6 V, -40 °C≤ TA ≤ 105 °C | 0.17VDD+0.7 (1) | -     | -                | V      |
| VIH      | BOOT I/O input high level voltage                 | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 105 °C    | 0.17VDD+0.7 (1) | -     | -                | V      |

![Image](DS_stm32f722ic_artifacts/image_000191_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

200

Table 61. I/O static characteristics (continued)

| Symbol   | Parameter                               | Parameter                                            | Conditions                               | Min        | Typ   | Max   | Unit   |
|----------|-----------------------------------------|------------------------------------------------------|------------------------------------------|------------|-------|-------|--------|
| VHYS     | FT, TTa and NRST I/O input hysteresis   | FT, TTa and NRST I/O input hysteresis                | 1.7 V≤ VDD≤ 3.6 V                        | 10%VDD (3) | -     | -     | V      |
| VHYS     |                                         |                                                      | 1.75 V≤ VDD ≤ 3.6 V, -40 °C≤ TA ≤ 105 °C | 0.1        | -     | -     | V      |
| VHYS     | BOOT I/O input hysteresis               | BOOT I/O input hysteresis                            | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 105 °C    | 0.1        | -     | -     | V      |
| Ilkg     | I/O input leakage current (4)           | I/O input leakage current (4)                        | VSS ≤ VIN ≤ VDD                          | -          | -     | ±1    | µA     |
| Ilkg     | I/O FT input leakage current (5)        | I/O FT input leakage current (5)                     | VIN = 5 V                                | -          | -     | 3     | µA     |
| RPU      | Weak pull-up equivalent resistor (6)    | All pins except for PA10/PB12 (OTG_FS_ID, OTG_HS_ID) | VIN = VSS                                | 30         | 40    | 50    | kΩ     |
| RPU      | Weak pull-up equivalent resistor (6)    | PA10/PB12 (OTG_FS_ID, OTG_HS_ID)                     | VIN = VSS                                | 7          | 10    | 14    | kΩ     |
| RPD      | Weak pull- down equivalent resistor (7) | All pins except for PA10/PB12 (OTG_FS_ID, OTG_HS_ID) | VIN = VDD                                | 30         | 40    | 50    | kΩ     |
| RPD      | Weak pull- down equivalent resistor (7) | PA10/PB12 (OTG_FS_ID, OTG_HS_ID)                     | VIN = VDD                                | 7          | 10    | 14    | kΩ     |
| CIO (8)  | I/O pin capacitance                     | I/O pin capacitance                                  | -                                        | -          | 5     | -     | pF     |

1. Guaranteed by design.

2. Tested in production.
3. With a minimum of 200 mV.
4. Leakage could be higher than the maximum value, if negative current is injected on adjacent pins, Refer to Table 60: I/O current injection susceptibility
5. To sustain a voltage higher than VDD +0.3 V, the internal pull-up/pull-down resistors must be disabled. Leakage could be higher than the maximum value, if negative current is injected on adjacent pins.Refer to Table 60: I/O current injection susceptibility
6. Pull-up resistors are designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance is minimum (~10% order).
7. Pull-down resistors are designed with a true resistance in series with a switchable NMOS. This NMOS contribution to the series resistance is minimum (~10% order).
8. Hysteresis voltage between Schmitt trigger switching levels. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000192_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000193_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

All I/Os are CMOS and TTL compliant (no software configuration required). Their characteristics cover more than the strict CMOS-technology or TTL parameters. The coverage of these requirements for FT I/Os is shown in Figure 46.

Figure 46. FT I/O input characteristics

![Image](DS_stm32f722ic_artifacts/image_000194_ad16d7eea9ba39ab84669ce32836126b82ddf6979a6b447b18ba05da3f67bdad.png)

## Output driving current

The GPIOs (general purpose input/outputs) can sink or source up to ±8 mA, and sink or source up to ±20 mA (with a relaxed VOL/VOH) except PC13, PC14, PC15 and PI8 which can sink or source up to ±3 mA. When using the PC13 to PC15 and PI8 GPIOs in output mode, the speed must not exceed 2 MHz with a maximum load of 30 pF.

In the user application, the number of I/O pins which can drive current must be limited to respect the absolute maximum rating specified in Section 6.2. In particular:

- The sum of the currents sourced by all the I/Os on VDD, plus the maximum Run consumption of the MCU sourced on VDD, cannot exceed the absolute maximum rating ΣIVDD (see Table 14).
- The sum of the currents sunk by all the I/Os on VSS plus the maximum Run consumption of the MCU sunk on VSS cannot exceed the absolute maximum rating ΣIVSS (see Table 14).

200

## Output voltage levels

Unless otherwise specified, the parameters given in Table 62 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 16. All I/Os are CMOS and TTL compliant.

Table 62. Output voltage characteristics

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

1. The IIO current sunk by the device must always respect the absolute maximum rating specified in Table 14. and the sum of IIO (I/O ports and control pins) must not exceed IVSS.

2. TTL and CMOS outputs are compatible with JEDEC standards JESD36 and JESD52.
3. The IIO current sourced by the device must always respect the absolute maximum rating specified in Table 14 and the sum of IIO (I/O ports and control pins) must not exceed IVDD.
4. Based on characterization data.
5. Guaranteed by design.

![Image](DS_stm32f722ic_artifacts/image_000195_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## Input/output AC characteristics

The definition and values of input/output AC characteristics are given in Figure 47 and Table 63, respectively.

Unless otherwise specified, the parameters given in Table 63 are derived from tests performed under the ambient temperature and VDD supply voltage conditions summarized in Table 16.

Table 63. I/O AC characteristics (1)(2)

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

![Image](DS_stm32f722ic_artifacts/image_000196_e06bfd5908730a1b9ab7d4bea3099ccc2677cf349ed588e11635e16774418ae2.png)

200

Table 63. I/O AC characteristics (1)(2) (continued)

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

2. The I/O speed is configured using the OSPEEDRy[1:0] bits. Refer to the STM32F72xxx and STM32F73xxx reference manual for a description of the GPIOx\_SPEEDR GPIO port output speed register.
3. The maximum frequency is defined in Figure 47.
4. For maximum frequencies above 50 MHz and VDD &gt; 2.4 V, the compensation cell should be used.

Figure 47. I/O AC characteristics definition

![Image](DS_stm32f722ic_artifacts/image_000197_f0181540fc623ab9424cba5659be2b018b4ef13ebb2bc8f8593edf2e4aab5518.png)

![Image](DS_stm32f722ic_artifacts/image_000198_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 6.3.21 NRST pin characteristics

The NRST pin input driver uses CMOS technology. It is connected to a permanent pull-up resistor, RPU (see Table 61: I/O static characteristics).

Unless otherwise specified, the parameters given in Table 64 are derived from tests performed under the ambient temperature and VDD supply voltage conditions summarized in Table 16.

Table 64. NRST pin characteristics

| Symbol        | Parameter                            | Conditions            | Min   | Typ   | Max   | Unit   |
|---------------|--------------------------------------|-----------------------|-------|-------|-------|--------|
| RPU           | Weak pull-up equivalent resistor (1) | VIN = VSS             | 30    | 40    | 50    | kΩ     |
| VF(NRST) (2)  | NRST Input filtered pulse            | -                     | -     | -     | 100   | ns     |
| VNF(NRST) (2) | NRST Input not filtered pulse        | VDD > 2.7 V           | 300   | -     | -     | ns     |
| TNRST_OUT     | Generated reset pulse duration       | Internal Reset source | 20    | -     | -     | µs     |

1. The pull-up is designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance must be minimum (~10% order).

2. Guaranteed by design.
1. The reset network protects the device against parasitic resets. 0.1 uF capacitor must be placed as close as possible to the chip.
2. The user must ensure that the level on the NRST pin can go below the VIL(NRST) max level specified in Table 61. Otherwise the reset is not taken into account by the device.

![Image](DS_stm32f722ic_artifacts/image_000199_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

Figure 48. Recommended NRST pin protection

![Image](DS_stm32f722ic_artifacts/image_000200_40e40f55229bf5a3e5d24657eaca3f85ce559fa9944bd0de8d96a14deb15f577.png)

200

## 6.3.22 TIM timer characteristics

The parameters given in Table 65 are guaranteed by design.

Refer to Section 6.3.20: I/O port characteristics for details on the input/output alternate function characteristics (output compare, input capture, external clock, PWM output).

Table 65. TIMx characteristics (1)(2)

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

## 6.3.23 RTC characteristics

Table 66. RTC characteristics

| Symbol   | Parameter                     | Conditions                                       |   Min | Max   |
|----------|-------------------------------|--------------------------------------------------|-------|-------|
| -        | fPCLK1/RTCCLK frequency ratio | Any read/write operation from/to an RTC register |     4 | -     |

## 6.3.24 12-bit ADC characteristics

Unless otherwise specified, the parameters given in Table 67 are derived from tests performed under the ambient temperature, fPCLK2 frequency and VDDA supply voltage conditions summarized in Table 16.

Table 67. ADC characteristics

| Symbol   | Parameter                  | Conditions              | Min     | Typ   | Max   | Unit   |
|----------|----------------------------|-------------------------|---------|-------|-------|--------|
| VDDA     | Power supply               | VDDA - VREF+ < 1.2 V    | 1.7 (1) | -     | 3.6   | V      |
| VREF+    | Positive reference voltage | VDDA - VREF+ < 1.2 V    | 1.7 (1) | -     | VDDA  | V      |
| VREF-    | Negative reference voltage | -                       | -       | 0     | -     | V      |
| fADC     | ADC clock frequency        | VDDA = 1.7 (1) to 2.4 V | 0.6     | 15    | 18    | MHz    |
| fADC     | ADC clock frequency        | VDDA = 2.4 to 3.6 V     | 0.6     | 30    | 36    | MHz    |

![Image](DS_stm32f722ic_artifacts/image_000201_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 67. ADC characteristics (continued)

| Symbol      | Parameter                                            | Conditions                                                                | Min                                                                       | Typ                                                                       | Max                                                                       | Unit   |
|-------------|------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|--------|
| fTRIG (2)   | External trigger frequency                           | fADC = 30 MHz, 12-bit resolution                                          | -                                                                         | -                                                                         | 1764                                                                      | kHz    |
| fTRIG (2)   | External trigger frequency                           | -                                                                         | -                                                                         | -                                                                         | 17                                                                        | 1/fADC |
| VAIN        | Conversion voltage range (3)                         | -                                                                         | 0 (VSSA or VREF- tied to ground)                                          | -                                                                         | VREF+                                                                     | V      |
| RAIN (2)    | External input impedance                             | See Equation 1 for details                                                | -                                                                         | -                                                                         | 50                                                                        | κΩ     |
| RADC (2)(4) | Sampling switch resistance                           | -                                                                         | 1.5                                                                       | -                                                                         | 6                                                                         | κΩ     |
| CADC (2)    | Internal sample and hold capacitor                   | -                                                                         | -                                                                         | 4                                                                         | 7                                                                         | pF     |
| tlat (2)    | Injection trigger conversion latency                 | fADC = 30 MHz                                                             | -                                                                         | -                                                                         | 0.100                                                                     | µs     |
| tlat (2)    | Injection trigger conversion latency                 | -                                                                         | -                                                                         | -                                                                         | 3 (5)                                                                     | 1/fADC |
| tlatr (2)   | Regular trigger conversion latency                   | fADC = 30 MHz                                                             | -                                                                         | -                                                                         | 0.067                                                                     | µs     |
| tlatr (2)   | Regular trigger conversion latency                   | -                                                                         | -                                                                         | -                                                                         | 2 (5)                                                                     | 1/fADC |
| tS (2)      | Sampling time                                        | fADC = 30 MHz                                                             | 0.100                                                                     | -                                                                         | 16                                                                        | µs     |
| tS (2)      | Sampling time                                        | -                                                                         | 3                                                                         | -                                                                         | 480                                                                       | 1/fADC |
| tSTAB (2)   | Power-up time                                        | -                                                                         | -                                                                         | 2                                                                         | 3                                                                         | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 12-bit resolution                                           | 0.50                                                                      | -                                                                         | 16.40                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 10-bit resolution                                           | 0.43                                                                      | -                                                                         | 16.34                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 8-bit resolution                                            | 0.37                                                                      | -                                                                         | 16.27                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | fADC = 30 MHz 6-bit resolution                                            | 0.30                                                                      | -                                                                         | 16.20                                                                     | µs     |
| tCONV (2)   | Total conversion time (including sampling time)      | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 1/fADC |
| fS (2)      | Sampling rate (fADC = 36 MHz, and tS = 3 ADC cycles) | 12-bit resolution Single ADC                                              | -                                                                         | -                                                                         | 2.4                                                                       | Msps   |
| fS (2)      | Sampling rate (fADC = 36 MHz, and tS = 3 ADC cycles) | 12-bit resolution Interleave Dual ADC mode                                | -                                                                         | -                                                                         | 4.5                                                                       | Msps   |
| fS (2)      | Sampling rate (fADC = 36 MHz, and tS = 3 ADC cycles) | 12-bit resolution Interleave Triple ADC mode                              | -                                                                         | -                                                                         | 7.2                                                                       | Msps   |

![Image](DS_stm32f722ic_artifacts/image_000202_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

200

Table 67. ADC characteristics (continued)

| Symbol     | Parameter                                          | Conditions   | Min   |   Typ |   Max | Unit   |
|------------|----------------------------------------------------|--------------|-------|-------|-------|--------|
| IVREF+ (2) | ADC VREF DC current consumption in conversion mode | -            | -     |   300 |   500 | µA     |
| IVDDA (2)  | ADC VDDA DC current consumption in conversion mode | -            | -     |   1.6 |   1.8 | mA     |

1. VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).

2. Guaranteed by characterization results.
3. VREF+ is internally connected to VDDA and VREF- is internally connected to VSSA.
4. RADC maximum value is given for VDD = 1.7 V, and minimum value for VDD = 3.3 V.
5. For external triggers, a delay of 1/fPCLK2 must be added to the latency specified in Table 67.

## Equation 1: RAIN max formula

<!-- formula-not-decoded -->

The formula above (Equation 1) is used to determine the maximum external impedance allowed for an error below 1/4 of LSB. N = 12 (from 12-bit resolution) and k is the number of sampling periods defined in the ADC\_SMPR1 register.

Table 68. ADC static accuracy at fADC = 18 MHz

| Symbol   | Parameter                    | Test conditions                                             | Typ   | Max (1)   | Unit   |
|----------|------------------------------|-------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±4        | LSB    |
| EO       | Offset error                 | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EG       | Gain error                   | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±1    | ±3        | LSB    |
| ED       | Differential linearity error | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±1    | ±2        | LSB    |
| EL       | Integral linearity error     | VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |

1. Guaranteed by characterization results.

Table 69. ADC static accuracy at fADC = 30 MHz

| Symbol   | Parameter                    | Test conditions                                                                            | Typ   | Max (1)   | Unit   |
|----------|------------------------------|--------------------------------------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±2    | ±5        | LSB    |
| EO       | Offset error                 | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±2.5      | LSB    |
| EG       | Gain error                   | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±4        | LSB    |
| ED       | Differential linearity error | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1    | ±2        | LSB    |
| EL       | Integral linearity error     | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±3        | LSB    |

1. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000203_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 70. ADC static accuracy at fADC = 36 MHz

| Symbol   | Parameter                    | Test conditions                                                            | Typ   | Max (1)   | Unit   |
|----------|------------------------------|----------------------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±4    | ±7        | LSB    |
| EO       | Offset error                 | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EG       | Gain error                   | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±6        | LSB    |
| ED       | Differential linearity error | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EL       | Integral linearity error     | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±6        | LSB    |

1. Guaranteed by characterization results.

Table 71. ADC dynamic accuracy at fADC = 18 MHz - limited test conditions (1)

| Symbol   | Parameter                            | Test conditions                                                               | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------------|-------------------------------------------------------------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 kHz Temperature = 25 °C | 10.3  | 10.4  | -     | bits   |
| SINAD    | Signal-to-noise and distortion ratio | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 kHz Temperature = 25 °C | 64    | 64.2  | -     | dB     |
| SNR      | Signal-to-noise ratio                | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 kHz Temperature = 25 °C | 64    | 65    | -     | dB     |
| THD      | Total harmonic distortion            | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 kHz Temperature = 25 °C | - 67  | - 72  | -     | dB     |

1. Guaranteed by characterization results.

Table 72. ADC dynamic accuracy at fADC = 36 MHz - limited test conditions (1)

| Symbol   | Parameter                            | Test conditions                                                                | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------------|--------------------------------------------------------------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 kHz Temperature = 25 °C | 10.6  | 10.8  | -     | bits   |
| SINAD    | Signal-to noise and distortion ratio | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 kHz Temperature = 25 °C | 66    | 67    | -     | dB     |
| SNR      | Signal-to noise ratio                | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 kHz Temperature = 25 °C | 64    | 68    | -     | dB     |
| THD      | Total harmonic distortion            | fADC =36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 kHz Temperature = 25 °C | - 70  | - 72  | -     | dB     |

1. Guaranteed by characterization results.

## Note:

![Image](DS_stm32f722ic_artifacts/image_000204_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

ADC accuracy vs. negative injection current: injecting a negative current on any analog input pins should be avoided as this significantly reduces the accuracy of the conversion being performed on another analog input. It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative currents.

Any positive injection current within the limits specified for IINJ(PIN) and ΣIINJ(PIN) in Section 6.3.20 does not affect the ADC accuracy.

200

Figure 49. ADC accuracy characteristics

![Image](DS_stm32f722ic_artifacts/image_000205_b58e1b11c2a6bf95647e8348e4baf6dd74fb6e1b254fb7db4d39b674cade10a5.png)

1. See also Table 69.
2. Example of an actual transfer curve.
3. Ideal transfer curve.
4. End point correlation line.
5. ET = Total Unadjusted Error: maximum deviation between the actual and the ideal transfer curves.
6. EO = Offset Error: deviation between the first actual transition and the first ideal one.
7. EG = Gain Error: deviation between the last ideal transition and the last actual one.
8. ED = Differential Linearity Error: maximum deviation between actual steps and the ideal one.
9. EL = Integral Linearity Error: maximum deviation between any actual transition and the end point correlation line.
1. Refer to Table 67 for the values of RAIN and CADC.
2. Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (refer to Table 61: I/O static characteristics). A high Cparasitic value downgrades conversion accuracy. To remedy this, fADC should be reduced.
3. Refer to Table 61: I/O static characteristics.
4. Refer to Figure 51: Power supply and reference decoupling (VREF+ not connected to VDDA) and Figure 52: Power supply and reference decoupling (VREF+ connected to VDDA).

Figure 50. Typical connection diagram when using the ADC with FT/TT pins featuring analog switch function

![Image](DS_stm32f722ic_artifacts/image_000206_452545353564c76ec3aad8e1e6c3bee7c9058cb7c6fe5e6ce3eb35b9ecc852e4.png)

![Image](DS_stm32f722ic_artifacts/image_000207_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000208_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

## General PCB design guidelines

Power supply decoupling should be performed as shown in Figure 51 or Figure 52, depending on whether VREF+ is connected to VDDA or not. The 10 nF capacitors should be ceramic (good quality). They should be placed them as close as possible to the chip.

Figure 51. Power supply and reference decoupling (VREF+ not connected to VDDA)

![Image](DS_stm32f722ic_artifacts/image_000209_9a842f22d5fcf2b801dc39906f1b8e5ae8048e17772b8af69bddafad51827c5c.png)

1. VREF+ input is available on all the packages except LQFP64, whereas the VREF- is available only on UFBGA176 and UFBGA144. When VREF- is not available, it is internally connected to VSSA.

Figure 52. Power supply and reference decoupling (VREF+ connected to VDDA)

![Image](DS_stm32f722ic_artifacts/image_000210_a9de33bf859499ae88177aea9c5a12e4eea03a4aad1fef38a28fda8ca1432e0f.png)

1. VREF+ input is available on all the packages except LQFP64, whereas the VREF- is available only on UFBGA176 and UFBGA144. When VREF- is not available, it is internally connected to VSSA.

200

## 6.3.25 Temperature sensor characteristics

Table 73. Temperature sensor characteristics

| Symbol        | Parameter                                                      | Min   | Typ   | Max   | Unit   |
|---------------|----------------------------------------------------------------|-------|-------|-------|--------|
| TL (1)        | VSENSE linearity with temperature                              | -     | ±1    | ±2    | °C     |
| Avg_Slope (1) | Average slope                                                  | -     | 2.5   | -     | mV/°C  |
| V25 (1)       | Voltage at 25 °C                                               | -     | 0.76  | -     | V      |
| tSTART (2)    | Startup time                                                   | -     | 6     | 10    | µs     |
| TS_temp (2)   | ADC sampling time when reading the temperature (1 °C accuracy) | 10    | -     | -     | µs     |

1. Guaranteed by characterization results.

2. Guaranteed by design.

Table 74. Temperature sensor calibration values

| Symbol   | Parameter                                                      | Memory address            |
|----------|----------------------------------------------------------------|---------------------------|
| TS_CAL1  | TS ADC raw data acquired at temperature of 30 °C, VDDA= 3.3 V  | 0x1FF0 7A2C - 0x1FF0 7A2D |
| TS_CAL2  | TS ADC raw data acquired at temperature of 110 °C, VDDA= 3.3 V | 0x1FF0 7A2E - 0x1FF0 7A2F |

## 6.3.26 VBAT monitoring characteristics

Table 75. VBAT monitoring characteristics

| Symbol         | Parameter                                             | Min   | Typ   | Max   | Unit   |
|----------------|-------------------------------------------------------|-------|-------|-------|--------|
| R              | Resistor bridge for VBAT                              | -     | 50    | -     | KΩ     |
| Q              | Ratio on VBAT measurement                             | -     | 4     | -     | -      |
| Er (1)         | Error on Q                                            | -1    | -     | +1    | %      |
| TS_vbat (2)(2) | ADC sampling time when reading the VBAT 1 mV accuracy | 5     | -     | -     | µs     |

1. Guaranteed by design.

2. Shortest sampling time can be determined in the application by multiple iterations.

## 6.3.27 Reference voltage

The parameters given in Table 76 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 16.

Table 76. internal reference voltage

| Symbol         | Parameter                                                     | Conditions            | Min   | Typ   | Max   | Unit   |
|----------------|---------------------------------------------------------------|-----------------------|-------|-------|-------|--------|
| VREFINT        | Internal reference voltage                                    | -40 °C < TA < +105 °C | 1.18  | 1.21  | 1.24  | V      |
| TS_vrefint (1) | ADC sampling time when reading the internal reference voltage | -                     | 10    | -     | -     | µs     |
| VRERINT_s (2)  | Internal reference voltage spread over the temperature range  | VDD = 3V ± 10mV       | -     | 3     | 5     | mV     |

![Image](DS_stm32f722ic_artifacts/image_000211_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

Table 76. internal reference voltage (continued)

| Symbol     | Parameter               | Conditions   | Min   |   Typ |   Max | Unit   |
|------------|-------------------------|--------------|-------|-------|-------|--------|
| TCoeff (2) | Temperature coefficient | -            | -     |    30 |    50 | ppm/°C |
| tSTART (2) | Startup time            | -            | -     |     6 |    10 | µs     |

1. Shortest sampling time can be determined in the application by multiple iterations.

2. Guaranteed by design.

Table 77. Internal reference voltage calibration values

| Symbol     | Parameter                                              | Memory address            |
|------------|--------------------------------------------------------|---------------------------|
| VREFIN_CAL | Raw data acquired at temperature of 30 °C VDDA = 3.3 V | 0x1FF0 7A2A - 0x1FF0 7A2B |

## 6.3.28 DAC electrical characteristics

Table 78. DAC characteristics

| Symbol          | Parameter                              | Min                                    | Typ     |     | Max          | Unit   | Comments                                                                                                                                                          |
|-----------------|----------------------------------------|----------------------------------------|---------|-----|--------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| VDDA            | Analog supply voltage 1.7 (1)          | Analog supply voltage 1.7 (1)          |         | -   | 3.6          | V      | -                                                                                                                                                                 |
| VREF+           | Reference supply voltage               | Reference supply voltage               | 1.7 (1) | -   | 3.6          | V      | VREF+ ≤ VDDA                                                                                                                                                      |
| VSSA            | Ground                                 | Ground                                 | 0       | -   | 0            | V      | -                                                                                                                                                                 |
| RLOAD (2)       | Resistive load with buffer ON          | Connected to VSSA                      | 5       | -   | -            | kΩ     | -                                                                                                                                                                 |
| RLOAD (2)       | Resistive load with buffer ON          | Connected to VDDA                      | 25      | -   | -            | kΩ     | -                                                                                                                                                                 |
| RO (2)          | Impedance output with buffer OFF       | Impedance output with buffer OFF       | -       | -   | 15           | kΩ     | When the buffer is OFF, the Minimum resistive load between DAC_OUT and VSS to have a 1% accuracy is 1.5 MΩ                                                        |
| CLOAD (2)       | Capacitive load                        | Capacitive load                        | -       | -   | 50           | pF     | Maximum capacitive load at DAC_OUT pin (when the buffer is ON).                                                                                                   |
| DAC_OUT min (2) | Lower DAC_OUT voltage with buffer ON   | Lower DAC_OUT voltage with buffer ON   | 0.2     | -   | -            | V      | It gives the maximum output excursion of the DAC. It corresponds to 12-bit input code (0x0E0) to (0xF1C) at VREF+ = 3.6 V and (0x1C7) to (0xE38) at VREF+ = 1.7 V |
| DAC_OUT max (2) | Higher DAC_OUT voltage with buffer ON  | Higher DAC_OUT voltage with buffer ON  | -       | -   | VDDA - 0.2   | V      | It gives the maximum output excursion of the DAC. It corresponds to 12-bit input code (0x0E0) to (0xF1C) at VREF+ = 3.6 V and (0x1C7) to (0xE38) at VREF+ = 1.7 V |
| DAC_OUT min (2) | Lower DAC_OUT voltage with buffer OFF  | Lower DAC_OUT voltage with buffer OFF  | -       | 0.5 | -            | mV     | It gives the maximum output excursion of the DAC.                                                                                                                 |
| DAC_OUT max (2) | Higher DAC_OUT voltage with buffer OFF | Higher DAC_OUT voltage with buffer OFF | -       | -   | VREF+ - 1LSB | V      | It gives the maximum output excursion of the DAC.                                                                                                                 |

![Image](DS_stm32f722ic_artifacts/image_000212_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Table 78. DAC characteristics (continued)

| Symbol          | Parameter                                                                                                                                           | Min   | Typ   | Max   | Unit   | Comments                                                                                   |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-------|-------|-------|--------|--------------------------------------------------------------------------------------------|
| IVREF+ (4)      | DAC DC VREF current consumption in quiescent mode (Standby mode)                                                                                    | -     | 170   | 240   | µA     | With no load, worst code (0x800) at VREF+ = 3.6 V in terms of DC consumption on the inputs |
| IVREF+ (4)      | DAC DC VREF current consumption in quiescent mode (Standby mode)                                                                                    | -     | 50    | 75    | µA     | With no load, worst code (0xF1C) at VREF+ = 3.6 V in terms of DC consumption on the inputs |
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

![Image](DS_stm32f722ic_artifacts/image_000213_71ecf97177c64083519d11cff58d71ad3b31a75b433b41c2f347af0d9c308c1a.png)

Table 78. DAC characteristics (continued)

| Symbol      | Parameter                                                                    | Min   |   Typ |   Max | Unit   | Comments                                                                         |
|-------------|------------------------------------------------------------------------------|-------|-------|-------|--------|----------------------------------------------------------------------------------|
| tWAKEUP (4) | Wakeup time from off state (Setting the ENx bit in the DAC Control register) | -     |   6.5 |    10 | µs     | CLOAD ≤ 50 pF, RLOAD ≥ 5 kΩ input code between lowest and highest possible ones. |
| PSRR+ (2)   | Power supply rejection ratio (to VDDA) (static DC measurement)               | -     |   -67 |   -40 | dB     | No RLOAD, CLOAD = 50 pF                                                          |

1. VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).

2. Guaranteed by design.
3. The quiescent mode corresponds to a state where the DAC maintains a stable output level to ensure that no dynamic consumption occurs.
4. Guaranteed by characterization results.
1. The DAC integrates an output buffer that can be used to reduce the output impedance and to drive external loads directly without the use of an external operational amplifier. The buffer can be bypassed by configuring the BOFFx bit in the DAC\_CR register.

Figure 53. 12-bit buffered /non-buffered DAC

![Image](DS_stm32f722ic_artifacts/image_000214_e12a128298bb26480dd972f52a8e51288b5928f204505c21cae1265553e8ae3b.png)

## 6.3.29 Communications interfaces

## I 2 C interface characteristics

The I 2 C interface meets the timings requirements of the I 2 C-bus specification and user manual rev. 03 for:

- Standard-mode (Sm): with a bit rate up to 100 kbit/s
- Fast-mode (Fm): with a bit rate up to 400 kbit/s.
- Fast-mode Plus (Fm+): with a bit rate up to 1Mbit/s.

The I 2 C timings requirements are guaranteed by design when the I2C peripheral is properly configured (refer to RM0431 reference manual) and when the I2CCLK frequency is greater than the minimum shown in the table below:

![Image](DS_stm32f722ic_artifacts/image_000215_b1a3f3e8eabfe592d6934d87aaebc1eab3808b08c859295130c07ab41765ed98.png)

200

Table 79. Minimum I2CCLK frequency in all I2C modes

| Symbol    | Parameter        | Condition      | Condition               |   Min | Unit   |
|-----------|------------------|----------------|-------------------------|-------|--------|
| f(I2CCLK) | I2CCLK frequency | Standard-mode  | -                       |     2 | MHz    |
| f(I2CCLK) | Fast-mode        | Standard-mode  | Analog Filter ON DNF=0  |    10 | MHz    |
| f(I2CCLK) | I2CCLK frequency | Standard-mode  | Analog Filter OFF DNF=1 |     9 | MHz    |
| f(I2CCLK) | I2CCLK frequency | Fast-mode Plus | Analog Filter ON DNF=0  |  22.5 | MHz    |
| f(I2CCLK) | I2CCLK frequency | Fast-mode Plus | Analog Filter OFF DNF=1 |    16 | MHz    |

The SDA and SCL I/O requirements are met with the following restrictions: the SDA and SCL I/O pins are not "true" open-drain. When configured as open-drain, the PMOS connected between the I/O pin and VDD is disabled, but is still present.

The 20mA output drive requirement in Fast-mode Plus is not supported. This limits the maximum load Cload supported in Fm+, which is given by these formulas:

- Tr(SDA/SCL)=0.8473 x Rp x Cload
- Rp(min)= (VDD - VOL(max))/IOL(max)

Where Rp is the I2C lines pull-up. Refer to Section 6.3.20: I/O port characteristics for the I2C I/Os characteristics.

All I 2 C SDA and SCL I/Os embed an analog filter. Refer to the table below for the analog filter characteristics:

Table 80. I2C analog filter characteristics (1)

| Symbol   | Parameter                                                              | Min    | Max     | Unit   |
|----------|------------------------------------------------------------------------|--------|---------|--------|
| tAF      | Maximum pulse width of spikes that are suppressed by the analog filter | 50 (2) | 260 (3) | ns     |

1. Guaranteed by characterization results.

2. Spikes with widths below tAF(min) are filtered.

3. Spikes with widths above tAF(max) are not filtered

![Image](DS_stm32f722ic_artifacts/image_000216_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## SPI interface characteristics

Unless otherwise specified, the parameters given in Table 81 for the SPI interface are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 16, with the following configuration:

- Output speed set to OSPEEDRy[1:0] = 11
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output alternate function characteristics (NSS, SCK, MOSI, MISO for SPI).

Table 81. SPI dynamic characteristics (1)

| Symbol            | Parameter             | Conditions                                               | Min     | Typ   | Max     | Unit   |
|-------------------|-----------------------|----------------------------------------------------------|---------|-------|---------|--------|
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master mode SPI1,4,5 2.7≤VDD≤3.6                         | -       | -     | 54 (2)  | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master mode SPI1,4,5 1.71≤VDD≤3.6                        | -       | -     | 27      | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master transmitter mode SPI1,4,5 1.71≤VDD≤3.6            | -       | -     | 54      | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Slave receiver mode SPI1,4,5 1.71≤VDD≤3.6                | -       | -     | 54      | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Slave mode transmitter/full duplex SPI1,4,5 2.7≤VDD≤3.6  | -       | -     | 50 (3)  | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Slave mode transmitter/full duplex SPI1,4,5 1.71≤VDD≤3.6 | -       | -     | 37 (3)  | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency   | Master & Slave mode SPI2,3 1.71≤VDD≤3.6                  | -       | -     | 27      | MHz    |
| tsu(NSS)          | NSS setup time        | Slave mode, SPI presc = 2                                | 4xTpclk | -     | -       | ns     |
| th(NSS)           | NSS hold time         | Slave mode, SPI presc = 2                                | 2xTpclk | -     | -       | ns     |
| tw(SCKH) tw(SCKL) | SCK high and low time | Master mode                                              | Tpclk-1 | Tpclk | Tpclk+1 | ns     |

![Image](DS_stm32f722ic_artifacts/image_000217_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Table 81. SPI dynamic characteristics (1) (continued)

| Symbol   | Parameter                | Conditions               | Min   | Typ   | Max   | Unit   |
|----------|--------------------------|--------------------------|-------|-------|-------|--------|
| tsu(MI)  | Data input setup time    | Master mode              | 5     | -     | -     | ns     |
| tsu(SI)  | Data input setup time    | Slave mode               | 2     | -     | -     | ns     |
| th(MI)   | Data input hold time     | Master mode              | 3     | -     | -     | ns     |
| th(SI)   | Data input hold time     | Slave mode               | 1     | -     | -     | ns     |
| ta(SO)   | Data output access time  | Slave mode               | 7     | 9     | 21    | ns     |
| tdis(SO) | Data output disable time | Slave mode               | 5     | 7     | 12    | ns     |
| tv(SO)   | Data output valid time   | Slave mode 2.7≤VDD≤3.6V  | -     | 6.5   | 10    | ns     |
| tv(SO)   | Data output valid time   | Slave mode 1.71≤VDD≤3.6V | -     | 6.5   | 13.5  | ns     |
| tv(MO)   | Data output valid time   | Master mode              | -     | 2     | 3     | ns     |
| th(SO)   | Data output hold time    | Slave mode 1.71≤VDD≤3.6V | 4.5   | -     | -     | ns     |
| th(MO)   | Data output hold time    | Master mode              | 0     | -     | -     | ns     |

1. Guaranteed by characterization results.

2. Excepting SPI1 with SCK IO=PA5. In this configuration, the maximum achievable frequency is 40 MHz.
3. Maximum frequency of the slave transmitter is determined by sum of Tv(SO) and Tsu(MI) intervals which has to fit into SCK level phase preceding the SCK sampling edge.This value can be achieved when it communicates with a Master having Tsu(MI) = 0 while signal Duty(SCK) = 50%.

Figure 54. SPI timing diagram - slave mode and CPHA = 0

![Image](DS_stm32f722ic_artifacts/image_000218_324dcaf2869364b34d4d6d1c2304c93554ee5d3261368dc13a73229a21b53fba.png)

![Image](DS_stm32f722ic_artifacts/image_000219_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 55. SPI timing diagram - slave mode and CPHA = 1

![Image](DS_stm32f722ic_artifacts/image_000220_720a0059162db7cd3c8db91ff826fcfffc8885c1b554e40aec61838429d4ab93.png)

Figure 56. SPI timing diagram - master mode

![Image](DS_stm32f722ic_artifacts/image_000221_7534b4031e2cf88d4986cb466935b1de86d42e25c6267ae8dfa00a8cadf2a061.png)

## I 2 S interface characteristics

Unless otherwise specified, the parameters given in Table 82 for the I 2 S interface are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 16, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

![Image](DS_stm32f722ic_artifacts/image_000222_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output alternate function characteristics (CK, SD, WS).

Table 82. I 2 S dynamic characteristics (1)

| Symbol     | Parameter                      | Conditions                             | Min      | Max        | Unit   |
|------------|--------------------------------|----------------------------------------|----------|------------|--------|
| fMCK       | I2S Main clock output          | -                                      | 256 x 8K | 256xFs (2) | MHz    |
| fCK        | I2S clock frequency            | Master data: 32 bits                   | -        | 64xFs      | MHz    |
| fCK        | I2S clock frequency            | Slave data: 32 bits                    | -        | 64xFs      | MHz    |
| DCK        | I2S clock frequency duty cycle | Slave receiver                         | 30       | 70         | %      |
| tv(WS)     | WS valid time                  | Master mode                            | -        | 3          | ns     |
| th(WS)     | WS hold time                   | Master mode                            | 0        | -          | ns     |
| tsu(WS)    | WS setup time                  | Slave mode                             | 5        | -          | ns     |
| th(WS)     | WS hold time                   | Slave mode                             | 2        | -          | ns     |
| tsu(SD_MR) | Data input setup time          | Master receiver                        | 2.5      | -          | ns     |
| tsu(SD_SR) | Data input setup time          | Slave receiver                         | 2.5      | -          | ns     |
| th(SD_MR)  | Data input hold time           | Master receiver                        | 3.5      | -          | ns     |
| th(SD_SR)  | Data input hold time           | Slave receiver                         | 2        | -          | ns     |
| tv(SD_ST)  | Data output valid time         | Slave transmitter (after enable edge)  | -        | 12         | ns     |
| tv(SD_MT)  | Data output valid time         | Master transmitter (after enable edge) | -        | 3          | ns     |
| th(SD_ST)  | Data output hold time          | Slave transmitter (after enable edge)  | 5        | -          | ns     |
| th(SD_MT)  | Data output hold time          | Master transmitter (after enable edge) | 0        | -          | ns     |

1. Guaranteed by characterization results.

2. 256xFs maximum is 49.152 MHz (APB1 Maximum frequency).

## Note:

Refer to RM0431 reference manual I2S section for more details on the sampling frequency (FS).

fMCK, fCK, and DCK values reflect only the digital peripheral behavior. The values of these parameters might be slightly impacted by the source clock precision. DCK depends mainly on the value of ODD bit. The digital contribution leads to a minimum value of (I2SDIV/(2*I2SDIV+ODD) and a maximum value of (I2SDIV+ODD)/(2*I2SDIV+ODD). FS maximum value is supported for each mode/condition.

![Image](DS_stm32f722ic_artifacts/image_000223_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000224_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 57. I 2 S slave timing diagram (Philips protocol) (1)

![Image](DS_stm32f722ic_artifacts/image_000225_4f50c6c65ce4c69d456c667c22666758241f186029a01f34ca97cb8ae5949a8b.png)

1. LSB transmit/receive of the previously transmitted byte. No LSB transmit/receive is sent before the first byte.
1. LSB transmit/receive of the previously transmitted byte. No LSB transmit/receive is sent before the first byte.

Figure 58. I 2 S master timing diagram (Philips protocol) (1)

![Image](DS_stm32f722ic_artifacts/image_000226_7ba47ff436081a715ffe862db8b3de1568e77eb06f999dccb4841dfd25cf6d83.png)

200

## SAI characteristics

Unless otherwise specified, the parameters given in Table 83 for SAI are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 16, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C=30 pF
- Measurement points are performed at CMOS levels: 0.5VDD

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output alternate function characteristics (SCK,SD,WS).

Table 83. SAI characteristics (1)

| Symbol       | Parameter               | Conditions                                           | Min    | Max        | Unit   |
|--------------|-------------------------|------------------------------------------------------|--------|------------|--------|
| fMCKL        | SAI main clock output   | -                                                    | 256x8K | 256xFs     | MHz    |
| FCK          | SAI clock frequency (2) | Master data: 32 bits                                 | -      | 128xFs (3) | MHz    |
| FCK          | SAI clock frequency (2) | Slave data: 32 bits                                  | -      | 128xFs (3) | MHz    |
| tv(FS)       | FS valid time           | Master mode 2.7≤VDD≤3.6V                             | -      | 18         | ns     |
| tv(FS)       | FS valid time           | Master mode 1.71≤VDD≤3.6V                            | -      | 20         | ns     |
| tsu(FS)      | FS setup time           | Slave mode                                           | 1      | -          | ns     |
| th(FS)       | FS hold time            | Master mode                                          | 7      | -          | ns     |
| th(FS)       | FS hold time            | Slave mode                                           | 0.5    | -          | ns     |
| tsu(SD_A_MR) | Data input setup time   | Master receiver                                      | 1      | -          | ns     |
| tsu(SD_B_SR) | Data input setup time   | Slave receiver                                       | 2.5    | -          | ns     |
| th(SD_A_MR)  | Data input hold time    | Master receiver                                      | 3.5    | -          | ns     |
| th(SD_B_SR)  | Data input hold time    | Slave receiver                                       | 0.5    | -          | ns     |
| tv(SD_B_MT)  | Data output valid time  | Slave transmitter (after enable edge) 2.7≤VDD≤3.6V   | -      | 11         | ns     |
| tv(SD_B_MT)  | Data output valid time  | Slave transmitter (after enable edge) 1.71≤VDD≤3.6V  | -      | 18         | ns     |
| th(SD_B_ST)  | Data output hold time   | Slave transmitter (after enable edge)                | 5      | -          | ns     |
| tv(SD_A_MT)  | Data output valid time  | Master transmitter (after enable edge) 2.7≤VDD≤3.6V  | -      | 16         | ns     |
| tv(SD_A_MT)  | Data output valid time  | Master transmitter (after enable edge) 1.71≤VDD≤3.6V | -      | 18.5       | ns     |
| th(SD_A_MT)  | Data output hold time   | Master transmitter (after enable edge)               | 7.5    | -          | ns     |

1. Guaranteed by characterization results.

2. APB clock frequency must be at least twice SAI clock frequency.

3. With Fs = 192 kHz.

![Image](DS_stm32f722ic_artifacts/image_000227_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000228_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

Figure 59. SAI master timing waveforms

![Image](DS_stm32f722ic_artifacts/image_000229_daa79a1680096e1e8309cf69ef2ec82c6ec41990cf9ff1d62a9a7216763483c5.png)

Figure 60. SAI slave timing waveforms

![Image](DS_stm32f722ic_artifacts/image_000230_7842335699495eeb1e95501bff46ebe23f418332477e518979fc6e4bbe7befd4.png)

200

## USB OTG full speed (FS) characteristics

This interface is present in both the USB OTG HS and USB OTG FS controllers.

Table 84. USB OTG full speed startup time

| Symbol       | Parameter                                   |   Max | Unit   |
|--------------|---------------------------------------------|-------|--------|
| tSTARTUP (1) | USB OTG full speed transceiver startup time |     1 | µs     |

1. Guaranteed by design.

Table 85. USB OTG full speed DC electrical characteristics

| Symbol        | Symbol   | Parameter                                        | Conditions                    | Min. (1)   | Typ.   | Max. ( 1)   | Unit   |
|---------------|----------|--------------------------------------------------|-------------------------------|------------|--------|-------------|--------|
| Input levels  | VDDUSB   | USB OTG full speed transceiver operating voltage | -                             | 3.0 (2)    | -      | 3.6         | V      |
| Input levels  | VDI (3)  | Differential input sensitivity                   | I(USB_FS_DP/DM, USB_HS_DP/DM) | 0.2        | -      | -           | V      |
| Input levels  | VCM (3)  | Differential common mode range                   | Includes VDI range            | 0.8        | -      | 2.5         | V      |
| Input levels  | VSE (3)  | Single ended receiver threshold                  | -                             | 1.3        | -      | 2.0         | V      |
| Output levels | VOL      | Static output level low                          | RL of 1.5 kΩ to 3.6 V (4)     | -          | -      | 0.3         | V      |
| Output levels | VOH      | Static output level high                         | RL of 15 kΩ to VSS (4)        | 2.8        | -      | 3.6         | V      |
|               |          | PA11, PA12 (USB_FS_DP/DM)                        | VIN = VDD                     | 14.25      | -      | 24.8        | kΩ     |
| RPD           | RPD      | PA9, PB13 (OTG_FS_VBUS, OTG_HS_VBUS)             | VIN = VDD                     | 2.4        | 5.2    | 8           |        |
|               |          | PA12 (USB_FS_DP)                                 | VIN = VSS, during idle        | 0.9        | 1.25   | 1.575       |        |
| RPU           | RPU      | PA9, PB13 (OTG_FS_VBUS, OTG_HS_VBUS)             | VIN = VSS, during reception   | 0.55       | 0.95   | 1.35        |        |

1. All the voltages are measured from the local ground potential.

2. The USB OTG full speed transceiver functionality is ensured down to 2.7 V but not the full USB full speed electrical characteristics which are degraded in the 2.7-to-3.0 V VDDUSB voltage range.

3. Guaranteed by design.
4. RL is the load connected on the USB OTG full speed drivers.

Note: When VBUS sensing feature is enabled, PA9 and PB13 should be left at their default state (floating input), not as alternate function. A typical 200 µA current consumption of the sensing block (current to voltage conversion to determine the different sessions) can be observed on PA9 and PB13 when the feature is enabled.

![Image](DS_stm32f722ic_artifacts/image_000231_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000232_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

Figure 61. USB OTG full speed timings: definition of data signal rise and fall time

![Image](DS_stm32f722ic_artifacts/image_000233_1d6288d5130ea1e20412d61d48eca6d707fae6610a43ff6e9a2f7f7eb9491440.png)

Table 86. USB OTG full speed electrical characteristics (1)

| Driver characteristics - Symbol   | Driver characteristics - Parameter   | Driver characteristics - Conditions   |   Driver characteristics - Min |   Driver characteristics - Max | Driver characteristics - Unit   |
|-----------------------------------|--------------------------------------|---------------------------------------|--------------------------------|--------------------------------|---------------------------------|
| tr                                | Rise time (2)                        | CL = 50 pF                            |                              4 |                             20 | ns                              |
| tf                                | Fall time (2)                        | CL = 50 pF                            |                              4 |                             20 | ns                              |
| trfm                              | Rise/ fall time matching             | tr/tf                                 |                             90 |                            111 | %                               |
| VCRS                              | Output signal crossover voltage      | -                                     |                            1.3 |                            2.0 | V                               |
| ZDRV                              | Output driver impedance (3)          | Driving high or low                   |                             28 |                             44 | Ω                               |

1. Guaranteed by design.

2. Measured from 10% to 90% of the data signal. For more detailed informations, refer to USB Specification - Chapter 7 (version 2.0).

3. No external termination series resistors are required on DP (D+) and DM (D-) pins since the matching impedance is included in the embedded driver.

## USB high speed (HS) characteristics (through ULPI in STM32F722xx devices)

Unless otherwise specified, the parameters given in Table 89 for ULPI are derived from tests performed under the ambient temperature, fHCLK frequency summarized in Table 88 and VDD supply voltage conditions summarized in Table 87, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11, unless otherwise specified
- Capacitive load C = 20 pF, unless otherwise specified
- Measurement points are done at CMOS levels: 0.5VDD.

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output characteristics.

Table 87. USB HS DC electrical characteristics

| Symbol      | Symbol   | Parameter                    |   Min. (1) |   Max. (1) | Unit   |
|-------------|----------|------------------------------|------------|------------|--------|
| Input level | VDD      | USB OTG HS operating voltage |        1.7 |        3.6 | V      |

1. All the voltages are measured from the local ground potential.

200

Table 88. USB HS clock timing parameters (1)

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

Figure 62. ULPI timing diagram

![Image](DS_stm32f722ic_artifacts/image_000234_80ca6b50be66bdd774796663b0c94c2f453eced81213b077cfd3e5950e2fd80b.png)

![Image](DS_stm32f722ic_artifacts/image_000235_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Table 89. Dynamic characteristics: USB ULPI (1)

| Symbol   | Parameter                                  | Conditions                                             | Min.   | Typ.   | Max.   | Unit   |
|----------|--------------------------------------------|--------------------------------------------------------|--------|--------|--------|--------|
| tSC      | Control in (ULPI_DIR, ULPI_NXT) setup time | -                                                      | 1.5    | -      | -      | ns     |
| tHC      | Control in (ULPI_DIR, ULPI_NXT) hold time  | -                                                      | 1      | -      | -      | ns     |
| tSD      | Data in setup time                         | -                                                      | 1.5    | -      | -      | ns     |
| tHD      | Data in hold time                          | -                                                      | 1      | -      | -      | ns     |
| tDC/tDD  | Data/control output delay                  | 2.7 V < VDD < 3.6 V, CL = 20 pF and OSPEEDRy[1:0] = 11 | -      | 6      | 7.5    | ns     |
| tDC/tDD  | Data/control output delay                  | -                                                      | -      |        |        | ns     |
| tDC/tDD  | Data/control output delay                  | 1.7 V < VDD < 3.6 V, CL = 15 pF and OSPEEDRy[1:0] = 11 | -      | 9.5    | 11     | ns     |

1. Guaranteed by characterization results.

## USB high speed (HS) characteristics (embedded PHY High speed on STM32F723xx devices)

Table 90. USB OTG high speed DC electrical characteristics

| Symbol   | Parameter                                           | Conditions   |   Min | Typ   | Max   | Unit   |
|----------|-----------------------------------------------------|--------------|-------|-------|-------|--------|
| Vhssq    | High speed squelch detection threshold              | -            |   100 | -     | 150   | mV     |
| Vhsdsc   | High speed disconnect detection threshold           | -            |   525 | -     | 625   | mV     |
| Vhsdif   | High speed differential detection threshold         | -            |   100 | -     | -     | mV     |
| Vhscm    | High speed data signaling common mode voltage range | -            |   -50 | -     | 500   | mV     |
| Vhsoi    | High speed idle level                               | -            |   -10 | -     | 10    | mV     |
| Vhsoh    | High speed data signaling high                      | -            |   360 | -     | 440   | mV     |
| Vhsol    | High speed data signaling low                       | -            |   -10 | -     | 10    | mV     |
| Vchirpj  | Chirp J level                                       | -            |   700 | -     | 1100  | mV     |
| Vchirpk  | Chirp K level                                       | -            |  -900 | -     | -500  | mV     |

Table 91. USB OTG high speed electrical characteristics

| Parameter   | Comments                                                                    | Conditions   |   Min | Typ   | Max   | Unit   |
|-------------|-----------------------------------------------------------------------------|--------------|-------|-------|-------|--------|
| tlr         | Rise time                                                                   | -            |   0.5 | -     | -     | ns     |
| tlf         | Fall time                                                                   | -            |   0.5 | -     | -     | ns     |
| tlrfm       | Setup time from INHSDRIVERENABLE=1 to the transition on INHSDATAP/INHSDATAN | -            |    10 | -     | -     | ns     |
| Zdrv        | Driver output impedance                                                     | -            |  40.5 | -     | 49.5  | Ω      |

![Image](DS_stm32f722ic_artifacts/image_000236_e06bfd5908730a1b9ab7d4bea3099ccc2677cf349ed588e11635e16774418ae2.png)

200

Table 92. USB FS PHY BCD electrical characteristics

| Symbol   | Parameter                                       | Conditions   | Min   | Typ   | Max   | Unit   |
|----------|-------------------------------------------------|--------------|-------|-------|-------|--------|
| IDDUSB   | Primary detection mode consumption              | -            | -     | -     | 300   | µA     |
| IDDUSB   | Secondary detection mode consumption            | -            | -     | -     | 300   | µA     |
| RDAT_LKG | Data line leakage resistance                    | -            | 300   | -     | -     | kΩ     |
| VDAT_LKG | Data line leakage voltage                       | -            | 0.0   | -     | 3.6   | V      |
| RDCP_DAT | Dedicated charging port resistance across D+/D- | -            | -     | -     | 200   | Ω      |
| VLGC_HI  | Logic high                                      | -            | 2.0   | -     | 3.6   | V      |
| VLGC_LOW | Logic low                                       | -            | -     | -     | 0.8   | V      |
| VLGC     | Logic threshold                                 | -            | 0.8   | -     | 2.0   | V      |
| VDAT_REF | Data detect voltage                             | -            | 0.25  | -     | 3.6   | V      |
| VDP_SRC  | D+ source voltage                               | -            | 0.5   | -     | 3.6   | V      |
| VDM_SRC  | D- source voltage                               | -            | 0.5   | -     | 3.6   | V      |
| IDM_SINK | D- sink current                                 | -            | 25    | -     | 175   | µA     |
| IDP_SINK | D+ sink current                                 | -            | 25    | -     | 175   | µA     |
| IDP_SRC  | Data contact detect current source              | -            | 7     | -     | 30    | µA     |

## CAN (controller area network) interface

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output alternate function characteristics (CANx\_TX and CANx\_RX).

## 6.3.30 FMC characteristics

Unless otherwise specified, the parameters given in Table 93 to Table 106 for the FMC interface are derived from tests performed under the ambient temperature, fHCLK frequency and VDD supply voltage conditions summarized in Table 16, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output characteristics.

## Asynchronous waveforms and timings

Figure 63 through Figure 66 represent asynchronous waveforms and Table 93 through Table 100 provide the corresponding timings. The results shown in these tables are obtained with the following FMC configuration:

- AddressSetupTime = 0x1
- AddressHoldTime = 0x1
- DataSetupTime = 0x1 (except for asynchronous NWAIT mode, DataSetupTime = 0x5)
- BusTurnAroundDuration = 0x0
- Capacitive load CL = 30 pF

In all timing tables, the THCLK is the HCLK clock period

![Image](DS_stm32f722ic_artifacts/image_000237_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

![Image](DS_stm32f722ic_artifacts/image_000238_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 63. Asynchronous non-multiplexed SRAM/PSRAM/NOR read waveforms

![Image](DS_stm32f722ic_artifacts/image_000239_5c094aa035d9e02c02e5e172443d42c78a36c9f9b0b5914aa46fd23d1b5445bc.png)

1. Mode 2/B, C and D only. In Mode 1, FMC\_NADV is not used.

200

Table 93. Asynchronous non-multiplexed SRAM/PSRAM/NOR read timings (1)

| Symbol        | Parameter                             | Min        | Max        | Unit   |
|---------------|---------------------------------------|------------|------------|--------|
| tw(NE)        | FMC_NE low time                       | 2Thclk -1  | 2Thclk +1  | ns     |
| tv(NOE_NE)    | FMC_NEx low to FMC_NOE low            | 0          | 0.5        | ns     |
| tw(NOE)       | FMC_NOE low time                      | 2Thclk -1  | 2Thclk +1  | ns     |
| th(NE_NOE)    | FMC_NOE high to FMC_NE high hold time | 0          | -          | ns     |
| tv(A_NE)      | FMC_NEx low to FMC_A valid            | -          | 0.5        | ns     |
| th(A_NOE)     | Address hold time after FMC_NOE high  | 0          | -          | ns     |
| tv(BL_NE)     | FMC_NEx low to FMC_BL valid           | -          | 0.5        | ns     |
| th(BL_NOE)    | FMC_BL hold time after FMC_NOE high   | 0          | -          | ns     |
| tsu(Data_NE)  | Data to FMC_NEx high setup time       | Thclk -1.5 | -          | ns     |
| tsu(Data_NOE) | Data to FMC_NOEx high setup time      | Thclk -1.5 | -          | ns     |
| th(Data_NOE)  | Data hold time after FMC_NOE high     | 0          | -          | ns     |
| th(Data_NE)   | Data hold time after FMC_NEx high     | 0          | -          | ns     |
| tv(NADV_NE)   | FMC_NEx low to FMC_NADV low           | -          | 0          | ns     |
| tw(NADV)      | FMC_NADV low time                     | -          | Thclk -0.5 | ns     |

1. CL = 30 pF.

Table 94. Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT timings (1)

| Symbol        | Parameter                                 | Min         | Max       | Unit   |
|---------------|-------------------------------------------|-------------|-----------|--------|
| tw(NE)        | FMC_NE low time                           | 7Thclk +1   | 7Thclk +1 | ns     |
| tw(NOE)       | FMC_NWE low time                          | 5Thclk -1   | 5Thclk +1 | ns     |
| tw(NWAIT)     | FMC_NWAIT low time                        | Thclk -0.5  | -         | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 5Thclk +1.5 | -         | ns     |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4Thclk +1   | -         | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000240_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000241_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 64. Asynchronous non-multiplexed SRAM/PSRAM/NOR write waveforms

![Image](DS_stm32f722ic_artifacts/image_000242_6759742641148ed16fa04a98f7bc0463d4e3d09b57253f5c4fca08bdb14a3163.png)

1. Mode 2/B, C and D only. In Mode 1, FMC\_NADV is not used.

## Table 95. Asynchronous non-multiplexed SRAM/PSRAM/NOR write timings (1)

| Symbol       | Parameter                             | Min         | Max         | Unit   |
|--------------|---------------------------------------|-------------|-------------|--------|
| tw(NE)       | FMC_NE low time                       | 3Thclk +1   | 3Thclk +1   | ns     |
| tv(NWE_NE)   | FMC_NEx low to FMC_NWE low            | Thclk - 0.5 | Thclk +0.5  | ns     |
| tw(NWE)      | FMC_NWE low time                      | Thclk - 1.5 | Thclk +0.5  | ns     |
| th(NE_NWE)   | FMC_NWE high to FMC_NE high hold time | Thclk       | -           | ns     |
| tv(A_NE)     | FMC_NEx low to FMC_A valid            | -           | 0           | ns     |
| th(A_NWE)    | Address hold time after FMC_NWE high  | Thclk - 0.5 | -           | ns     |
| tv(BL_NE)    | FMC_NEx low to FMC_BL valid           | -           | 0.5         | ns     |
| th(BL_NWE)   | FMC_BL hold time after FMC_NWE high   | Thclk - 0.5 | -           | ns     |
| tv(Data_NE)  | Data to FMC_NEx low to Data valid     | -           | Thclk +1.5  | ns     |
| th(Data_NWE) | Data hold time after FMC_NWE high     | Thclk +0.5  | -           | ns     |
| tv(NADV_NE)  | FMC_NEx low to FMC_NADV low           | -           | 0           | ns     |
| tw(NADV)     | FMC_NADV low time                     | -           | Thclk - 0.5 | ns     |

1. Guaranteed by characterization results.

200

Table 96. Asynchronous non-multiplexed SRAM/PSRAM/NOR write - NWAIT timings (1)

| Symbol        | Parameter                                 | Min         | Max         | Unit   |
|---------------|-------------------------------------------|-------------|-------------|--------|
| tw(NE)        | FMC_NE low time                           | 8Thclk -1   | 8Thclk +1   |        |
| tw(NWE)       | FMC_NWE low time                          | 6Thclk -1.5 | 6Thclk +0.5 | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 6Thclk -1   | -           |        |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4Thclk + 2  | -           |        |

1. Guaranteed by characterization results.

Figure 65. Asynchronous multiplexed PSRAM/NOR read waveforms

![Image](DS_stm32f722ic_artifacts/image_000243_ac7ad7579a5cf6423779223c3a6a91bc6a5204e3fec62fa4da75b8219ee6931f.png)

![Image](DS_stm32f722ic_artifacts/image_000244_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000245_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Table 97. Asynchronous multiplexed PSRAM/NOR read timings (1)

| Symbol        | Parameter                                            | Min        | Max         | Unit   |
|---------------|------------------------------------------------------|------------|-------------|--------|
| tw(NE)        | FMC_NE low time                                      | 3Thclk -1  | 3Thclk +1   | ns     |
| tv(NOE_NE)    | FMC_NEx low to FMC_NOE low                           | 2Thclk     | 2Thclk +0.5 | ns     |
| ttw(NOE)      | FMC_NOE low time                                     | Thclk -1   | Thclk +1    | ns     |
| th(NE_NOE)    | FMC_NOE high to FMC_NE high hold time                | 0          | -           | ns     |
| tv(A_NE)      | FMC_NEx low to FMC_A valid                           | -          | 0.5         | ns     |
| tv(NADV_NE)   | FMC_NEx low to FMC_NADV low                          | 0          | 0.5         | ns     |
| tw(NADV)      | FMC_NADV low time                                    | Thclk -0.5 | Thclk +1    | ns     |
| th(AD_NADV)   | FMC_AD(address) valid hold time after FMC_NADV high) | Thclk +0.5 | -           | ns     |
| th(A_NOE)     | Address hold time after FMC_NOE high                 | Thclk -0.5 | -           | ns     |
| th(BL_NOE)    | FMC_BL time after FMC_NOE high                       | 0          | -           | ns     |
| tv(BL_NE)     | FMC_NEx low to FMC_BL valid                          | -          | 0.5         | ns     |
| tsu(Data_NE)  | Data to FMC_NEx high setup time                      | Thclk -1.5 | -           | ns     |
| tsu(Data_NOE) | Data to FMC_NOE high setup time                      | Thclk -1.5 | -           | ns     |
| th(Data_NE)   | Data hold time after FMC_NEx high                    | 0          | -           | ns     |
| th(Data_NOE)  | Data hold time after FMC_NOE high                    | 0          | -           | ns     |

1. Guaranteed by characterization results.

Table 98. Asynchronous multiplexed PSRAM/NOR read-NWAIT timings (1)

| Symbol        | Parameter                                 | Min         | Max         | Unit   |
|---------------|-------------------------------------------|-------------|-------------|--------|
| tw(NE)        | FMC_NE low time                           | 8Thclk -1   | 8Thclk +1   | ns     |
| tw(NOE)       | FMC_NWE low time                          | 5Thclk -1.5 | 8Thclk +0.5 | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 5Thclk +1.5 | -           | ns     |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4Thclk +1   | -           | ns     |

1. Guaranteed by characterization results.

200

Figure 66. Asynchronous multiplexed PSRAM/NOR write waveforms

![Image](DS_stm32f722ic_artifacts/image_000246_754f7eaea2b600cc74ad9c89c6c27ac48b1bc5495cbda15dd341ef37c0afa560.png)

Table 99. Asynchronous multiplexed PSRAM/NOR write timings (1)

| Symbol        | Parameter                                           | Min         | Max         | Unit   |
|---------------|-----------------------------------------------------|-------------|-------------|--------|
| tw(NE)        | FMC_NE low time                                     | 4Thclk -1   | 4Thclk +1   | ns     |
| tv(NWE_NE)    | FMC_NEx low to FMC_NWE low                          | Thclk -0.5  | Thclk +0.5  | ns     |
| tw(NWE)       | FMC_NWE low time                                    | 2Thclk -0.5 | 2Thclk +0.5 | ns     |
| th(NE_NWE)    | FMC_NWE high to FMC_NE high hold time               | Thclk -0.5  | -           | ns     |
| tv(A_NE)      | FMC_NEx low to FMC_A valid                          | -           | 0           | ns     |
| tv(NADV_NE)   | FMC_NEx low to FMC_NADV low                         | 0           | 0.5         | ns     |
| tw(NADV)      | FMC_NADV low time                                   | Thclk       | Thclk +1    | ns     |
| th(AD_NADV)   | FMC_AD(adress) valid hold time after FMC_NADV high) | Thclk +0.5  | -           | ns     |
| th(A_NWE)     | Address hold time after FMC_NWE high                | Thclk +0.5  | -           | ns     |
| th(BL_NWE)    | FMC_BL hold time after FMC_NWE high                 | Thclk -0.5  | -           | ns     |
| tv(BL_NE)     | FMC_NEx low to FMC_BL valid                         | -           | 0.5         | ns     |
| tv(Data_NADV) | FMC_NADV high to Data valid                         | -           | Thclk +1.5  | ns     |
| th(Data_NWE)  | Data hold time after FMC_NWE high                   | Thclk +0.5  | -           | ns     |

![Image](DS_stm32f722ic_artifacts/image_000247_a08841a15888d8f55895790a91a0b0de49bd003674c50837eac883d6ad8aa80e.png)

![Image](DS_stm32f722ic_artifacts/image_000248_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

1. Guaranteed by characterization results.

Table 100. Asynchronous multiplexed PSRAM/NOR write-NWAIT timings (1)

| Symbol        | Parameter                                 | Min         | Max          | Unit   |
|---------------|-------------------------------------------|-------------|--------------|--------|
| tw(NE)        | FMC_NE low time                           | 9Thclk - 1  | 9Thclk + 1   |        |
| tw(NWE)       | FMC_NWE low time                          | 7Thclk -0.5 | 7Thclk + 0.5 | ns     |
| tsu(NWAIT_NE) | FMC_NWAIT valid before FMC_NEx high       | 6Thclk + 2  | -            |        |
| th(NE_NWAIT)  | FMC_NEx hold time after FMC_NWAIT invalid | 4Thclk - 1  | -            |        |

1. Guaranteed by characterization results.

## Synchronous waveforms and timings

Figure 67 through Figure 70 represent synchronous waveforms and Table 101 through Table 104 provide the corresponding timings. The results shown in these tables are obtained with the following FMC configuration:

- BurstAccessMode = FMC\_BurstAccessMode\_Enable;
- MemoryType = FMC\_MemoryType\_CRAM;
- WriteBurst = FMC\_WriteBurst\_Enable;
- CLKDivision = 1;
- DataLatency = 1 for NOR Flash; DataLatency = 0 for PSRAM
- CL = 30 pF on data and address lines. CL = 10 pF on FMC\_CLK unless otherwise specified.

In all timing tables, the THCLK is the HCLK clock period.

- For 2.7 V≤ VDD≤ 3.6 V, maximum FMC\_CLK = 108 MHz at CL=20 pF or 90 MHz at CL=30 pF (on FMC\_CLK).
- For 1.71 V≤ VDD&lt;2.7 V, maximum FMC\_CLK = 70 MHz at CL=10 pF (on FMC\_CLK).

200

Figure 67. Synchronous multiplexed NOR/PSRAM read timings

![Image](DS_stm32f722ic_artifacts/image_000249_181db4fe70322dfdc7c2c57b06dcb01dd3e3effba50057fe0f25d4bc9a847290.png)

![Image](DS_stm32f722ic_artifacts/image_000250_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000251_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

Table 101. Synchronous multiplexed NOR/PSRAM read timings (1)

| Symbol          | Parameter                                    | Min          | Max   | Unit   |
|-----------------|----------------------------------------------|--------------|-------|--------|
| tw(CLK)         | FMC_CLK period                               | 2Thclk - 0.5 | -     | ns     |
| td(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)          | -            | 2     | ns     |
| td(CLKH_NExH)   | FMC_CLK high to FMC_NEx high (x= 0…2)        | Thclk + 0.5  | -     | ns     |
| td(CLKL-NADVL)  | FMC_CLK low to FMC_NADV low                  | -            | 1     | ns     |
| td(CLKL-NADVH)  | FMC_CLK low to FMC_NADV high                 | 0            | -     | ns     |
| td(CLKL-AV)     | FMC_CLK low to FMC_Ax valid (x=16…25)        | -            | 3     | ns     |
| td(CLKH-AIV)    | FMC_CLK high to FMC_Ax invalid (x=16…25)     | Thclk        | -     | ns     |
| td(CLKL-NOEL)   | FMC_CLK low to FMC_NOE low                   | -            | 2     | ns     |
| td(CLKH-NOEH)   | FMC_CLK high to FMC_NOE high                 | Thclk - 0.5  | -     | ns     |
| td(CLKL-ADV)    | FMC_CLK low to FMC_AD[15:0] valid            | -            | 2     | ns     |
| td(CLKL-ADIV)   | FMC_CLK low to FMC_AD[15:0] invalid          | 0            | -     | ns     |
| tsu(ADV-CLKH)   | FMC_A/D[15:0] valid data before FMC_CLK high | 1.5          | -     | ns     |
| th(CLKH-ADV)    | FMC_A/D[15:0] valid data after FMC_CLK high  | 3            | -     | ns     |
| tsu(NWAIT-CLKH) | FMC_NWAIT valid before FMC_CLK high          | 3            | -     | ns     |
| th(CLKH-NWAIT)  | FMC_NWAIT valid after FMC_CLK high           | 2            | -     | ns     |

1. Guaranteed by characterization results.

200

Figure 68. Synchronous multiplexed PSRAM write timings

![Image](DS_stm32f722ic_artifacts/image_000252_12df1921a065c23c2ed32692c701a3d559f4db54d9525bfee5cbe00543f25b31.png)

![Image](DS_stm32f722ic_artifacts/image_000253_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000254_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

Table 102. Synchronous multiplexed PSRAM write timings (1)

| Symbol          | Parameter                                  | Min          | Max   | Unit   |
|-----------------|--------------------------------------------|--------------|-------|--------|
| tw(CLK)         | FMC_CLK period                             | 2Thclk - 0.5 | -     | ns     |
| td(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)        | -            | 2     | ns     |
| td(CLKH-NExH)   | FMC_CLK high to FMC_NEx high (x= 0…2)      | Thclk +0.5   | -     | ns     |
| td(CLKL-NADVL)  | FMC_CLK low to FMC_NADV low                | -            | 1     | ns     |
| td(CLKL-NADVH)  | FMC_CLK low to FMC_NADV high               | 0            | -     | ns     |
| td(CLKL-AV)     | FMC_CLK low to FMC_Ax valid (x=16…25)      | -            | 3     | ns     |
| td(CLKH-AIV)    | FMC_CLK high to FMC_Ax invalid (x=16…25)   | Thclk        | -     | ns     |
| td(CLKL-NWEL)   | FMC_CLK low to FMC_NWE low                 | -            | 1.5   | ns     |
| t(CLKH-NWEH)    | FMC_CLK high to FMC_NWE high               | Thclk +0.5   | -     | ns     |
| td(CLKL-ADV)    | FMC_CLK low to FMC_AD[15:0] valid          | -            | 3     | ns     |
| td(CLKL-ADIV)   | FMC_CLK low to FMC_AD[15:0] invalid        | 0            | -     | ns     |
| td(CLKL-DATA)   | FMC_A/D[15:0] valid data after FMC_CLK low | -            | 3     | ns     |
| td(CLKL-NBLL)   | FMC_CLK low to FMC_NBL low                 | -            | 2     | ns     |
| td(CLKH-NBLH)   | FMC_CLK high to FMC_NBL high               | Thclk +0.5   | -     | ns     |
| tsu(NWAIT-CLKH) | FMC_NWAIT valid before FMC_CLK high        | 2            | -     | ns     |
| th(CLKH-NWAIT)  | FMC_NWAIT valid after FMC_CLK high         | 3            | -     | ns     |

1. Guaranteed by characterization results.

200

Figure 69. Synchronous non-multiplexed NOR/PSRAM read timings

![Image](DS_stm32f722ic_artifacts/image_000255_e791caa0844a570ea950cb49e5d7e86512b34231b706dc7f7ac59e97ec64d4ed.png)

Table 103. Synchronous non-multiplexed NOR/PSRAM read timings (1)

| Symbol         | Parameter                                  | Min          | Max   | Unit   |
|----------------|--------------------------------------------|--------------|-------|--------|
| tw(CLK)        | FMC_CLK period                             | 2Thclk - 0.5 | -     | ns     |
| t(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)        | -            | 2     | ns     |
| td(CLKH-NExH)  | FMC_CLK high to FMC_NEx high (x= 0…2)      | Thclk +0.5   | -     | ns     |
| td(CLKL-NADVL) | FMC_CLK low to FMC_NADV low                | -            | 0.5   | ns     |
| td(CLKL-NADVH) | FMC_CLK low to FMC_NADV high               | 0            | -     | ns     |
| td(CLKL-AV)    | FMC_CLK low to FMC_Ax valid (x=16…25)      | -            | 3     | ns     |
| td(CLKH-AIV)   | FMC_CLK high to FMC_Ax invalid (x=16…25)   | Thclk        | -     | ns     |
| td(CLKL-NOEL)  | FMC_CLK low to FMC_NOE low                 | -            | 2     | ns     |
| td(CLKH-NOEH)  | FMC_CLK high to FMC_NOE high               | Thclk -0.5   | -     | ns     |
| tsu(DV-CLKH)   | FMC_D[15:0] valid data before FMC_CLK high | 1.5          | -     | ns     |
| th(CLKH-DV)    | FMC_D[15:0] valid data after FMC_CLK high  | 3            | -     | ns     |
| t(NWAIT-CLKH)  | FMC_NWAIT valid before FMC_CLK high        | 3            | -     | ns     |
| th(CLKH-NWAIT) | FMC_NWAIT valid after FMC_CLK high         | 2            | -     | ns     |

![Image](DS_stm32f722ic_artifacts/image_000256_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000257_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

1. Guaranteed by characterization results.

Figure 70. Synchronous non-multiplexed PSRAM write timings

![Image](DS_stm32f722ic_artifacts/image_000258_88d52deb00a2b94722713330441170783f3f033cf9b610ab1561225c2485a854.png)

200

Table 104. Synchronous non-multiplexed PSRAM write timings (1)

| Symbol          | Parameter                                | Min          | Max   | Unit   |
|-----------------|------------------------------------------|--------------|-------|--------|
| t(CLK)          | FMC_CLK period                           | 2Thclk - 0.5 | -     | ns     |
| td(CLKL-NExL)   | FMC_CLK low to FMC_NEx low (x=0..2)      | -            | 2     | ns     |
| t(CLKH-NExH)    | FMC_CLK high to FMC_NEx high (x= 0…2)    | Thclk +0.5   | -     | ns     |
| td(CLKL-NADVL)  | FMC_CLK low to FMC_NADV low              | -            | 0.5   | ns     |
| td(CLKL-NADVH)  | FMC_CLK low to FMC_NADV high             | 0            | -     | ns     |
| td(CLKL-AV)     | FMC_CLK low to FMC_Ax valid (x=16…25)    | -            | 3     | ns     |
| td(CLKH-AIV)    | FMC_CLK high to FMC_Ax invalid (x=16…25) | Thclk        | -     | ns     |
| td(CLKL-NWEL)   | FMC_CLK low to FMC_NWE low               | -            | 1.5   | ns     |
| td(CLKH-NWEH)   | FMC_CLK high to FMC_NWE high             | Thclk +1     | -     | ns     |
| td(CLKL-Data)   | FMC_D[15:0] valid data after FMC_CLK low | -            | 3     | ns     |
| td(CLKL-NBLL)   | FMC_CLK low to FMC_NBL low               | -            | 2     | ns     |
| td(CLKH-NBLH)   | FMC_CLK high to FMC_NBL high             | Thclk +1     | -     | ns     |
| tsu(NWAIT-CLKH) | FMC_NWAIT valid before FMC_CLK high      | 2            | -     | ns     |
| th(CLKH-NWAIT)  | FMC_NWAIT valid after FMC_CLK high       | 3.5          | -     | ns     |

1. Guaranteed by characterization results.

## NAND controller waveforms and timings

Figure 71 represents synchronous waveforms, and Table 105 and Table 106 provide the corresponding timings. The results shown in this table are obtained with the following FMC configuration:

- COM.FMC\_SetupTime = 0x01
- COM.FMC\_WaitSetupTime = 0x03
- COM.FMC\_HoldSetupTime = 0x02
- COM.FMC\_HiZSetupTime = 0x01
- ATT.FMC\_SetupTime = 0x01
- ATT.FMC\_WaitSetupTime = 0x03
- ATT.FMC\_HoldSetupTime = 0x02
- ATT.FMC\_HiZSetupTime = 0x01
- Bank = FMC\_Bank\_NAND
- MemoryDataWidth = FMC\_MemoryDataWidth\_16b
- ECC = FMC\_ECC\_Enable
- ECCPageSize = FMC\_ECCPageSize\_512Bytes
- TCLRSetupTime = 0
- TARSetupTime = 0

In all timing tables, the THCLK is the HCLK clock period.

![Image](DS_stm32f722ic_artifacts/image_000259_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000260_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 71. NAND controller waveforms for read access

![Image](DS_stm32f722ic_artifacts/image_000261_1404ad2537a348bedc9ef1d09eeb09abaa84730c0727443ff1b0f2d80a44f81a.png)

Figure 72. NAND controller waveforms for write access

![Image](DS_stm32f722ic_artifacts/image_000262_74361a44fdb453ccf3e2646557d1b8f2609a39fb63b313b208511f7cfa2d1e99.png)

Table 105. Switching characteristics for NAND Flash read cycles (1)

| Symbol      | Parameter                                  | Min         | Max         | Unit   |
|-------------|--------------------------------------------|-------------|-------------|--------|
| tw(N0E)     | FMC_NOE low width                          | 4Thclk -0.5 | 4Thclk +0.5 |        |
| tsu(D-NOE)  | FMC_D[15-0] valid data before FMC_NOE high | 11          | -           |        |
| th(NOE-D)   | FMC_D[15-0] valid data after FMC_NOE high  | 0           | -           | ns     |
| td(ALE-NOE) | FMC_ALE valid before FMC_NOE low           | -           | 3Thclk +1.5 |        |
| th(NOE-ALE) | FMC_NWE high to FMC_ALE invalid            | 4Thclk - 2  | -           |        |

1. Guaranteed by characterization results.

200

Table 106. Switching characteristics for NAND Flash write cycles (1)

| Symbol      | Parameter                             | Min         | Max         | Unit   |
|-------------|---------------------------------------|-------------|-------------|--------|
| tw(NWE)     | FMC_NWE low width                     | 4Thclk -0.5 | 4Thclk +0.5 |        |
| tv(NWE-D)   | FMC_NWE low to FMC_D[15-0] valid      | 0           | -           |        |
| th(NWE-D)   | FMC_NWE high to FMC_D[15-0] invalid   | 2Thclk - 1  | -           |        |
| td(D-NWE)   | FMC_D[15-0] valid before FMC_NWE high | 5Thclk - 1  | -           | ns     |
| td(ALE-NWE) | FMC_ALE valid before FMC_NWE low      | -           | 3Thclk +1.5 |        |
| th(NWE-ALE) | FMC_NWE high to FMC_ALE invalid       | 2Thclk - 2  | -           |        |

1. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000263_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000264_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

## SDRAM waveforms and timings

- CL = 30 pF on data and address lines. CL = 10 pF on FMC\_SDCLK unless otherwise specified.

In all timing tables, the THCLK is the HCLK clock period.

- For 3.0 V≤ VDD≤ 3.6 V, maximum FMC\_SDCLK= 100 MHz at CL=20 pF (on FMC\_SDCLK).
- For 2.7 V≤ VDD≤ 3.6 V, maximum FMC\_SDCLK = 90 MHz at CL=30 pF (on FMC\_SDCLK).
- For 1.71 V≤ VDD&lt;1.9 V, maximum FMC\_SDCLK = 70 MHz at CL=10 pF (on FMC\_SDCLK).

Figure 73. SDRAM read access waveforms (CL = 1)

![Image](DS_stm32f722ic_artifacts/image_000265_9ddacb44521904463c63984d22ba2aa6cb32ddfdf359950e9ee63139b6b34c95.png)

200

Table 107. SDRAM read timings (1)

| Symbol            | Parameter              | Min         | Max         | Unit   |
|-------------------|------------------------|-------------|-------------|--------|
| tw(SDCLK)         | FMC_SDCLK period       | 2Thclk -0.5 | 2Thclk +0.5 | ns     |
| tsu(SDCLKH _Data) | Data input setup time  | 2.5         | -           | ns     |
| th(SDCLKH_Data)   | Data input hold time   | 1           | -           | ns     |
| td(SDCLKL_Add)    | Address valid time     | -           | 1.5         | ns     |
| td(SDCLKL- SDNE)  | Chip select valid time | -           | 1.5         | ns     |
| th(SDCLKL_SDNE)   | Chip select hold time  | 0.5         | -           | ns     |
| td(SDCLKL_SDNRAS) | SDNRAS valid time      | -           | 1           | ns     |
| th(SDCLKL_SDNRAS) | SDNRAS hold time       | 0.5         | -           | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS valid time      | -           | 1.5         | ns     |
| th(SDCLKL_SDNCAS) | SDNCAS hold time       | 0           | -           | ns     |

1. Guaranteed by characterization results.

Table 108. LPSDR SDRAM read timings (1)

| Symbol            | Parameter              | Min         | Max         | Unit   |
|-------------------|------------------------|-------------|-------------|--------|
| tW(SDCLK)         | FMC_SDCLK period       | 2Thclk -0.5 | 2Thclk +0.5 | ns     |
| tsu(SDCLKH_Data)  | Data input setup time  | 1           | -           | ns     |
| th(SDCLKH_Data)   | Data input hold time   | 3.5         | -           | ns     |
| td(SDCLKL_Add)    | Address valid time     | -           | 1.5         | ns     |
| td(SDCLKL_SDNE)   | Chip select valid time | -           | 1.5         | ns     |
| th(SDCLKL_SDNE)   | Chip select hold time  | 0           | -           | ns     |
| td(SDCLKL_SDNRAS  | SDNRAS valid time      | -           | 0.5         | ns     |
| th(SDCLKL_SDNRAS) | SDNRAS hold time       | 0           | -           | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS valid time      | -           | 1.5         | ns     |
| th(SDCLKL_SDNCAS) | SDNCAS hold time       | 0           | -           | ns     |

1. Guaranteed by characterization results.

![Image](DS_stm32f722ic_artifacts/image_000266_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000267_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 74. SDRAM write access waveforms

![Image](DS_stm32f722ic_artifacts/image_000268_2fa79a3b503ba9b3437210147f835a402ba8834077f70a802072cc06c8beb57f.png)

Table 109. SDRAM write timings (1)

| Symbol            | Parameter              | Min         | Max         | Unit   |
|-------------------|------------------------|-------------|-------------|--------|
| tw(SDCLK)         | FMC_SDCLK period       | 2Thclk -0.5 | 2Thclk +0.5 | ns     |
| td(SDCLKL _Data)  | Data output valid time | -           | 1.5         | ns     |
| th(SDCLKL _Data)  | Data output hold time  | 0           | -           | ns     |
| td(SDCLKL_Add)    | Address valid time     | -           | 1.5         | ns     |
| td(SDCLKL_SDNWE)  | SDNWE valid time       | -           | 1.5         | ns     |
| th(SDCLKL_SDNWE)  | SDNWE hold time        | 0.5         | -           | ns     |
| td(SDCLKL_ SDNE)  | Chip select valid time | -           | 1.5         | ns     |
| th(SDCLKL-_SDNE)  | Chip select hold time  | 0.5         | -           | ns     |
| td(SDCLKL_SDNRAS) | SDNRAS valid time      | -           | 1           | ns     |
| th(SDCLKL_SDNRAS) | SDNRAS hold time       | 0.5         | -           | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS valid time      | -           | 1.5         | ns     |
| td(SDCLKL_SDNCAS) | SDNCAS hold time       | 0.5         | -           | ns     |

1. Guaranteed by characterization results.

200

Table 110. LPSDR SDRAM write timings (1)

| Symbol            | Parameter              | Min         | Max         | Unit   |
|-------------------|------------------------|-------------|-------------|--------|
| tw(SDCLK)         | FMC_SDCLK period       | 2Thclk -0.5 | 2Thclk +0.5 | ns     |
| td(SDCLKL _Data)  | Data output valid time | -           | 2           | ns     |
| th(SDCLKL _Data)  | Data output hold time  | 0           | -           | ns     |
| td(SDCLKL_Add)    | Address valid time     | -           | 1.5         | ns     |
| td(SDCLKL-SDNWE)  | SDNWE valid time       | -           | 1.5         | ns     |
| th(SDCLKL-SDNWE)  | SDNWE hold time        | 0           | -           | ns     |
| td(SDCLKL- SDNE)  | Chip select valid time | -           | 0.5         | ns     |
| th(SDCLKL- SDNE)  | Chip select hold time  | 0.          | -           | ns     |
| td(SDCLKL-SDNRAS) | SDNRAS valid time      | -           | 2           | ns     |
| th(SDCLKL-SDNRAS) | SDNRAS hold time       | 0           | -           | ns     |
| td(SDCLKL-SDNCAS) | SDNCAS valid time      | -           | 2           | ns     |
| td(SDCLKL-SDNCAS) | SDNCAS hold time       | 0           | -           | ns     |

1. Guaranteed by characterization results.

## 6.3.31 Quad-SPI interface characteristics

Unless otherwise specified, the parameters given in Table 111 and Table 112 for Quad-SPI are derived from tests performed under the ambient temperature, fAHB frequency and VDD supply voltage conditions summarized in Table 16: General operating conditions, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 20 pF
- Measurement points are done at CMOS levels: 0.5 ₓ VDD

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output alternate function characteristics.

Table 111. Quad-SPI characteristics in SDR mode (1)

| Symbol     | Parameter                | Conditions                | Min   | Typ   |   Max | Unit   |
|------------|--------------------------|---------------------------|-------|-------|-------|--------|
| Fck1/t(CK) | Quad-SPI clock frequency | 2.7 V≤ VDD<3.6 V CL=20 pF | -     | -     |   108 | MHz    |
| Fck1/t(CK) | Quad-SPI clock frequency | 1.71 V<VDD<3.6 V CL=15 pF | -     | -     |   100 | MHz    |

![Image](DS_stm32f722ic_artifacts/image_000269_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000270_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Table 111. Quad-SPI characteristics (continued)in SDR mode (1) (continued)

| Symbol   | Parameter                        | Conditions       | Min           | Typ   | Max           | Unit   |
|----------|----------------------------------|------------------|---------------|-------|---------------|--------|
| tw(CKH)  | Quad-SPI clock high and low time | -                | t(CK)/2 - 0.5 | -     | t(CK)/2 + 0.5 | ns     |
| tw(CKL)  | Quad-SPI clock high and low time | -                | t(CK)/2 - 0.5 | -     | t(CK)/2 + 0.5 | ns     |
| ts(IN)   | Data input setup time            | 2.7 V<VDD<3.6 V  | 2             | -     | -             | ns     |
| ts(IN)   | Data input setup time            | 1.71 V<VDD<3.6 V | 2             | -     | -             | ns     |
| th(IN)   | Data input hold time             | 2.7 V<VDD<3.6 V  | 1             | -     | -             | ns     |
| th(IN)   | Data input hold time             | 1.71 V<VDD<3.6 V | 2             | -     | -             | ns     |
| tv(OUT)  | Data output valid time           | 2.7 V<VDD<3.6 V  | -             | 1.5   | 2.5           | ns     |
| tv(OUT)  | Data output valid time           | 1.71 V<VDD<3.6 V | -             | 1.5   | 3             | ns     |
| th(OUT)  | Data output hold time            | -                | 0.5           | -     | -             | ns     |

1. Guaranteed by characterization results.

Table 112. Quad-SPI characteristics in DDR mode (1)

| Symbol             | Parameter                        | Conditions                | Min           | Typ        | Max           | Unit   |
|--------------------|----------------------------------|---------------------------|---------------|------------|---------------|--------|
| Fck1/t(CK)         | Quad-SPI clock frequency         | 2.7 V<VDD<3.6 V CL=20 pF  | -             | -          | 80            | MHz    |
| Fck1/t(CK)         |                                  | 1.8 V<VDD<3.6 V CL=15 pF  | -             | -          | 80            | MHz    |
| Fck1/t(CK)         |                                  | 1.71 V<VDD<3.6 V CL=10 pF | -             | -          | 80            | MHz    |
| tw(CKH)            | Quad-SPI clock high and low time | -                         | t(CK)/2 - 0.5 | -          | t(CK)/2 + 0.5 | ns     |
| tw(CKL)            | Quad-SPI clock high and low time | -                         | t(CK)/2 - 0.5 | -          | t(CK)/2 + 0.5 | ns     |
| ts(IN), tsf(IN)    | Data input setup time            | 2.7 V<VDD<3.6 V           | 2             | -          | -             | ns     |
| ts(IN), tsf(IN)    | Data input setup time            | 1.71 V<VDD<2 V            | 1.5           | -          | -             | ns     |
| thr(IN), thf(IN)   | Data input hold time             | 2.7 V<VDD<3.6 V           | 1.25          | -          | -             | ns     |
| thr(IN), thf(IN)   | Data input hold time             | 1.71 V<VDD<2 V            | 1.75          | -          | -             | ns     |
| tvr(OUT), tvf(OUT) | Data output valid time           | 2.7 V<VDD<3.6 V           | -             | 9.5        | 11.5          | ns     |
| tvr(OUT), tvf(OUT) | Data output valid time           | 1.71 V<VDD<3.6 V DHHC=0   | -             | 9.5        | 12.25         | ns     |
| tvr(OUT), tvf(OUT) | Data output valid time           | DHHC=1 Pres=1, 2...       | -             | Thclk/2 +2 | Thclk/2 +2.5  | ns     |
| thr(OUT), thf(OUT) | Data output hold time            | DHHC=0                    | 5.5           | -          | -             | ns     |
| thr(OUT), thf(OUT) | Data output hold time            | DHHC=1 Pres=1, 2...       | Thclk/2 +0.75 | -          | -             | ns     |

1. Guaranteed by characterization results.

200

Figure 75. Quad-SPI timing diagram - SDR mode

![Image](DS_stm32f722ic_artifacts/image_000271_f7326db17ce83f2ff59bb3508894e98d3a3048f91d104abe8b855022cbcf846d.png)

Figure 76. Quad-SPI timing diagram - DDR mode

![Image](DS_stm32f722ic_artifacts/image_000272_aea5e4432f38626148e600b2be1b3350b9276db91ce8a8196686d8592189b33e.png)

## 6.3.32 SD/SDIO MMC card host interface (SDMMC) characteristics

Unless otherwise specified, the parameters given in Table 113 for the SDIO/MMC interface are derived from tests performed under the ambient temperature, fPCLK2 frequency and VDD supply voltage conditions summarized in Table 16, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.20: I/O port characteristics for more details on the input/output characteristics.

![Image](DS_stm32f722ic_artifacts/image_000273_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

Figure 77. SDIO high-speed mode

![Image](DS_stm32f722ic_artifacts/image_000274_04807c6c1e8e645794937a7d11c2367a18fd2f85a85f4100211258bc0d7af19b.png)

Figure 78. SD default mode

![Image](DS_stm32f722ic_artifacts/image_000275_5d3b8604ae00de0ef041bf0c27d7ef70e9c305e52f10b4b1f18decd80c782dfd.png)

Table 113. Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V (1)

| Symbol                                                  | Parameter                                               | Conditions                                              | Min                                                     | Typ                                                     | Max                                                     | Unit                                                    |
|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| fPP                                                     | Clock frequency in data transfer mode                   | -                                                       | 0                                                       | -                                                       | 50                                                      | MHz                                                     |
| -                                                       | SDMMC_CK/fPCLK2 frequency ratio                         | -                                                       | -                                                       | -                                                       | 8/3                                                     | -                                                       |
| tW(CKL)                                                 | Clock low time                                          | fpp =50 MHz                                             | 9                                                       | 10                                                      | -                                                       | ns                                                      |
| tW(CKH)                                                 | Clock high time                                         | fpp =50 MHz                                             | 9                                                       | 10                                                      | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  |
| tISU                                                    | Input setup time HS                                     | fpp =50 MHz                                             | 2                                                       | -                                                       | -                                                       | ns                                                      |
| tIH                                                     | Input hold time HS                                      | fpp =50 MHz                                             | 2                                                       | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode |
| tOV                                                     | Output valid time HS                                    | fpp =50 MHz                                             | -                                                       | 11                                                      | 12                                                      | ns                                                      |
| tOH                                                     | Output hold time HS                                     | fpp =50 MHz                                             | 9                                                       | -                                                       | -                                                       | ns                                                      |

![Image](DS_stm32f722ic_artifacts/image_000276_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

200

Table 113. Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V (1) (continued)

| Symbol                                               | Parameter                                            | Conditions                                           | Min                                                  | Typ                                                  | Max                                                  | Unit                                                 |
|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|
| CMD, D inputs (referenced to CK) in SD default mode  | CMD, D inputs (referenced to CK) in SD default mode  | CMD, D inputs (referenced to CK) in SD default mode  | CMD, D inputs (referenced to CK) in SD default mode  | CMD, D inputs (referenced to CK) in SD default mode  | CMD, D inputs (referenced to CK) in SD default mode  | CMD, D inputs (referenced to CK) in SD default mode  |
| tISUD                                                | Input setup time SD                                  | fpp =25 MHz                                          | 2                                                    | -                                                    | -                                                    | ns                                                   |
| tIHD                                                 | Input hold time SD                                   | fpp =25 MHz                                          | 2                                                    | -                                                    | -                                                    | ns                                                   |
| CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode |
| tOVD                                                 | Output valid default time SD                         | fpp =25 MHz                                          | -                                                    | 2                                                    | 2.5                                                  | ns                                                   |
| tOHD                                                 | Output hold default time SD                          | fpp =25 MHz                                          | 0.5                                                  | -                                                    | -                                                    | ns                                                   |

1. Guaranteed by characterization results,.

Table 114. Dynamic characteristics: eMMC characteristics, VDD=1.71V to 1.9V (1)(2)

| Symbol                                         | Parameter                                      | Conditions                                     | Min                                            | Typ                                            | Max                                            | Unit                                           |
|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|
| fPP                                            | Clock frequency in data transfer mode          | -                                              | 0                                              | -                                              | 50                                             | MHz                                            |
| -                                              | SDMMC_CK/fPCLK2 frequency ratio                | -                                              | -                                              | -                                              | 8/3                                            | -                                              |
| tW(CKL)                                        | Clock low time                                 | fpp =50 MHz                                    | 9.5                                            | 10.5                                           | -                                              | ns                                             |
| tW(CKH)                                        | Clock high time                                | fpp =50 MHz                                    | 8.5                                            | 9.5                                            | -                                              | ns                                             |
| CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  |
| tISU                                           | Input setup time HS                            | fpp =50 MHz                                    | 1                                              | -                                              | -                                              | ns                                             |
| tIH                                            | Input hold time HS                             | fpp =50 MHz                                    | 3.5                                            | -                                              | -                                              | ns                                             |
| CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode |
| tOV                                            | Output valid time HS                           | fpp =50 MHz                                    | -                                              | 12                                             | 14                                             | ns                                             |
| tOH                                            | Output hold time HS                            | fpp =50 MHz                                    | 10.5                                           | -                                              | -                                              | ns                                             |

1. Guaranteed by characterization results.

2. Cload = 20 pF.

![Image](DS_stm32f722ic_artifacts/image_000277_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 7 Package information

In order to meet environmental requirements, ST offers these devices in different grades of ECOPACK packages, depending on their level of environmental compliance. ECOPACK specifications, grade definitions and product status are available at: www.st.com. ECOPACK is an ST trademark.

## 7.1 Device marking

Refer to technical note "Reference device marking schematics for STM32 microcontrollers and microprocessors" (TN1433) available on www.st.com, for the location of pin 1 / ball A1 as well as the location and orientation of the marking areas versus pin 1 / ball A1.

Parts marked as "ES", "E" or accompanied by an engineering sample notification letter, are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

A WLCSP simplified marking example (if any) is provided in the corresponding package information subsection.

![Image](DS_stm32f722ic_artifacts/image_000278_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

225

## 7.2 LQFP64 package information (5W)

This LQFP is a 64-pin, 10 x 10 mm low-profile quad flat package.

Figure 79. LQFP64 - Outline (15)

![Image](DS_stm32f722ic_artifacts/image_000279_8a72e1247261024b1415f9dd89b523799c6244e252ea6082868b09930686fa9d.png)

![Image](DS_stm32f722ic_artifacts/image_000280_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000281_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

Table 115. LQFP64 - Mechanical data

| Symbol    | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14) - Min   | inches (14) - Typ   | inches (14) - Max   |
|-----------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| A         | -                   | -                   | 1.60                | -                   | -                   | 0.0630              |
| A1 (12)   | 0.05                | -                   | 0.15                | 0.0020              | -                   | 0.0059              |
| A2        | 1.35                | 1.40                | 1.45                | 0.0531              | 0.0551              | 0.0570              |
| b (9)(11) | 0.17                | 0.22                | 0.27                | 0.0067              | 0.0087              | 0.0106              |
| b1 (11)   | 0.17                | 0.20                | 0.23                | 0.0067              | 0.0079              | 0.0091              |
| c (11)    | 0.09                | -                   | 0.20                | 0.0035              | -                   | 0.0079              |
| c1 (11)   | 0.09                | -                   | 0.16                | 0.0035              | -                   | 0.0063              |
| D (4)     | 12.00 BSC           | 12.00 BSC           | 12.00 BSC           | 0.4724 BSC          | 0.4724 BSC          | 0.4724 BSC          |
| D1 (2)(5) | 10.00 BSC           | 10.00 BSC           | 10.00 BSC           | 0.3937 BSC          | 0.3937 BSC          | 0.3937 BSC          |
| E (4)     | 12.00 BSC           | 12.00 BSC           | 12.00 BSC           | 0.4724 BSC          | 0.4724 BSC          | 0.4724 BSC          |
| E1 (2)(5) | 10.00 BSC           | 10.00 BSC           | 10.00 BSC           | 0.3937 BSC          | 0.3937 BSC          | 0.3937 BSC          |
| e         | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.1970 BSC          | 0.1970 BSC          | 0.1970 BSC          |
| L         | 0.45                | 0.60                | 0.75                | 0.0177              | 0.0236              | 0.0295              |
| L1        | REF                 | REF                 | REF                 | 0.0394 REF          | 0.0394 REF          | 0.0394 REF          |
| N (13)    | 64                  | 64                  | 64                  | 64                  | 64                  | 64                  |
| θ         | 0°                  | 3.5°                | 7°                  | 0°                  | 3.5°                | 7°                  |
| θ1        | 0°                  | -                   | -                   | 0°                  | -                   | -                   |
| θ2        | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| θ3        | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| R1        | 0.08                | -                   | -                   | 0.0031              | -                   | -                   |
| R2        | 0.08                | -                   | 0.20                | 0.0031              | -                   | 0.0079              |
| S         | 0.20                | -                   | -                   | 0.0079              | -                   | -                   |
| aaa (1)   | 0.20                | 0.20                | 0.20                | 0.0079              | 0.0079              | 0.0079              |
| bbb (1)   | 0.20                | 0.20                | 0.20                | 0.0079              | 0.0079              | 0.0079              |
| ccc (1)   | 0.08                | 0.08                | 0.08                | 0.0031              | 0.0031              | 0.0031              |
| ddd (1)   | 0.08                | 0.08                | 0.08                | 0.0031              | 0.0031              | 0.0031              |

225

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
10. Exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. "N" is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to 4 decimal digits.
15. Drawing is not to scale.

![Image](DS_stm32f722ic_artifacts/image_000282_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 7.3 VFQFPN68 package information (B029)

This VFQFPN is a 68 pins, 8 x 8 mm, 0.4 mm pitch, very thin fine pitch quad flat package.

Figure 80. VFQFPN68 - Outline

![Image](DS_stm32f722ic_artifacts/image_000283_66963663c33b2065f7d5ffa9e6b998016f729f295891a5e9ed956da5ca5c32ff.png)

1. VFQFPN stands for Thermally Enhanced Very thin Fine pitch Quad Flat Packages No lead. Sawed version. Very thin profile: 0.80 &lt; A ≤ 1.00mm.
2. The pin #1 identifier must be existed on the top surface of the package by using indentation mark or other feature of package body. Exact shape and size of this feature is optional.

![Image](DS_stm32f722ic_artifacts/image_000284_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

225

Table 116. VFQFPN68 - Mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | 0.80                | 0.90                | 1.00                | 0.0315             | 0.0354             | 0.0394             |
| A1       | 0                   | -                   | 0.05                | 0                  | -                  | 0.0020             |
| b        | 0.15                | 0.20                | 0.25                | 0.0059             | 0.0079             | 0.0098             |
| D        | 8.00 BSC            | 8.00 BSC            | 8.00 BSC            | 0.3150 BSC         | 0.3150 BSC         | 0.3150 BSC         |
| D2       | 6.30                | 6.40                | 6.50                | 0.2480             | 0.2520             | 0.2559             |
| E        | 8.00 BSC            | 8.00 BSC            | 8.00 BSC            | 0.3150 BSC         | 0.3150 BSC         | 0.3150 BSC         |
| E2       | 6.30                | 6.40                | 6.50                | 0.2480             | 0.2520             | 0.2559             |
| e        | 0.40 BSC            | 0.40 BSC            | 0.40 BSC            | 0.0157 BSC         | 0.0157 BSC         | 0.0157 BSC         |
| L        | 0.45                | -                   | 0.65                | 0.0177             | -                  | 0.0256             |
| R        | 0.07                | -                   | -                   | 0.0028             | -                  | -                  |
| aaa      | 0.10                | 0.10                | 0.10                | 0.0039             | 0.0039             | 0.0039             |
| bbb      | 0.07                | 0.07                | 0.07                | 0.0028             | 0.0028             | 0.0028             |
| ccc      | 0.10                | 0.10                | 0.10                | 0.0039             | 0.0039             | 0.0039             |
| ddd      | 0.05                | 0.05                | 0.05                | 0.0020             | 0.0020             | 0.0020             |
| eee      | 0.08                | 0.08                | 0.08                | 0.0031             | 0.0031             | 0.0031             |
| fff      | 0.10                | 0.10                | 0.10                | 0.0039             | 0.0039             | 0.0039             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
1. Dimensions are expressed in millimeters.

Figure 81. VFQFPN68 - Footprint example

![Image](DS_stm32f722ic_artifacts/image_000285_70b5483e965f385286599acf2971eb42cd44987f097a3a7cdb5f035f716c2f89.png)

![Image](DS_stm32f722ic_artifacts/image_000286_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

## 7.4 LQFP100-EP package information (OS\_A)

This LQFP is a 100-pin, 14 x 14 mm, low-profile quad flat package with an exposed pad (EP) measuring 5.5 x 5.5 mm.

Figure 82. LQFP100-EP - Outline

![Image](DS_stm32f722ic_artifacts/image_000287_33fcefdcfb03ed3d6b3b3c2cdf2967a8c9513194d23a8961e257c1b06f05a058.png)

1. The drawing is not to scale.

![Image](DS_stm32f722ic_artifacts/image_000288_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

225

Table 117. LQFP100-EP - Mechanical data

| Symbol (1)    | Millimeters - Min   | Millimeters - Typ   | Millimeters - Max   | Inches (2) - Min   | Inches (2) - Typ   | Inches (2) - Max   |
|---------------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| θ             | 0°                  | 3.5°                | 7°                  | 0°                 | 3.5°               | 7°                 |
| θ1            | 0°                  | -                   | -                   | 0°                 | -                  | -                  |
| θ2            | 10°                 | 12°                 | 14°                 | 10°                | 12°                | 14°                |
| θ3            | 10°                 | 12°                 | 14°                 | 10°                | 12°                | 14°                |
| A (3)         | -                   | -                   | 1.60                | -                  | -                  | 0.0630             |
| A1 (4)        | 0.05                | -                   | 0.15                | 0.0020             | -                  | 0.0059             |
| A2            | 1.35                | 1.40                | 1.45                | 0.0531             | 0.0551             | 0.0571             |
| b (5)(6)      | 0.17                | 0.22                | 0.27                | 0.0067             | 0.0087             | 0.0106             |
| b1 (6)        | 0.17                | 0.20                | 0.23                | 0.0067             | 0.0079             | 0.0091             |
| c (6)         | 0.09                | -                   | 0.20                | 0.0035             | -                  | 0.0079             |
| c1 (6)        | 0.09                | -                   | 0.16                | 0.0035             | -                  | 0.0063             |
| D (7)(8)      | 16.00 BSC           | 16.00 BSC           | 16.00 BSC           | 0.6299 BSC         | 0.6299 BSC         | 0.6299 BSC         |
| D1 (8)(9)(10) | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC         | 0.5512 BSC         | 0.5512 BSC         |
| D2 (11)       | -                   | -                   | 5.55                | -                  | -                  | 0.2185             |
| D3 (12)       | 4.65                | -                   | -                   | 0.1831             | -                  | -                  |
| e (8)         | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.0197 BSC         | 0.0197 BSC         | 0.0197 BSC         |
| E (7)(8)      | 16.00 BSC           | 16.00 BSC           | 16.00 BSC           | 0.6299 BSC         | 0.6299 BSC         | 0.6299 BSC         |
| E1 (8)(9)(10) | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC         | 0.5512 BSC         | 0.5512 BSC         |
| E2 (11)       | -                   | -                   | 5.55                | -                  | -                  | 0.2185             |
| E3 (12)       | 4.65                | -                   | -                   | 0.1831             | -                  | -                  |
| L             | 0.45                | 0.60                | 0.75                | 0.0177             | 0.0236             | 0.0295             |
| L1            | 1.00 REF            | 1.00 REF            | 1.00 REF            | 0.0394 REF         | 0.0394 REF         | 0.0394 REF         |
| N (13)        | 100                 | 100                 | 100                 | 100                | 100                | 100                |
| R1            | 0.08                | -                   | -                   | 0.0031             | -                  | -                  |
| R2            | 0.08                | -                   | 0.20                | 0.0031             | -                  | 0.0079             |
| S             | 0.20                | -                   | -                   | 0.0079             | -                  | -                  |
| aaa (14)      | 0.20                | 0.20                | 0.20                | 0.0079             | 0.0079             | 0.0079             |
| bbb (14)      | 0.20                | 0.20                | 0.20                | 0.0079             | 0.0079             | 0.0079             |
| ccc (14)      | 0.08                | 0.08                | 0.08                | 0.0031             | 0.0031             | 0.0031             |
| ddd (14)      | 0.08                | 0.08                | 0.08                | 0.0031             | 0.0031             | 0.0031             |

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.

2. Values in inches are converted from millimeters and rounded to four decimal digits, except for the θ values, which are provided in degrees.

3. The profile height, A, is the distance from the seating plane to the highest point on the package. It is measured perpendicular to the seating plane.

![Image](DS_stm32f722ic_artifacts/image_000289_da03fd7eb9ea9fad9831cc32c212404a9f6b858f6f801f80cd4f28cc0d74ff5e.png)

![Image](DS_stm32f722ic_artifacts/image_000290_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

4. A1 is defined as the distance from the seating plane to the lowest point on the package body.
5. Dimension b does not include dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum b dimension by more than 0.08 mm. Dambar cannot be located on the lower radius or the foot. Minimum space between protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.
6. These dimensions apply to the flat section of the lead between 0.10 mm and 0.25 mm from the lead tip.
7. To be determined at seating datum plane C.
8. BSC stands for basic dimensions. It corresponds to the nominal value and has no tolerance.
9. Top package body size may be smaller than the bottom package size by as much as 0.15 mm.
10. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is 0.25 mm per side. D1 and E1 are maximum plastic body size dimensions including mold mismatch.
11. Dimensions D2 and E2 show the maximum exposed metal area on the package surface where the exposed pad is located. It includes all metal protrusions from exposed pad itself.
12. Dimensions D3 and E3 show the minimum solderable area, defined as the portion of exposed pad which is guaranteed to be free from resin flashes/bleeds, bordered by internal edge of inner groove.
13. N represents the total number of pins on the QFP.
14. Tolerance of form and position.

## LQFP100-EP - Footprint example

![Image](DS_stm32f722ic_artifacts/image_000291_409802e3b9364c50d514a5efca51998ec2aa0dec2afc66cb77b631a013e41775.png)

225

## 7.5 LQFP144 package information (1A)

This LQFP is a 144-pin, 20 x 20 mm low-profile quad flat package.

Note: See list of notes in the notes section.

Figure 83. LQFP144 - Outline (15)

![Image](DS_stm32f722ic_artifacts/image_000292_55271875a3dfd12eb10471725242f48192f61d4b7a92658145e8fb99d25fa3b8.png)

![Image](DS_stm32f722ic_artifacts/image_000293_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

![Image](DS_stm32f722ic_artifacts/image_000294_603b23453c87c703f985f8cda0783416f532d6347d46bb7a6b3841dc9ff82f00.png)

Table 118. LQFP144 - Mechanical data

| Symbol    | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14) - Min   | inches (14) - Typ   | inches (14) - Max   |
|-----------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| A         | -                   | -                   | 1.60                | -                   | -                   | 0.0630              |
| A1 (12)   | 0.05                | -                   | 0.15                | 0.0020              | -                   | 0.0059              |
| A2        | 1.35                | 1.40                | 1.45                | 0.0531              | 0.0551              | 0.0571              |
| b (9)(11) | 0.17                | 0.22                | 0.27                | 0.0067              | 0.0087              | 0.0106              |
| b1 (11)   | 0.17                | 0.20                | 0.23                | 0.0067              | 0.0079              | 0.0090              |
| c (11)    | 0.09                | -                   | 0.20                | 0.0035              | -                   | 0.0079              |
| c1 (11)   | 0.09                | -                   | 0.16                | 0.0035              | -                   | 0.0063              |
| D (4)     | 22.00 BSC           | 22.00 BSC           | 22.00 BSC           | 0.8661 BSC          | 0.8661 BSC          | 0.8661 BSC          |
| D1 (2)(5) | 20.00 BSC           | 20.00 BSC           | 20.00 BSC           | 0.7874 BSC          | 0.7874 BSC          | 0.7874 BSC          |
| E (4)     | 22.00 BSC           | 22.00 BSC           | 22.00 BSC           | 0.8661 BSC          | 0.8661 BSC          | 0.8661 BSC          |
| E1 (2)(5) | 20.00 BSC           | 20.00 BSC           | 20.00 BSC           | 0.7874 BSC          | 0.7874 BSC          | 0.7874 BSC          |
| e         | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.0197 BSC          | 0.0197 BSC          | 0.0197 BSC          |
| L         | 0.45                | 0.60                | 0.75                | 0.0177              | 0.0236              | 0.0295              |
| L1        | 1.00 REF            | 1.00 REF            | 1.00 REF            | 0.0394 REF          | 0.0394 REF          | 0.0394 REF          |
| N (13)    | 144                 | 144                 | 144                 | 144                 | 144                 | 144                 |
| θ         | 0°                  | 3.5°                | 7°                  | 0°                  | 3.5°                | 7°                  |
| θ1        | 0°                  | -                   | -                   | 0°                  | -                   | -                   |
| θ2        | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| θ3        | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| R1        | 0.08                | -                   | -                   | 0.0031              | -                   | -                   |
| R2        | 0.08                | -                   | 0.20                | 0.0031              | -                   | 0.0079              |
| S         | 0.20                | -                   | -                   | 0.0079              | -                   | -                   |
| aaa       | 0.20                | 0.20                | 0.20                | 0.0079              | 0.0079              | 0.0079              |
| bbb       | 0.20                | 0.20                | 0.20                | 0.0079              | 0.0079              | 0.0079              |
| ccc       | 0.08                | 0.08                | 0.08                | 0.0031              | 0.0031              | 0.0031              |
| ddd       | 0.08                | 0.08                | 0.08                | 0.0031              | 0.0031              | 0.0031              |

225

## Notes:

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.
2. The top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at the seating datum plane C.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is 0.25 mm per side. D1 and E1 are maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
7. All dimensions are in millimeters.
8. No intrusion is allowed inwards the leads.
9. Dimension b does not include a dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum b dimension by more than 0.08 mm. The dambar cannot be located on the lower radius or the foot. The minimum space between the protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.
10. The exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead that is between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. N is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to four decimal digits.
15. Drawing is not to scale.

![Image](DS_stm32f722ic_artifacts/image_000295_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000296_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Figure 84. LQFP144 - Footprint example

![Image](DS_stm32f722ic_artifacts/image_000297_83bb2f9dd15aae1f13abe85020e72aa8934f36c47903c240a75aca71fa7e8273.png)

1. Dimensions are expressed in millimeters.

225

## 7.6 LQFP176 package information (1T)

This LQFP is a 176-pin, 24 x 24 mm, 0.5 mm pitch, low profile quad flat package.

Note: See list of notes in the notes section.

Figure 85. LQFP176 - Outline (15)

![Image](DS_stm32f722ic_artifacts/image_000298_19d907673ff08fb50f49a6fcb4b4d6cffe7d10190d45fef70b3af4612a5f216e.png)

![Image](DS_stm32f722ic_artifacts/image_000299_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000300_137955b11c3578b7cb2f789e3aa476df7aba78eabb31213431094a6e4690b941.png)

Table 119. LQFP176 - Mechanical data

| Symbol     | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14) - Min   | inches (14) - Typ   | inches (14) - Max   |
|------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| A          | -                   | -                   | 1.600               | -                   | -                   | 0.0630              |
| A1 (12)    | 0.050               | -                   | 0.150               | 0.0020              | -                   | 0.0059              |
| A2         | 1.350               | 1.400               | 1.450               | 0.0531              | 0.0551              | 0.0571              |
| b (9)(11)  | 0.170               | 0.220               | 0.270               | 0.0067              | 0.0087              | 0.0106              |
| b1 (11)    | 0.170               | 0.200               | 0.230               | 0.0067              | 0.0079              | 0.0091              |
| c (11)     | 0.090               | -                   | 0.200               | 0.0035              | -                   | 0.0079              |
| c1 (11)    | 0.090               | -                   | 0.160               | 0.0035              | -                   | 0.063               |
| D (4)      | 26.000              | 26.000              | 26.000              | 1.0236              | 1.0236              | 1.0236              |
| D1 (2)(5)  | 24.000              | 24.000              | 24.000              | 0.9449              | 0.9449              | 0.9449              |
| E (4)      | 26.000              | 26.000              | 26.000              | 0.0197              | 0.0197              | 0.0197              |
| E1 (2)(5)  | 24.000              | 24.000              | 24.000              | 0.9449              | 0.9449              | 0.9449              |
| e          | 0.500               | 0.500               | 0.500               | 0.1970              | 0.1970              | 0.1970              |
| L          | 0.450               | 0.600               | 0.750               | 0.0177              | 0.0236              | 0.0295              |
| L1 (1)(11) | 0.0394 REF          | 0.0394 REF          | 0.0394 REF          | 0.0394 REF          | 0.0394 REF          | 0.0394 REF          |
| N (13)     | 176                 | 176                 | 176                 | 176                 | 176                 | 176                 |
| θ          | 0°                  | 3.5°                | 7°                  | 0°                  | 3.5°                | 7°                  |
| θ1         | 0°                  | -                   | -                   | 0°                  | -                   | -                   |
| θ2         | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| θ3         | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| R1         | 0.080               | -                   | -                   | 0.0031              | -                   | -                   |
| R2         | 0.080               | -                   | 0.200               | 0.0031              | -                   | 0.0079              |
| S          | 0.200               | -                   | -                   | 0.0079              | -                   | -                   |
| aaa (1)    | 0.200               | 0.200               | 0.200               | 0.0079              | 0.0079              | 0.0079              |
| bbb (1)    | 0.200               | 0.200               | 0.200               | 0.0079              | 0.0079              | 0.0079              |
| ccc (1)    | 0.080               | 0.080               | 0.080               | 0.0031              | 0.0031              | 0.0031              |
| ddd (1)    | 0.080               | 0.080               | 0.080               | 0.0031              | 0.0031              | 0.0031              |

225

## Notes:

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-1994.
2. The top package body size may be smaller than the bottom package size by as much as 0.15 mm.
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at the seating datum plane C.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash or protrusions is 0.25 mm per side. D1 and E1 are maximum plastic body size dimensions including mold mismatch.
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
7. All dimensions are in millimeters.
8. No intrusion is allowed inwards the leads.
9. Dimension b does not include a dambar protrusion. Allowable dambar protrusion shall not cause the lead width to exceed the maximum b dimension by more than 0.08 mm. The dambar cannot be located on the lower radius or the foot. The minimum space between the protrusion and an adjacent lead is 0.07 mm for 0.4 mm and 0.5 mm pitch packages.
10. The exact shape of each corner is optional.
11. These dimensions apply to the flat section of the lead that is between 0.10 mm and 0.25 mm from the lead tip.
12. A1 is defined as the distance from the seating plane to the lowest point on the package body.
13. N is the number of terminal positions for the specified body size.
14. Values in inches are converted from mm and rounded to four decimal digits.
15. Drawing is not to scale.

![Image](DS_stm32f722ic_artifacts/image_000301_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000302_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

Figure 86. LQFP176 - Footprint example

![Image](DS_stm32f722ic_artifacts/image_000303_4f4f4ea2444592f4c420c5509b283139382b8c7d56668e869c4beea2143dac0f.png)

1. Dimensions are expressed in millimeters.

225

## 7.7 UFBGA144 package information (A0AS)

Figure 87. UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package outline

![Image](DS_stm32f722ic_artifacts/image_000304_8f5093dcbe87555dc5af6e7954127c6816d8c1928ef7adc159d5220768a5bcac.png)

1. Drawing is not to scale.

Table 120. UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data

| Symbol   | millimeters - Min.   |   millimeters - Typ. | millimeters - Max.   | inches (1) - Min.   |   inches (1) - Typ. | inches (1) - Max.   |
|----------|----------------------|----------------------|----------------------|---------------------|---------------------|---------------------|
| A        | 0.460                |                0.530 | 0.600                | 0.0181              |              0.0209 | 0.0236              |
| A1       | 0.050                |                0.080 | 0.110                | 0.0020              |              0.0031 | 0.0043              |
| A2       | 0.400                |                0.450 | 0.500                | 0.0157              |              0.0177 | 0.0197              |
| A3       | -                    |                0.130 | -                    | -                   |              0.0051 | -                   |
| A4       | 0.270                |                0.320 | 0.370                | 0.0106              |              0.0126 | 0.0146              |
| b        | 0.230                |                0.280 | 0.320                | 0.0091              |              0.0110 | 0.0126              |
| D        | 6.950                |                7.000 | 7.050                | 0.2736              |              0.2756 | 0.2776              |
| D1       | 5.450                |                5.500 | 5.550                | 0.2146              |              0.2165 | 0.2185              |
| E        | 6.950                |                7.000 | 7.050                | 0.2736              |              0.2756 | 0.2776              |
| E1       | 5.450                |                5.500 | 5.550                | 0.2146              |              0.2165 | 0.2185              |
| e        | -                    |                0.500 | -                    | -                   |              0.0197 | -                   |
| F        | 0.700                |                0.750 | 0.800                | 0.0276              |              0.0295 | 0.0315              |

![Image](DS_stm32f722ic_artifacts/image_000305_71ecf97177c64083519d11cff58d71ad3b31a75b433b41c2f347af0d9c308c1a.png)

![Image](DS_stm32f722ic_artifacts/image_000306_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Table 120. UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data (continued)

| Symbol   | millimeters - Min.   | millimeters - Typ.   |   millimeters - Max. | inches (1) - Min.   | inches (1) - Typ.   |   inches (1) - Max. |
|----------|----------------------|----------------------|----------------------|---------------------|---------------------|---------------------|
| ddd      | -                    | -                    |                0.100 | -                   | -                   |              0.0039 |
| eee      | -                    | -                    |                0.150 | -                   | -                   |              0.0059 |
| fff      | -                    | -                    |                0.050 | -                   | -                   |              0.0020 |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 88. UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package recommended footprint

![Image](DS_stm32f722ic_artifacts/image_000307_f1303657de140b689728305bdb1794028339ae9188c8b8097574d3a32faf87ef.png)

Table 121. UFBGA144 recommended PCB design rules (0.50 mm pitch BGA)

| Dimension         | Recommended values                                               |
|-------------------|------------------------------------------------------------------|
| Pitch             | 0.50 mm                                                          |
| Dpad              | 0.280 mm                                                         |
| Dsm               | 0.370 mm typ. (depends on the soldermask registration tolerance) |
| Stencil opening   | 0.280 mm                                                         |
| Stencil thickness | Between 0.100 mm and 0.125 mm                                    |
| Pad trace width   | 0.120 mm                                                         |

225

## 7.8 UFBGA(176+25) package information (A0E7)

This UFBGA is a 176+25-ball, 10 x 10 mm, 0.65 mm pitch, ultra fine pitch ball grid array package.

Figure 89. UFBGA(176+25) - Outline

![Image](DS_stm32f722ic_artifacts/image_000308_e9f806357c032c3fa74a88e87ee64e1478eb588e8370c06fafb1384ec6deaa62.png)

1. Drawing is not to scale.

Table 122. UFBGA(176+25) - Mechanical data

| Symbol   | millimeters - Min.   | millimeters - Typ.   | millimeters - Max.   | inches (1) - Min.   | inches (1) - Typ.   | inches (1) - Max.   |
|----------|----------------------|----------------------|----------------------|---------------------|---------------------|---------------------|
| A        | -                    | -                    | 0.600                | -                   | -                   | 0.0236              |
| A1       | 0.050                | 0.080                | 0.110                | 0.0020              | 0.0031              | 0.0043              |
| A2       | -                    | 0.450                | -                    | -                   | 0.0177              | -                   |
| A3       | -                    | 0.130                | -                    | -                   | 0.0051              | -                   |
| A4       | -                    | 0.320                | -                    | -                   | 0.0126              | -                   |
| b        | 0.240                | 0.290                | 0.340                | 0.0094              | 0.0114              | 0.0134              |
| D        | 9.850                | 10.000               | 10.150               | 0.3878              | 0.3937              | 0.3996              |
| D1       | -                    | 9.100                | -                    | -                   | 0.3583              | -                   |
| E        | 9.850                | 10.000               | 10.150               | 0.3878              | 0.3937              | 0.3996              |
| E1       | -                    | 9.100                | -                    | -                   | 0.3583              | -                   |
| e        | -                    | 0.650                | -                    | -                   | 0.0256              | -                   |
| F        | -                    | 0.450                | -                    | -                   | 0.0177              | -                   |
| ddd      | -                    | -                    | 0.080                | -                   | -                   | 0.0031              |

![Image](DS_stm32f722ic_artifacts/image_000309_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000310_8d21e20e70fffa49813fbc9015637616e5c3eb8411dd211551df2dd44fe62f71.png)

Table 122. UFBGA(176+25) - Mechanical data (continued)

| Symbol   | millimeters - Min.   | millimeters - Typ.   |   millimeters - Max. | inches (1) - Min.   | inches (1) - Typ.   |   inches (1) - Max. |
|----------|----------------------|----------------------|----------------------|---------------------|---------------------|---------------------|
| eee      | -                    | -                    |                0.150 | -                   | -                   |              0.0059 |
| fff      | -                    | -                    |                0.050 | -                   | -                   |              0.0020 |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 90. UFBGA(176+25) - Footprint example

![Image](DS_stm32f722ic_artifacts/image_000311_2f38f654b1e24251c14d8f7406192738ea11f39f0cef47a6ddf938555443a776.png)

Table 123. UFBGA(176+25) - Example of PCB design rules (0.65 mm pitch BGA)

| Dimension         | Values                                                           |
|-------------------|------------------------------------------------------------------|
| Pitch             | 0.65 mm                                                          |
| Dpad              | 0.300 mm                                                         |
| Dsm               | 0.400 mm typ. (depends on the soldermask registration tolerance) |
| Stencil opening   | 0.300 mm                                                         |
| Stencil thickness | Between 0.100 mm and 0.125 mm                                    |
| Pad trace width   | 0.100 mm                                                         |

225

## 7.9 WLCSP100 package information (A084)

This WLCSP is a 100-ball, 4.341x4.775 mm, 0.4 mm pitch, wafer level chip scale package.

Figure 91. WLCSP100 - Outline

![Image](DS_stm32f722ic_artifacts/image_000312_b8fc5b9aac57cdfffa3613d644488585544c2ad7f325cbbfc650ab906aa1fb11.png)

1. Dimension is measured at the maximum bump diameter parallel to primary datum Z.
2. Primary datum Z and seating plane are defined by the spherical crowns of the bump.
3. Bump position designation per JESD 95-1, SPP-010.

![Image](DS_stm32f722ic_artifacts/image_000313_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

![Image](DS_stm32f722ic_artifacts/image_000314_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

Table 124. WLCSP100 - Mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | 0.525               | 0.555               | 0.585               | 0.0207             | 0.0219             | 0.0230             |
| A1       | -                   | 0.175               | -                   | -                  | 0.0069             | -                  |
| A2 (2)   | -                   | 0.380               | -                   | -                  | 0.0150             | -                  |
| A3       | -                   | 0.025 (3)           | -                   | -                  | 0.0010             | -                  |
| b        | 0.220               | 0.250               | 0.280               | 0.0087             | 0.0098             | 0.0110             |
| D        | 4.306               | 4.341               | 4.376               | 0.1695             | 0.1709             | 0.1723             |
| E        | 4.740               | 4.775               | 4.810               | 0.1866             | 0.1880             | 0.1894             |
| e        | -                   | 0.400               | -                   | -                  | 0.0157             | -                  |
| e1       | -                   | 3.600               | -                   | -                  | 0.1417             | -                  |
| e2       | -                   | 3.600               | -                   | -                  | 0.1417             | -                  |
| F (4)    | -                   | 0.3705              | -                   | -                  | 0.0146             | -                  |
| G (4)    | -                   | 0.5875              | -                   | -                  | 0.0231             | -                  |
| N        | 100                 | 100                 | 100                 | 100                | 100                | 100                |
| aaa      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| bbb      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| ccc      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| ddd      | -                   | -                   | 0.050               | -                  | -                  | 0.0020             |
| eee      | -                   | -                   | 0.050               | -                  | -                  | 0.0020             |

1. Values in inches are converted from mm and rounded to the 4rd decimal place.
2. Back side coating.
3. Nominal dimension rounded to the 3rd decimal place results from process capability.
4. Calculated dimensions are rounded to 3rd decimal place.

Figure 92. WLCSP100 - Recommended footprint

![Image](DS_stm32f722ic_artifacts/image_000315_7675e51db199b04846f482be611622d78da0f65b6e054fad2a61fc02ce565d49.png)

225

Table 125. WLCSP100 - Recommended PCB design rules

| Dimension         | Recommended values                                               |
|-------------------|------------------------------------------------------------------|
| Pitch             | 0.4 mm                                                           |
| Dpad              | 0.250 mm                                                         |
| Dsm               | 0.290 mm typ. (depends on the soldermask registration tolerance) |
| Stencil opening   | 0.325 mm                                                         |
| Stencil thickness | 0.100 mm                                                         |

## WLCSP100 device marking

The following figure gives an example of topside marking orientation versus ball A1 identifier location.

The printed markings may differ depending on the supply chain.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 93. WLCSP100 top view example

![Image](DS_stm32f722ic_artifacts/image_000316_51682c705e8c69f1912479f7da2f5aaa1637cf74c4ebbf7f8e6c109e9e815162.png)

1. Parts marked as ES or E or accompanied by an engineering sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

![Image](DS_stm32f722ic_artifacts/image_000317_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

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

Table 126. Package thermal characteristics

| Symbol   | Parameter                                                                |   Value | Unit   |
|----------|--------------------------------------------------------------------------|---------|--------|
| ΘJA      | Thermal resistance junction-ambient LQFP64 - 10 × 10 mm / 0.5 mm pitch   |    48.5 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient VFQFPN68 - 8 × 8 mm / 0.5 mm pitch   |    24.6 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP100 - 14× 14 mm / 0.5 mm pitch   |    47.1 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient WLCSP100 - 0.4 mm pitch              |   35.85 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP144 - 20 × 20 mm / 0.5 mm pitch  |    45.6 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP176 - 24 × 24 mm / 0.5 mm pitch  |    43.9 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient UFBGA144 - 7 × 7 mm / 0.5 mm pitch   |      42 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient UFBGA176 - 10× 10 mm / 0.65 mm pitch |    41.2 | °C/W   |

## Reference document

JESD51-2 Integrated Circuits Thermal Test Method Environment Conditions - Natural Convection (Still Air). Available from www.jedec.org.

![Image](DS_stm32f722ic_artifacts/image_000318_611de583842c6b9c09581c5db52bc6f60a3b098a78b352090b1839bd5550a11c.png)

225

## 8 Ordering information

Table 127. Ordering information scheme

![Image](DS_stm32f722ic_artifacts/image_000319_b5b0095955df09ba1ec1780f1970b751dd61b00aad48f2443406ed1511726f37.png)

xxx = programmed parts

TR = tape and reel

1. Range -40° to +105°C is not available for WLCSP packages.

For a list of available options (such as speed or package) or for further information on any aspect of this device, contact the nearest ST sales office.

![Image](DS_stm32f722ic_artifacts/image_000320_dfa392abedfad7f026e39a3644169d1947fc8b451ecbfe084cdbdd72a44d2af8.png)

## Appendix A Recommendations when using internal reset OFF

When the internal reset is OFF, the following integrated features are no longer supported:

- The integrated power-on reset (POR) / power-down reset (PDR) circuitry is disabled.
- The brownout reset (BOR) circuitry must be disabled.
- The embedded programmable voltage detector (PVD) is disabled.
- VBAT functionality is no more available and VBAT pin should be connected to VDD.
- The over-drive mode is not supported.

## A.1 Operating conditions

Table 128. Limitations depending on the operating power supply range

| Operating power supply range   | ADC operation                  | Maximum Flash memory access frequency with no wait states (fFlashmax)   | Maximum Flash memory access frequency with wait states (1)(2)   | I/O operation         | Possible Flash memory operations        |
|--------------------------------|--------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------|-----------------------|-----------------------------------------|
| VDD =1.7 to 2.1 V (3)          | Conversion time up to 1.2 Msps | 20 MHz                                                                  | 180 MHz with 8 wait states and over-drive OFF                   | - No I/O compensation | 8-bit erase and program operations only |

1. Applicable only when the code is executed from Flash memory. When the code is executed from RAM, no wait state is required.

2. Thanks to the ART accelerator on ITCM interface and L1-cache on AXI interface, the number of wait states given here does not impact the execution speed from the Flash memory since the ART accelerator or L1-cache is used to achieve a performance equivalent to 0-wait state program execution.

3. VDD/VDDA minimum value of 1.7 V, with the use of an external power supply supervisor (refer to Section 3.15.1: Internal reset ON).

![Image](DS_stm32f722ic_artifacts/image_000321_b1a3f3e8eabfe592d6934d87aaebc1eab3808b08c859295130c07ab41765ed98.png)

227

## 9 Important security notice

The STMicroelectronics group of companies (ST) places a high value on product security, which is why the ST product(s) identified in this documentation may be certified by various security certification bodies and/or may implement our own security measures as set forth herein. However, no level of security certification and/or built-in security measures can guarantee that ST products are resistant to all forms of attacks. As such, it is the responsibility of each of ST's customers to determine if the level of security provided in an ST product meets the customer needs both in relation to the ST product alone, as well as when combined with other components and/or software for the customer end product or application. In particular, take note that:

- ST products may have been certified by one or more security certification bodies, such as Platform Security Architecture (www.psacertified.org) and/or Security Evaluation standard for IoT Platforms (www.trustcb.com). For details concerning whether the ST product(s) referenced herein have received security certification along with the level and current status of such certification, either visit the relevant certification standards website or go to the relevant product page on www.st.com for the most up to date information. As the status and/or level of security certification for an ST product can change from time to time, customers should re-check security certification status/level as needed. If an ST product is not shown to be certified under a particular security standard, customers should not assume it is certified.
- Certification bodies have the right to evaluate, grant and revoke security certification in relation to ST products. These certification bodies are therefore independently responsible for granting or revoking security certification for an ST product, and ST does not take any responsibility for mistakes, evaluations, assessments, testing, or other activity carried out by the certification body with respect to any ST product.
- Industry-based cryptographic algorithms (such as AES, DES, or MD5) and other open standard technologies which may be used in conjunction with an ST product are based on standards which were not developed by ST. ST does not take responsibility for any flaws in such cryptographic algorithms or open technologies or for any methods which have been or may be developed to bypass, decrypt or crack such algorithms or technologies.
- While robust security testing may be done, no level of certification can absolutely guarantee protections against all attacks, including, for example, against advanced attacks which have not been tested for, against new or unidentified forms of attack, or against any form of attack when using an ST product outside of its specification or intended use, or in conjunction with other components or software which are used by customer to create their end product or application. ST is not responsible for resistance against such attacks. As such, regardless of the incorporated security features and/or any information or support that may be provided by ST, each customer is solely responsible for determining if the level of attacks tested for meets their needs, both in relation to the ST product alone and when incorporated into a customer end product or application.
- All security features of ST products (inclusive of any hardware, software, documentation, and the like), including but not limited to any enhanced security features added by ST, are provided on an "AS IS" BASIS. AS SUCH, TO THE EXTENT PERMITTED BY APPLICABLE LAW, ST DISCLAIMS ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE, unless the applicable written and signed contract terms specifically provide otherwise.

![Image](DS_stm32f722ic_artifacts/image_000322_25e5a334ae1810e300554003fdaa687375b17620972012e8e92580197adae986.png)

## 10 Revision history

Table 129. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 03-Feb-2017 |          1 | Initial release.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 30-Mar-2017 |          2 | Updated cover with the maximum SPI speed at 54 Mbit/s. Updated Figure 14: STM32F732xx LQFP64 pinout.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 01-Jun-2017 |          3 | Updated Figure 16: STM32F733xx WLCSP100 ballout (with OTG PHY HS). Updated note 1 below all the package device marking figures. Updated Section 1: Introduction. Updated Table 60: I/O current injection susceptibility note by 'injection is not possible'. Updated Table 67: ADC characteristics RADC min at 1.5 kΩ Updated Figure 45: Recommended NRST pin protection note about the 0.1uF capacitor. Updated Table 78: DAC characteristics RLOAD feature. Updated Figure 39: ACCHSI versus temperature.                                                                                                                                                                                                                               |
| 10-Apr-2018 |          4 | Added Section 1: Introduction. Removed memory mapping, transferred in the reference manual (RM0431). Updated Table 10: STM32F732xx and STM32F733xx pin and ball definition footnote 5 only for PC14, PC15, PH0, PH1. Updated Table 125: Package thermal characteristics thermal values for LQFP packages.                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 23-Mar-2020 |          5 | Updated Table 1: Device summary adding STM32F723VC. Added LQFP100 package for STM32F723xx devices: - Updated Table 2: STM32F722xx and STM32F723xx features and peripheral counts. - Updated Section 2.2: STM32F723xx versus STM32F722xx LQFP100/ LQFP144/ LQFP176 packages. - Added Figure 3: Compatible board design for LQFP100 package. - Added Figure 17: STM32F723xx LQFP100 pinout. - Updated Table 10: STM32F722xx and STM32F723xx pin and ball definition Added VDDPHYS - Updated Figure 6: STM32F722xx and STM32F723xx block diagram. - Updated Figure 29: STM32F723xx power supply scheme. - Updated Table 13: Voltage characteristics - Updated Table 16: General operating conditions Updated Section 7: Package information. |
| 04-Apr-2020 |          6 | Updated Table 53: Flash memory programming maximum programming voltage (Vprog) for 32-bit Flash program operation at 3.6V (instead of 3V).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 05-Nov-2020 |          7 | Updated - Section 2: Description - Section 2.1: Full compatibility throughout the family - Note 1 of Table 42: HSI oscillator characteristics                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 3-Feb-2022  |          8 | Updated Section 7.7: WLCSP100 package information                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

![Image](DS_stm32f722ic_artifacts/image_000323_afd4ecc81d959e68eb8ceaa953daa7a03f9aee9c0c84815bf562db1d16e8296c.png)

230

Table 129. Document revision history (continued)

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 27-Jul-2022 |          9 | Updated: - Table 81: SPI dynamic characteristics - Table 101: Synchronous multiplexed NOR/PSRAM read timings - Table 103: Synchronous non-multiplexed NOR/PSRAM read timings - Table 107: SDRAM read timings - Table 108: LPSDR SDRAM read timings - Table 111: Quad-SPI characteristics in SDR mode - Table 112: Quad-SPI characteristics in DDR mode - Table 113: Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V - Table 114: Dynamic characteristics: eMMC characteristics, VDD=1.71V to 1.9V - New Section 9: Important security notice |
| 02-Nov-2026 |         10 | Added the VQFPN68 package and updated the entire document to reflect this change. Updated: - Section 7: Package information - Figure 16: STM32F723xx VQFPN68 pinout - Table 10: STM32F722xx and STM32F723xx pin and ball definition                                                                                                                                                                                                                                                                                                                              |

![Image](DS_stm32f722ic_artifacts/image_000324_9f0700515f2ffe06466767d3060cd21c19e7071ef35f9a13d0a0201d50bb0119.png)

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

![Image](DS_stm32f722ic_artifacts/image_000325_cfa1abb40427deab75be6983dabd9bbcda9a33df17c321c29a3c321ce5e73b65.png)

231
---

## Source notes
- Source: `ST/DS_stm32f722ic.pdf`
- Main text: Docling standard pipeline (layout, tables); figures in `DS_stm32f722ic_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
November 2026 DS11853 Rev 10 1/231
~~~~

### Supplement page 17

~~~~text
MSv41001V2
STM32F427xx / STM32F437xx
STM32F429xx / STM32F439xx
STM32F415xx / STM32F417xx
STM32F405xx / STM32F407xx
STM32F72xxx18
~~~~

### Supplement page 18

~~~~text
MSv41007V3
PB11 not available anymore
STM32F4x1
29 30 31 3228
STM32F405/
STM32F415 line
29 30 31 3228
V         increased to 4.7 μf
ESR 1 ohm or below 1 ohm
PC5 not available anymore
V        increased to 4.7 μf
24 29 30 31 3225 26 27 28
ESR between 0.1 ohm and 0.2 ohm
21 22 2317 18 19 20
STM32F4x1 or STM32F405/F415 or both
~~~~

### Supplement page 19

~~~~text
MSv63473V1
MSv41098V1
~~~~

### Supplement page 20

~~~~text
MSv41099V1
~~~~

### Supplement page 21

~~~~text
MSv41012V4
EXT IT. WKUP168 AF
4 KB BKPRAM
smcard
GPDMA2
SCL, SDA, SMBAL as AFI2C3/SMBUS
NWAIT, INTN
IFIF
SUPERVISION
XTAL 32 kHz
MGT
AWU
PLL1+PLL2+PLL3
AHB1PCLK
VDD12 BBgen + POWER MNGT
AHB bus-matrix 8S7M
TIM92 channels as AF
smcard
DAC2
bxCAN1
SCL, SDA, SMBAL as AF
SCL, SDA, SMBAL as AF
smcard
smcard
1 channel as AFTIM13
GPDMA1
AHB2PCLK
XTAL OSC
RX, TX as AFUART7
RX, TX as AFUART8
RTC_TAMPx
ICTMTRACECK
NVICETM
AHB BUS-MATRIX 11S8M
VDDMMC33 = 3.0 to 3.6V
AHB2AXI
@VSW
DAC2
WDG32K
PWRCTRL
FCLK
APBP2CLK
APBP1CLK
BGR
~~~~

### Supplement page 24

~~~~text
MSv41005V1
AHBperiph2
MemCtl
Periph1
DMA_MEM1
DMA_MEM2
~~~~

### Supplement page 29

~~~~text
Power-on Power-downOperating mode
MS37591V1
MS37590V1
Power-on Power-downOperating mode
~~~~

### Supplement page 30

~~~~text
MS31383V4
~~~~

### Supplement page 31

~~~~text
MS19009V7
~~~~

### Supplement page 33

~~~~text
ai18498V3
~~~~

### Supplement page 34

~~~~text
ai18491f
ai18492e
~~~~

### Supplement page 48

~~~~text
17 18 19 20 21 22 23 24 29 30 31 3225 26 27 28
MS40455V3
~~~~

### Supplement page 49

~~~~text
MSv78046V1
1VBAT
34PB13
~~~~

### Supplement page 50

~~~~text
MSv40457V1
~~~~

### Supplement page 51

~~~~text
MSv63474V1
~~~~

### Supplement page 52

~~~~text
MSv42002V2
~~~~

### Supplement page 53

~~~~text
PD10VDD
MS39132V1
~~~~

### Supplement page 54

~~~~text
MS41014V1
~~~~

### Supplement page 55

~~~~text
MSv42000V1
123456789101112
PG9 PD2VSS VSSPF5 PDR_ON
PE11 PD11VSS VCAP_1PC3 BYPASS_ REG
PE12 PD10PG1 PE10PC4 PB2
~~~~

### Supplement page 56

~~~~text
MS41015V1
~~~~

### Supplement page 57

~~~~text
MS41082V1
~~~~

### Supplement page 58

~~~~text
MS39130V1
BPE4PE5PE6 PB9 PB7 PB6 PG15 PG12 PG11 PG10 PD6 PD0 PC11 PC10 PA12
FPC15VSS VDD PH2 VSS VSS VSS VSS VSS VSS VCAP2 PC9 PA8
MVSSAPC0
PVREF+PA2 PA6 PA5 PC5 PF12 PF15 PE8 PE9 PE11 PE14 PB12 PB13 PD9 PD8
45678
~~~~

### Supplement page 59

~~~~text
MS42001V1
BPE4PE5PE6 PB9 PB7 PB6 PG15 PG12 PG11 PG10 PD6 PD0 PC11 PC10 PA12
FPC15VSS VDD PH2 VSS VSS VSS VSS VSS VSS VCAP2 PC9 PA8
MVSSAPC0
PVREF+PA2 PA6 PA5 PC5 PF12 PF15 PE8 PE9 PE11 PE14 PB12 PB13 PD9 PD8
45678
~~~~

### Supplement page 62

~~~~text
499F1104 9E10F1C1910
---D311---D3--11 PI9 I/OFT-UART4_RX, CAN1_RX, FMC_D30, EVENTOUT -
---F315---F3--15 VDD S-- - -
~~~~

### Supplement page 63

~~~~text
- 1117G323 - 11F10G3D31723 VDD S - - - -
51223G129 5 12G10G1D12329 PH0-OSC_INI/OFT(6) EVENTOUT OSC_IN
~~~~

### Supplement page 64

~~~~text
--30-36- - J7-F103036 VDD S-- - -
-2133R13913 21K9R1M13339 VDDA S -- - -
~~~~

### Supplement page 65

~~~~text
---G444---G4--44 PH3 I/OFT-
---H445---H4--45 PH4 I/OFTf(5) I2C2_SCL, OTG_HS_ULPI_NXT, EVENTOUT -
---J446---J4--46 PH5 I/OFTf- I2C2_SDA, SPI5_NSS, FMC_SDNWE, EVENTOUT -
~~~~

### Supplement page 66

~~~~text
-3345P555-(2) 33 J6 P5 K4 45 55 PC5 I/O FT - FMC_SDCKE0, EVENTOUT ADC1_IN15, ADC2_IN15
~~~~

### Supplement page 67

~~~~text
-3758R868-(2) 37 J5 R8 M7 58 68 PE7 I/O FT -
~~~~

### Supplement page 68

~~~~text
-3859P869-(2) 38 H5 P8 L7 59 69 PE8 I/O FT -
-3960P970-(2) 39 K5 P9 K7 60 70 PE9 I/O FT -
-4063R973-(2) 40 E4 R9 J7 63 73 PE10 I/O FT -
-4265R1075-(2) 42 H4 R10 J8 65 75 PE12 I/O FT -
-4366N1176-(2) 43 J4 N11 K8 66 76 PE13 I/O FT -
-4467P1177-(2) 44 K4 P11 L8 67 77 PE14 I/O FT -
-4568R1178-(2) 45 F4 R11 M8 68 78 PE15 I/O FT - TIM1_BKIN, FMC_D12, EVENTOUT -
~~~~

### Supplement page 69

~~~~text
---M1183---M11--83 PH6 I/OFT-
~~~~

### Supplement page 70

~~~~text
---H1290---H12--90 VSS S-- - -
~~~~

### Supplement page 71

~~~~text
-5880N1499-(2) 58 F3 N14 H9 82 101 PD11 I/O FT -
-5981N13100-(2) 59 F2 N13 L10 83 102 PD12 I/O FT -
~~~~

### Supplement page 72

~~~~text
--91J15110------- PG6 I/OFT- EVENTOUT -
--92J14111------- PG7 I/OFT- USART6_CK, FMC_INT, EVENTOUT -
~~~~

### Supplement page 74

~~~~text
---D9135---D9--135 VSS S-- - -
---C9136---C9--136 VDD S-- - -
~~~~

### Supplement page 75

~~~~text
-82115C12143-(2) 82 A4 C12 D10 115 143 PD1 I/O FT - CAN1_TX, FMC_D3, EVENTOUT -
-86119C11147-(2) 86 A5 C11 B9 119 147 PD5 I/O FT - USART2_TX, FMC_NWE, EVENTOUT -
~~~~

### Supplement page 79

~~~~text
---C4174---C4--174 PI5 I/OFT- TIM8_CH1, SAI2_SCK_A, FMC_NBL3, EVENTOUT -
---C3175---C3--175 PI6 I/OFT- TIM8_CH2, SAI2_SD_A, FMC_D28, EVENTOUT -
~~~~

### Supplement page 80

~~~~text
---C2176---C2--176 PI7 I/OFT- TIM8_CH3, SAI2_FS_A, FMC_D29, EVENTOUT -
~~~~

### Supplement page 100

~~~~text
MS19011V2
MS19010V2
~~~~

### Supplement page 101

~~~~text
MSv42076V2
 PHY100 nF
Level shifter
(OSC32K,RTC,
Wakeup logicVBAT = 1.65 to 3.6V
Level shifter
~~~~

### Supplement page 102

~~~~text
MSv42069V1
(OSC32K,RTC,
Level shifter
LogicLevel shifter
Level shifter
3 Kohm +/-1%
~~~~

### Supplement page 103

~~~~text
ai14126
~~~~

### Supplement page 108

~~~~text
MS19044V2
~~~~

### Supplement page 121

~~~~text
020406080100120
MS37585V1
MS37586V1
~~~~

### Supplement page 122

~~~~text
020406080100120
MS37587V1
MS37588V1
~~~~

### Supplement page 123

~~~~text
MS37589V1
~~~~

### Supplement page 124

~~~~text
20.20.1
80.60.3
~~~~

### Supplement page 125

~~~~text
20.30.1
81.00.5
20.30.2
81.30.7
~~~~

### Supplement page 129

~~~~text
tWUSLEEP (2) Wakeup from Sleep mode -1313 CPU clock cycles
~~~~

### Supplement page 131

~~~~text
ai17528
~~~~

### Supplement page 132

~~~~text
ai17529
OSC32_INExternal
TLSE
~~~~

### Supplement page 133

~~~~text
ai17530
Bias
~~~~

### Supplement page 134

~~~~text
ai17531a
Bias
~~~~

### Supplement page 135

~~~~text
MSv41055V1
~~~~

### Supplement page 136

~~~~text
MS37554V1Temperature (°C)
-8.0%
-6.0%
6.0%
8.0%
Normalized deviation (%)
fPLL_IN PLL input clock(1) -0.95(2) 12.10
~~~~

### Supplement page 137

~~~~text
fPLLI2S_IN PLLI2S input clock(1) -0.95(2) 12.10
~~~~

### Supplement page 138

~~~~text
fPLLSAI_IN PLLSAI input clock(1) -0.95(2) 12.10
~~~~

### Supplement page 139

~~~~text
MODEPER round fPLL_IN 4fMod×()⁄[]=
MODEPER round 106 4103×()⁄[]250==
INCSTEP round 215 1–()2 240××()100 5× 250×()⁄[]126md(quantitazed)%==
mdquantized% MODEPER INCSTEP× 100× 5×()215 1–()PLLN×()⁄=
mdquantized% 250 126× 100× 5×()215 1–()240×()⁄ 2.002%(peak)==
~~~~

### Supplement page 140

~~~~text
tmode 2xtmode
ai17291
tmode 2xtmode
2xmd
ai17292b
~~~~

### Supplement page 142

~~~~text
mAWrite/erase 16-bit mode, VDD = 2.1 V - 9.2 -
tprog Word programming time Program/erase parallelism (PSIZE) = x 8/16/32 -16100(2) µs
msProgram/erase parallelism (PSIZE) = x 16 - 252 312
msProgram/erase parallelism (PSIZE) = x 16 - 1252 1639
msProgram/erase parallelism (PSIZE) = x 16 - 675 840
~~~~

### Supplement page 143

~~~~text
msProgram/erase parallelism (PSIZE) = x 16 - 4869 6379
-16100(2)
~~~~

### Supplement page 146

~~~~text
VESD(CDM) Electrostatic discharge voltage (charge device model) TA = +25 °C conforming to ANSI/ESD STM5.3.1-2009, all the packages excepted WLCSP100 3250
~~~~

### Supplement page 147

~~~~text
UnitNegative
~~~~

### Supplement page 148

~~~~text
71014
71014
~~~~

### Supplement page 149

~~~~text
MS33746V2
1.065
Tested in production  - CMOS requirement VIHmin = 0.7VDD
Tested in production  - CMOS requirement VILmax = 0.3VDD
Based on Design simulations, VILmax= 0.35VDD-0.04
VIHmin = 2V
VILmax = 0.8V0.51
Area not determined1.19
Based on Design simulations, VIHmin= 0.45VDD+0.3
~~~~

### Supplement page 152

~~~~text
ai14131e
Maximum frequency is achieved with a duty cycle at (45-55%) when loaded by
~~~~

### Supplement page 153

~~~~text
ai14132c
RPUNRST(2)
~~~~

### Supplement page 156

~~~~text
--1.61.8mA
~~~~

### Supplement page 158

~~~~text
MSv19880V6
MSv67871V3
multiplexing
~~~~

### Supplement page 159

~~~~text
ai17535c
ai17536c
~~~~

### Supplement page 162

~~~~text
-170240
-5075
-280380µAWith no load, middle code (0x800) on the inputs
-475625µA
~~~~

### Supplement page 163

~~~~text
DAC_OUTx
ai17157V3
~~~~

### Supplement page 166

~~~~text
MSv41658V2
CPOL=0
SCK inputCPHA=0
CPOL=1
~~~~

### Supplement page 167

~~~~text
MSv41659V2
CPOL=0
CPOL=1
First bit IN Last bit INNext bits IN
MSv72626V1
CPOL=0
CPOL=1
First bit OUT Last bit OUTNext bits OUT
First bit IN Last bit INNext bits IN
CPOL=0
CPOL=1
~~~~

### Supplement page 169

~~~~text
CPOL = 0
CPOL = 1
SDtransmit
SDreceive
MSB receive Bitn receive LSB receive
MSB transmit Bitn transmit LSB transmit
MS46528V1
CPOL = 0
CPOL = 1
SDreceive
SDtransmit
MSB receive Bitn receive LSB receive
MSB transmit Bitn transmit LSB transmit
MS46529V1
~~~~

### Supplement page 171

~~~~text
MS32771V1
Slot n
Slot n+2
Slot n
MS32772V1
Slot n
Slot n+2
Slot n
~~~~

### Supplement page 172

~~~~text
VVCM (3) Differential common mode range Includes VDI range 0.8 - 2.5
~~~~

### Supplement page 173

~~~~text
ai14137b
~~~~

### Supplement page 174

~~~~text
tHDtSD
tHCtSC
ai17361c
~~~~

### Supplement page 177

~~~~text
AddressFMC_A[25:0]
MS32753V1
~~~~

### Supplement page 179

~~~~text
AddressFMC_A[25:0]
MS32754V1
~~~~

### Supplement page 180

~~~~text
AddressFMC_ A[25:16]
MS32755V1
~~~~

### Supplement page 182

~~~~text
AddressFMC_ A[25:16]
MS32756V1
~~~~

### Supplement page 184

~~~~text
(WAITCFG = 1b,
WAITPOL + 0b)
(WAITCFG = 0b,
WAITPOL + 0b)
MS32757V1
~~~~

### Supplement page 186

~~~~text
(WAITCFG = 0b,
 WAITPOL + 0b)
MS32758V1
~~~~

### Supplement page 188

~~~~text
(WAITCFG = 1b,
WAITPOL + 0b)
(WAITCFG = 0b,
WAITPOL + 0b)
MS32759V1
~~~~

### Supplement page 189

~~~~text
MS32760V1
(WAITCFG = 0b, WAITPOL + 0b)
~~~~

### Supplement page 191

~~~~text
MSv73150V1
FMC_NCEx
MSv73151V1
FMC_NCEx
~~~~

### Supplement page 193

~~~~text
MS32751V2
td(SDCLKL_AddR) td(SDCLKL_AddC) th(SDCLKL_AddR)
th(SDCLKL_AddC)
td(SDCLKL_SNDE)
Col2 Coli Coln
Data2 Datai DatanData1
th(SDCLKL_SNDE)
~~~~

### Supplement page 195

~~~~text
MS32752V2
td(SDCLKL_AddR) td(SDCLKL_AddC) th(SDCLKL_AddR)
th(SDCLKL_AddC)
td(SDCLKL_SNDE)
Col2 Coli Coln
Data2 Datai DatanData1
th(SDCLKL_SNDE)
~~~~

### Supplement page 198

~~~~text
MSv36878V1
MSv36879V1
~~~~

### Supplement page 199

~~~~text
ai14888
~~~~

### Supplement page 202

~~~~text
4x N/4 TIPS
GAUGE PLANE
WITH PLATING
~~~~

### Supplement page 205

~~~~text
indicator e
ABbbb
CABfff M
CABfff M
Index area
A3ccc C
~~~~

### Supplement page 206

~~~~text
8.30
7.00
6.65
8.30
7.00
6.65
0.82
~~~~

### Supplement page 207

~~~~text
Section A - ASection A - A
Gauge
With plating
~~~~

### Supplement page 210

~~~~text
GAUGE PLANE
WITH PLATING
4xH A-B Dbbb
4x N/4 TIPS
~~~~

### Supplement page 212

~~~~text
212/231 DS11853 Rev 10
~~~~

### Supplement page 213

~~~~text
19.90 17.85
22.60
22.60
19.90
73108
~~~~

### Supplement page 214

~~~~text
SECTION A-ABOTTOM VIEW
b WITH PLATING
BASE METALb1
GAUGE PLANE
4x N/4 TIPS
~~~~

### Supplement page 217

~~~~text
21.8
26.7
26.7
21.8
~~~~

### Supplement page 218

~~~~text
TOP VIEWBOTTOM VIEW
AA2
index area
~~~~

### Supplement page 220

~~~~text
Cddd
BeeeØ M
index
~~~~

### Supplement page 222

~~~~text
A1A2A3A4A5A6A7A8A9A10
B1B2B3B4B5B6B7B8B9B10
C1C2C3C4C5C6C7C8C9C10
D1D2D3D4D5D6D7D8D9D10
E1E2E3E4E5E6E7E8E9E10
F1F2F3F4F5F6F7F8F9F10
G1G2G3G4G5G6G7G8G9G10
H1H2H3H4H5H6H7H8H9H10
J1J2J3J4J5J6J7J8J9J10
K1K2K3K4K5K6K7K8K9K10
bFRONT VIEW
ROTATED 90
~~~~

### Supplement page 224

~~~~text
MSv44209V1
32F723VEY6
Product identification(1)
YWWR
~~~~

### Supplement page 226

~~~~text
Device subfamily
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
This is information on a product in full production.
Arm® Cortex®-M7 32b MCU+FPU, 462DMIPS, up to 512KB flash
256+16+4KB RAM, USB OTG HS/FS, 18 TIMs, 3 ADCs, 21 com IF
Datasheet - production data
• Includes ST state-of-the-art patented
• Core: Arm® 32-bit Cortex®-M7 CPU with FPU,
Accelerator) and L1-cache: 8 Kbytes of data
flash memory and external memories,
frequency up to 216 MHz, MPU,
– Up to 512 Kbytes of flash memory with
– 528 bytes of OTP memory
– SRAM: 256 Kbytes (including 64 Kbytes of
data TCM RAM for critical real-time data) +
16 Kbytes of instruction TCM RAM (for
critical real-time routines) + 4 Kbytes of
backup SRAM (available in the lowest
– Flexible external memory controller with up
to 32-bit data bus: SRAM, PSRAM,
SDRAM/LPSDR SDRAM, NOR/NAND
– 1.7 V to 3.6 V application supply and I/Os
– POR, PDR, PVD and BOR
– Dedicated USB power
– Internal 16 MHz factory-trimmed RC (1%
– 32 kHz oscillator for RTC with calibration
– Internal 32 kHz RC with calibration
–VBAT supply for RTC, 32×32 bit backup
registers + 4 Kbytes of backup SRAM
• 3×12-bit, 2.4 MSPS ADC: up to 24 channels
• 2×12-bit D/A converters
• Up to 18 timers: up to thirteen 16-bit (1x low-
power 16-bit timer available in Stop mode) and
two 32-bit timers, each with up to 4
(incremental) encoder inputs. All 15 timers
• General-purpose DMA: 16-stream DMA
controller with FIFOs and burst support
– SWD and JTAG interfaces
– Up to 136 fast I/Os up to 108 MHz
– Up to 138 5 V-tolerant I/Os
– Up to 3× I2C interfaces (SMBus/PMBus)
– Up to 4 USARTs/4 UARTs (27 Mbit/s,
ISO7816 interface, LIN, IrDA, modem
– Up to 5 SPIs (up to 54 Mbit/s), 3 with
muxed simplex I2Ss for audio class
– 2 x SAIs (serial audio interface)
– 1 x CAN (2.0B active)
(7 x 7 mm)
(10 x 10 mm)
LQFP64
(10 x 10 mm)
LQFP100
(14 x 14 mm)
LQFP144
(20 x 20 mm)
LQFP176
(24 x 24 mm)
VFQFPN68
(8 x 8 mm)
www.st.com
~~~~

### Count supplement page 2

~~~~text
– 2 x SDMMCs
– USB 2.0 full-speed device/host/OTG
controller with on-chip PHY
– USB 2.0 high-speed/full-speed
device/host/OTG controller with dedicated
DMA, on-chip full-speed PHY and on-chip
Hi-speed PHY or ULPI depending on the
• CRC calculation unit
• RTC: subsecond accuracy, hardware calendar
• 96-bit unique ID
~~~~

### Count supplement page 3

~~~~text
STM32F722xx STM32F723xx Contents
Contents
1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2 Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
2.1 Full compatibility throughout the family  . . . . . . . . . . . . . . . . . . . . . . . . . . 16
2.2 STM32F723xx versus STM32F722xx LQFP100/ LQFP144/
3 Functional overview  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
3.1 Arm Cortex-M7 with FPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
3.3 Embedded flash memory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.6 AXI-AHB bus matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
3.8 Flexible memory controller (FMC)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
3.11 External interrupt/event controller (EXTI) . . . . . . . . . . . . . . . . . . . . . . . . . 26
3.12 Clocks and startup  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
3.13 Boot modes  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
3.15 Power supply supervisor  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
3.15.1 Internal reset ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
3.15.2 Internal reset OFF  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
3.16 Voltage regulator  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
3.16.1 Regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
3.16.3 Regulator ON/OFF and internal reset ON/OFF availability  . . . . . . . . . . 35
3.17 Real-time clock (RTC), backup SRAM and backup registers . . . . . . . . . . 35
3.19 VBAT operation  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
~~~~

### Count supplement page 4

~~~~text
Contents STM32F722xx STM32F723xx
3.21 Inter-integrated circuit interface (I2C) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
3.23 Serial peripheral interface (SPI)/inter- integrated sound interfaces (I2S) . 42
3.27 SD/SDIO/MMC card host interface (SDMMC) . . . . . . . . . . . . . . . . . . . . . 43
3.28 Controller area network (bxCAN) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
3.29 Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 44
3.30 Universal serial bus on-the-go high-speed (OTG_HS) . . . . . . . . . . . . . . . 44
3.31 True random number generator (RNG)  . . . . . . . . . . . . . . . . . . . . . . . . . . 45
3.33 Analog-to-digital converters (ADCs) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
3.34 Temperature sensor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
3.35 Digital-to-analog converter (DAC)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
3.36 Serial-wire JTAG debug port (SWJ-DP) . . . . . . . . . . . . . . . . . . . . . . . . . . 47
4 Pinouts and pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
5 Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 99
6.1.2 Typical values  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100
6.1.3 Typical curves  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100
~~~~

### Count supplement page 5

~~~~text
STM32F722xx STM32F723xx Contents
6.1.4 Loading capacitor  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100
6.3.2 VCAP1/VCAP2 external capacitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108
6.3.9 External clock source characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . 130
6.3.11 PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 136
6.3.13 USB OTG HS PHY PLLs characteristics (on STM32F723xx devices)  140
6.3.14 USB OTG HS PHY regulator characteristics
6.3.15 USB HS PHY external resistor characteristics
6.3.20 I/O port characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
6.3.21 NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 153
6.3.24 12-bit ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
6.3.28 DAC electrical characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 161
~~~~

### Count supplement page 6

~~~~text
6.3.30 FMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 176
6.3.31 Quad-SPI interface characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . 196
6.3.32 SD/SDIO MMC card host interface (SDMMC) characteristics . . . . . . . 198
7 Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 201
7.2 LQFP64 package information (5W)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . 202
7.3 VFQFPN68 package information (B029)  . . . . . . . . . . . . . . . . . . . . . . . . 205
7.4 LQFP100-EP package information (OS_A)  . . . . . . . . . . . . . . . . . . . . . . 207
7.5 LQFP144 package information (1A) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 210
7.6 LQFP176 package information (1T) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 214
7.7 UFBGA144 package information (A0AS) . . . . . . . . . . . . . . . . . . . . . . . . 218
7.8 UFBGA(176+25) package information (A0E7) . . . . . . . . . . . . . . . . . . . . 220
7.9 WLCSP100 package information (A084) . . . . . . . . . . . . . . . . . . . . . . . . 222
8 Ordering information  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 226
Appendix A Recommendations when using internal reset OFF  . . . . . . . . . . . 227
10 Revision history  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 229
~~~~

### Count supplement page 7

~~~~text
STM32F722xx STM32F723xx List of tables
List of tables
Table 2. STM32F722xx and STM32F723xx features and peripheral counts . . . . . . . . . . . . . . . . . . 15
Table 4. Regulator ON/OFF and internal reset ON/OFF availability. . . . . . . . . . . . . . . . . . . . . . . . . 35
Table 7. I2C implementation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
Table 9. Legend/abbreviations used in the pinout table . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
Table 10. STM32F722xx and STM32F723xx pin and ball definition  . . . . . . . . . . . . . . . . . . . . . . . . . 61
Table 11. FMC pin definition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82
Table 15. Thermal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 105
Table 18. VCAP1/VCAP2 operating conditions  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108
Table 19. VCAP1 operating conditions in the LQFP64 package  . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
Table 24. Typical and maximum current consumption in Run mode, code with data processing
 running from ITCM RAM, regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
Table 25. Typical and maximum current consumption in Run mode, code with data processing
 running from Flash memory (ART ON except prefetch / L1-cache ON)
Table 26. Typical and maximum current consumption in Run mode, code with data processing
 running from Flash memory or SRAM on AXI (L1-cache disabled), regulator ON  . . . . . 114
Table 27. Typical and maximum current consumption in Run mode, code with data processing
 running from Flash memory on ITCM interface (ART disabled), regulator ON . . . . . . . . 115
Table 28. Typical and maximum current consumption in Run mode, code with data processing
 running from Flash memory (ART ON except prefetch / L1-cache ON)
Table 33. Typical and maximum current consumptions in VBAT mode. . . . . . . . . . . . . . . . . . . . . . . 120
Table 36. USB OTG HS and USB OTG PHY HS current consumption . . . . . . . . . . . . . . . . . . . . . . 129
Table 40. HSE 4-26 MHz oscillator characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132
Table 41. LSE oscillator characteristics (fLSE = 32.768 kHz) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
~~~~

### Count supplement page 8

~~~~text
List of tables STM32F722xx STM32F723xx
Table 48. USB OTG HS PLL1 characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 140
Table 49. USB OTG HS PLL2 characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 141
Table 50. USB OTG HS PHY regulator characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 141
Table 51. USB HS PHY external resistor characteristics (on STM32F723xx devices). . . . . . . . . . . 142
Table 52. Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 142
Table 53. Flash memory programming. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 142
Table 54. Flash memory programming with VPP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143
Table 55. Flash memory endurance and data retention . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143
Table 56. EMS characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 144
Table 57. EMI characteristics for fHSE = 25 MHz and fHCLK = 250 MHz . . . . . . . . . . . . . . . . . . . . 145
Table 60. I/O current injection susceptibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
Table 64. NRST pin characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 153
Table 65. TIMx characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
Table 79. Minimum I2CCLK frequency in all I2C modes  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 164
Table 80. I2C analog filter characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 164
Table 82. I2S dynamic characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
Table 88. USB HS clock timing parameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 174
Table 89. Dynamic characteristics: USB ULPI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 175
Table 90. USB OTG high speed DC electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 175
Table 93. Asynchronous non-multiplexed SRAM/PSRAM/NOR read timings . . . . . . . . . . . . . . . . . 178
~~~~

### Count supplement page 9

~~~~text
STM32F722xx STM32F723xx List of tables
Table 94. Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT timings . . . . . . . . . . 178
Table 96. Asynchronous non-multiplexed SRAM/PSRAM/NOR write - NWAIT timings. . . . . . . . . . 180
Table 98. Asynchronous multiplexed PSRAM/NOR read-NWAIT timings . . . . . . . . . . . . . . . . . . . . 181
Table 100. Asynchronous multiplexed PSRAM/NOR write-NWAIT timings . . . . . . . . . . . . . . . . . . . . 183
Table 113. Dynamic characteristics: SD / MMC characteristics, VDD=2.7V to 3.6V . . . . . . . . . . . . . 199
Table 114. Dynamic characteristics: eMMC characteristics, VDD=1.71V to 1.9V . . . . . . . . . . . . . . . 200
Table 118. LQFP144 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 211
Table 119. LQFP176 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 215
Table 120. UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array
package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 218
Table 121. UFBGA144 recommended PCB design rules (0.50 mm pitch BGA)  . . . . . . . . . . . . . . . . 219
Table 123. UFBGA(176+25) - Example of PCB design rules (0.65 mm pitch BGA)  . . . . . . . . . . . . . 221
Table 126. Package thermal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 225
Table 127. Ordering information scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 226
Table 129. Document revision history  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 229
~~~~

### Count supplement page 10

~~~~text
List of figures STM32F722xx STM32F723xx
List of figures
Figure 1. Compatible board design for LQFP100 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
Figure 2. Compatible board design for LQFP64 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
Figure 3. Compatible board design for LQFP100 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
Figure 4. Compatible board design for LQFP144 package   . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
Figure 5. Compatible board design for LQFP176 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
Figure 8. VDDUSB connected to VDD power supply  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
Figure 9. VDDUSB connected to external power supply . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
Figure 10. Power supply supervisor interconnection with internal reset OFF . . . . . . . . . . . . . . . . . . . 30
Figure 11. PDR_ON control with internal reset OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
Figure 13. Startup in regulator OFF: slow VDD slope
- power-down reset risen after VCAP_1/VCAP_2 stabilization . . . . . . . . . . . . . . . . . . . . . . . . 34
Figure 14. Startup in regulator OFF mode: fast VDD slope
- power-down reset risen before VCAP_1/VCAP_2 stabilization  . . . . . . . . . . . . . . . . . . . . . . 34
Figure 15. STM32F722xx LQFP64 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
Figure 16. STM32F723xx VQFPN68 pinout  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 49
Figure 18. STM32F723xx LQFP100 pinout (with OTG PHY HS)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
Figure 19. STM32F723xx WLCSP100 ballout (with OTG PHY HS)  . . . . . . . . . . . . . . . . . . . . . . . . . . 52
Figure 20. STM32F722xx LQFP144 pinout  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 53
Figure 40. Typical application with an 8 MHz crystal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
~~~~

### Count supplement page 11

~~~~text
Figure 43. LSI deviation versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 136
Figure 48. Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 153
Figure 49. ADC accuracy characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 158
Figure 50. Typical connection diagram when using the ADC with
FT/TT pins featuring analog switch function . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 158
Figure 51. Power supply and reference decoupling (VREF+ not connected to VDDA). . . . . . . . . . . . . 159
Figure 52. Power supply and reference decoupling (VREF+ connected to VDDA). . . . . . . . . . . . . . . . 159
Figure 53. 12-bit buffered /non-buffered DAC . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163
Figure 54. SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 166
Figure 55. SPI timing diagram - slave mode and CPHA = 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 167
Figure 57. I2S slave timing diagram (Philips protocol)(1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 169
Figure 58. I2S master timing diagram (Philips protocol)(1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 169
Figure 61. USB OTG full speed timings: definition of data signal rise and fall time. . . . . . . . . . . . . . 173
Figure 62. ULPI timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 174
Figure 65. Asynchronous multiplexed PSRAM/NOR read waveforms. . . . . . . . . . . . . . . . . . . . . . . . 180
Figure 73. SDRAM read access waveforms (CL = 1)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 193
Figure 79. LQFP64 - Outline(15). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 202
Figure 81. VFQFPN68 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 206
Figure 83. LQFP144 - Outline(15). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 210
Figure 85. LQFP176 - Outline(15). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 214
Figure 87. UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array
package outline. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 218
Figure 88. UFBGA - 144 balls, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array
package recommended footprint  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 219
Figure 89. UFBGA(176+25) - Outline  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 220
~~~~

### Count supplement page 12

~~~~text
Figure 90. UFBGA(176+25) - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 221
Figure 93. WLCSP100 top view example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 224
~~~~

### Count supplement page 13

~~~~text
This datasheet provides the ordering information and mechanical device characteristics of
advanced Arm®-based 32-bit MCUs reference manual (RM0431). The reference manual is
available from the STMicroelectronics website www.st.com.
For information on the Arm® Cortex®-M7 core, refer to the Cortex®-M7 technical reference
For information on the device errata with respect to the datasheet and reference manual,
STMicroelectronics website www.st.com.
~~~~

### Count supplement page 14

~~~~text
Description STM32F722xx STM32F723xx
2 Description
features a single floating point unit (SFPU) precision which supports Arm® single-precision
of data TCM RAM for critical real-time data), 16 Kbytes of instruction TCM RAM (for critical
real-time routines), 4 Kbytes of backup SRAM available in the lowest power modes, and an
buses, a 32-bit multi-AHB bus matrix and a multi layer AXI interconnect supporting internal
purpose 16-bit timers including two PWM timers for motor control, two general-purpose 32-
• Up to three I2Cs
• Five SPIs, three I2Ss in half duplex mode. To achieve the audio class accuracy, the I2S
ULPI or with the integrated HS PHY depending on the part number)
• One CAN
Advanced peripherals include two SDMMC interfaces, a flexible memory control (FMC)
The supply voltage can drop to 1.7 V with the use of an external power supply supervisor. A
pins to 176 pins. The set of included peripherals changes with the device chosen.
~~~~

### Count supplement page 15

~~~~text
STM32F722xx STM32F723xx Description
• Industrial applications: PLC, inverters, circuit breakers,
Backup 4
FMC memory controller No Yes(1)
SPI/I2S 3/3 (simplex)(3) 4/3 (simplex)(3) 5/3 (simplex)(3)
I2C 3
SDMMC1 Yes
~~~~

### Count supplement page 16

~~~~text
Description STM32F722xx STM32F723xx
Number of channels
Number of channels
Maximum CPU frequency 216 MHz(7)
Package VFQFPN68 (11) LQFP64 (10) LQFP100 WLCSP100(11) LQFP144 UFBGA144(11) UFBGA176 LQFP176
1. For the LQFP100 package, only FMC Bank1 is available. Bank1 can only support a multiplexed NOR/PSRAM memory
2. On the STM32F723xx device packages, except the 176-pin ones, the TIM12 is not available, so there are 9 general-
3. The SPI1, SPI2 and SPI3 interfaces give the flexibility to work in an exclusive way in either the SPI mode or the I2S audio
pin package.
8. VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to Section 3.15.2: Internal reset OFF).
9. Range -40° to +105°C is not available for WLCSP packages.
~~~~

### Count supplement page 17

~~~~text
STM32F722xx STM32F723xx Description
Figure 1. Compatible board design for LQFP100 package
PC3
VDD
VSSA
26   27   28   29   30   31   32   33   34   35   36   37   38   39   40   41   42   43   44   45   46   47   48   49   50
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
VDD
PE15
26   27   28   29   30   31   32   33   34   35   36   37   38   39   40   41   42   43   44   45   46   47   48   49   50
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
VDD
PE15
PC3
VSSA
Pins 19 to 49 are not compatible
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
Description STM32F722xx STM32F723xx
Figure 2. Compatible board design for LQFP64 package
PB11 not available anymore
Replaced by VCAP_1
53 52 51 50 49
PC12
PC11
PC10
PA15
PA14
VDD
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
PB15
PB14
PB13
PB12
PB2
PB10
VCAP_1
VDD
VSS
STM32F415 line
PC12
PC11
PC10
PA15
PA14
VSS
VSS
VDD
VDD
VDD
VCAP_2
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
PB15
PB14
PB13
PB12
PB2
PB10
VCAP_1
VDD
PB11
V         increased to 4.7 μf
ESR 1 ohm or below 1 ohm
CAP
VDDVSS
VDD
PC12
PC10
PB5
PB4
PB3
A15
A14
PD2
PC5 not available anymore
V        increased to 4.7 μf
VDD
PC 11
VDD
VSS
PC8
PC7
PC6
PB12
PC4
PB2
PB10
PB11
VSS
VDD
PA13
PA12
PA11
PA10
PA9
PA8
PC9
PB15
PB14
PB13
PB0
PB1
P
P
VCAP_1
CAP
VDDVSS
Replaced by VCAP_1
VDD
PA4
PA6
PA7
PA3
VSS
PA5
VSS
VSS
~~~~

### Count supplement page 19

~~~~text
STM32F722xx STM32F723xx Description
Figure 3. Compatible board design for LQFP100 package
PD11
PD10
PD9
PD8
PB15
PB14
PB13
PB12
VDD
PD11
PB15
PB14
VDD12OTGHS
VDDPHYHS
OTG_HS_REXT
PB13
PB12
VDD
PD11
PD10
PD9
PD8
PB15
PB14
PB13
PB12
VDD
PG6, PG7 removed on the STM32F723xx
PG3
PG2
PD15
PD14
VDD
VSS
PD13
PD12
89 PG4
PG8
PG7
PG6
PG5
PD9
PD8
PB15
PB14
VDD12OTGHS
OTG_HS_REXT
PB13
PB12
VDD
PD15
PD14
VDD
VSS
PD13
PD12
PD11
PD10
89 PG2
PG8
PG5
PG4
PG3
~~~~

### Count supplement page 20

~~~~text
Description STM32F722xx STM32F723xx
PD8
PB15
PB14
PB13
PB12
VDD
VSS
PH12
PH11
PG6, PG7 removed on the STM32F723xx
PD14
VDD
VSS
PD13
PD12
PD11
PD10
PD9
105 PD15
PG5
PG4
PG3
PG2
PB14
VDD12OTGHS
OTG_HS_REXT
PB13
PB12
VDD
VSS
PH12
PH11
PD13
PD12
PD11
PD10
PD9
PD8
PB15
VSS
PG2
PD15
PD14
VDD
PG8
PG7
PG6
PG3
PG4
PG8
PG5
~~~~

### Count supplement page 21

~~~~text
STM32F722xx STM32F723xx Description
1. The timers connected to APB2 are clocked from TIMxCLK up to 216 MHz, while the timers connected to APB1 are clocked
from TIMxCLK either up to 108 MHz or 216 MHz depending on TIMPRE bit configuration in the RCC_DCKCFGR register.
GPIO PORT A
AHB/APB2
EXT IT. WKUP168 AF
PA[15:0]
TIM1 / PWM
4 compl. chan. (TIM1_CH1[1:4]N),
4 chan. (TIM1_CH1[1:4]ETR, BKIN as AF
USART1RX, TX, SCK, CTS, RTS as AF
SPI1/I2S1
APB1 30MHz
8 analog inputs common
VDDREF_ADC
MOSI, MISO, SCK
NSS as AF
SPI3/I2S3
DAC1
as AF
ITF
WWDG
OSC32_IN
OSC32_OUT
VDDA, VSSA
NRESET
irDA
16b
D[7:0]
CMD, CK as AF
SCL, SDA, SMBAL as AFI2C3/SMBUS
GP-DMA2
8 Streams
FIFO
ACCEL/
SRAM1 176KB
CLK, NE [3:0], A[23:0],
D[31:0], NOEN, NWEN,
NBL[3:0], SDCLKE[1:0]
SDNE[1:0], SDNWE, NL
NWAIT, INTN
DP
DM
SCL, SDA, INT, ID, VBUS
AHB1 216 MHz
FIFO
USAR T 2 M B p sTemperature sensor
ADC1
ADC3
POR/PDR
Int
RC LS
VDDUSB33 = 3.0 to 3.6 V
VSS
VOLT. REG
3.3V TO 1.2V
VDD12 BBgen + POWER MNGT
LS
TIM14
TIM92 channels as AF
DAC1
TIM2
TIM3
TIM4
TIM5
APB1   54 MHz (max)
SRAM2 16KB
GP-DMA1
8 Streams
FIFO
PB[15:0]
PC[15:0]
PD[15:0]
PE[15:0]
PF[15:0]
PG[15:0]
PH[15:0]
PI[11:0]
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
4 chan. (TIM8_CH1[1:4], ETR, BKIN as AF
1 channel  as AF
1 channel  as AF
RX, TX, SCK,
CTS, RTS as AF
8 analog inputs common
8 analog inputs for ADC3
as AF
16b
16b
I2C1/SMBUS
SCL, SDA, SMBAL as AF
SCL, SDA, SMBAL as AF
SPI2/I2S2 MOSI, MISO, SCK NSS as AF
TX, RX
RX, TX as AF
RX, TX as AF
RX, TX, SCK
CTS, RTS as AF
RX, TX, SCK
CTS, RTS as AF
1 channel as AF
UART5
USART3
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
LS
OSC_IN
OSC_OUT
XTAL OSC
4- 16MHz
SPI4SCK, NSS as AF
SCK, NSS as AF
MOSI, MISO,
MOSI, MISO,
SAI1SD, SCK, FS, MCLK as AF
FIFO
NRAS, NCAS, NADV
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
Quad-SPI CLK, CS,D[7:0]
VDDMMC33 = 3.0 to 3.6V
WKUP[4:0]
LPTIM1 16b
SAI2SD, SCK, FS, MCLK as AF
FIFO
EXT MEM CTL (FMC)
216MHz
 8KB
D-Cache
 8KB
@VDD33
@VDD33
Digital filter
FLASH 512KB
SDMMC2D[7:0]
SYSCFG
FIFO
VDD = 1.8 to 3.6 V
HCLK
SCK, NSS as AF
MOSI, MISO,
FIFO
LDO
FIFO
SCL, SDA, INT, ID, VBUS
DP, DM
ULPI:CK, D[7:0], DIR, STP, NXT
SCL/SDA, INT, ID, VBUS
LDO
FIFO
ULPI:CK, D[7:0], DIR, STP, NXT
VDDPHYHS  = 3.0 to 3.6V
~~~~

### Count supplement page 22

~~~~text
Functional overview STM32F722xx STM32F723xx
3 Functional overview
MCU implementation, with a reduced pin count and low-power consumption, while
delivering outstanding computational performance and low interrupt latency.
• Harvard caches (8 Kbytes of I-cache and 8 Kbytes of D-cache)
• 64-bit ITCM interface
• 2x32-bit DTCM interfaces
• Harvard instruction and data caches and AXI master (AXIM) interface
• dedicated low-latency AHB-Lite peripheral (AHBP) interface
The processor supports a set of DSP instructions which allow efficient signal processing and
It supports single precision FPU (floating point unit), speeds up software development by
prevent one task to accidentally corrupt the memory or resources used by any other active
task. This memory area is organized into up to eight protected areas that can in turn be
divided up into eight subareas. The protection area sizes are between 32 bytes and the
(real-time operating system). If a program accesses a memory location that is prohibited by
the MPU, the RTOS can detect it and take action. In an RTOS environment, the kernel can
dynamically update the MPU area setting, based on the process to be executed.
The MPU is optional and can be bypassed for applications that do not need it.
~~~~

### Count supplement page 23

~~~~text
STM32F722xx STM32F723xx Functional overview
configurable generator polynomial value and size.
– SRAM1 on AHB bus Matrix: 176 Kbytes
– SRAM2 on AHB bus Matrix: 16 Kbytes
– DTCM-RAM on TCM interface: 64 Kbytes for critical real-time data
The data TCM RAM is accessible by the GP-DMAs and peripheral DMAs through the
~~~~

### Count supplement page 24

~~~~text
Functional overview STM32F722xx STM32F723xx
USB HS) and the slaves (flash memory, RAM, FMC, QUADSPI, AHB and APB
176KB
16KB
FMC external
AXIM 16KB
64KB
AHBS
8KB
GP
DMA1
GP
DMA2
DMA_PI
DMA_P2
USB_HS_M
~~~~

### Count supplement page 25

~~~~text
STM32F722xx STM32F723xx Functional overview
support burst transfer and are designed to provide the maximum peripheral bandwidth
The two DMA controllers support a circular buffer management, so that no specific code is
needed when the controller reaches the end of the buffer. The two DMA controllers also
trigger on each stream. The configuration is made by software and transfer sizes between
• SPI and I2S
• I2C
3.8 Flexible memory controller (FMC)
The flexible memory controller (FMC) includes three memory controllers:
The main features of the FMC controller are the following:
~~~~

### Count supplement page 26

~~~~text
Functional overview STM32F722xx STM32F723xx
• HCLK/2 maximum FMC_CLK/FMC_SDCLK frequency for synchronous accesses
The FMC can be configured to interface seamlessly with most graphic LCD controllers.
• Interrupt entry vector table address passed directly to the core
pulse width shorter than the Internal APB2 clock period. Up to 140 GPIOs in the
~~~~

### Count supplement page 27

~~~~text
STM32F722xx STM32F723xx Functional overview
performance to be achieved. In this case, the I2S and SAI master clock can generate all
The PLL1 has as input HSE clock.
bytes, allowing any boot memory address to be programmed from 0x0000 0000 to
• VDD = 1.7 to 3.6 V: external power supply for I/Os and the internal regulator (when
enabled), provided externally through VDD pins.
• VSSA, VDDA = 1.7 to 3.6 V: external analog power supplies for ADC, DAC, reset blocks,
RCs and PLL. VDDA and VSSA must be connected to VDD and VSS, respectively.
• VBAT = 1.65 to 3.6 V: power supply for RTC, external clock 32 kHz oscillator and
backup registers (through power switch) when VDD is not present.
Note: The VDD/VDDA minimum value of 1.7 V is obtained when the internal reset is OFF (refer to
Section 3.15.2: Internal reset OFF). Refer to Table 3: Voltage regulator configuration mode
• The VDDSDMMC can be connected either to VDD or to an external independent power
~~~~

### Count supplement page 28

~~~~text
Functional overview STM32F722xx STM32F723xx
can be connected to VDDSDMMC.When the VDDSDMMC is connected to a separated
power supply, it is independent from VDD or VDDA, but it must be the last supply to be
provided, and the first to disappear. The following conditions VDDSDMMC must be
– During the power-on phase (VDD < VDD_MIN), VDDSDMMC must be always lower
than VDD.
– During the power-down phase (VDD < VDD_MIN), VDDSDMMC must be always lower
than VDD.
–The VDDSDMMC rising and falling time rate specifications must be respected.
– In the operating mode phase, VDDSDMMC can be lower or higher than VDD:
VDDSDMMC_MIN and VDDSDMMC_MAX.
• The VDDUSB can be connected either to VDD or to an external independent power
can be connected to the VDDUSB. When the VDDUSB is connected to a separated power
supply, it is independent from VDD or VDDA, but it must be the last supply to be
provided, and the first to disappear. The following conditions VDDUSB must be
– During the power-on phase (VDD < VDD_MIN), VDDUSB must be always lower
than VDD.
– During the power-down phase (VDD < VDD_MIN), VDDUSB must be always lower
than VDD.
–The VDDUSB rising and falling time rate specifications must be respected.
– In the operating mode phase, VDDUSB can be lower or higher than VDD:
by VDDUSB are operating between VDDUSB_MIN and VDDUSB_MAX.
If only one USB transceiver is used in the application, the GPIOs associated to the
by VDDUSB are operating between VDD_MIN and VDD_MAX.
~~~~

### Count supplement page 29

~~~~text
STM32F722xx STM32F723xx Functional overview
Figure 8. VDDUSB connected to VDD power supply
• The VDD12OTGHS pin is the output of PHY HS regulator (1.2 V). An external
capacitor of 2.2 µF must be connected on the VDD12OTGHS pin.
• On the LQFP100 only, a second power pin VDDPHYHS is used to supply the USB
OTG PHY HS and associated GPIOs.The VDDPHYHS follows the same rules provided
VDD_MIN
VDD= VDDA = VDDUSB
VDD_MAX
VDD
VDD_MIN
USB functional area
VDD =VDDA
functional
functional
~~~~

### Count supplement page 30

~~~~text
Functional overview STM32F722xx STM32F723xx
On packages embedding the PDR_ON pin, the power supply supervisor is enabled
by holding PDR_ON high. On the other packages, the power supply supervisor is always
The device has an integrated power-on reset (POR)/power-down reset (PDR) circuitry
coupled with a brownout reset (BOR) circuitry. At power-on, POR/PDR is always active, and
option bytes. The device remains in reset mode when VDD is below a specified threshold,
VPOR/PDR or VBOR, without the need for an external reset circuit.
the VDD/VDDA power supply, and compares it to the VPVD threshold. An interrupt can be
generated when VDD/VDDA drops below the VPVD threshold, and/or when VDD/VDDA is
This feature is available only on packages featuring the PDR_ON pin. The internal
POR/PDR circuitry is disabled through the PDR_ON pin.
An external power supply supervisor monitors VDD and NRST, and maintains the device in
reset mode as long as VDD is below a specified threshold. PDR_ON must be connected
to VSS (see the figure below).
The VDD specified threshold, below which the device must be maintained under reset,
is 1.7 V (see Figure 11).
NRST
VDD
External VDD power supply supervisor
Ext. reset controller active when
VDD < 1.7 V
VDD
VSS
~~~~

### Count supplement page 31

~~~~text
STM32F722xx STM32F723xx Functional overview
• VBAT functionality is no more available, and VBAT pin must be connected to VDD.
when connected to VSS.
On packages embedding the BYPASS_REG pin, the regulator is enabled by holding
BYPASS_REG low. On all other packages, the regulator is always enabled.
VDD
NRST
~~~~

### Count supplement page 32

~~~~text
Functional overview STM32F722xx STM32F723xx
output is in high impedance, and the kernel circuitry is powered down, inducing zero
VCAP_1 and VCAP_2 pins must be connected to 2 × 2.2 µF, ESR < 2 Ω (or 1 × 4.7 µF, ESR
between 0.1 Ω and 0.2 Ω if only the VCAP_1 pin is provided (on LQFP64 package)).
This feature is available only on packages featuring the BYPASS_REG pin. The regulator is
disabled by holding BYPASS_REG high. The regulator OFF mode supplies externally a V12
voltage source through VCAP_1 and VCAP_2 pins.
be aligned with the targeted maximum frequency.The two 2.2 µF ceramic capacitors must
be replaced by two 100 nF decoupling capacitors.
2. The over-drive mode is not available when VDD = 1.7 to 2.1 V.
~~~~

### Count supplement page 33

~~~~text
STM32F722xx STM32F723xx Functional overview
supply supervisor can be used to monitor the V12 of the logic power domain. The PA0 pin
• PA0 cannot be used as a GPIO pin since it is used to reset a part of the V12 logic power
domain which is not reset by the NRST pin.
• As long as PA0 is kept low, the debug mode cannot be used under power-on reset.
As a consequence, PA0 and NRST pins must be managed separately if the debug
• VDD must always be higher than VCAP_1 and VCAP_2 to avoid current injection between
• If the time for VCAP_1 and VCAP_2 to reach V12 minimum value is faster than the time
for VDD to reach 1.7 V, then PA0 must be kept low to cover both conditions: until
VCAP_1 and VCAP_2 reach V12 minimum value and until VDD reaches 1.7 V
• Otherwise, if the time for VCAP_1 and VCAP_2 to reach V12 minimum value is slower
than the time for VDD to reach 1.7 V, then PA0 can be asserted low externally
• If VCAP_1 and VCAP_2 go below V12 minimum value, and VDD is higher than 1.7 V, then
a reset must be asserted on PA0 pin.
BYPASS_REG
PA0
VDD
NRST
VDD
Ext. reset controller active
~~~~

### Count supplement page 34

~~~~text
Functional overview STM32F722xx STM32F723xx
Figure 13. Startup in regulator OFF: slow VDD slope
Figure 14. Startup in regulator OFF mode: fast VDD slope
VDD
NRST
VDD
PA0 asserted externally
NRST
~~~~

### Count supplement page 35

~~~~text
STM32F722xx STM32F723xx Functional overview
• Digital calibration circuit with 0.95 ppm resolution, to compensate for quartz crystal
from the VDD supply when present or from the VBAT pin.
when VDD power is not present. They are not reset by a system or power reset, or when
• an external resonator or oscillator (LSE)
• the high-speed external clock (HSE) divided by 32
The RTC is functional in VBAT mode and in all low-power modes when it is clocked by the
LSE. When clocked by the LSI, the RTC is not functional in VBAT mode, but is functional in
PDR_ON set to VDD
PDR_ON set to VSSLQFP176, UFBGA144,
BYPASS_REG set
to VSS
to VDD
~~~~

### Count supplement page 36

~~~~text
Functional overview STM32F722xx STM32F723xx
voltage regulator is switched off, so that the entire 1.2 V domain is powered off.
The device exits Standby mode when an external reset (NRST pin), an IWDG reset,
a rising or falling edge on one of the six WKUP pins (PA0, PA2, PC1, PC13, PI8, PI11),
bypassed, and the 1.2 V domain is controlled by an external power.
~~~~

### Count supplement page 37

~~~~text
STM32F722xx STM32F723xx Functional overview
super-capacitor, or from VDD when no external battery and an external super-capacitor
The VBAT operation is activated when VDD is not present.
Note: When the microcontroller is supplied from VBAT, external interrupts and RTC alarm/events
When the PDR_ON pin is connected to VSS (internal reset OFF), the VBAT functionality is no
~~~~

### Count supplement page 38

~~~~text
Functional overview STM32F722xx STM32F723xx
~~~~

### Count supplement page 39

~~~~text
STM32F722xx STM32F723xx Functional overview
be used as a generic 16-bit time base.
~~~~

### Count supplement page 40

~~~~text
Functional overview STM32F722xx STM32F723xx
3.21 Inter-integrated circuit interface (I2C)
The devices embed three I2Cs. Refer to Table 7: I2C implementation for the features
The I2C bus interface handles communications between the microcontroller and the serial
I2C bus. It controls all I2C bus-specific sequencing, protocol, arbitration and timing.
~~~~

### Count supplement page 41

~~~~text
STM32F722xx STM32F723xx Functional overview
– Hardware PEC (packet error checking) generation and verification
• Power system management protocol (PMBusTM) specification rev 1.1 compatibility
• A common programmable transmit and receive baud rate of up to 27 Mbit/s when
• Programmable data order with MSB-first or LSB-first shifting
1. X: supported.
~~~~

### Count supplement page 42

~~~~text
Functional overview STM32F722xx STM32F723xx
• Smartcard mode (T = 0 and T = 1 asynchronous protocols for Smartcards as defined in
interfaces (I2S)
NSS pulse mode, TI mode and Hardware CRC calculation. All the SPIs can be served by
~~~~

### Count supplement page 43

~~~~text
STM32F722xx STM32F723xx Functional overview
Three standard I2S interfaces (multiplexed with SPI1, SPI2 and SPI3) are available. They
the achievement of an error-free I2S sampling clock accuracy without compromising on the
The PLLI2S configuration can be modified to manage an I2S/SAI sample rate change
The audio PLL can be programmed with very low error to obtain sampling rates ranging
~~~~

### Count supplement page 44

~~~~text
Functional overview STM32F722xx STM32F723xx
The interface allows data transfer at up to 50 MHz, and is compliant with the SD Memory
The CAN is compliant with the 2.0A and B (active) specifications with a bit rate
up to 1 Mbit/s. It can receive and transmit standard frames with 11-bit identifiers as well as
extended frames with 29-bit identifiers. The CAN has three transmit mailboxes, two receive
~~~~

### Count supplement page 45

~~~~text
STM32F722xx STM32F723xx Functional overview
~~~~

### Count supplement page 46

~~~~text
Additional logic functions embedded in the ADC interface allow:
~~~~

### Count supplement page 48

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
4 Pinouts and pin description
1. The above figure shows the package top view.
PC14-OSC32_IN
PC15-OSC32_OUT
NRST
PC0
PC1
PC2
PC3
VSSA
PA0-WKUP
PA1
PA2
PD2
PC12
PC11
PC10
VSS
PC8
PC7
PC6
PB12
VSS
PA3
PC4
PB2
PB10
PH1-OSC_OUT
PH0-OSC_IN
PC13
VSS
PB11
VSS
PA13
PA12
PA11
PA10
PA9
PA8
PC9
PB15
PB14
PB13
PA4
PA5
PA6
PA7
PB0
PB1
PB9
PB8
BOOT0
PB7
PB6
PB5
PB4
PB3
PA15
PA14
~~~~

### Count supplement page 49

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
1. The above figure shows the package top view.
PC13
PC14-OSC32_IN
PC15-OSC32_OUT
PH0-OSC_IN
PH1-OSC_OUT
PC0
PC1
PC2
PC3
VSSA
PA0-WKUP
PA1
PA2
PA3
PB12
VSS
PB11
PB10
PB2
PB1
PB0
PC4
PA7
PA6
PA5
PA4
VSS
VDD12OTGHS
OTG_HS_REXT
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
PB15
PB14
PA14
PA15
PC10
PC11
PC12
PD2
PD3
PB3
PB4
PB5
PB6
PB7
BOOT0
PB8
PB9
VSS
~~~~

### Count supplement page 50

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
1. The above figure shows the package top view.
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
PC13
PH1-OSC_OUT
PA0-WKUP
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
BOOT0
PB7
PB6
PB5
PB4
PB3
~~~~

### Count supplement page 51

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
1. The above figure shows the package top view.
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
PC13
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
VDD12OTGHS
OTG_HS_REXT
PB13
PB12
PB14
PB15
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
BOOT0
PB7
PB6
PB5
PB4
PB3
~~~~

### Count supplement page 52

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
1. The above figure shows the package top view.
B
E
F
G
H
J
PC3
PA4
PA3
PA7
BOOT0
PB4
PB5
PB6
PE0
PB0
PB1
PE8
PE7
PE9
PD5
PD0
PC11
PC12
PD2
PA5
PA6
PC4
PC5
PB2
PB3
PD4
PD3
PD6
PD7
PE15
PE11
PE12
PE13
PE14
PD1
PA15
PA14
PC7
PE10
PC10
PD13
PD11
PB10
PB11
VSS
PA9
PA8
PD12
_REXT
PB13
PB12
VSS
PA12
PA10
PC8
PD15
PD14
VDD12
OTGHS
PB15
PB14
PA13
PA11
PC9
PC6
PA1
VSS
PC0
VSS
PB7
PB8
PB9
PE5
PH0
PH1
PC2
VSSA
PE3
PE6
PC13
PC15
PE2
PE4
PC14
PC1
VSS
PE1
PA2
~~~~

### Count supplement page 53

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
1. The above figure shows the package top view.
PE1
PE0
PB9
PB8
BOOT0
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
PA 15
PA 14
PE2 VDD
PE3 VSS
PE4
PE5 PA 13
PE6 PA 12
VBAT PA 11
PC13 PA 10
PC14 PA 9
PC15 PA 8
PF0 PC9
PF1 PC8
PF2 PC7
PF3 PC6
PF4 VDDUSB
PF5 VSS
VSS PG8
VDD PG7
PF6 PG6
PF7 PG5
PF8 PG4
PF9 PG3
PF10 PG2
PH0 PD15
PH1 PD14
PC0 VSS
PC1 PD13
PC2 PD12
PC3 PD11
VSSA
PD9
VREF+ PD8
VDDA PB15
PA 0 PB14
PA 1 PB13
PA 2 PB12
PA 3
VSS
PA 4
PA 5
PA 6
PA 7
PC4
PC5
PB0
PB1
PB2
PF11
PF12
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
~~~~

### Count supplement page 54

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
1. The above figure shows the package top view.
PE1
PE0
PB9
PB8
BOOT0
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
PA 15
PA 14
PE2 VDD
PE3 VSS
PE4
PE5 PA13
PE6 PA12
VBAT PA11
PC13 PA10
PC14 PA 9
PC15 PA 8
PF0 PC9
PF1 PC8
PF2 PC7
PF3 PC6
PF4 VDDUSB
PF5 VSS
VSS PG8
VDD PG5
PF6 PG4
PF7 PG3
PF8 PG2
PF9 PD15
PF10 PD14
PH0
PH1
PC0
VSS
PC1
PD13
PC2
PD12
PC3
PD11
VSSA
PD10
PB15
PA 0
PB14
PA 1 PB13
PA 2 PB12
PA 3
VSS
PA 4
PA 5
PA 6
PA 7
PC4
PC5
PB0
PB1
PB2
PF11
PF12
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
PD9
PD8
VDD12OTGHS
OTG_HS_REXT
~~~~

### Count supplement page 55

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
1. The above figure shows the package top view.
PC13 PE3 PE2 PE1 PE0 PB4 PB3 PD6 PD7 PA15 PA14 PA13
B
E
F
G
H
J
L
M
PC14-
OSC32_IN PE4 PE5 PE6 PB9 PB5 PG15 PG12 PD5 PC11 PC10 PA12
PC15-
OSC32_OUT VBAT PF0 PF1 PB8 PG11 PD4 PC12 VDDUSB PA11
PH0 -
OSC_IN VSS VDD PD1 PA10 PA9
PH1 -
OSC_OUT PF3 PF4 PD0 PC9 PA8
NRST PF7 PC8 PC7
PF10 PF9 PG8 PC6
PC0 PC1 PC2 VDD12OTG HS OTG_HS _REXT PG5
VSSA PA0 PA4 PG4 PG3 PG2
VREF- PA1 PA5 PC5 PF13 PE13 PD9 PD13 PD14 PD15
VREF+ PA2 PA6 PB0 PF12 PF15 PE8 PE14 PD8 PD12 PB14 PB15
VDDA PA3 PA7 PB1 PF11 PF14 PE7 PE15 PB10 PB11 PB12 PB13
PF2 BOOT0 PB7 PG13
PB6 PG14
PG10 PD3
PG9 PD2VSS VSSPF5 PDR_ON
PF6 VDDVDD VDDVDD VDDVDD VDD
PF8 VSSVSS VCAP_2VDD VDDVSS VDD
PE11 PD11VSS VCAP_1PC3 BYPASS_ REG
PE12 PD10PG1 PE10PC4 PB2
PG0 PE9
~~~~

### Count supplement page 56

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
1. The above figure shows the package top view.
PE1
PE0
PB9
PB8
BOOT0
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
PB12
PA3
PA4
PA5
PA6
PA7
PC4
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
VSS
PE10
PE12
PE13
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

### Count supplement page 57

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
1. The above figure shows the package top view.
PE0
PB8
BOOT0
PB5
PB4
PB3
VSS
PG14
PG13
PG9
PD7
VSS
PD5
PD4
PD3
PD2
PD1
PC12
PI7
PI6
VSS
PA13
PA11
PI8
PA10
PC14
PA9
PF0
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
PF6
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
VSS
PC1
PD11
PC2
PD10
PC3
OTG_HS_REXT
PA1
PA3
PA4
PA7
PC4
PB0
PB1
PB2
PF11
VSS
PF13
PF14
PG0
PG1
PE7
VSS
PE10
PE13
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
PD12
PD13
~~~~

### Count supplement page 58

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
1. The above figure shows the package top view.
APE3PE2PE1 PE0 PB8 PB5 PG14 PG13 PB4 PB3 PD7 PC12 PA15 PA14 PA13
C VBAT PI7 PI6 PI5 PDR_ONVDD VDD VDD SDMMC VDD PG9 PD5 PD1 PI3 PI2 PA11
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
R VDDA PA3 PA7 PB1 PB0 PF11 PF14 PE7 PE10 PE12 PE15 PB10 PB11 PB14 PB15
VSS
PA1
~~~~

### Count supplement page 59

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
1. The above figure shows the package top view.
APE3PE2PE1 PE0 PB8 PB5 PG14 PG13 PB4 PB3 PD7 PC12 PA15 PA14 PA13
C VBAT PI7 PI6 PI5 PDR_ONVDD VDD VDD SDMMC VDD PG9 PD5 PD1 PI3 PI2 PA11
D PC13 PI8 PI9 PI4 BOOT0 VSS VSS VSS PD4 PD3 PD2 PH15 PI1 PA10
E PC14 PF0 PI10 PI11 PH13 PH14 PI0 PA9
FPC15VSS VDD PH2 VSS VSS VSS VSS VSS VSS VCAP2 PC9 PA8
G PH0 VSS VDD PH3 VSS VSS VSS VSS VSS VSS VDD PC8 PC7
H PH1 PF2 PF1 PH4 VSS VSS VSS VSS VSS VSS VDDUSB PG8 PC6
J NRST PF3 PH5 VSS VSS VSS VSS VSS VDD VDD VDD12 OTGHS OTG_HS _REXT
VDD VSS VSS VSS VSS VSS PH12 PG5 PG4 PG3
L PF10 PF9
REG PH11 PH10 PD15 PG2
PC1 PC2 PC3 PB2 PG1 VSS VSS VCAP_1 PH6 PH8 PH9 PD14 PD13
NVREF- PA0 PA4 PC4 PF13 PG0 VDD VDD VDD PE13 PH7 PD12 PD11 PD10
R VDDA PA3 PA7 PB1 PB0 PF11 PF14 PE7 PE10 PE12 PE15 PB10 PB11 PB14 PB15
~~~~

### Count supplement page 60

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
Pin name Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name
B Dedicated BOOT pin
~~~~

### Count supplement page 61

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
-11A21-(2) 1 C9 A2 A3 1 1 PE2 I/O FT -
TRACECLK, SPI4_SCK,
QUADSPI_BK1_IO2, FMC_A23,
-22A12-(2) 2 A10 A1 A2 2 2 PE3 I/O FT - TRACED0, SAI1_SD_B, FMC_A19, EVENTOUT -
-33B13-(2) 3 D9 B1 B2 3 3 PE4 I/O FT -
TRACED1, SPI4_NSS,
SAI1_FS_A, FMC_A20,
-44B24-(2) 4 E8 B2 B3 4 4 PE5 I/O FT -
SPI4_MISO, SAI1_SCK_A,
FMC_A21, EVENTOUT
-55B35-(2) 5 B10 B3 B4 5 5 PE6 I/O FT -
TIM9_CH2, SPI4_MOSI,
SAI1_SD_A, SAI2_MCK_B,
FMC_A22, EVENTOUT
1 6 6 C1 6 1 6 C10 C1 C2 6 6 VBAT S - - - -
- - - D2 7 - - - D2 - - 7 PI8 I/O FT
~~~~

### Count supplement page 62

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
2 7 7 D1 8 2 7 D10 D1 A1 7 8 PC13 I/O FT
3 8 8 E1 9 3 8 E9 E1 B1 8 9
---D311---D3--11 PI9 I/OFT-UART4_RX, CAN1_RX, FMC_D30, EVENTOUT -
- - - E3 12 - - - E3 - - 12 PI10 I/O FT - FMC_D31, EVENTOUT -
- - - E4 13 - - - E4 - - 13 PI11 I/O FT (5) OTG_HS_ULPI_DIR, EVENTOUT WKUP6
---F214---F2--14 VSS S-- - -
- - 10 E2 16 - - - E2 C3 10 16 PF0 I/O FTf - I2C2_SDA, FMC_A0, EVENTOUT -
- - 11 H3 17 - - - H3 C4 11 17 PF1 I/O FTf - I2C2_SCL, FMC_A1, EVENTOUT -
- - 12 H2 18 - - - H2 D4 12 18 PF2 I/O FT - I2C2_SMBA, FMC_A2, EVENTOUT -
- - 13 J2 19 - - - J2 E2 13 19 PF3 I/O FT - FMC_A3, EVENTOUT ADC3_IN9
- - 14 J3 20 - - - J3 E3 14 20 PF4 I/O FT - FMC_A4, EVENTOUT ADC3_IN14
~~~~

### Count supplement page 63

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
- - 15 K3 21 - - - K3 E4 15 21 PF5 I/O FT - FMC_A5, EVENTOUT ADC3_IN15
- 10 16 G2 22 - 10 F9 G2 D2 16 22 VSS S - - - -
TIM10_CH1, SPI5_NSS,
SAI1_SD_B, UART7_RX,
SAI1_MCLK_B, UART7_TX,
SPI5_MISO, SAI1_SCK_B,
- - 21 L2 27 - - - L2 G2 21 27 PF9 I/O FT -
SPI5_MOSI, SAI1_FS_B,
~~~~

### Count supplement page 64

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
6 13 24 H1 30 6 13 H10 H1 E1 24 30 PH1-OSC_OUT I/O FT (6) EVENTOUT OSC_OUT
7 14 25 J1 31 7 14 G9 J1 F1 25 31 NRST I/O RS T -- -
8 15 26 M2 32 8 15 F8 M2 H1 26 32 PC0 I/O FT (5) SAI2_FS_B, OTG_HS_ULPI_STP, FMC_SDNWE, EVENTOUT ADC1_IN10, ADC2_IN10, ADC3_IN10
9 16 27 M3 33 9 16 H9 M3 H2 27 33 PC1 I/O FT - TRACED0, SPI2_MOSI/I2S2_SD, SAI1_SD_A, EVENTOUT
10 17 28 M4 34 10 17 J10 M4 H3 28 34 PC2 I/O FT (5) SPI2_MISO, OTG_HS_ULPI_DIR, FMC_SDNE0, EVENTOUT ADC1_IN12, ADC2_IN12, ADC3_IN12
FMC_SDCKE0, EVENTOUT
12 19 31 M1 37 12 19 K10 M1 J1 31 37 VSSA S - - - -
~~~~

### Count supplement page 65

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
UART4_TX, SAI2_SD_B,
SAI2_MCK_B, EVENTOUT
USART2_TX, SAI2_SCK_B,
SAI2_SCK_B, FMC_SDCKE0,
SAI2_MCK_B, FMC_SDNE0,
---J446---J4--46 PH5 I/OFTf- I2C2_SDA, SPI5_NSS, FMC_SDNWE, EVENTOUT -
~~~~

### Count supplement page 66

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
17 25 37 R2 47 17 25 H7 R2 M2 37 47 PA3 I/O FT (5)
USART2_RX, OTG_HS_ULPI_D0,
SPI1_NSS/I2S1_WS,
SPI3_NSS/I2S3_WS,
FMC_SDNWE, EVENTOUT
24 32 44 N5 54 24 32 H6 N5 J4 44 54 PC4 I/O FT - I2S1_MCK, FMC_SDNE0, EVENTOUT ADC1_IN14, ADC2_IN14
-3345P555-(2) 33 J6 P5 K4 45 55 PC5 I/O FT - FMC_SDCKE0, EVENTOUT ADC1_IN15, ADC2_IN15
~~~~

### Count supplement page 67

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
OTG_HS_ULPI_D1, EVENTOUT
TIM8_CH3N, OTG_HS_ULPI_D2,
27 36 48 M6 58 27 36 K6 M6 J5 48 58 PB2 I/O FT - SAI1_SD_A, SPI3_MOSI/I2S3_SD, QUADSPI_CLK, EVENTOUT -
- - 49 R6 59 - - - R6 M5 49 59 PF11 I/O FT - SPI5_MOSI, SAI2_SD_B, FMC_SDNRAS, EVENTOUT -
- - 50 P6 60 - - - P6 L5 50 60 PF12 I/O FT - FMC_A6, EVENTOUT -
- - 53 N6 63 - - - N6 K5 53 63 PF13 I/O FT - FMC_A7, EVENTOUT -
- - 54 R7 64 - - - R7 M6 54 64 PF14 I/O FT - FMC_A8, EVENTOUT -
- - 55 P7 65 - - - P7 L6 55 65 PF15 I/O FT - FMC_A9, EVENTOUT -
- - 56 N7 66 - - - N7 K6 56 66 PG0 I/O FT - FMC_A10, EVENTOUT -
- - 57 M7 67 - - - M7 J6 57 67 PG1 I/O FT - FMC_A11, EVENTOUT -
QUADSPI_BK2_IO0, FMC_D4,
~~~~

### Count supplement page 68

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
QUADSPI_BK2_IO1, FMC_D5,
QUADSPI_BK2_IO2, FMC_D6,
QUADSPI_BK2_IO3, FMC_D7,
- 41 64 P10 74 -(2) 41 G4 P10 H8 64 74 PE11 I/O FT - TIM1_CH2, SPI4_NSS, SAI2_SD_B, FMC_D8, EVENTOUT -
SAI2_SCK_B, FMC_D9,
SAI2_FS_B, FMC_D10,
SAI2_MCK_B, FMC_D11,,
-4568R1178-(2) 45 F4 R11 M8 68 78 PE15 I/O FT - TIM1_BKIN, FMC_D12, EVENTOUT -
~~~~

### Count supplement page 69

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
TIM12_CH1, FMC_SDNE1,
- - - N12 84 - - - N12 - - 84 PH7 I/O FTf - I2C3_SCL, SPI5_MISO, FMC_SDCKE1, EVENTOUT -
- - - M12 85 - - - M12 - - 85 PH8 I/O FTf - I2C3_SDA, FMC_D16, EVENTOUT -
- - - M13 86 - - - M13 - - 86 PH9 I/O FT - I2C3_SMBA, TIM12_CH2, FMC_D17, EVENTOUT -
- - - L13 87 - - - L13 - - 87 PH10 I/O FT - TIM5_CH1, FMC_D18, EVENTOUT -
- - - L12 88 - - - L12 - - 88 PH11 I/O FT - TIM5_CH2, FMC_D19, EVENTOUT -
- - - K12 89 - - - K12 - - 89 PH12 I/O FT - TIM5_CH3, FMC_D20, EVENTOUT -
~~~~

### Count supplement page 70

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
SPI2_NSS/I2S2_WS,
USART3_CK, OTG_HS_ULPI_D5,
- - - - - 35 53 G2 J15 H11 75 94 OTG_HS_REXT - - - USB HS OTG PHY calibration resistor
TIM12_CH1, SDMMC2_D0,
~~~~

### Count supplement page 71

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
SDMMC2_D1, OTG_HS_DP,
- 55 77 P15 96 - - - P15 L9 79 98 PD8 I/O FT - USART3_TX, FMC_D13, EVENTOUT -
- 56 78 P14 97 - - - P14 K9 80 99 PD9 I/O FT - USART3_RX, FMC_D14, EVENTOUT -
- 57 79 N15 98 - - - N15 J9 81 100 PD10 I/O FT - USART3_CK, FMC_D15, EVENTOUT -
FMC_A16/FMC_CLE, EVENTOUT
FMC_A17/FMC_ALE, EVENTOUT
SAI2_SCK_A, FMC_A18,
~~~~

### Count supplement page 72

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
- 61 85 M14 104 -(2) 61 F1 M14 K11 87 106 PD14 I/O FT - TIM4_CH3, UART8_CTS, FMC_D0, EVENTOUT -
- 62 86 L14 105 -(2) 62 E2 L14 K12 88 107 PD15 I/O FT - TIM4_CH4, UART8_RTS, FMC_D1, EVENTOUT -
- - 87 L15 106 - - - L15 J12 89 108 PG2 I/O FT - FMC_A12, EVENTOUT -
- - 88 K15 107 - - - K15 J11 90 109 PG3 I/O FT - FMC_A13, EVENTOUT -
- - 89 K14 108 - - - K14 J10 91 110 PG4 I/O FT - FMC_A14/FMC_BA0, EVENTOUT -
- - 90 K13 109 - - - K13 H12 92 111 PG5 I/O FT - FMC_A15/FMC_BA1, EVENTOUT -
- - 93 H14 112 - - - H14 G11 93 112 PG8 I/O FT - USART6_RTS, FMC_SDCLK, EVENTOUT -
37 63 96 H15 115 40 63 E1 H15 G12 96 115 PC6 I/O FT -
~~~~

### Count supplement page 73

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
39 65 98 G14 117 42 65 D2 G14 F11 98 117 PC8 I/O FT -
SDMMC1_D0, EVENTOUT
40 66 99 F14 118 43 66 D1 F14 E11 99 118 PC9 I/O FTf -
SDMMC1_D1, EVENTOUT
42 68 101 E15 120 45 68 C3 E15 D12 101 120 PA9 I/O FT -
SAI2_FS_B, CAN1_TX,
47 74 107 F12 126 50 74 A2 F12 G10 107 126 VSS S - - - -
48 75 108 G13 127 51 75 A1 G13 F9 108 127 VDD S - - - -
~~~~

### Count supplement page 74

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
- - - E14 131 - - - E14 - - 131 PI0 I/O FT - TIM5_CH4, SPI2_NSS/I2S2_WS, FMC_D24, EVENTOUT -
SPI1_NSS/I2S1_WS,
SPI3_NSS/I2S3_WS, UART4_RTS,
~~~~

### Count supplement page 75

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
SDMMC1_D2, EVENTOUT
- 81 114 B12 142 56 81 B5 B12 E10 114 142 PD0 I/O FT - CAN1_RX, FMC_D2, EVENTOUT -
USART2_CTS, FMC_CLK,
- 85 118 D10 146 58 85 B6 D10 C9 118 146 PD4 I/O FT - USART2_RTS, FMC_NOE, EVENTOUT -
-86119C11147-(2) 86 A5 C11 B9 119 147 PD5 I/O FT - USART2_TX, FMC_NWE, EVENTOUT -
~~~~

### Count supplement page 76

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
FMC_NWAIT, EVENTOUT
SAI2_FS_B, SDMMC2_D0,
- - 125 B10 153 - - - B10 D8 125 153 PG10 I/O FT - SAI2_SD_B, SDMMC2_D1, FMC_NE3, EVENTOUT -
- - 126 B9 154 - - - B9 C8 126 154 PG11 I/O FT - SDMMC2_D2, FMC_INT, EVENTOUT -
~~~~

### Count supplement page 77

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
- - 132 B7 160 - - - B7 B7 132 160 PG15 I/O FT - USART6_CTS, FMC_SDNCAS, EVENTOUT -
SDMMC2_D2, EVENTOUT
~~~~

### Count supplement page 78

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
60 94 138 D6 166 63 94 A7 D6 D5 138 166 BOOT I B - - VPP
~~~~

### Count supplement page 79

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
~~~~

### Count supplement page 80

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
~~~~

### Count supplement page 81

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
      - These I/Os must not be used as a current source (e.g. to drive an LED).
~~~~

### Count supplement page 82

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
PF1 A1 - - A1
PD11 A16 A16 CLE -
PD12 A17 A17 ALE -
PD15 D1 DA1 D1 D1
~~~~

### Count supplement page 83

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
PD3 CLK CLK - -
PD4 NOE NOE NOE -
PD5 NWE NWE NWE -
PD6 NWAIT NWAIT NWAIT -
PB7 NADV NADV - -
~~~~

### Count supplement page 84

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
PF11 - - - SDNRAS
PG15 - - - SDNCAS
~~~~

### Count supplement page 85

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
ETR ---USART2_ CTS UART4_ TX - SAI2_ SD_B ----EVENT OUT
PA1 - TIM2_ CH2 TIM5_ CH2 -- - -USART2_ RTS UART4_ RX QUADSPI_ BK1_IO3 SAI2_ MCLK_B ----EVENT OUT
PA2 - TIM2_ CH3 TIM5_ CH3 TIM9_ CH1 ---USART2_ TX SAI2_ SCK_B ------EVENT OUT
~~~~

### Count supplement page 86

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
PA11 - TIM1_ CH4 -- - - -USART1_ CTS -CAN1_RXOTG_ FS_DM ----EVENT OUT
PA12 - TIM1_ ETR -- - - -USART1_ RTS SAI2_ FS_B CAN1_TX OTG_ FS_DP ----EVENT OUT
~~~~

### Count supplement page 87

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
Port B
PB0 - TIM1_ CH2N TIM3_ CH3 TIM8_ CH2N ----UART4_ CTS - OTG_HS_ ULPI_D1 ----EVENT OUT
PB2 - - - - - - SAI1_ SD_A SPI3_ MOSI/ I2S3_SD - QUADSPI_ CLK -----EVENT OUT
PB8 - - TIM4_ CH3 TIM10_ CH1 I2C1_ SCL ----CAN1_RXSDMMC2_ D4 - SDMMC 1_D4 --EVENT OUT
~~~~

### Count supplement page 88

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
Port B
PB15 RTC_ REFIN TIM1_ CH3N - TIM8_ CH3N - SPI2_ MOSI/ I2S2_SD ---TIM12_ CH2 SDMMC2_ D1 - OTG_* HS_DP --EVENT OUT
PC0--------SAI2_ FS_B OTG_HS_ DBG[0] OTG_HS_ ULPI_STP - FMC_S DNWE --EVENT OUT
~~~~

### Count supplement page 89

~~~~text
STM32F722xx STM32F723xx Pinouts and pin description
PC9 MCO2 - TIM3_ CH4 TIM8_ CH4 I2C3_ SDA I2S_CKIN - UART5_ CTS - QUADSPI_ BK1_IO0 --SDMMC 1_D1 --EVENT OUT
~~~~

### Count supplement page 90

~~~~text
Pinouts and pin description STM32F722xx STM32F723xx
- USART2_ CTS -- --FMC_ CLK --EVENT OUT
PD4 - - - - - - - USART2_ RTS -- --FMC_ NOE --EVENT OUT
PD5 - - - - - - - USART2_ TX -- --FMC_ NWE --EVENT OUT
NWAIT --EVENT OUT
~~~~

### Count supplement page 91

~~~~text
PD7 - - - - - - - USART2_ CK -- - SDMM C2_C MD FMC_ NE1 --EVENT OUT
ALE
~~~~

### Count supplement page 92

~~~~text
Port E
PE3 TRAC ED0 --- - -SAI1_ SD_B -- - --FMC_ A19 --EVENT OUT
PE6 TRAC ED3 TIM1_ BKIN2 - TIM9_ CH2 - SPI4_ MOSI SAI1_ SD_A -- -SAI2_ MCLK_B - FMC_ A22 --EVENT OUT
~~~~

### Count supplement page 93

~~~~text
Port E
PE11 - TIM1_ CH2 -- -SPI4_ NSS --- -SAI2_ SD_B - FMC_ D8 --EVENT OUT
PE12 - TIM1_ CH3N -- -SPI4_ SCK --- -SAI2_ SCK_B - FMC_ D9 --EVENT OUT
PE13 - TIM1_ CH3 -- -SPI4_ MISO --- -SAI2_ FS_B - FMC_ D10 --EVENT OUT
PE14 - TIM1_ CH4 -- -SPI4_ MOSI --- -SAI2_ MCLK_B - FMC_ D11 --EVENT OUT
Port F
PF1 - - - - I2C2_ SCL ---- - --FMC_ A1 --EVENT OUT
PF6 - - - TIM10_ CH1 - SPI5_ NSS SAI1_ SD_B - UART7_ RX QUADSPI_ BK1_IO3 -----EVENT OUT
~~~~

### Count supplement page 94

~~~~text
Port F
PF7 - - - TIM11_ CH1 - SPI5_ SCK SAI1_ MCLK_B - UART7_ TX QUADSPI_ BK1_IO2 -----EVENT OUT
~~~~

### Count supplement page 96

~~~~text
Port H
~~~~

### Count supplement page 97

~~~~text
Port H
~~~~

### Count supplement page 99

~~~~text
Refer to the product line reference manual for details on the memory mapping as well as the
~~~~

### Count supplement page 100

~~~~text
standard deviation (mean±3σ).
~~~~

### Count supplement page 101

~~~~text
1. The two 2.2 µF ceramic capacitors must be replaced by two 100 nF decoupling capacitors when the
2. The 4.7 µF ceramic capacitor must be connected to one of the VDD pin.
3. VDDA = VDD and VSSA = VSS.
RCs, PLL,
Kernel logic
12 ×  100 nF
+ 1 × 4.7 μF
VSSA
+ 1 μF
100 nF
+ 1 μF
VCAP_1VCAP_22 × 2.2 μF
100 nF
 PHY100 nF
+ 1 μF
PG[9..12], PD[6,7]
Logic
100 nF
+ 1 μF
GP I/Os
Wakeup logicVBAT = 1.65 to 3.6V
Logic
~~~~

### Count supplement page 102

~~~~text
ADC+ 1 μF
100 nF
+ 1 μF
100 nF
2.2 μF
Kernel logic
12 ×  100 nF
+ 1 × 4.7 μF
CAP_1VCAP_22 × 2.2 μF
100 nF
DDSDMMC
PG[9..12], PD[6,7]
PA[11,12], PB[14,15]
100 nF
~~~~

### Count supplement page 104

~~~~text
see Section 6.3.18:
sunk/sourced between two consecutive power supply pins referring to high pin count LQFP packages.
~~~~

### Count supplement page 105

~~~~text
z
~~~~

### Count supplement page 106

~~~~text
(ADC limited to 1.2 M samples)
(ADC limited to 2.4 M samples) 2.4 - 3.6
~~~~

### Count supplement page 107

~~~~text
3. VDD/VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).
~~~~

### Count supplement page 108

~~~~text
3. VDD/VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).
R Leak
~~~~

### Count supplement page 111

~~~~text
All the run-mode current consumption measurements given in this section are performed
~~~~

### Count supplement page 116

~~~~text
UnitTA= 25 °C TA= 85 °C TA= 105 °C
~~~~

### Count supplement page 117

~~~~text
UnitTA= 25 °C TA= 85 °C TA= 105 °C
~~~~

### Count supplement page 118

~~~~text
UnitVDD = 3.6 V
~~~~

### Count supplement page 119

~~~~text
UnitTA = 25 °C TA = 25 °C TA = 85 °C TA = 105 °C
~~~~

### Count supplement page 120

~~~~text
UnitTA =25 °C TA =85 °C TA =105 °C
and LSE in low drive mode 0.57 0.74 1.05 98 244
1. Crystal used: Abracon ABS07-120-32.768 kHz-T with a CL of 6 pF for typical values.
~~~~

### Count supplement page 121

~~~~text
IDD_VBAT (uA)
IDD_VBAT (uA)
~~~~

### Count supplement page 122

~~~~text
IDD_VBAT (uA)
IDD_VBAT (uA)
~~~~

### Count supplement page 123

~~~~text
IDD_VBAT (uA)
~~~~

### Count supplement page 124

~~~~text
ISW is the current sunk by a switching I/O to charge/discharge the capacitive load.
fSW is the I/O switching frequency.
~~~~

### Count supplement page 126

~~~~text
DMA1 3.07 x N + 8.7 2.98 x N + 8.4 2.52 x N + 7.02
DMA2 3.01 x N + 7.98 2.95 x N + 7.95 2.48 x N + 6.69
µA/MHzUSB_OTG_FS 28.7 27.9 23.5
~~~~

### Count supplement page 129

~~~~text
• STM32 MCU is enumerated as a HID device.
~~~~

### Count supplement page 130

~~~~text
fHSE_ext External user clock source frequency(1)
1-50MHz
VHSEH OSC_IN input pin high level voltage 0.7VDD -VDD
VHSEL OSC_IN input pin low level voltage VSS -0.3VDD
tw(HSE)
tw(HSE) OSC_IN high or low time(1) 5- - ns
IL OSC_IN Input leakage current VSS ≤ VIN ≤ VDD --±1µA
~~~~

### Count supplement page 131

~~~~text
fLSE_ext User External clock source frequency(1)
VLSEH OSC32_IN input pin high level voltage 0.7VDD -VDD V
VLSEL OSC32_IN input pin low level voltage VSS -0.3VDD
tw(LSE)
IL OSC32_IN Input leakage current VSS ≤ VIN ≤ VDD --±1µA
STM32F
tf(HSE) tW(HSE)
THSE
ttr(HSE) tW(HSE)
~~~~

### Count supplement page 132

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

### Count supplement page 133

~~~~text
For CL1 and CL2, it is recommended to use high-quality external ceramic capacitors in the
Note: For information on selecting the crystal, refer to the application note AN2867 “Oscillator
resonator oscillator. All the information given in this paragraph are based on
STM32F
controlled
gain
~~~~

### Count supplement page 134

~~~~text
Note: For information on selecting the crystal, refer to the application note AN2867 “Oscillator
tSU (2) start-up time  VDD is stabilized - 2 - s
2. Guaranteed by characterization results. tSU is the start-up time measured from the moment it is enabled (by software) to a stabilized 32.768 kHz oscillation is reached. This value is measured for a standard
OSC32_ OU T
R F
STM32F
gain
~~~~

### Count supplement page 135

~~~~text
tsu(HSI) (2) HSI oscillator startup time - - 2.2 4 µs
tsu(LSI) (3)
~~~~

### Count supplement page 136

~~~~text
Figure 43. LSI deviation versus temperature
Normalized deviation (%)
~~~~

### Count supplement page 137

~~~~text
1. Take care of using the appropriate division factor M to obtain the specified PLL input clock values. The M factor is shared
~~~~

### Count supplement page 138

~~~~text
1. Take care of using the appropriate division factor M to have the specified PLL input clock values.
~~~~

### Count supplement page 139

~~~~text
The frequency modulation period (MODEPER) is given by the equation below:
Equation 2 calculates the increment step (INCSTEP):
With a modulation depth (md) = ±2 % (4 % peak to peak), and PLLN = 240 (in MHz):
md Peak modulation depth 0.25 - 2 %
MODEPER * INCSTEP - - - 215 − 1-
MODEPER round fPLL_IN 4fMod×()⁄[]=
~~~~

### Count supplement page 140

~~~~text
• F0 is fPLL_OUT nominal.
F0
MHzfPLL1_OUT PLL1 output clock(2) --60-
~~~~

### Count supplement page 141

~~~~text
MHzfPLL2_OUT PLL2 output clock(2)
~~~~

### Count supplement page 143

~~~~text
mstERASE128KB Sector (128 Kbytes) erase time -900-
~~~~

### Count supplement page 144

~~~~text
Years1 kcycle(3) at TA = 105 °C 10
~~~~

### Count supplement page 146

~~~~text
frequency deviation).
~~~~

### Count supplement page 147

~~~~text
CMOS and TTL compliant.
Note: For information on GPIO configuration, refer to the application note AN4899 “STM32 GPIO
~~~~

### Count supplement page 149

~~~~text
All I/Os are CMOS and TTL compliant (no software configuration required). Their
source up to ±20 mA (with a relaxed VOL/VOH) except PC13, PC14, PC15 and PI8 which
respect the absolute maximum rating specified in Section 6.2. In particular:
Tested in production  - CMOS requirement VIHmin = 0.7VDD
Tested in production  - CMOS requirement VILmax = 0.3VDD
~~~~

### Count supplement page 150

~~~~text
VVOH (3)
VVOH (3) Output high level voltage for an I/O pin except PC14 IIO = -4 mA 1.7 V ≤ VDD ≤ 3.6V VDD −0.4(5) -
~~~~

### Count supplement page 151

~~~~text
3.6 V --100ns
~~~~

### Count supplement page 152

~~~~text
T
~~~~

### Count supplement page 153

~~~~text
STM32F
~~~~

### Count supplement page 154

~~~~text
Refer to Section 6.3.20: I/O port characteristics for details on the input/output alternate
otherwise TIMxCLK = 4x PCLKx.
~~~~

### Count supplement page 155

~~~~text
VAIN Conversion voltage range(3) -
RADC (2)(4) Sampling switch resistance - 1.5 - 6 κΩ
CADC (2) Internal sample and hold capacitor  --47pF
~~~~

### Count supplement page 156

~~~~text
1. VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).
4. RADC maximum value is given for VDD = 1.7 V, and minimum value for VDD = 3.3 V.
ET Total unadjusted error
EO Offset error ±2 ±3
EG Gain error ±1 ±3
ED Differential linearity error ±1 ±2
EL Integral linearity error ±2 ±3
ET Total unadjusted error
EO Offset error ±1.5 ±2.5
EG Gain error ±1.5 ±4
ED Differential linearity error ±1 ±2
EL Integral linearity error ±1.5 ±3
RAIN k0.5–()
fADC CADC 2
()ln××
~~~~

### Count supplement page 157

~~~~text
Section 6.3.20 does not affect the ADC accuracy.
dBSNR Signal-to-noise ratio 64 65 -
dBSNR Signal-to noise ratio 64 68 -
~~~~

### Count supplement page 158

~~~~text
2. Example of an actual transfer curve.
3. Ideal transfer curve.
4. End point correlation line.
5. ET = Total Unadjusted Error: maximum deviation between the actual and the ideal transfer curves. EO = Offset Error: deviation between the first actual transition and the first ideal one.
EG = Gain Error: deviation between the last ideal transition and the last actual one.
ED = Differential Linearity Error: maximum deviation between actual steps and the ideal one.
correlation line.
2. Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (refer to Table 61: I/O static characteristics). A high Cparasitic value downgrades conversion accuracy. To remedy this, fADC should be reduced.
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
(2n/2n)*VREF+
VSSVSS
~~~~

### Count supplement page 159

~~~~text
STM32
STM32F
~~~~

### Count supplement page 161

~~~~text
VREF+ Reference supply voltage 1.7(1) -3.6VVREF+ ≤ VDDA
RO (2) Impedance output with buffer OFF --15kΩ When the buffer is OFF, the Minimum resistive load between DAC_OUT and VSS to have a 1% accuracy is 1.5 MΩ
(0x1C7) to (0xE38) at VREF+ = 1.7 VDAC_OUT max(2) Higher DAC_OUT voltage with buffer ON --VDDA − 0.2 V
~~~~

### Count supplement page 162

~~~~text
--±3LSBGiven for the DAC in 10-bit at VREF+ = 3.6 V
--±12LSBGiven for the DAC in 12-bit at VREF+ = 3.6 V
-3 6µsCLOAD ≤  50 pF, RLOAD ≥ 5 kΩ
THD(4) Total Harmonic Distortion Buffer ON -- -dBCLOAD ≤  50 pF, RLOAD ≥ 5 kΩ
-- 1MS/sCLOAD ≤  50 pF, RLOAD ≥ 5 kΩ
~~~~

### Count supplement page 163

~~~~text
1. VDDA minimum value of 1.7 V is obtained with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).
R L
C L
~~~~

### Count supplement page 164

~~~~text
• Rp(min)= (VDD - VOL(max))/IOL(max)
Where Rp is the I2C lines pull-up. Refer to Section 6.3.20: I/O port characteristics for the
~~~~

### Count supplement page 165

~~~~text
• Measurement points are done at CMOS levels: 0.5VDD
tsu(NSS) NSS setup time Slave mode, SPI presc = 2 4xTpclk - -
nsth(NSS) NSS hold time Slave mode, SPI presc = 2 2xTpclk - -
tw(SCKH)
tw(SCKL) SCK high and low time Master mode Tpclk-1 Tpclk Tpclk+1
~~~~

### Count supplement page 166

~~~~text
Figure 54. SPI timing diagram - slave mode and CPHA = 0
tsu(MI)
tsu(SI) Slave mode 2 - -
th(MI)
th(SI) Slave mode 1 - -
ta(SO) Data output access time Slave mode 7 9 21
tdis(SO) Data output disable time Slave mode 5 7 12
tv(SO)
tv(MO) Master mode - 2 3
th(SO)
th(MO) Master mode 0 - -
3. Maximum frequency of the slave transmitter is determined by sum of Tv(SO) and Tsu(MI) intervals which has to fit into SCK
Tsu(MI) = 0 while signal Duty(SCK) = 50%.
CPHA=0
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

### Count supplement page 167

~~~~text
Figure 55. SPI timing diagram - slave mode and CPHA = 1
th(SI)
tw(SCKH)
tw(SCKL)
tsu(NSS)
ta(SO) tv(SO)
th(NSS)
tsu(SI)
CPHA=1
CPHA=1
First bit OUT Next bits OUT Last bit OUT
th(SO)
th(MI)
tw(SCKH)
tw(SCKL)
tsu(MI)
tv(MO) th(MO)
~~~~

### Count supplement page 168

~~~~text
tv(WS) WS valid time Master mode - 3
th(WS) WS hold time Master mode 0 -
tsu(WS) WS setup time Slave mode 5 -
th(WS) WS hold time Slave mode 2 -
tsu(SD_MR)
tsu(SD_SR) Slave receiver 2.5 -
th(SD_MR)
th(SD_SR) Slave receiver 2 -
tv(SD_ST)
tv(SD_MT) Master transmitter (after enable edge) - 3
th(SD_ST)
th(SD_MT) Master transmitter (after enable edge) 0 -
~~~~

### Count supplement page 169

~~~~text
1. LSB transmit/receive of the previously transmitted byte. No LSB transmit/receive is sent before the first
tw(CKH) tw(CKL)
tsu(WS) tv(SD_ST) th(SD_ST)
th(WS)
tsu(SD_SR) th(SD_SR)
tw(CKH)
tw(CKL)
tsu(SD_MR)
tv(SD_MT) th(SD_MT)
th(WS)
th(SD_MR)
tv(WS)
~~~~

### Count supplement page 170

~~~~text
tv(FS) FS valid time
tsu(FS) FS setup time Slave mode 1 -
th(FS) FS hold time
tsu(SD_A_MR)
tsu(SD_B_SR) Slave receiver 2.5 -
th(SD_A_MR)
th(SD_B_SR) Slave receiver 0.5 -
tv(SD_B_MT) Data output valid time
th(SD_B_ST) Data output hold time Slave transmitter (after enable edge) 5 -
tv(SD_A_MT) Data output valid time
th(SD_A_MT) Data output hold time Master transmitter (after enable edge) 7.5 -
~~~~

### Count supplement page 171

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

### Count supplement page 173

~~~~text
CL = 50 pF 420ns
VCRS Output signal crossover voltage - 1.3 2.0 V
Cross over
~~~~

### Count supplement page 174

~~~~text
tSTEADY Time to reach the steady state frequency and duty cycle after the first transition --1.4ms
~~~~

### Count supplement page 176

~~~~text
• DataSetupTime = 0x1 (except for asynchronous NWAIT mode, DataSetupTime = 0x5)
µAIDP_SINK D+ sink current - 25 - 175
~~~~

### Count supplement page 177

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

### Count supplement page 178

~~~~text
tw(NE) FMC_NE low time 2Thclk -1 2Thclk +1
tv(NOE_NE) FMC_NEx low to FMC_NOE low 0 0.5
tw(NOE) FMC_NOE low time 2Thclk -1 2Thclk +1
th(NE_NOE) FMC_NOE high to FMC_NE high hold time 0 -
tv(A_NE) FMC_NEx low to FMC_A valid - 0.5
th(A_NOE) Address hold time after FMC_NOE high 0 -
tv(BL_NE) FMC_NEx low to FMC_BL valid - 0.5
th(BL_NOE) FMC_BL hold time after FMC_NOE high 0 -
tsu(Data_NE) Data to FMC_NEx high setup time Thclk -1.5 -
tsu(Data_NOE) Data to FMC_NOEx high setup time Thclk -1.5 -
th(Data_NOE) Data hold time after FMC_NOE high 0 -
th(Data_NE) Data hold time after FMC_NEx high 0 -
tv(NADV_NE) FMC_NEx low to FMC_NADV low - 0
tw(NADV) FMC_NADV low time - Thclk -0.5
Table 94. Asynchronous non-multiplexed SRAM/PSRAM/NOR read - NWAIT
tw(NE) FMC_NE low time 7Thclk +1 7Thclk +1
tw(NOE) FMC_NWE low time 5Thclk -1 5Thclk +1
tw(NWAIT) FMC_NWAIT low time Thclk -0.5 -
tsu(NWAIT_NE) FMC_NWAIT valid before FMC_NEx high 5Thclk +1.5 -
th(NE_NWAIT) FMC_NEx hold time after FMC_NWAIT invalid 4Thclk +1 -
~~~~

### Count supplement page 179

~~~~text
1. Mode 2/B, C and D only. In Mode 1, FMC_NADV is not used.
tw(NE) FMC_NE low time 3Thclk +1 3Thclk +1
tv(NWE_NE) FMC_NEx low to FMC_NWE low Thclk - 0.5 Thclk +0.5
tw(NWE) FMC_NWE low time Thclk - 1.5 Thclk +0.5
th(NE_NWE) FMC_NWE high to FMC_NE high hold time Thclk -
tv(A_NE) FMC_NEx low to FMC_A valid - 0
th(A_NWE) Address hold time after FMC_NWE high Thclk - 0.5 -
tv(BL_NE) FMC_NEx low to FMC_BL valid - 0.5
th(BL_NWE) FMC_BL hold time after FMC_NWE high Thclk - 0.5 -
tv(Data_NE) Data to FMC_NEx low to Data valid - Thclk +1.5
th(Data_NWE) Data hold time after FMC_NWE high Thclk +0.5 -
tv(NADV_NE) FMC_NEx low to FMC_NADV low - 0
tw(NADV) FMC_NADV low time - Thclk - 0.5
NBL
FMC_NBL[1:0]
tv(BL_NE)
th(Data_NWE)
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

### Count supplement page 180

~~~~text
tw(NE) FMC_NE low time 8Thclk -1 8Thclk +1
tw(NWE) FMC_NWE low time 6Thclk -1.5 6Thclk +0.5
th(NE_NWAIT) FMC_NEx hold time after FMC_NWAIT invalid 4Thclk + 2 -
NBL
FMC_ NBL[1:0]
FMC_ AD[15:0]
th(Data_NE)
FMC_NADV
tw(NADV)
th(AD_NADV)
tw(NE)
tv(NOE_NE) th(NE_NOE)
th(A_NOE)
th(BL_NOE)
tsu(Data_NOE) th(Data_NOE)
th(NE_NWAIT)
~~~~

### Count supplement page 181

~~~~text
th(NE_NOE) FMC_NOE high to FMC_NE high hold time 0 -
th(AD_NADV) FMC_AD(address) valid hold time after FMC_NADV high) Thclk +0.5 -
nstw(NOE) FMC_NWE low time 5Thclk -1.5 8Thclk +0.5
~~~~

### Count supplement page 182

~~~~text
th(AD_NADV) FMC_AD(adress) valid hold time after FMC_NADV high) Thclk +0.5 -
NBL
FMC_ NBL[1:0]
FMC_ AD[15:0]
th(AD_NADV)
~~~~

### Count supplement page 183

~~~~text
• CL = 30 pF on data and address lines. CL = 10 pF on FMC_CLK unless otherwise
–For 2.7 V≤ VDD≤ 3.6 V, maximum FMC_CLK = 108 MHz at CL=20 pF or 90 MHz at
CL=30 pF (on FMC_CLK).
–For 1.71 V≤ VDD<2.7 V, maximum FMC_CLK = 70 MHz at CL=10 pF (on FMC_CLK).
nstw(NWE) FMC_NWE low time 7Thclk -0.5 7Thclk + 0.5
~~~~

### Count supplement page 184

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

### Count supplement page 185

~~~~text
td(CLKL-NExL) FMC_CLK low to FMC_NEx low (x=0..2) - 2
td(CLKH_NExH) FMC_CLK high to FMC_NEx high (x= 0…2) Thclk + 0.5 -
td(CLKL-NADVL) FMC_CLK low to FMC_NADV low - 1
td(CLKL-NADVH) FMC_CLK low to FMC_NADV high 0 -
td(CLKL-AV) FMC_CLK low to FMC_Ax valid (x=16…25) - 3
td(CLKH-AIV) FMC_CLK high to FMC_Ax invalid (x=16…25) Thclk -
td(CLKL-NOEL) FMC_CLK low to FMC_NOE low - 2
td(CLKH-NOEH) FMC_CLK high to FMC_NOE high Thclk - 0.5 -
td(CLKL-ADV) FMC_CLK low to FMC_AD[15:0] valid - 2
td(CLKL-ADIV) FMC_CLK low to FMC_AD[15:0] invalid 0 -
tsu(ADV-CLKH) FMC_A/D[15:0] valid data before FMC_CLK high 1.5 -
th(CLKH-ADV) FMC_A/D[15:0] valid data after FMC_CLK high 3 -
tsu(NWAIT-CLKH) FMC_NWAIT valid before FMC_CLK high 3 -
th(CLKH-NWAIT) FMC_NWAIT valid after FMC_CLK high 2 -
~~~~

### Count supplement page 186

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

### Count supplement page 187

~~~~text
td(CLKL-NExL) FMC_CLK low to FMC_NEx low (x=0..2) - 2
td(CLKH-NExH) FMC_CLK high to FMC_NEx high (x= 0…2) Thclk +0.5 -
td(CLKL-NADVL) FMC_CLK low to FMC_NADV low - 1
td(CLKL-NADVH) FMC_CLK low to FMC_NADV high 0 -
td(CLKL-AV) FMC_CLK low to FMC_Ax valid (x=16…25) - 3
td(CLKH-AIV) FMC_CLK high to FMC_Ax invalid (x=16…25) Thclk -
td(CLKL-NWEL) FMC_CLK low to FMC_NWE low - 1.5
t(CLKH-NWEH) FMC_CLK high to FMC_NWE high Thclk +0.5 -
td(CLKL-ADV) FMC_CLK low to FMC_AD[15:0] valid - 3
td(CLKL-ADIV) FMC_CLK low to FMC_AD[15:0] invalid 0 -
td(CLKL-DATA) FMC_A/D[15:0] valid data after FMC_CLK low - 3
td(CLKL-NBLL) FMC_CLK low to FMC_NBL low - 2
td(CLKH-NBLH) FMC_CLK high to FMC_NBL high Thclk +0.5 -
tsu(NWAIT-CLKH) FMC_NWAIT valid before FMC_CLK high 2 -
th(CLKH-NWAIT) FMC_NWAIT valid after FMC_CLK high 3 -
~~~~

### Count supplement page 188

~~~~text
td(CLKH-NExH) FMC_CLK high to FMC_NEx high (x= 0…2) Thclk +0.5 -
td(CLKL-NADVL) FMC_CLK low to FMC_NADV low - 0.5
td(CLKL-NADVH) FMC_CLK low to FMC_NADV high 0 -
td(CLKL-AV) FMC_CLK low to FMC_Ax valid (x=16…25) - 3
td(CLKH-AIV) FMC_CLK high to FMC_Ax invalid (x=16…25) Thclk -
td(CLKL-NOEL) FMC_CLK low to FMC_NOE low - 2
td(CLKH-NOEH) FMC_CLK high to FMC_NOE high Thclk -0.5 -
tsu(DV-CLKH) FMC_D[15:0] valid data before FMC_CLK high 1.5 -
th(CLKH-DV) FMC_D[15:0] valid data after FMC_CLK high 3 -
t(NWAIT-CLKH) FMC_NWAIT valid before FMC_CLK high 3 -
tsu(DV-CLKH) th(CLKH-DV)
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
tsu(NWAITV-CLKH) t h(CLKH-NWAITV)
tsu(NWAITV-CLKH) th(CLKH-NWAITV)
~~~~

### Count supplement page 189

~~~~text
tsu(NWAITV-CLKH)
th(CLKH-NWAITV)
FMC_NBL
~~~~

### Count supplement page 191

~~~~text
td(ALE-NOE) FMC_ALE valid before FMC_NOE low - 3Thclk +1.5
th(NOE-ALE) FMC_NWE high to FMC_ALE invalid 4Thclk - 2 -
FMC_NOE (NRE)
FMC_D[y:0]
FMC_NOE (NRE)
FMC_D[y:0]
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
td(SDCLKL_Add) Address valid time - 1.5
td(SDCLKL- SDNE) Chip select valid time - 1.5
th(SDCLKL_SDNE) Chip select hold time 0.5 -
~~~~

### Count supplement page 195

~~~~text
Row n Col1
td(SDCLKL_NRAS)
td(SDCLKL_NCAS) th(SDCLKL_NCAS)
th(SDCLKL_NRAS)
~~~~

### Count supplement page 197

~~~~text
tw(CKH) Quad-SPI clock high
tw(CKL) t(CK)/2 - 0.5 - t(CK)/2 + 0.5
MHz1.8 V<VDD<3.6 V CL=15 pF --80
tw(CKH)
tw(CKL) t(CK)/2 - 0.5 - t(CK)/2 + 0.5
~~~~

### Count supplement page 198

~~~~text
tsr(IN) thr(IN)
~~~~

### Count supplement page 199

~~~~text
tOVD tOHD
~~~~

### Count supplement page 201

~~~~text
STM32F722xx STM32F723xx Package information
7 Package information
and microprocessors” (TN1433) available on www.st.com, for the location of pin 1 / ball A1
as well as the location and orientation of the marking areas versus pin 1 / ball A1.
Parts marked as “ES”, “E” or accompanied by an engineering sample notification letter, are
A WLCSP simplified marking example (if any) is provided in the corresponding package
information subsection.
~~~~

### Count supplement page 202

~~~~text
Package information STM32F722xx STM32F723xx
7.2 LQFP64 package information (5W)
E 1/4
aaa C A-B D
4x N/4 TIPS
bbb H A-B D 4x
(13) (N – 4)x e
A2 A1 (12) b ddd C A-B D ccc
E 1/4
E1 E
AA
5W_LQFP64_ME_V1
BOTTOM VIEW
TOP VIEW
GAUGE PLANE
H
L
R1
R2
BASE METAL
~~~~

### Count supplement page 203

~~~~text
A1(12) 0.05 - 0.15 0.0020 - 0.0059
E(4) 12.00 BSC 0.4724 BSC
E1(2)(5) 10.00 BSC 0.3937 BSC
e 0.50 BSC 0.1970 BSC
L 0.45 0.60 0.75 0.0177 0.0236 0.0295
aaa(1) 0.20 0.0079
bbb(1) 0.20 0.0079
ccc(1) 0.08 0.0031
ddd(1) 0.08 0.0031
~~~~

### Count supplement page 204

~~~~text
2. The Top package body size may be smaller than the bottom package size by as much
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at seating datum plane C.
5. Dimensions D1 and E1 do not include mold flash or protrusions. Allowable mold flash
or protrusions is “0.25 mm” per side. D1 and E1 are Maximum plastic body size
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
12. A1 is defined as the distance from the seating plane to the lowest point on the package
13. “N” is the number of terminal positions for the specified body size.
~~~~

### Count supplement page 205

~~~~text
7.3 VFQFPN68 package information (B029)
This VFQFPN is a 68 pins, 8 x 8 mm, 0.4 mm pitch, very thin fine pitch quad flat package.
2. The pin #1 identifier must be existed on the top surface of the package by using indentation mark or other
B029_VFQFPN68_ME_V2
BOTTOM VIEW
Terminal 1
indicator e
ddd
(See FIG.2)
e
E
A A(see FIG.2)
X4
aaa C
eee C
Seating plane
Seating plane
2xR b
L
DETAIL C
~~~~

### Count supplement page 206

~~~~text
E 8.00 BSC 0.3150 BSC
e 0.40 BSC 0.0157 BSC
aaa 0.10 0.0039
bbb 0.07 0.0028
ccc 0.10 0.0039
ddd 0.05 0.0020
eee 0.08 0.0031
fff 0.10 0.0039
B029_VFQFPN68_FP_V2
~~~~

### Count supplement page 207

~~~~text
OS_LQFP100_ME_V1
Base metal
Bottom view
~~~~

### Count supplement page 208

~~~~text
3. The profile height, A, is the distance from the seating plane to the highest point on the package. It is
e(8) 0.50 BSC 0.0197 BSC
E(7)(8) 16.00 BSC 0.6299 BSC
aaa(14) 0.20 0.0079
ccc(14) 0.08 0.0031
ddd(14) 0.08 0.0031
~~~~

### Count supplement page 209

~~~~text
9. Top package body size may be smaller than the bottom package size by as much as 0.15 mm.
0.25  mm per side. D1 and E1 are maximum plastic body size dimensions including mold mismatch.
11. Dimensions D2 and E2 show the maximum exposed metal area on the package surface where the
OS_LQFP100_FP_V1
~~~~

### Count supplement page 210

~~~~text
7.5 LQFP144 package information (1A)
E 1/4
BOTTOM VIEW
ddd C A-B D0.05 (12) A1A2
(N-4)x e
1A_LQFP144_ME_V2
E 1/4
E1 E
AA
~~~~

### Count supplement page 211

~~~~text
E(4) 22.00 BSC 0.8661 BSC
~~~~

### Count supplement page 212

~~~~text
6. Details of pin 1 identifier are optional but must be located within the zone indicated.
~~~~

### Count supplement page 213

~~~~text
1A_LQFP144_FP
~~~~

### Count supplement page 214

~~~~text
7.6 LQFP176 package information (1T)
aaa C A-BD
ddd C A-BDb ccc C
1T_LQFP176_ME_V2
~~~~

### Count supplement page 217

~~~~text
1T_FP_V1
~~~~

### Count supplement page 218

~~~~text
A0AS_ME_V2
Y
Z
ddd Z
eee Z Y X
fff
M Z
A3A4
~~~~

### Count supplement page 219

~~~~text
Table 121. UFBGA144 recommended PCB design rules (0.50 mm pitch BGA)
Dpad 0.280 mm
Dsm 0.370 mm typ. (depends on the soldermask registration tolerance)
BGA_WLCSP_FT_V1
Dsm
Dpad
~~~~

### Count supplement page 220

~~~~text
A0E7_ME_V10
A1A
~~~~

### Count supplement page 221

~~~~text
Dpad 0.300 mm
Dsm 0.400 mm typ. (depends on the soldermask registration tolerance)
BGA_WLCSP_FT_V1
~~~~

### Count supplement page 222

~~~~text
1. Dimension is measured at the maximum bump diameter parallel to primary datum Z.
A084_WLCSP100_ME_V1
DETAIL A
DETAIL A
X Y
~~~~

### Count supplement page 223

~~~~text
N100
BGA_WLCSP_FT_V1
~~~~

### Count supplement page 225

~~~~text
• PD max is the sum of PINT max and PI/O max (PD max = PINT max + PI/Omax),
PI/O max = Σ (VOL × IOL) + Σ((VDD – VOH) × IOH),
~~~~

### Count supplement page 226

~~~~text
For a list of available options (such as speed or package) or for further information on any
Example: STM32 F 722 V C T 6 xxx
722 = STM32F722xx, no OTG PHY HS
723 = STM32F723xx, with OTG PHY HS
Y = WLCSP
6 = Industrial temperature range, –40 to 85 °C.
~~~~
