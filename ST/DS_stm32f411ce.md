![Image](DS_stm32f411ce_artifacts/image_000000_07a739a22ce973140106266a00b789a908a4bf46b26e96b077b8eba029e978ce.png)

## STM32F411xC STM32F411xE

Arm ® Cortex ® -M4 32b MCU+FPU, 125 DMIPS, 512KB Flash, 128KB RAM, USB OTG FS, 11 TIMs, 1 ADC, 13 comm. interfaces

Datasheet - production data

![Image](DS_stm32f411ce_artifacts/image_000001_c421a5d1ee9f95529acaa1edaadee82094383d9982e55f30219fee9683d5d164.png)

timers (independent and window) and a SysTick timer

- Debug mode
- Serial wire debug (SWD) &amp; JTAG interfaces
- Cortex®-M4 Embedded Trace Macrocell™
- Up to 81 I/O ports with interrupt capability
- Up to 78 fast I/Os up to 100 MHz
- Up to 77 5 V-tolerant I/Os
- Up to 13 communication interfaces
- Up to 3 x I 2 C interfaces (SMBus/PMBus)
- Up to 3 USARTs (2 x 12.5 Mbit/s, 1 x 6.25 Mbit/s), ISO 7816 interface, LIN, IrDA, modem control)
- Up to 5 SPI/I2Ss (up to 50 Mbit/s, SPI, or I2S audio protocol), SPI2 and SPI3 with muxed full-duplex I 2 S to achieve audio class accuracy via internal audio PLL or external clock
- SDIO interface (SD/MMC/eMMC)
- Advanced connectivity: USB 2.0 full-speed device/host/OTG controller with on-chip PHY
- CRC calculation unit
- 96-bit unique ID
- RTC: subsecond accuracy, hardware calendar
- All packages are ECOPACK2 compliant

Table 1. Device summary

| Reference   | Part number                           |
|-------------|---------------------------------------|
| STM32F411xC | STM32F411CC, STM32F411RC, STM32F411VC |
| STM32F411xE | STM32F411CE, STM32F411RE, STM32F411VE |

## Features

- Includes ST state-of-the-art patented technology
- Dynamic efficiency line with BAM (Batch acquisition mode)
- 1.7 V to 3.6 V power supply
- - 40°C to 85/105/125 °C temperature range
- Core: Arm ® 32-bit Cortex ® -M4 CPU with FPU, adaptive real-time accelerator (ART Accelerator) allowing 0-wait state execution from flash memory, frequency up to 100 MHz, memory protection unit, 125 DMIPS/1.25 DMIPS/MHz (Dhrystone 2.1), and DSP instructions
- Memories
- Up to 512 Kbytes of flash memory
- 128 Kbytes of SRAM
- Clock, reset, and supply management
- 1.7 V to 3.6 V application supply and I/Os
- POR, PDR, PVD, and BOR
- 4-to-26 MHz crystal oscillator
- Internal 16 MHz factory-trimmed RC
- 32 kHz oscillator for RTC with calibration
- Internal 32 kHz RC with calibration
- Power consumption
- Run: 100 µA/MHz (peripheral off)
- Stop (Flash in Stop mode, fast wakeup time): 42 µA typical at 25 °C; 65 µA max at 25 °C
- Stop (Flash in Deep power down mode, slow wakeup time): down to 9 µA at 25 °C; 28 µA max at 25 °C
- Standby: 1.8 µA at 25 °C / 1.7 V without RTC; 11 µA at 85 °C at 1.7 V
- VBAT supply for RTC: 1 µA at 25 °C
- 1×12-bit, 2.4 MSPS A/D converter: up to 16 channels
- General-purpose DMA: 16-stream DMA controllers with FIFOs and burst support
- Up to 11 timers: up to six 16-bit, two 32-bit timers up to 100 MHz, each with up to four IC/OC/PWM or pulse counter and quadrature (incremental) encoder input, two watchdog

## Application

- Motor drive and application control
- Medical equipment
- Industrial applications: PLC, inverters, circuit breakers
- Printers, and scanners
- Alarm systems, video intercom, and HVAC
- Home audio appliances
- Mobile phone sensor hub

![Image](DS_stm32f411ce_artifacts/image_000002_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## Contents

|   1 | Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                 | . . . . . . . . 11         |
|-----|---------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------|
|   2 | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . . . . . 12               |
|     | 2.1                                                                                               | Compatibility with STM32F4 series . . . . . . . . . . . . . . . . . . .                                                    | . . . . . . . . . . 14     |
|   3 | Functional overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | . .                                                                                                                        | . . . . . . . . . 17       |
|     | 3.1                                                                                               | Arm ® Cortex ® -M4 with FPU core with embedded flash memory and SRAM . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . 17     |
|     | 3.2                                                                                               | Adaptive real-time memory accelerator (ART Accelerator) .                                                                  | . . . . . . . . . . 17     |
|     | 3.3                                                                                               | Batch acquisition mode (BAM) . . . . . . . . . . . . . . . . . . . . . . .                                                 | . . . . . . . . . . 17     |
|     | 3.4                                                                                               | Memory protection unit . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                           | . . . . . . . . . . 18     |
|     | 3.5                                                                                               | Embedded flash memory . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | . . . . . . . . . . 18     |
|     | 3.6                                                                                               | CRC (cyclic redundancy check) calculation unit . . . . . . . . .                                                           | . . . . . . . . . . 18     |
|     | 3.7                                                                                               | Embedded SRAM . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                            | . . . . . . . . . . 18     |
|     | 3.8                                                                                               | Multi-AHB bus matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                           | . . . . . . . . . . 19     |
|     | 3.9                                                                                               | DMA controller (DMA) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                             | . . . . . . . . . . 19     |
|     | 3.10                                                                                              | Nested vectored interrupt controller (NVIC) . . . . . . . . . . . . .                                                      | . . . . . . . . . . 20     |
|     | 3.11                                                                                              | External interrupt/event controller (EXTI) . . . . . . . . . . . . . . .                                                   | . . . . . . . . . . 20     |
|     | 3.12                                                                                              | Clocks and startup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                         | . . . . . . . . . . 20     |
|     | 3.13                                                                                              | Boot modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . 21     |
|     | 3.14                                                                                              | Power supply schemes . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                               | . . . . . . . . . . 21     |
|     | 3.15                                                                                              | Power supply supervisor . . . . . . . . . . . . . . . . . . . . . . . . . . .                                              | . . . . . . . . . . 22     |
|     |                                                                                                   | 3.15.1 Internal reset ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . . . 22 |
|     |                                                                                                   | 3.15.2 Internal reset OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                        | . . . . . . . . . . . . 22 |
|     | 3.16                                                                                              | Voltage regulator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                        | . . . . . . . . . . 23     |
|     |                                                                                                   | 3.16.1 Regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                      | . . . . . . . . . . . . 23 |
|     |                                                                                                   | 3.16.2 Regulator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                           | . . . . . . . . . . . . 23 |
|     |                                                                                                   | OFF 3.16.3 Regulator ON/OFF and internal power supply supervisor                                                           | availability . . 26        |
|     | 3.17                                                                                              | Real-time clock (RTC) and backup registers . . . . . . . . . . . .                                                         | . . . . . . . . . . 26     |
|     | 3.18                                                                                              | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . 27     |
|     | 3.19                                                                                              | Low-power modes VBAT operation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                       | . . . . . . . . . . 27     |
|     | 3.20                                                                                              | Timers and watchdogs . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                             | . . . . . . . . . . 28     |

![Image](DS_stm32f411ce_artifacts/image_000003_94e3ca3371b940c1b0effe895103bc744a32725bda3c833e2815732b545181b7.png)

6

4

5

6

|                                                                                              | 3.20.1                                                                                       | Advanced-control timers (TIM1) . . . . . . . . . . . . . . . . . . . . . . . .               | . . . . . . 28   |
|----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|------------------|
|                                                                                              | 3.20.2                                                                                       | General-purpose timers (TIMx) . . . . . . . . . . . . . . . . . . . . . . . . .              | . . . . . . 29   |
|                                                                                              | 3.20.3                                                                                       | Independent watchdog . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . 29   |
|                                                                                              | 3.20.4                                                                                       | Window watchdog . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . 29   |
|                                                                                              | 3.20.5                                                                                       | SysTick timer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . 30   |
| 3.21                                                                                         | Inter-integrated circuit interface (I2C) . . . . . . . . . . . . . . . .                     | . . . . . . .                                                                                | . . . . . 30     |
| 3.22                                                                                         | Universal synchronous/asynchronous receiver transmitters (USART)                             | Universal synchronous/asynchronous receiver transmitters (USART)                             | . . 30           |
| 3.23                                                                                         | Serial peripheral interface (SPI) . . . . . . .                                              | . . . . . . . . . . . . . . . . . . . .                                                      | . . . . . 31     |
| 3.24                                                                                         | Inter-integrated sound (I 2 S) . . . . .                                                     | . . . . . . . . . . . . . . . . . . . . . . . . .                                            | . . . . . 31     |
| 3.25                                                                                         | Audio PLL (PLLI2S) . . . . . . .                                                             | . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                    | . . . . . 31     |
| 3.26                                                                                         | Secure digital input/output interface (SDIO) . . . . . . . . . . . . . . . .                 | . .                                                                                          | . . . . . 32     |
| 3.27                                                                                         | Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . .                         | . .                                                                                          | . . . . . 32     |
| 3.28                                                                                         | General-purpose input/outputs (GPIOs) . . . . . . . . . . . . . . . . .                      | . . . .                                                                                      | . . . . . 32     |
| 3.29                                                                                         | Analog-to-digital converter (ADC) . . . . .                                                  | . . . . . . . . . . . . . . . . . . . .                                                      | . . . . . 33     |
| 3.30                                                                                         | Temperature sensor . . . . . . . .                                                           | . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                      | . . . . . 33     |
| 3.31                                                                                         | Serial wire JTAG debug port (SWJ-DP) . . . . . . .                                           | . . . . . . . . . . . . . .                                                                  | . . . . . 33     |
| 3.32                                                                                         | Embedded Trace Macrocell™ . . . . .                                                          | . . . . . . . . . . . . . . . . . . . . . . .                                                | . . . . . 33     |
| Pinouts and pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | Pinouts and pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | .                                                                                            | . . . . 34       |
| Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . 54       |
| Electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                 | Electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                 | . . . . . . .                                                                                | . . . . 58       |
| 6.1                                                                                          | Parameter conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . . . . .                                                                                    | . . . . . 58     |
| 6.1                                                                                          | 6.1.1                                                                                        | Minimum and maximum values . . . . . . . . . . . . . . . . . . . . . . . . .                 | . . . . . . 58   |
| 6.1                                                                                          | 6.1.2                                                                                        | Typical values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . 58   |
| 6.1                                                                                          | 6.1.3                                                                                        | Typical curves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . 58   |
| 6.1                                                                                          | 6.1.4                                                                                        | Loading capacitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . 58   |
| 6.1                                                                                          | 6.1.5                                                                                        | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . 59   |
| 6.1                                                                                          | 6.1.6                                                                                        | Power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . 60   |
| 6.1                                                                                          | 6.1.7                                                                                        | Current consumption measurement . . . . . . . . . . . . . . . . . . . . .                    | . . . . . . 61   |
| 6.2                                                                                          | Absolute maximum ratings . . . . . . . .                                                     | . . . . . . . . . . . . . . . . . . . . . . .                                                | . . . . . 61     |
| 6.3                                                                                          | Operating conditions . . . . . . . .                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . .                                        | . . . . . 63     |
| 6.3                                                                                          | 6.3.1                                                                                        | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . 63   |
| 6.3                                                                                          | 6.3.2                                                                                        | VCAP_1/VCAP_2 external capacitors . . . . . . . . . . . . . . . . . . . .                    | . . . . . . 65   |
| 6.3                                                                                          | 6.3.3                                                                                        | Operating conditions at power-up/power-down (regulator ON) .                                 | . . . . . . 66   |

![Image](DS_stm32f411ce_artifacts/image_000004_cd7dfa519782ab19b6c6359ab8744ef93d2c3fd5570eb6ac548b4c4d055b254a.png)

|            |                                                                                     | 6.3.4                                                                               | Operating conditions at power-up / power-down (regulator OFF) . . .                                                 | . . 66   |
|------------|-------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|----------|
|            |                                                                                     | 6.3.5                                                                               | Embedded reset and power control block characteristics . . . . . . . . .                                            | . . 67   |
|            |                                                                                     | 6.3.6                                                                               | Supply current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . . 68   |
|            |                                                                                     | 6.3.7                                                                               | Wakeup time from low-power modes . . . . . . . . . . . . . . . . . . . . . . . . .                                  | . . 82   |
|            |                                                                                     | 6.3.8                                                                               | External clock source characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                             | . . 83   |
|            |                                                                                     | 6.3.9                                                                               | Internal clock source characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                             | . . 87   |
|            |                                                                                     | 6.3.10                                                                              | PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   | . . 89   |
|            |                                                                                     | 6.3.11                                                                              | PLL spread spectrum clock generation (SSCG) characteristics . . . .                                                 | . . 91   |
|            |                                                                                     | 6.3.12                                                                              | Memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . . 92   |
|            |                                                                                     | 6.3.13                                                                              | EMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | . . 94   |
|            |                                                                                     | 6.3.14                                                                              | Absolute maximum ratings (electrical sensitivity) . . . . . . . . . . . . . . .                                     | . . 96   |
|            |                                                                                     | 6.3.15                                                                              | I/O current injection characteristics . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . . 97   |
|            |                                                                                     | 6.3.16                                                                              | I/O port characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . . 98   |
|            |                                                                                     | 6.3.17                                                                              | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . 104    |
|            |                                                                                     | 6.3.18                                                                              | TIM timer characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                       | . 105    |
|            |                                                                                     | 6.3.19                                                                              | Communications interfaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . 105    |
|            |                                                                                     | 6.3.20                                                                              | 12-bit ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . 114    |
|            |                                                                                     | 6.3.21                                                                              | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . . . .                              | . 120    |
|            |                                                                                     | 6.3.22                                                                              | VBAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . 121    |
|            |                                                                                     | 6.3.23                                                                              | Embedded reference voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . 121    |
|            |                                                                                     | 6.3.24                                                                              | SD/SDIO MMC/eMMC card host interface (SDIO) characteristics . .                                                     | . 122    |
|            |                                                                                     | 6.3.25                                                                              | RTC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | . 124    |
| 7          | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . .                                                                                                       | 125      |
|            | 7.1                                                                                 | Device marking . . . . . . . . . .                                                  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                   | . 125    |
|            | 7.2                                                                                 | WLCSP49 package information (A0ZV) . . . . . . . . . . . . . . . . . .              | . . . . . .                                                                                                         | . 126    |
|            | 7.3                                                                                 | UFQFPN48 package information (A0B9) . . . . . . . . . . .                           | . . . . . . . . . . . .                                                                                             | . 129    |
|            | 7.4                                                                                 | LQFP64 package information (5W) .                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . 131    |
|            | 7.5                                                                                 | LQFP100 package information (1L) . . .                                              | . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . 134    |
|            | 7.6                                                                                 | UFBGA100 package information (A0C2) . . . . .                                       | . . . . . . . . . . . . . . . . . .                                                                                 | . 137    |
|            | 7.7                                                                                 | Thermal characteristics . .                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                 | . 140    |
|            |                                                                                     | 7.7.1                                                                               | Reference document . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . 140    |
| 8 Appendix | Ordering information . . . . . A                                                    | Recommendations                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . when using the internal reset OFF . . . . . . . . | 141 142  |

![Image](DS_stm32f411ce_artifacts/image_000005_72ab0c7c72814c1df5babfe50f2f324168d00c053bf7c5bba4ca5413cb5f8eb2.png)

6

| A.1                                                                                                      | . . . . .                                                                                                | Operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 142   |
|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Appendix B                                                                                               | Application block diagrams .                                                                             | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143                                    |
| B.1                                                                                                      | USB OTG Full Speed (FS) interface solutions                                                              | . . . . . . . . . . . . . . . . . . . . 143                                                      |
| B.2                                                                                                      | Sensor Hub application example . .                                                                       | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145                                    |
| B.3                                                                                                      | Batch Acquisition Mode (BAM) example                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . . 146                                            |
| 9                                                                                                        | Important security notice . . . .                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147                                |
| Revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . 148                                                                                |

![Image](DS_stm32f411ce_artifacts/image_000006_fd1a7e39752506aac98c78a61b755b328b91753921da15954015d8b9dbcfac74.png)

## List of tables

| Table 1.           | Device summary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                  | . . . . . 1   |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Table 2.           | STM32F411xC/xE features and peripheral counts . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . 13    |
| Table 3.           | Regulator ON/OFF and internal power supply supervisor availability . . . . . . . . . . . . .                                                                              | . . . . 26    |
| Table 4.           | Timer feature comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . . . 28    |
| Table 5.           | Comparison of I2C analog and digital filters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . . . . 30    |
| Table 6.           | USART feature comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | . . . . 31    |
| Table 7.           | Legend/abbreviations used in the pinout table . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . . . . 39    |
| Table 8.           | STM32F411xC/xE pin definitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . 39    |
| Table 9. Table 10. | Alternate function mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . STM32F411xC/xE                                       | . . . . 48    |
|                    | register boundary addresses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . . . 54    |
| Table 11.          | Voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                   | . . . . 61    |
| Table 12.          | Current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                   | . . . . 62    |
| Table 13.          | Thermal characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                   | . . . . 62    |
| Table 14.          | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                        | . . . . 63    |
| Table 15.          | Features depending on the operating power supply range . . . . . . . . . . . . . . . . . . . .                                                                            | . . . . 64 .  |
| Table 16.          | VCAP_1/VCAP_2 operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . . . 66      |
| Table 17.          | Operating conditions at power-up / power-down (regulator ON) . . . . . . . . . . . . . . . .                                                                              | . . . . 66    |
| Table 18.          | Operating conditions at power-up / power-down (regulator OFF) . . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . 66    |
| Table 19.          | Embedded reset and power control block characteristics . . . . . . . . . . . . . . . . .                                                                                  | . . . . 67    |
| Table 20.          | Typical and maximum current consumption, code with data processing (ART accelerator disabled) running from SRAM - VDD = 1.7 V . . . . . . . . . . . . . . . . . . . . . . | . . . . 69    |
| Table 21.          | Typical and maximum current consumption, code with data processing (ART accelerator disabled) running from SRAM - VDD = 3.6 V . . . . . . . . . . . . . . . . . . . . . . | . . . . 70    |
| Table 22.          | Typical and maximum current consumption in run mode, code with data processing (ART accelerator enabled except prefetch) running from flash memory- VDD = 1.7 V           | . . . 71      |
| Table 23.          | Typical and maximum current consumption in run mode, code with data processing (ART accelerator enabled except prefetch) running from flash memory - VDD = 3.6            | V . . . 72    |
| Table 24.          | Typical and maximum current consumption in run mode, code with data processing (ART accelerator disabled) running from flash memory - VDD = 3.6 V . . . . . . . . . . .   | . . . . 73    |
| Table 25.          | Typical and maximum current consumption in run mode, code with data processing (ART accelerator enabled with prefetch) running from flash memory - VDD = 3.6 V .          | . . . . 74    |
| Table 26.          | Typical and maximum current consumption in Sleep mode - VDD = 3.6 V . . . . . . . . .                                                                                     | . . . . 75    |
| Table 27.          | Typical and maximum current consumptions in Stop mode - VDD = 1.7 V . . . . . . . . .                                                                                     | . . . . 75    |
| Table 28.          | Typical and maximum current consumption in Stop mode - VDD=3.6 V . . . . . . . . . . .                                                                                    | . . . . 76    |
| Table 29.          | Typical and maximum current consumption in Standby mode - VDD= 1.7 V . . . . . . .                                                                                        | . . . . 76    |
| Table 30.          | Typical and maximum current consumption in Standby mode - VDD= 3.6 V . . . . . . .                                                                                        | . . . . 76    |
| Table 31.          | Typical and maximum current consumptions in VBAT mode . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . 77    |
| Table 32.          | Switching output I/O current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . . . . 79    |
| Table 33.          | Peripheral current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | . . . . 80    |
| Table 34.          | Low-power mode wakeup timings (1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | . . . . 83    |
| Table 35.          | High-speed external user clock characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . . . . 83    |
| Table 36.          | Low-speed external user clock characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . . . . 84    |
| Table 37.          | HSE 4-26 MHz oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | . . . . 85    |
| Table 38.          | LSE oscillator characteristics (fLSE = 32.768 kHz) . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . . . . 86    |
| Table 39.          | HSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . . . 87    |
| Table 40.          | LSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                    | . . . . 88    |
| Table 41.          | Main PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . . . . 89    |

![Image](DS_stm32f411ce_artifacts/image_000007_e3b19406e92bc4c699fe90434b41e885092b4c95085c65bdd06d369322e52222.png)

8

| Table 42.           | PLLI2S (audio PLL) characteristics . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . . . . . . . . . . . . . . . . 90                              |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Table 43.           | SSCG parameter constraints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | . . . . . . . . . . . . . . . . 91                              |
| Table 44.           | Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . . . . . . . . . . . . . . . . 92                              |
| Table 45.           | Flash memory programming . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | . . . . . . . . . . . . . . . . 93                              |
| Table 46.           | Flash memory programming with VPP voltage . . . . . . . . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . . 93                              |
| Table 47.           | Flash memory endurance and data retention . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . . . . . . . 94                              |
| Table 48.           | EMS characteristics for LQFP100 package . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . . . . . . . 95                              |
| Table 49.           | EMI characteristics for LQFP100 . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . . . . . . . . . . . . . . . . 96                              |
| Table 50.           | ESD absolute maximum ratings . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . . . . . . . . . . . . . . . . 96                              |
| Table 51.           | Electrical sensitivities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | . . . . . . . . . . . . . . . . 97                              |
| Table 52.           | I/O current injection susceptibility . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . . . . . . . . . . . . . . . . 97                              |
| Table 53.           | I/O static characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . 98                              |
| Table 54.           | Output voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . . . . . . . . . . . . . . . 101                               |
| Table 55.           | I/O AC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . 102                               |
| Table 56.           | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . . . . . . . . . . . . . . . 104                               |
| Table 57.           | TIMx characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . 105                               |
| Table 58.           | I 2 C characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                       | . . . . . . . . . . . . . . . 106                               |
| Table 59.           | SCL frequency (fPCLK1= 50 MHz, VDD = VDD_I2C = 3.3 V) . . . . . . . . .                                                                                     | . . . . . . . . . . . . . . . 107                               |
| Table 60.           | SPI dynamic characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . . . . . . . . . . . . . . . 108                               |
| Table 61.           | I 2 S dynamic characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . . . . . . . . . . . . . . . 111                               |
| Table 62.           | USB OTG FS startup time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . . . . . . . . . . . . 113                               |
| Table 63.           | USB OTG FS DC electrical characteristics . . . . . . . . . . . . . . . . . . . . .                                                                          | . . . . . . . . . . . . . . . 113                               |
| Table 64.           | USB OTG FS electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . 114                               |
| Table 65.           | ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | . . . . . . . . . . . . . . . 114                               |
| Table 66.           | ADC accuracy at fADC = 18 MHz . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . 116                               |
| Table 67.           | ADC accuracy at fADC = 30 MHz . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . 116                               |
| Table 68.           | ADC accuracy at fADC = 36 MHz . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . 116                               |
| Table 69.           | ADC dynamic accuracy at fADC = 18 MHz - limited test conditions . .                                                                                         | . . . . . . . . . . . . . . . 117                               |
| Table 70.           | ADC dynamic accuracy at fADC = 36 MHz - limited test conditions . .                                                                                         | . . . . . . . . . . . . . . . 117                               |
| Table 71.           | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . . . . . . . . . . . . . . . 120                               |
| Table 72.           | Temperature sensor calibration values . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . 120                               |
| Table 73.           | VBAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . . . . . . . . . . . . 121                               |
| Table 74.           | Embedded internal reference voltage . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . . . . . . . . . . . . . . 121                               |
| Table 75.           | Internal reference voltage calibration values . . . . . . . . . . . . . . . . . . .                                                                         | . . . . . . . . . . . . . . . 121                               |
| Table 76.           | Dynamic characteristics: SD / MMC characteristics . . . . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . 123                               |
| Table 77.           | Dynamic characteristics: eMMC characteristics VDD = 1.7 V to 1.9 V                                                                                          | . . . . . . . . . . . . . . . 124                               |
| Table 78.           | RTC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | . . . . . . . . . . . . . . . 124                               |
| Table 79.           | WLCSP49 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . . . . . . . . . . . . . . . 127                               |
| Table 80.           | WLCSP49 - Example of PCB design rules (0.4 mm pitch) . . . . . . . . .                                                                                      | . . . . . . . . . . . . . . . 128                               |
| Table 81.           | UFQFPN48 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . . . . . . . . . . . . . . . 130                               |
| Table 82.           | LQFP64 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . . . . . . . . . . . . . . . 132                               |
| Table 83.           | LQFP100 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . . . . . . . . . . . . 135                               |
| Table 84.           | UFBGA100 - Mechanical . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . . . . . . . . . . . . . . . 138                               |
|                     | data .                                                                                                                                                      | 139                                                             |
| Table 85. Table 86. | UFBGA100 - Example of PCB design rules (0.5 mm pitch BGA) . . . . Package thermal characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 140 |
| Table 87.           | Ordering information scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . . . . . . . . . . . . 141 142                           |
| Table 88.           | Limitations depending on the operating power supply range . . . . . . .                                                                                     | . . . . . . . . . . . . . . .                                   |
| Table 89.           | Document revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . . . . . . . . . . . . . . . 148                               |

![Image](DS_stm32f411ce_artifacts/image_000008_cd7dfa519782ab19b6c6359ab8744ef93d2c3fd5570eb6ac548b4c4d055b254a.png)

## List of figures

| Figure 1.   | Compatible board design for LQFP100 package . . . . . . . . . . . . . . . . . . . . .                                             | . . . . . . . . . . . 14    |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| Figure 2.   | Compatible board design for LQFP64 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . . . . . . . . . . . 15    |
| Figure 3.   | STM32F411xC/xE block diagram . . . . . . . . . . . . . . . . . . . . . .                                                          | . . . . . . . . . . . 16    |
| Figure 4.   | Multi-AHB matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . . . . . . . . . . . 19    |
| Figure 5.   | Power supply supervisor interconnection with internal reset OFF . . . . . . . .                                                   | . . . . . . . . . . . 22    |
| Figure 6.   | Regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                       | . . . . . . . . . . . 24    |
| Figure 7.   | Startup in regulator OFF: slow VDD slope - power-down reset risen after VCAP_1/VCAP_2 stabilization . . . . . . . . . . . . . .   | . . . . . . . . . . . 25    |
| Figure 8.   | Startup in regulator OFF mode: fast VDD slope - power-down reset risen before VCAP_1/VCAP_2 stabilization . . . . . . . . . . . . | . . . . . . . . . . . 25    |
| Figure 9.   | STM32F411xC/xE WLCSP49 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                         | . . . . . . . . . . . 34 .  |
| Figure 10.  | STM32F411xC/xE UFQFPN48 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                          | . . . . . . . . . . 35      |
| Figure 11.  | STM32F411xC/xE LQFP64 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                      | . . . . . . . . . . . 36    |
| Figure 12.  | STM32F411xC/xE LQFP100 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . . 37    |
| Figure 13.  | STM32F411xC/xE UFBGA100 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                          | . . . . . . . . . . . 38    |
| Figure 14.  | Memory map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . . . . . . . . . . . 54 .  |
| Figure 15.  | Pin loading conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . . . . . . . . . . 58      |
| Figure 16.  | Input voltage measurement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                               | . . . . . . . . . . . 59    |
| Figure 17.  | Power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                             | . . . . . . . . . . . 60    |
| Figure 18.  | Current consumption measurement scheme . . . . . . . . . . . . . . . . . . . . . . . .                                            | . . . . . . . . . . . 61    |
| Figure 19.  | External capacitor CEXT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . . . . . . . . . . . 65    |
| Figure 20.  | Typical VBAT current consumption (LSE in low-drive mode and RTC ON) . .                                                           | . . . . . . . . . . . 77    |
| Figure 21.  | Low-power mode wakeup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                               | . . . . . . . . . . . 82    |
| Figure 22.  | High-speed external clock source AC timing diagram . . . . . . . . . . . . . . . . .                                              | . . . . . . . . . . . 84    |
| Figure 23.  | Low-speed external clock source AC timing diagram . . . . . . . . . . . . . . . . . .                                             | . . . . . . . . . . . 85    |
| Figure 24.  | Typical application with an 8 MHz crystal . . . . . . . . . . . . . . . . . . . . . . . . . . .                                   | . . . . . . . . . . . 86    |
| Figure 25.  | Typical application with a 32.768 kHz crystal . . . . . . . . . . . . . . . . . . . . . . . .                                     | . . . . . . . . . . . 87    |
| Figure 26.  | ACCHSI versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                               | . . . . . . . . . . . 88    |
| Figure 27.  | ACCLSI versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                               | . . . . . . . . . . . 89    |
| Figure 28.  | PLL output clock waveforms in center spread mode . . . . . . . . . . . . . . . . . .                                              | . . . . . . . . . . . 92    |
| Figure 29.  | PLL output clock waveforms in down spread mode . . . . . . . . . . . . . . . . . . .                                              | . . . . . . . . . . . 92    |
| Figure 30.  | FT/TC I/O input characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                             | . . . . . . . . . . 100     |
| Figure 31.  | I/O AC characteristics definition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                             | . . . . . . . . . . 103     |
| Figure 32.  | Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . 104     |
| Figure 33.  | I 2 C bus AC waveforms and measurement circuit . . . . . . . . . . . . . . . . . . . . .                                          | . . . . . . . . . . 107     |
| Figure 34.  | SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . . . . . .                                            | . . . . . . . . . . 109     |
| Figure 35.  | SPI timing diagram - slave mode and CPHA = 1 (1) . . . . . . . . . . . . . . . . . . .                                            | . . . . . . . . . . 110     |
| Figure 36.  | SPI timing diagram - master mode (1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . 110     |
| Figure 37.  | I 2 S slave timing diagram (Philips protocol) (1) . . . . . . . . . . . . . . . . . . . . . . . .                                 | . . . . . . . . . . 112     |
| Figure 38.  | I 2 S master timing diagram (Philips protocol) (1) . . . . . . . . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . 112     |
| Figure 39.  | USB OTG FS timings: definition of data signal rise and fall time . . . . . . . . .                                                | . . . . . . . . . . 114     |
| Figure 40.  | ADC accuracy characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                              | . . . . . . . . . . 118     |
| Figure 41.  | Typical connection diagram using the ADC . . . . . . . . . . . . . . . . . . . . . . . . .                                        | . . . . . . . . . . 118     |
| Figure 42.  | Power supply and reference decoupling (VREF+ not connected to . . .                                                               | . . . . . . . . . . 119     |
| Figure 43.  | VDDA) Power supply and reference decoupling (VREF+ connected to VDDA) . . . . . .                                                 | . . . . . . . . . . 120     |
| Figure 44.  | SDIO high-speed mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                              | . . . . . . . . . . 122 122 |
| Figure 45.  | SD default mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                       | . . . . . . . . . . 126     |
| Figure 46.  | WLCSP49 - Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . . . . . . . . . .         |

![Image](DS_stm32f411ce_artifacts/image_000009_e3b19406e92bc4c699fe90434b41e885092b4c95085c65bdd06d369322e52222.png)

10

| Figure 47.   | WLCSP49 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . 127   |
|--------------|-------------------------------------------------------------------------------------------------------------|---------------------------|
| Figure 48.   | WLCSP49 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . .                  | . . . . . . . . . . 128   |
| Figure 49.   | UFQFPN48 - Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . 129   |
| Figure 50.   | UFQFPN48 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              | . . . . . . . . . . 130   |
| Figure 51.   | LQFP64 - Outline (15) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . 131   |
| Figure 52.   | LQFP64 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . 133   |
| Figure 53.   | LQFP100 - Outline (15) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . 134   |
| Figure 54.   | LQFP100 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . 136   |
| Figure 55.   | UFBGA100 - Outline (13) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . 137   |
| Figure 56.   | UFBGA100 - Footprint example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . 139   |
| Figure 57.   | USB controller configured as peripheral-only and used in Full-Speed mode                                    | . . . . . . . . . . 143   |
| Figure 58.   | USB controller configured as host-only and used in Full-Speed mode . . . . .                                | . . . . . . . . . . 143   |
| Figure 59.   | USB controller configured in dual mode and used in Full-Speed mode . . . .                                  | . . . . . . . . . . 144   |
| Figure 60.   | Sensor Hub application example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . 145   |
| Figure 61.   | Batch Acquisition Mode (BAM) example . . . . . . . . . . . . . . . . . . . . . . . . . . .                  | . . . . . . . . . . 146   |

![Image](DS_stm32f411ce_artifacts/image_000010_69e088a11e44e2e642474cf01b4d10d670c0f8e496073724b329caf919ef8e9e.png)

## 1 Introduction

This document provides the ordering information and mechanical device characteristics of the STM32F411xC/xE microcontrollers.

This document has to be read with RM0383 reference manual, which is available from the STMicroelectronics website www.st.com. It includes all information concerning flash memory programming.

For information on the Arm ®(a) Cortex ® -M33 core, refer to the Cortex®-M33 Technical Reference Manual, available from the www.arm.com website.

![Image](DS_stm32f411ce_artifacts/image_000011_8f013af172daea7bfa1d490166c4b2963daa677ff387213d8a10c3d3db1a3795.png)

![Image](DS_stm32f411ce_artifacts/image_000012_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

a. Arm is a registered trademark of Arm Limited (or its subsidiaries) in the US and/or elsewhere.

57

## 2 Description

The STM32F411XC/XE devices are based on the high-performance Arm ® Cortex ® -M4 32bit RISC core operating at a frequency of up to 100 MHz.

The Cortex ® -M4 core features a floating-point unit (FPU) single precision, which supports all Arm single-precision data-processing instructions and data types. It also implements a full set of DSP instructions and a memory protection unit (MPU), which enhances application security.

The STM32F411xC/xE belongs to the STM32 Dynamic Efficiency product line (with products combining power efficiency, performance and integration) while adding a new innovative feature called Batch Acquisition Mode (BAM) allowing to save even more power consumption during data batching.

The STM32F411xC/xE incorporate high-speed embedded memories (up to 512 Kbytes of flash memory, 128 Kbytes of SRAM), and an extensive range of enhanced I/Os and peripherals connected to two APB buses, two AHB bus and a 32-bit multi-AHB bus matrix.

All devices offer one 12-bit ADC, a low-power RTC, six general-purpose 16-bit timers including one PWM timer for motor control, two general-purpose 32-bit timers. They also feature standard and advanced communication interfaces.

- Up to three I 2 Cs
- Five SPIs
- Five I 2 Ss out of which two are full duplex. To achieve audio class accuracy, the I 2 S peripherals can be clocked via a dedicated internal audio PLL or via an external clock to allow synchronization.
- Three USARTs
- SDIO interface
- USB 2.0 OTG full speed interface

The STM32F411xC/xE operate in the - 40 to + 125 °C temperature range from a 1.7 (PDR OFF) to 3.6 V power supply. A comprehensive set of power-saving mode allows the design of low-power applications.

![Image](DS_stm32f411ce_artifacts/image_000013_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 2. STM32F411xC/xE features and peripheral counts

| Peripherals - Flash memory in Kbytes   | Peripherals - Flash memory in Kbytes   | STM32F411xC - 256                                                         | STM32F411xC - 256                                                         | STM32F411xC - 256                                                         | STM32F411xE - 512                                                         | STM32F411xE - 512                                                         | STM32F411xE - 512                                                         |
|----------------------------------------|----------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|
| SRAM in Kbytes                         | System                                 | 128                                                                       | 128                                                                       | 128                                                                       | 128                                                                       | 128                                                                       | 128                                                                       |
| Timers                                 | General- purpose                       | 7                                                                         | 7                                                                         | 7                                                                         | 7                                                                         | 7                                                                         | 7                                                                         |
| Timers                                 | Advanced- control                      | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         |
| Communication interfaces               | SPI/ I 2 S                             | 5/5 (2 full duplex)                                                       | 5/5 (2 full duplex)                                                       | 5/5 (2 full duplex)                                                       | 5/5 (2 full duplex)                                                       | 5/5 (2 full duplex)                                                       | 5/5 (2 full duplex)                                                       |
| Communication interfaces               | I 2 C                                  | 3                                                                         | 3                                                                         | 3                                                                         | 3                                                                         | 3                                                                         | 3                                                                         |
| Communication interfaces               | USART                                  | 3                                                                         | 3                                                                         | 3                                                                         | 3                                                                         | 3                                                                         | 3                                                                         |
| Communication interfaces               | SDIO                                   | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         |
| Communication interfaces               | USB OTG FS                             | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         |
| GPIOs                                  | GPIOs                                  | 36                                                                        | 50                                                                        | 81                                                                        | 36                                                                        | 50                                                                        | 81                                                                        |
| 12-bit ADC                             | 12-bit ADC                             | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         | 1                                                                         |
| Number of channels                     | Number of channels                     | 10                                                                        | 16                                                                        | 16                                                                        | 10                                                                        | 16                                                                        | 16                                                                        |
| Maximum CPU frequency                  | Maximum CPU frequency                  | 100 MHz                                                                   | 100 MHz                                                                   | 100 MHz                                                                   | 100 MHz                                                                   | 100 MHz                                                                   | 100 MHz                                                                   |
| Operating voltage                      | Operating voltage                      | 1.7 to 3.6 V                                                              | 1.7 to 3.6 V                                                              | 1.7 to 3.6 V                                                              | 1.7 to 3.6 V                                                              | 1.7 to 3.6 V                                                              | 1.7 to 3.6 V                                                              |
|                                        |                                        | Ambient temperatures: - 40 to +85 °C / - 40 to + 105 °C/ - 40 to + 125 °C | Ambient temperatures: - 40 to +85 °C / - 40 to + 105 °C/ - 40 to + 125 °C | Ambient temperatures: - 40 to +85 °C / - 40 to + 105 °C/ - 40 to + 125 °C | Ambient temperatures: - 40 to +85 °C / - 40 to + 105 °C/ - 40 to + 125 °C | Ambient temperatures: - 40 to +85 °C / - 40 to + 105 °C/ - 40 to + 125 °C | Ambient temperatures: - 40 to +85 °C / - 40 to + 105 °C/ - 40 to + 125 °C |
| Operating temperatures Package         |                                        | WLCSP49 UFQFPN48                                                          | Junction LQFP64                                                           | temperature: UFBGA100 LQFP100                                             | - 40 to + WLCSP49 UFQFPN48                                                | 130 °C LQFP64                                                             | UFBGA100 LQFP100                                                          |

![Image](DS_stm32f411ce_artifacts/image_000014_6d82ef6ac500f12c6af7d3254a778149fbb6d4f6ade47e49b488090ffc194fc9.png)

57

## 2.1 Compatibility with STM32F4 series

The STM32F411xC/xE are fully software and feature compatible with the STM32F4 series (STM32F42x, STM32F401, STM32F43x, STM32F41x, STM32F405 and STM32F407)

The STM32F411xC/xE can be used as a drop-in replacement of the other STM32F4 products but some slight changes have to be done on the PCB board.

Figure 1. Compatible board design for LQFP100 package

![Image](DS_stm32f411ce_artifacts/image_000015_ce25b5a6af30f12b589502d81a9772972e5f9c4abda3821271b5ee2c04d4f905.png)

![Image](DS_stm32f411ce_artifacts/image_000016_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

![Image](DS_stm32f411ce_artifacts/image_000017_503944ce7fd4e2f14fa2cb922d12aec77079184d0c554ed7c0b19c8495767488.png)

Figure 2. Compatible board design for LQFP64 package

![Image](DS_stm32f411ce_artifacts/image_000018_583bf1924fd0f3414e81418c76cc99869755399fa62d20e2f52d0c5b4373379a.png)

57

Figure 3. STM32F411xC/xE block diagram

![Image](DS_stm32f411ce_artifacts/image_000019_70927962696a85cb05dffaa82cbc0b564dc6209c7ec7f98e41dfb96690162008.png)

1. The timers connected to APB2 are clocked from TIMxCLK up to 100 MHz, while the timers connected to APB1 are clocked from TIMxCLK up to 100 MHz.

![Image](DS_stm32f411ce_artifacts/image_000020_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

## 3 Functional overview

## 3.1 Arm ® Cortex ® -M4 with FPU core with embedded flash memory and SRAM

The Arm ® Cortex ® -M4 with FPU processor is the latest generation of Arm processors for embedded systems. It was developed to provide a low-cost platform that meets the needs of MCU implementation, with a reduced pin count and low-power consumption, while delivering outstanding computational performance and an advanced response to interrupts.

The Arm ® Cortex ® -M4 with FPU 32-bit RISC processor features exceptional codeefficiency, delivering the high-performance expected from an Arm core in the memory size usually associated with 8- and 16-bit devices. The processor supports a set of DSP instructions, which allow efficient signal processing and complex algorithm execution. Its single precision FPU (floating-point unit) speeds up software development by using metalanguage development tools, while avoiding saturation.

The STM32F411xC/xE devices are compatible with all Arm tools and software.

Figure 3 shows the general block diagram of the STM32F411xC/xE.

Note:

Cortex®-M4 with FPU is binary compatible with Cortex®-M3.

## 3.2 Adaptive real-time memory accelerator (ART Accelerator)

The ART Accelerator is a memory accelerator, which is optimized for STM32 industrystandard Arm ® Cortex®-M4 with FPU processors. It balances the inherent performance advantage of the Arm® Cortex®-M4 with FPU over flash memory technologies, which normally requires the processor to wait for the flash memory at higher frequencies.

To release the processor full 105 DMIPS performance at this frequency, the accelerator implements an instruction prefetch queue and branch cache, which increases program execution speed from the -bit flash memory. Based on CoreMark benchmark, the performance achieved thanks to the ART Accelerator is equivalent to 0 wait state program execution from flash memory at a CPU frequency up to 100 MHz.

## 3.3 Batch acquisition mode (BAM)

The batch acquisition mode allows enhanced power efficiency during data batching. It enables data acquisition through any communication peripherals directly to memory using the DMA in reduced power consumption as well as data processing while the rest of the system is in low-power mode (including the flash and ART). For example in an audio system, a smart combination of PDM audio sample acquisition and processing from the I2S directly to RAM (flash and ART™ stopped) with the DMA using BAM followed by some very short processing from flash allows to drastically reduce the power consumption of the application. A dedicated application note (AN4515) describes how to implement the BAM to allow the best power efficiency.

![Image](DS_stm32f411ce_artifacts/image_000021_237e52430cf6bfec858ad77d4e1f89d621f75beebca9fca099027136b5b8ab56.png)

57

## 3.4 Memory protection unit

The memory protection unit (MPU) is used to manage the CPU accesses to memory to prevent one task to accidentally corrupt the memory or resources used by any other active task. This memory area is organized into up to eight protected areas that can in turn be divided up into eight subareas. The protection area sizes are between 32 bytes and the whole 4 gigabytes of addressable memory.

The MPU is especially helpful for applications where some critical or certified code has to be protected against the misbehavior of other tasks. It is usually managed by an RTOS (realtime operating system). If a program accesses a memory location that is prohibited by the MPU, the RTOS can detect it and take action. In an RTOS environment, the kernel can dynamically update the MPU area setting, based on the process to be executed.

The MPU is optional and can be bypassed for applications that do not need it.

## 3.5 Embedded flash memory

The devices embed up to 512 Kbytes of flash memory available for storing programs and data.

To optimize the power consumption the flash memory can also be switched off in Run or in Sleep mode (see Section 3.18: Low-power modes). Two modes are available: Flash in Stop mode or in DeepSleep mode (trade off between power saving and startup time, see Table 34: Low-power mode wakeup timings (1) ). Before disabling the flash memory, the code must be executed from the internal RAM. One-time programmable bytes

A one-time programmable area is available with 16 OTP blocks of 32 bytes. Each block can be individually locked.

(Additional information can be found in the product reference manual.)

## 3.6 CRC (cyclic redundancy check) calculation unit

The CRC (cyclic redundancy check) calculation unit is used to get a CRC code from a 32-bit data word and a fixed generator polynomial.

Among other applications, CRC-based techniques are used to verify data transmission or storage integrity. In the scope of the EN/IEC 60335-1 standard, they offer a means of verifying the flash memory integrity. The CRC calculation unit helps compute a software signature during runtime, to be compared with a reference signature generated at link-time and stored at a given memory location.

## 3.7 Embedded SRAM

All devices embed:

- 128 Kbytes of system SRAM, which can be accessed (read/write) at CPU clock speed with 0 wait states

![Image](DS_stm32f411ce_artifacts/image_000022_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

## 3.8 Multi-AHB bus matrix

The 32-bit multi-AHB bus matrix interconnects all the masters (CPU, DMAs) and the slaves (flash memory, RAM, AHB and APB peripherals) and ensures a seamless and efficient operation even when several high-speed peripherals work simultaneously.

Figure 4. Multi-AHB matrix

![Image](DS_stm32f411ce_artifacts/image_000023_ae052c3757d06d4dd14c9881c7c1c597974c824640aa8fda0d0dc16884819c8a.png)

## 3.9 DMA controller (DMA)

The devices feature two general-purpose dual-port DMAs (DMA1 and DMA2) with 8 streams each. They are able to manage memory-to-memory, peripheral-to-memory, and memory-to-peripheral transfers. They feature dedicated FIFOs for APB/AHB peripherals, support burst transfer and are designed to provide the maximum peripheral bandwidth (AHB/APB).

The two DMA controllers support circular buffer management, so that no specific code is needed when the controller reaches the end of the buffer. The two DMA controllers also have a double buffering feature, which automates the use and switching of two memory buffers without requiring any special code.

Each stream is connected to dedicated hardware DMA requests, with support for software trigger on each stream. Configuration is made by software and transfer sizes between source and destination are independent.

![Image](DS_stm32f411ce_artifacts/image_000024_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

57

The DMA can be used with the main peripherals:

- SPI and I 2 S
- I 2 C
- USART
- General-purpose, basic and advanced-control timers TIMx
- SD/SDIO/MMC/eMMC host interface
- ADC

## 3.10 Nested vectored interrupt controller (NVIC)

The devices embed a nested vectored interrupt controller able to manage 16 priority levels, and handle up to 62 maskable interrupt channels plus the 16 interrupt lines of the Cortex®- M4 with FPU.

- Closely coupled NVIC gives low-latency interrupt processing
- Interrupt entry vector table address passed directly to the core
- Allows early processing of interrupts
- Processing of late arriving, higher-priority interrupts
- Support tail chaining
- Processor state automatically saved
- Interrupt entry restored on interrupt exit with no instruction overhead

This hardware block provides flexible interrupt management features with minimum interrupt latency.

## 3.11 External interrupt/event controller (EXTI)

The external interrupt/event controller consists of 21 edge-detector lines used to generate interrupt/event requests. Each line can be independently configured to select the trigger event (rising edge, falling edge, both) and can be masked independently. A pending register maintains the status of the interrupt requests. The EXTI can detect an external line with a pulse width shorter than the Internal APB2 clock period. Up to 81 GPIOs can be connected to the 16 external interrupt lines.

## 3.12 Clocks and startup

On reset the 16 MHz internal RC oscillator is selected as the default CPU clock. The 16 MHz internal RC oscillator is factory-trimmed to offer 1% accuracy at 25 °C. The application can then select as system clock either the RC oscillator or an external 4-26 MHz clock source. This clock can be monitored for failure. If a failure is detected, the system automatically switches back to the internal RC oscillator and a software interrupt is generated (if enabled). This clock source is input to a PLL thus allowing to increase the frequency up to 100 MHz. Similarly, full interrupt management of the PLL clock entry is available when necessary (for example if an indirectly used external oscillator fails).

Several prescalers allow the configuration of the two AHB buses, the high-speed APB (APB2) and the low-speed APB (APB1) domains. The maximum frequency of the two AHB

![Image](DS_stm32f411ce_artifacts/image_000025_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

buses is 100 MHz while the maximum frequency of the high-speed APB domains is 100 MHz. The maximum allowed frequency of the low-speed APB domain is 50 MHz.

The devices embed a dedicated PLL (PLLI2S), which allows to achieve audio class performance. In this case, the I 2 S master clock can generate all standard sampling frequencies from 8 kHz to 192 kHz.

## 3.13 Boot modes

At startup, boot pins are used to select one out of three boot options:

- Boot from user flash memory
- Boot from system memory
- Boot from embedded SRAM

The bootloader is located in system memory. It is used to reprogram the flash memory by using USART1(PA9/10), USART2(PD5/6), USB OTG FS in device mode (PA11/12) through DFU (device firmware upgrade), I2C1(PB6/7), I2C2(PB10/3), I2C3(PA8/PB4), SPI1(PA4/5/6/7), SPI2(PB12/13/14/15) or SPI3(PA15, PC10/11/12).

For more detailed information on the bootloader, refer to Application Note: AN2606, STM32 microcontroller system memory boot mode.

## 3.14 Power supply schemes

- VDD = 1.7 to 3.6 V: external power supply for I/Os with the internal supervisor (POR/PDR) disabled, provided externally through VDD pins. Requires the use of an external power supply supervisor connected to the VDD and NRST pins.
- VSSA, VDDA = 1.7 to 3.6 V: external analog power supplies for ADC, Reset blocks, RCs, and PLL. VDDA and VSSA must be connected to VDD and VSS, respectively, with decoupling technique.
- VBAT = 1.65 to 3.6 V: power supply for RTC, external clock 32 kHz oscillator and backup registers (through power switch) when VDD is not present.

Refer to Figure 17: Power supply scheme for more details.

![Image](DS_stm32f411ce_artifacts/image_000026_bcd7a4d890d399890c51ebbb96271e2b96c3b7126104d146c2b1673b5faf272b.png)

57

## 3.15 Power supply supervisor

## 3.15.1 Internal reset ON

This feature is available for VDD operating voltage range 1.8 V to 3.6 V.

The internal power supply supervisor is enabled by holding PDR\_ON high.

The devices have an integrated power-on reset (POR) / power-down reset (PDR) circuitry coupled with a brownout reset (BOR) circuitry. At power-on, POR is always active, and ensures proper operation starting from 1.8 V. After the 1.8 V POR threshold level is reached, the option byte loading process starts, either to confirm or modify default thresholds, or to disable BOR permanently. Three BOR thresholds are available through option bytes.

The devices remain in reset mode when VDD is below a specified threshold, VPOR/PDR, or VBOR, without the need for an external reset circuit.

The devices also feature an embedded programmable voltage detector (PVD) that monitors the VDD/VDDA power supply and compares it to the VPVD threshold. An interrupt can be generated when VDD/VDDA drops below the VPVD threshold and/or when VDD/VDDA is higher than the VPVD threshold. The interrupt service routine can then generate a warning message and/or put the MCU into a safe state. The PVD is enabled by software.

## 3.15.2 Internal reset OFF

This feature is available only on packages featuring the PDR\_ON pin. The internal power-on reset (POR) / power-down reset (PDR) circuitry is disabled by setting the PDR\_ON pin to low.

An external power supply supervisor should monitor VDD and should set the device in reset mode when VDD is below 1.7 V. NRST should be connected to this external power supply supervisor. Refer to Figure 5.

Figure 5. Power supply supervisor interconnection with internal reset OFF (1)

![Image](DS_stm32f411ce_artifacts/image_000027_f2911dd60b45ebe6ab5e464cd303cd654e1cac9151b77f6ec3e9b879ef296599.png)

1. The PRD\_ON pin is only available on the WLCSP49 and UFBGA100 packages.

![Image](DS_stm32f411ce_artifacts/image_000028_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

A comprehensive set of power-saving mode allows to design low-power applications.

When the internal reset is OFF, the following integrated features are no longer supported:

- The integrated power-on reset (POR) / power-down reset (PDR) circuitry is disabled.
- The brownout reset (BOR) circuitry must be disabled.
- The embedded programmable voltage detector (PVD) is disabled.
- VBAT functionality is no more available and the VBAT pin should be connected to VDD.

## 3.16 Voltage regulator

The regulator has four operating modes:

- Regulator ON
- Main regulator mode (MR)
- Low power regulator (LPR)
- Power-down
- Regulator OFF

## 3.16.1 Regulator ON

On packages embedding the BYPASS\_REG pin, the regulator is enabled by holding BYPASS\_REG low. On all other packages, the regulator is always enabled.

There are three power modes configured by software when the regulator is ON:

- MR is used in the nominal regulation mode (With different voltage scaling in Run) In Main regulator mode (MR mode), different voltage scaling are provided to reach the best compromise between maximum frequency and dynamic power consumption.
- LPR is used in the Stop modes

The LP regulator mode is configured by software when entering Stop mode.

- Power-down is used in Standby mode.

The Power-down mode is activated only when entering in Standby mode. The regulator output is in high impedance and the kernel circuitry is powered down, inducing zero consumption. The contents of the registers and SRAM are lost.

Depending on the package, one or two external ceramic capacitors should be connected on the VCAP\_1 and VCAP\_2 pins. The VCAP\_2 pin is only available for the LQFP100 and UFBGA100 packages.

All packages have the regulator ON feature.

## 3.16.2 Regulator OFF

The Regulator OFF is available only on the UFBGA100, which features the BYPASS\_REG pin. The regulator is disabled by holding BYPASS\_REG high. The regulator OFF mode allows to supply externally a V12 voltage source through VCAP\_1 and VCAP\_2 pins.

Since the internal voltage scaling is not managed internally, the external voltage value must be aligned with the targeted maximum frequency. Refer to Table 14: General operating conditions.

The two 2.2 µF VCAP ceramic capacitors should be replaced by two 100 nF decoupling capacitors. Refer to Figure 17: Power supply scheme.

![Image](DS_stm32f411ce_artifacts/image_000029_bcd7a4d890d399890c51ebbb96271e2b96c3b7126104d146c2b1673b5faf272b.png)

57

When the regulator is OFF, there is no more internal monitoring on V12. An external power supply supervisor should be used to monitor the V12 of the logic power domain. PA0 pin should be used for this purpose, and act as a power-on reset on the V12 power domain.

In regulator OFF mode, the following features are no more supported:

- PA0 cannot be used as a GPIO pin since it allows to reset a part of the V12 logic power domain, which is not reset by the NRST pin.
- As long as PA0 is kept low, the debug mode cannot be used under power-on reset. As a consequence, PA0 and NRST pins must be managed separately if the debug connection under reset or prereset is required.

Figure 6. Regulator OFF

![Image](DS_stm32f411ce_artifacts/image_000030_9bdd076e7b6c4e4985e0a6c43d2b9f4b95e3c58c7afb218a60060060fdf3d395.png)

The following conditions must be respected:

- VDD should always be higher than VCAP\_1 and VCAP\_2 to avoid current injection between power domains.
- If the time for VCAP\_1 and VCAP\_2 to reach V12 minimum value is faster than the time for VDD to reach 1.7 V, then PA0 should be kept low to cover both conditions: until VCAP\_1 and VCAP\_2 reach V12 minimum value and until VDD reaches 1.7 V (see Figure 7).
- Otherwise, if the time for VCAP\_1 and VCAP\_2 to reach the V12 minimum value is slower than the time for VDD to reach 1.7 V, then PA0 could be asserted low externally (see Figure 8).
- If VCAP\_1 and VCAP\_2 go below V12 minimum value and VDD is higher than 1.7 V, then a reset must be asserted on PA0 pin.

Note: The minimum value of V12 depends on the maximum frequency targeted in the application

![Image](DS_stm32f411ce_artifacts/image_000031_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

![Image](DS_stm32f411ce_artifacts/image_000032_6d82ef6ac500f12c6af7d3254a778149fbb6d4f6ade47e49b488090ffc194fc9.png)

Figure 7. Startup in regulator OFF: slow VDD slope - power-down reset risen after VCAP\_1/VCAP\_2 stabilization

![Image](DS_stm32f411ce_artifacts/image_000033_17339f7effad513ac3565e718334188c1e7b376d94955e100a6dc5cf1d606942.png)

1. This figure is valid whatever the internal reset mode (ON or OFF).
1. This figure is valid whatever the internal reset mode (ON or OFF).

Figure 8. Startup in regulator OFF mode: fast VDD slope - power-down reset risen before VCAP\_1/VCAP\_2 stabilization

![Image](DS_stm32f411ce_artifacts/image_000034_bfdf9a218f014bff82f5062cb340298d2c984c7aed776f036a8cecd227763ce9.png)

57

## 3.16.3 Regulator ON/OFF and internal power supply supervisor availability

Table 3. Regulator ON/OFF and internal power supply supervisor availability

| Package   | Regulator ON              | Regulator OFF             | Power supply supervisor ON   | Power supply supervisor OFF     |
|-----------|---------------------------|---------------------------|------------------------------|---------------------------------|
| UFQFPN48  | Yes                       | No                        | Yes                          | No                              |
| WLCSP49   | Yes                       | No                        | Yes PDR_ON set to VDD        | Yes PDR_ON external control (1) |
| LQFP64    | Yes                       | No                        | Yes                          | No                              |
| LQFP100   | Yes                       | No                        | Yes                          | No                              |
| UFBGA100  | Yes BYPASS_REG set to VSS | Yes BYPASS_REG set to VDD | Yes PDR_ON set to VDD        | Yes PDR_ON external control (1) |

1. Refer to Section 3.15: Power supply supervisor

## 3.17 Real-time clock (RTC) and backup registers

The backup domain includes:

- The real-time clock (RTC)
- 20 backup registers

The real-time clock (RTC) is an independent BCD timer/counter. Dedicated registers contain the second, minute, hour (in 12/24 hour), week day, date, month, year, in BCD (binarycoded decimal) format. Correction for 28 th , 29 th (leap year), 30 th , and 31 st day of the month are performed automatically. The RTC features a reference clock detection, a more precise second source clock (50 or 60 Hz) can be used to enhance the calendar precision. The RTC provides a programmable alarm and programmable periodic interrupts with wakeup from Stop and Standby modes. The subseconds value is also available in binary format.

It is clocked by a 32.768 kHz external crystal, resonator or oscillator, the internal low-power RC oscillator or the high-speed external clock divided by 128. The internal low-speed RC has a typical frequency of 32 kHz. The RTC can be calibrated using an external 512 Hz output to compensate for any natural quartz deviation.

Two alarm registers are used to generate an alarm at a specific time and calendar fields can be independently masked for alarm comparison. To generate a periodic interrupt, a 16-bit programmable binary autoreload downcounter with programmable resolution is available and allows automatic wakeup and periodic alarms from every 120 µs to every 36 hours.

A 20-bit prescaler is used for the time base clock. It is by default configured to generate a time base of 1 second from a clock at 32.768 kHz.

The backup registers are 32-bit registers used to store 80 bytes of user application data when VDD power is not present. Backup registers are not reset by a system, a power reset, or when the device wakes up from the Standby mode (see Section 3.18).

Additional 32-bit registers contain the programmable alarm subseconds, seconds, minutes, hours, day, and date.

The RTC and backup registers are supplied through a switch that is powered either from the VDD supply when present or from the VBAT pin.

![Image](DS_stm32f411ce_artifacts/image_000035_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

## 3.18 Low-power modes

The devices support three low-power modes to achieve the best compromise between low power consumption, short startup time and available wakeup sources:

## · Sleep mode

In Sleep mode, only the CPU is stopped. All peripherals continue to operate and can wake up the CPU when an interrupt/event occurs.

To further reduce the power consumption, the flash memory can be switched off before entering in Sleep mode. Note that this requires a code execution from the RAM.

## · Stop mode

The Stop mode achieves the lowest power consumption while retaining the contents of SRAM and registers. All clocks in the 1.2 V domain are stopped, the PLL, the HSI RC and the HSE crystal oscillators are disabled. The voltage regulator can also be put either in normal or in low-power mode.

The devices can be woken up from the Stop mode by any of the EXTI lines (the EXTI line source can be one of the 16 external lines, the PVD output, the RTC alarm/ wakeup/ tamper/ time stamp events).

## · Standby mode

The Standby mode is used to achieve the lowest power consumption. The internal voltage regulator is switched off so that the entire 1.2 V domain is powered off. The PLL, the HSI RC and the HSE crystal oscillators are also switched off. After entering Standby mode, the SRAM and register contents are lost except for registers in the backup domain when selected.

The devices exit the Standby mode when an external reset (NRST pin), an IWDG reset, a rising edge on the WKUP pin, or an RTC alarm/ wakeup/ tamper/time stamp event occurs.

Standby mode is not supported when the embedded voltage regulator is bypassed and the 1.2 V domain is controlled by an external power.

## 3.19 VBAT operation

The VBAT pin allows to power the device VBAT domain from an external battery, an external super-capacitor, or from VDD when no external battery and an external super-capacitor are present.

VBAT operation is activated when VDD is not present.

The VBAT pin supplies the RTC and the backup registers.

Note: When the microcontroller is supplied from VBAT, external interrupts and RTC alarm/events do not exit it from VBAT operation. When PDR\_ON pin is not connected to VDD (internal Reset OFF), the VBAT functionality is no more available and VBAT pin should be connected to VDD.

![Image](DS_stm32f411ce_artifacts/image_000036_237e52430cf6bfec858ad77d4e1f89d621f75beebca9fca099027136b5b8ab56.png)

57

## 3.20 Timers and watchdogs

The devices embed one advanced-control timer, seven general-purpose timers, and two watchdog timers.

All timer counters can be frozen in debug mode.

Table 4 compares the features of the advanced-control and general-purpose timers.

Table 4. Timer feature comparison

| Timer type        | Timer        | Counter resolution   | Counter type      | Prescaler factor                | DMA request generation   |   Capture/ compare channels | Complemen- tary output   |   Max. interface clock (MHz) |   Max. timer clock (MHz) |
|-------------------|--------------|----------------------|-------------------|---------------------------------|--------------------------|-----------------------------|--------------------------|------------------------------|--------------------------|
| Advanced -control | TIM1         | 16-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | Yes                      |                          100 |                      100 |
| General purpose   | TIM2, TIM5   | 32-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | No                       |                           50 |                      100 |
| General purpose   | TIM3, TIM4   | 16-bit               | Up, Down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | No                       |                           50 |                      100 |
| General purpose   | TIM9         | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           2 | No                       |                          100 |                      100 |
| General purpose   | TIM10, TIM11 | 16-bit               | Up                | Any integer between 1 and 65536 | No                       |                           1 | No                       |                          100 |                      100 |

## 3.20.1 Advanced-control timers (TIM1)

The advanced-control timer (TIM1) can be seen as three-phase PWM generators multiplexed on four independent channels. It has complementary PWM outputs with programmable inserted dead times. It can also be considered as a complete generalpurpose timer. Its four independent channels can be used for:

- Input capture
- Output compare
- PWM generation (edge- or center-aligned modes)
- One-pulse mode output

![Image](DS_stm32f411ce_artifacts/image_000037_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

If configured as a standard 16-bit timers, it has the same features as the general-purpose TIMx timers. If configured as a 16-bit PWM generator, it has full modulation capability (0-100%).

The advanced-control timer can work together with the TIMx timers via the Timer Link feature for synchronization or event chaining.

TIM1 supports independent DMA request generation.

## 3.20.2 General-purpose timers (TIMx)

There are seven synchronizable general-purpose timers embedded in the STM32F411xC/xE (see Table 4 for differences).

## · TIM2, TIM3, TIM4, TIM5

The STM32F411xC/xE devices are 4 full-featured general-purpose timers: TIM2, TIM5, TIM3, and TIM4.The TIM2 and TIM5 timers are based on a 32-bit autoreload up/downcounter and a 16-bit prescaler. The TIM3 and TIM4 timers are based on a 16bit autoreload up/downcounter and a 16-bit prescaler. They all feature four independent channels for input capture/output compare, PWM or one-pulse mode output. This gives up to 15 input capture/output compare/PWMs.

The TIM2, TIM3, TIM4, TIM5 general-purpose timers can work together, or with the other general-purpose timers and the advanced-control timer TIM1 via the timer Link feature for synchronization or event chaining.

Any of these general-purpose timers can be used to generate PWM outputs.

TIM2, TIM3, TIM4, TIM5 all have independent DMA request generation. They are capable of handling quadrature (incremental) encoder signals and the digital outputs from 1 to 4 hall-effect sensors.

## · TIM9, TIM10, and TIM11

These timers are based on a 16-bit autoreload upcounter and a 16-bit prescaler. TIM10 and TIM11 feature one independent channel, whereas TIM9 has two independent channels for input capture/output compare, PWM or one-pulse mode output. They can be synchronized with the TIM2, TIM3, TIM4, TIM5 full-featured general-purpose timers. They can also be used as simple time bases.

## 3.20.3 Independent watchdog

The independent watchdog is based on a 12-bit downcounter and 8-bit prescaler. It is clocked from an independent 32 kHz internal RC and as it operates independently from the main clock, it can operate in Stop and Standby modes. It can be used either as a watchdog to reset the device when a problem occurs, or as a free-running timer for application timeout management. It is hardware- or software-configurable through the option bytes.

## 3.20.4 Window watchdog

The window watchdog is based on a 7-bit downcounter that can be set as free-running. It can be used as a watchdog to reset the device when a problem occurs. It is clocked from the main clock. It has an early warning interrupt capability and the counter can be frozen in debug mode.

![Image](DS_stm32f411ce_artifacts/image_000038_237e52430cf6bfec858ad77d4e1f89d621f75beebca9fca099027136b5b8ab56.png)

57

## 3.20.5 SysTick timer

This timer is dedicated to real-time operating systems, but could also be used as a standard downcounter. It features:

- A 24-bit downcounter
- Auto reload capability
- Maskable system interrupt generation when the counter reaches 0
- Programmable clock source.

## 3.21 Inter-integrated circuit interface (I 2 C)

Up to three I 2 C bus interfaces can operate in multimaster and slave modes. They can support the standard (up to 100 kHz) and fast (up to 400 kHz) modes. The I2C bus frequency can be increased up to 1 MHz. For more details about the complete solution, please contact your local ST sales representative. They also support the 7/10-bit addressing mode and the 7-bit dual addressing mode (as slave). A hardware CRC generation/verification is embedded.

They can be served by DMA and they support SMBus 2.0/PMBus.

The devices also include programmable analog and digital noise filters (see Table 5).

Table 5. Comparison of I2C analog and digital filters

| -                                | Analog filter   | Digital filter                                         |
|----------------------------------|-----------------|--------------------------------------------------------|
| Pulse width of suppressed spikes | ≥ 50 ns         | Programmable length from 1 to 15 I2C peripheral clocks |

## 3.22 Universal synchronous/asynchronous receiver transmitters (USART)

The devices embed three universal synchronous/asynchronous receiver transmitters (USART1, USART2, and USART6).

These three interfaces provide asynchronous communication, IrDA SIR ENDEC support, multiprocessor communication mode, single-wire half-duplex communication mode and have LIN Master/Slave capability. The USART1 and USART6 interfaces are able to communicate at speeds of up to 12.5 Mbit/s. The USART2 interface communicates at up to 6.25 bit/s.

USART1 and USART2 also provide hardware management of the CTS and RTS signals, smartcard mode (ISO 7816 compliant) and SPI-like communication capability. All interfaces can be served by the DMA controller.

![Image](DS_stm32f411ce_artifacts/image_000039_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 6. USART feature comparison

| USART name   | Standard features   | Modem (RTS/CTS)   | LIN   | SPI master   | irDA   | Smartcard (ISO 7816)   |   Max. baud rate in Mbit/s (oversampling by 16) |   Max. baud rate in Mbit/s (oversampling by 8) | APB mapping         |
|--------------|---------------------|-------------------|-------|--------------|--------|------------------------|-------------------------------------------------|------------------------------------------------|---------------------|
| USART1       | X                   | X                 | X     | X            | X      | X                      |                                            6.25 |                                           12.5 | APB2 (max. 100 MHz) |
| USART2       | X                   | X                 | X     | X            | X      | X                      |                                            3.12 |                                           6.25 | APB1 (max. 50 MHz)  |
| USART6       | X                   | N.A               | X     | X            | X      | X                      |                                            6.25 |                                           12.5 | APB2 (max. 100 MHz) |

## 3.23 Serial peripheral interface (SPI)

The devices feature five SPIs in slave and master modes in full-duplex and simplex communication modes. SPI1, SPI4, and SPI5 can communicate at up to 50 Mbit/s, SPI2 and SPI3 can communicate at up to 25 Mbit/s. The 3-bit prescaler gives 8 master mode frequencies and the frame is configurable to 8 bits or 16 bits. The hardware CRC generation/verification supports basic SD Card/MMC modes. All SPIs can be served by the DMA controller.

The SPI interface can be configured to operate in TI mode for communications in master mode and slave mode.

## 3.24 Inter-integrated sound (I 2 S)

Five standard I 2 S interfaces (multiplexed with SPI1 to SPI5) are available. They can be operated in master or slave mode, in simplex communication modes and full duplex for I2S2 and I2S3 and can be configured to operate with a 16-/32-bit resolution as an input or output channel. All the I2Sx audio sampling frequencies from 8 kHz up to 192 kHz are supported. When either or both of the I 2 S interfaces is/are configured in master mode, the master clock can be output to the external DAC/CODEC at 256 times the sampling frequency.

All I 2 Sx can be served by the DMA controller.

## 3.25 Audio PLL (PLLI2S)

The devices feature an additional dedicated PLL for audio I 2 S application, making it possible to achieve error-free I 2 S sampling clock accuracy without compromising on the CPU performance.

The PLLI2S configuration can be modified to manage an I 2 S sample rate change without disabling the main PLL (PLL) used for the CPU.

The audio PLL can be programmed with very low error to obtain sampling rates ranging from 8 kHz to 192 kHz.

![Image](DS_stm32f411ce_artifacts/image_000040_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

57

In addition to the audio PLL, a master clock input pin can be used to synchronize the I2S flow with an external PLL (or Codec output).

## 3.26 Secure digital input/output interface (SDIO)

An SD/SDIO/MMC/eMMC host interface is available that supports MultiMediaCard System Specification Version 4.2 in three different databus modes: 1-bit (default), 4-bit and 8-bit.

The interface allows data transfer at up to 50 MHz, and is compliant with the SD memory card specification version 2.0.

The SDIO Card Specification Version 2.0 is also supported with two different databus modes: 1-bit (default) and 4-bit.

The current version supports only one SD/SDIO/MMC4.2 card at any one time and a stack of MMC4.1 or previous.

In addition to SD/SDIO/MMC/eMMC, this interface is fully compliant with the CE-ATA digital protocol Rev1.1.

## 3.27 Universal serial bus on-the-go full-speed (OTG\_FS)

The devices embed a USB OTG full-speed device/host/OTG peripheral with integrated transceivers. The USB OTG FS peripheral is compliant with the USB 2.0 specification and with the OTG 1.0 specification. It has software-configurable endpoint setting and supports suspend/resume. The USB OTG full-speed controller requires a dedicated 48 MHz clock that is generated by a PLL connected to the HSE oscillator. The major features are:

- Combined Rx and Tx FIFO size of 320 × 35 bits with dynamic FIFO sizing
- Supports the session request protocol (SRP) and host negotiation protocol (HNP)
- 4 bidirectional endpoints
- 8 host channels with periodic OUT support
- HNP/SNP/IP inside (no need for any external resistor)
- For OTG/Host modes, a power switch is needed in case bus-powered devices are connected

## 3.28 General-purpose input/outputs (GPIOs)

Each of the GPIO pins can be configured by software as output (push-pull or open-drain, with or without pull-up or pull-down), as input (floating, with or without pull-up or pull-down) or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog alternate functions. All GPIOs are high-current-capable and have speed selection to better manage internal noise, power consumption and electromagnetic emission.

The I/O configuration can be locked if needed by following a specific sequence to avoid spurious writing to the I/Os registers.

Fast I/O handling allowing maximum I/O toggling up to 100 MHz.

![Image](DS_stm32f411ce_artifacts/image_000041_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

## 3.29 Analog-to-digital converter (ADC)

One 12-bit analog-to-digital converter is embedded and shares up to 16 external channels, performing conversions in the single-shot or scan mode. In scan mode, automatic conversion is performed on a selected group of analog inputs.

The ADC can be served by the DMA controller. An analog watchdog feature allows very precise monitoring of the converted voltage of one, some or all selected channels. An interrupt is generated when the converted voltage is outside the programmed thresholds.

To synchronize A/D conversion and timers, the ADCs could be triggered by any of the TIM1, TIM2, TIM3, TIM4, or TIM5 timer.

## 3.30 Temperature sensor

The temperature sensor has to generate a voltage that varies linearly with temperature. The conversion range is between 1.7 V and 3.6 V. The temperature sensor is internally connected to the ADC\_IN18 input channel, which is used to convert the sensor output voltage into a digital value. Refer to the reference manual for additional information.

As the offset of the temperature sensor varies from chip to chip due to process variation, the internal temperature sensor is mainly suitable for applications that detect temperature changes instead of absolute temperatures. If an accurate temperature reading is needed, then an external temperature sensor part should be used.

## 3.31 Serial wire JTAG debug port (SWJ-DP)

The Arm SWJ-DP interface is embedded, and is a combined JTAG and serial wire debug port that enables either a serial wire debug or a JTAG probe to be connected to the target.

Debug is performed using 2 pins only instead of the five reuse as GPIO with the alternate function): the JTAG TMS and TCK pins are shared with SWDIO and SWCLK, respectively, and a specific sequence on the TMS pin is used to switch between JTAG-DP and SW-DP.

## 3.32 Embedded Trace Macrocell™

The Arm Embedded Trace Macrocell provides a greater visibility of the instruction and data flow inside the CPU core by streaming compressed data at a very high rate from the STM32F411xC/xE through a small number of ETM pins to an external hardware trace port analyzer (TPA) device. The TPA is connected to a host computer using any high-speed channel available. Real-time instruction and data flow activity can be recorded and then formatted for display on the host computer that runs the debugger software. TPA hardware is commercially available from common development tool vendors.

The Embedded Trace Macrocell operates with third party debugger software tools.

![Image](DS_stm32f411ce_artifacts/image_000042_237e52430cf6bfec858ad77d4e1f89d621f75beebca9fca099027136b5b8ab56.png)

57

## 4 Pinouts and pin description

Figure 9. STM32F411xC/xE WLCSP49 pinout

![Image](DS_stm32f411ce_artifacts/image_000043_82f78e8579b8415fcba6577fea0fa7210ab33924638e23907f127729f7938dc7.png)

1. The above figure shows the package bump side.

![Image](DS_stm32f411ce_artifacts/image_000044_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

![Image](DS_stm32f411ce_artifacts/image_000045_18f3e313c847a8a17eedfc7aabea2517cdc0d41ced674f5c1c34778ac240bfde.png)

Figure 10. STM32F411xC/xE UFQFPN48 pinout

![Image](DS_stm32f411ce_artifacts/image_000046_7198d892050ca918fd99c93e9f8e27a6816be48c5a6d5269435a488538b4bf53.png)

1. The above figure shows the package top view.

57

Figure 11. STM32F411xC/xE LQFP64 pinout

![Image](DS_stm32f411ce_artifacts/image_000047_f59972ee152678cfcb913e052929ddbcb6bd866857e658424fd8317b578010e7.png)

1. The above figure shows the package top view.

![Image](DS_stm32f411ce_artifacts/image_000048_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

![Image](DS_stm32f411ce_artifacts/image_000049_18f3e313c847a8a17eedfc7aabea2517cdc0d41ced674f5c1c34778ac240bfde.png)

Figure 12. STM32F411xC/xE LQFP100 pinout

![Image](DS_stm32f411ce_artifacts/image_000050_9b4549c5c751807aa372a90b5c6b6779052e185061c40b4655aa8479dc327a75.png)

1. The above figure shows the package top view.

57

Figure 13. STM32F411xC/xE UFBGA100 pinout

![Image](DS_stm32f411ce_artifacts/image_000051_d60de0038b8d0b5ebd7fbd1364ccfc84a4ec2f0cd5fbdd3a1f37297523d3e0bb.png)

1. This figure shows the package top view

06�����9�

![Image](DS_stm32f411ce_artifacts/image_000052_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

Table 7. Legend/abbreviations used in the pinout table

| Name                 | Abbreviation                                                                                                                          | Definition                                                                                                                            |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Pin name             | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name | Unless otherwise specified in brackets below the pin name, the pin function during and after reset is the same as the actual pin name |
| Pin type             | S                                                                                                                                     | Supply pin                                                                                                                            |
| Pin type             | I                                                                                                                                     | Input only pin                                                                                                                        |
| Pin type             | I/O                                                                                                                                   | Input/ output pin                                                                                                                     |
| I/O structure        | FT                                                                                                                                    | 5 V tolerant I/O                                                                                                                      |
| I/O structure        | TC                                                                                                                                    | Standard 3.3 V I/O                                                                                                                    |
| I/O structure        | B                                                                                                                                     | Dedicated BOOT0 pin                                                                                                                   |
| I/O structure        | NRST                                                                                                                                  | Bidirectional reset pin with embedded weak pull-up resistor                                                                           |
| Notes                | Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset                                      | Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset                                      |
| Alternate functions  | Functions selected through GPIOx_AFR registers                                                                                        | Functions selected through GPIOx_AFR registers                                                                                        |
| Additional functions | Functions directly selected/enabled through peripheral registers                                                                      | Functions directly selected/enabled through peripheral registers                                                                      |

Table 8. STM32F411xC/xE pin definitions

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   |   Pin number - LQFP100 | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                    | Additional functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------|------------------------|
| -                       | -                     | -                      |                      1 | B2                      | PE2                                   | I/O        | FT              | -       | TRACECLK, SPI4_SCK/I2S4_CK, SPI5_SCK/I2S5_CK, EVENTOUT | -                      |
| -                       | -                     | -                      |                      2 | A1                      | PE3                                   | I/O        | FT              | -       | TRACED0, EVENTOUT                                      | -                      |
| -                       | -                     | -                      |                      3 | B1                      | PE4                                   | I/O        | FT              | -       | TRACED1, SPI4_NSS/I2S4_WS, SPI5_NSS/I2S5_WS, EVENTOUT  | -                      |
| -                       | -                     | -                      |                      4 | C2                      | PE5                                   | I/O        | FT              | -       | TRACED2, TIM9_CH1, SPI4_MISO, SPI5_MISO, EVENTOUT      | -                      |

![Image](DS_stm32f411ce_artifacts/image_000053_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

57

## Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   | Pin number - LQFP100   | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes      | Alternate functions                                               | Additional functions      |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|------------|-------------------------------------------------------------------|---------------------------|
| -                       | -                     | -                      | 5                      | D2                      | PE6                                   | I/O        | FT              | -          | TRACED3, TIM9_CH2, SPI4_MOSI/I2S4_SD, SPI5_MOSI/I2S5_SD, EVENTOUT | -                         |
| -                       | -                     | -                      | -                      | D3                      | VSS                                   | S          | -               | -          | -                                                                 | -                         |
| -                       | -                     | -                      | -                      | C4                      | VDD                                   | S          | -               | -          | -                                                                 | -                         |
| 1                       | 1                     | B7                     | 6                      | E2                      | VBAT                                  | S          | -               | -          | -                                                                 | -                         |
| 2                       | 2                     | D5                     | 7                      | C1                      | PC13- ANTI_TAMP                       | I/O        | FT              | (2)(3)     | -                                                                 | RTC_AMP1, RTC_OUT, RTC_TS |
| 3                       | 3                     | C7                     | 8                      | D1                      | PC14- OSC32_IN                        | I/O        | FT              | (2)(3) (4) | -                                                                 | OSC32_IN                  |
| 4                       | 4                     | C6                     | 9                      | E1                      | PC15- OSC32_OUT                       | I/O        | FT              | -          | -                                                                 | OSC32_OUT                 |
| -                       | -                     | -                      | 10                     | F2                      | VSS                                   | S          | -               | -          | -                                                                 | -                         |
| -                       | -                     | -                      | 11                     | G2                      | VDD                                   | S          | -               | -          | -                                                                 | -                         |
| 5                       | 5                     | D7                     | 12                     | F1                      | PH0 - OSC_IN                          | I/O        | FT              | -          | -                                                                 | OSC_IN                    |
| 6                       | 6                     | D6                     | 13                     | G1                      | PH1 - OSC_OUT                         | I/O        | FT              | -          | -                                                                 | OSC_OUT                   |
| 7                       | 7                     | E7                     | 14                     | H2                      | NRST                                  | I/O        | FT              | -          | EVENTOUT                                                          | -                         |
| -                       | 8                     | -                      | 15                     | H1                      | PC0                                   | I/O        | FT              | -          | EVENTOUT                                                          | ADC1_10                   |
| -                       | 9                     | -                      | 16                     | J2                      | PC1                                   | I/O        | FT              | -          | EVENTOUT                                                          | ADC1_11                   |
| -                       | 10                    | -                      | 17                     | J3                      | PC2                                   | I/O        | FT              | -          | SPI2_MISO, I2S2ext_SD, EVENTOUT                                   | ADC1_12                   |
| -                       | 11                    | -                      | 18                     | K2                      | PC3                                   | I/O        | FT              | -          | SPI2_MOSI/I2S2_SD, EVENTOUT                                       | ADC1_13                   |
| -                       | -                     | -                      | 19                     | -                       | VDD                                   | S          | -               | -          | -                                                                 | -                         |
| 8                       | 12                    | E6                     | 20                     | -                       | VSSA/VREF-                            | S          | -               | -          | -                                                                 | -                         |
| -                       | -                     | -                      | -                      | J1                      | VSSA                                  | S          | -               | -          | -                                                                 | -                         |
| -                       | -                     | -                      | -                      | K1                      | VREF-                                 | S          | -               | -          | -                                                                 | -                         |
| 9                       | 13                    | F7                     | -                      | -                       | VDDA/VREF+                            | S          | -               | -          | -                                                                 | -                         |
| -                       | -                     | -                      | 21                     | L1                      | VREF+                                 | S          |                 |            | -                                                                 | -                         |
| -                       | -                     | -                      | 22                     | M1                      | VDDA                                  | S          | -               | -          | -                                                                 | -                         |

![Image](DS_stm32f411ce_artifacts/image_000054_955cd505906802a5f108d2b14c1baca854c40e62d2878a85d9fec38e67f1e1e1.png)

## Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   | Pin number - LQFP100   | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                          | Additional - functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------------|--------------------------|
| 10                      | 14                    | F6                     | 23                     | L2                      | PA0-WKUP                              | I/O        | TC              | (5)     | TIM2_CH1/TIM2_ET, TIM5_CH1, USART2_CTS, EVENTOUT             | ADC1_0, WKUP1            |
| 11                      | 15                    | G7                     | 24                     | M2                      | PA1                                   | I/O        | FT              | -       | TIM2_CH2, TIM5_CH2, SPI4_MOSI/I2S4_SD, USART2_RTS, EVENTOUT  | ADC1_1                   |
| 12                      | 16                    | E5                     | 25                     | K3                      | PA2                                   | I/O        | FT              | -       | TIM2_CH3, TIM5_CH3, TIM9_CH1, I2S2_CKIN, USART2_TX, EVENTOUT | ADC1_2                   |
| 13                      | 17                    | E4                     | 26                     | L3                      | PA3                                   | I/O        | FT              | -       | TIM2_CH4, TIM5_CH4, TIM9_CH2, I2S2_MCK, USART2_RX, EVENTOUT  | ADC1_3                   |
| -                       | 18                    | -                      | 27                     | -                       | VSS                                   | S          | -               | -       | -                                                            | -                        |
| -                       | -                     | -                      | -                      | E3                      | BYPASS_REG                            | S          | -               | -       | -                                                            | -                        |
| -                       | 19                    | -                      | 28                     | -                       | VDD                                   | I          | FT              | -       | EVENTOUT                                                     | -                        |
| 14                      | 20                    | G6                     | 29                     | M3                      | PA4                                   | I/O        | FT              | -       | SPI1_NSS/I2S1_WS, SPI3_NSS/I2S3_WS, USART2_CK, EVENTOUT      | ADC1_4                   |
| 15                      | 21                    | F5                     | 30                     | K4                      | PA5                                   | I/O        | FT              | -       | TIM2_CH1/TIM2_ET, SPI1_SCK/I2S1_CK, EVENTOUT                 | ADC1_5                   |
| 16                      | 22                    | F4                     | 31                     | L4                      | PA6                                   | I/O        | FT              | -       | TIM1_BKIN, TIM3_CH1, SPI1_MISO, I2S2_MCK, SDIO_CMD, EVENTOUT | ADC1_6                   |
| 17                      | 23                    | F3                     | 32                     | M4                      | PA7                                   | I/O        | FT              | -       | TIM1_CH1N, TIM3_CH2, SPI1_MOSI/I2S1_SD, EVENTOUT             | ADC1_7                   |

![Image](DS_stm32f411ce_artifacts/image_000055_3519906dc165b5f2e13b767abe1be0d0739812137947f8b12e33ac00ac4cab9a.png)

57

Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   |   Pin number - LQFP100 | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                      | Additional functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|----------------------------------------------------------|------------------------|
| -                       | 24                    | -                      |                     33 | K5                      | PC4                                   | I/O        | FT              | -       | EVENTOUT                                                 | ADC1_14                |
| -                       | 25                    | -                      |                     34 | L5                      | PC5                                   | I/O        | FT              | -       | EVENTOUT                                                 | ADC1_15                |
| 18                      | 26                    | G5                     |                     35 | M5                      | PB0                                   | I/O        | FT              | -       | TIM1_CH2N, TIM3_CH3, SPI5_SCK/I2S5_CK, EVENTOUT          | ADC1_8                 |
| 19                      | 27                    | G4                     |                     36 | M6                      | PB1                                   | I/O        | FT              | -       | TIM1_CH3N, TIM3_CH4, SPI5_NSS/I2S5_WS, EVENTOUT          | ADC1_9                 |
| 20                      | 28                    | G3                     |                     37 | L6                      | PB2                                   | I/O        | FT              | -       | EVENTOUT                                                 | BOOT1                  |
| -                       | -                     | -                      |                     38 | M7                      | PE7                                   | I/O        | FT              | -       | TIM1_ETR, EVENTOUT                                       | -                      |
| -                       | -                     | -                      |                     39 | L7                      | PE8                                   | I/O        | FT              | -       | TIM1_CH1N, EVENTOUT                                      | -                      |
| -                       | -                     | -                      |                     40 | M8                      | PE9                                   | I/O        | FT              | -       | TIM1_CH1, EVENTOUT                                       | -                      |
| -                       | -                     | -                      |                     41 | L8                      | PE10                                  | I/O        | FT              | -       | TIM1_CH2N, EVENTOUT                                      | -                      |
| -                       | -                     | -                      |                     42 | M9                      | PE11                                  | I/O        | FT              | -       | TIM1_CH2, SPI4_NSS/I2S4_WS, SPI5_NSS/I2S5_WS, EVENTOUT   | -                      |
| -                       | -                     | -                      |                     43 | L9                      | PE12                                  | I/O        | FT              | -       | TIM1_CH3N, SPI4_SCK/I2S4_CK, SPI5_SCK/I2S5_CK, EVENTOUT  | -                      |
| -                       | -                     | -                      |                     44 | M10                     | PE13                                  | I/O        | FT              | -       | TIM1_CH3, SPI4_MISO, SPI5_MISO, EVENTOUT                 | -                      |
| -                       | -                     | -                      |                     45 | M11                     | PE14                                  | I/O        | FT              | -       | TIM1_CH4, SPI4_MOSI/I2S4_SD, SPI5_MOSI/I2S5_SD, EVENTOUT | -                      |
| -                       | -                     | -                      |                     46 | M12                     | PE15                                  | I/O        | FT              | -       | TIM1_BKIN, EVENTOUT                                      | -                      |

![Image](DS_stm32f411ce_artifacts/image_000056_955cd505906802a5f108d2b14c1baca854c40e62d2878a85d9fec38e67f1e1e1.png)

## Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   | Pin number - LQFP100   | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                  | Additional functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|--------------------------------------------------------------------------------------|------------------------|
| 21                      | 29                    | E3                     | 47                     | L10                     | PB10                                  | I/O        | FT              | -       | TIM2_CH3, I2C2_SCL, SPI2_SCK/I2S2_CK, I2S3_MCK, SDIO_D7, EVENTOUT                    | -                      |
| -                       | -                     | -                      | -                      | K9                      | PB11                                  | I/O        | FT              | -       | TIM2_CH4, I2C2_SDA, I2S2_CKIN, EVENTOUT                                              | -                      |
| 22                      | 30                    | G2                     | 48                     | L11                     | VCAP_1                                | S          | -               | -       | -                                                                                    | -                      |
| 23                      | 31                    | D3                     | 49                     | F12                     | VSS                                   | S          | -               | -       | -                                                                                    | -                      |
| 24                      | 32                    | F2                     | 50                     | G12                     | VDD                                   | S          | -               | -       | -                                                                                    | -                      |
| 25                      | 33                    | E2                     | 51                     | L12                     | PB12                                  | I/O        | FT              | -       | TIM1_BKIN, I2C2_SMBA, SPI2_NSS/I2S2_WS, SPI4_NSS/I2S4_WS, SPI3_SCK/I2S3_CK, EVENTOUT | -                      |
| 26                      | 34                    | G1                     | 52                     | K12                     | PB13                                  | I/O        | FT              | -       | TIM1_CH1N, SPI2_SCK/I2S2_CK, SPI4_SCK/I2S4_CK, EVENTOUT                              | -                      |
| 27                      | 35                    | F1                     | 53                     | K11                     | PB14                                  | I/O        | FT              | -       | TIM1_CH2N, SPI2_MISO, I2S2ext_SD, SDIO_D6, EVENTOUT                                  | -                      |
| 28                      | 36                    | E1                     | 54                     | K10                     | PB15                                  | I/O        | FT              | -       | RTC_50Hz, TIM1_CH3N, SPI2_MOSI/I2S2_SD, SDIO_CK, EVENTOUT                            | RTC_REFIN              |
| -                       | -                     | -                      | 55                     | -                       | PD8                                   | I/O        | FT              | -       | -                                                                                    | -                      |
| -                       | -                     | -                      | 56                     | K8                      | PD9                                   | I/O        | FT              | -       | -                                                                                    | -                      |
| -                       | -                     | -                      | 57                     | J12                     | PD10                                  | I/O        | FT              | -       | -                                                                                    | -                      |
| -                       | -                     | -                      | 58                     | J11                     | PD11                                  | I/O        | FT              | -       | -                                                                                    | -                      |
| -                       | -                     | -                      | 59                     | J10                     | PD12                                  | I/O        | FT              | -       | TIM4_CH1, EVENTOUT                                                                   | -                      |

![Image](DS_stm32f411ce_artifacts/image_000057_4eaddc386ee12ee4dc05d801b3b916421d2805cf13418c2a1cf35d06d219e495.png)

57

Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   |   Pin number - LQFP100 | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                 | Additional functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|---------------------------------------------------------------------|------------------------|
| -                       | -                     | -                      |                     60 | H12                     | PD13                                  | I/O        | FT              | -       | TIM4_CH2, EVENTOUT                                                  | -                      |
| -                       | -                     | -                      |                     61 | H11                     | PD14                                  | I/O        | FT              | -       | TIM4_CH3, EVENTOUT                                                  | -                      |
| -                       | -                     | -                      |                     62 | H10                     | PD15                                  | I/O        | FT              | -       | TIM4_CH4, EVENTOUT                                                  | -                      |
| -                       | 37                    | -                      |                     63 | E12                     | PC6                                   | I/O        | FT              | -       | TIM3_CH1, I2S2_MCK, USART6_TX, SDIO_D6, EVENTOUT                    | -                      |
| -                       | 38                    | -                      |                     64 | E11                     | PC7                                   | I/O        | FT              | -       | TIM3_CH2, SPI2_SCK/I2S2_CK, I2S3_MCK, USART6_RX, SDIO_D7, EVENTOUT  | -                      |
| -                       | 39                    | -                      |                     65 | E10                     | PC8                                   | I/O        | FT              | -       | TIM3_CH3, USART6_CK, SDIO_D0, EVENTOUT                              | -                      |
| -                       | 40                    | -                      |                     66 | D12                     | PC9                                   | I/O        | FT              | -       | MCO_2, TIM3_CH4, I2C3_SDA, I2S2_CKIN, SDIO_D1, EVENTOUT             | -                      |
| 29                      | 41                    | D1                     |                     67 | D11                     | PA8                                   | I/O        | FT              | -       | MCO_1, TIM1_CH1, I2C3_SCL, USART1_CK, USB_FS_SOF, SDIO_D1, EVENTOUT | -                      |
| 30                      | 42                    | D2                     |                     68 | D10                     | PA9                                   | I/O        | FT              | -       | TIM1_CH2, I2C3_SMBA, USART1_TX, USB_FS_VBUS, SDIO_D2, EVENTOUT      | OTG_FS_VBUS            |

![Image](DS_stm32f411ce_artifacts/image_000058_955cd505906802a5f108d2b14c1baca854c40e62d2878a85d9fec38e67f1e1e1.png)

## Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   |   Pin number - LQFP100 | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                               | Additional functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-----------------------------------------------------------------------------------|------------------------|
| 31                      | 43                    | C2                     |                     69 | C12                     | PA10                                  | I/O        | FT              | -       | TIM1_CH3, SPI5_MOSI/I2S5_SD, USART1_RX, USB_FS_ID, EVENTOUT                       | -                      |
| 32                      | 44                    | C1                     |                     70 | B12                     | PA11                                  | I/O        | FT              | -       | TIM1_CH4, SPI4_MISO, USART1_CTS, USART6_TX, USB_FS_DM, EVENTOUT                   | -                      |
| 33                      | 45                    | C3                     |                     71 | A12                     | PA12                                  | I/O        | FT              | -       | TIM1_ETR, SPI5_MISO, USART1_RTS, USART6_RX, USB_FS_DP, EVENTOUT                   | -                      |
| 34                      | 46                    | B3                     |                     72 | A11                     | PA13                                  | I/O        | FT              | -       | JTMS-SWDIO, EVENTOUT                                                              | -                      |
| -                       | -                     | -                      |                     73 | C11                     | VCAP_2                                | S          | -               | -       | -                                                                                 | -                      |
| 35                      | 47                    | B1                     |                     74 | F11                     | VSS                                   | S          | -               | -       | -                                                                                 | -                      |
| 36                      | 48                    | B2                     |                     75 | G11                     | VDD                                   | S          | -               | -       | -                                                                                 | -                      |
| 37                      | 49                    | A1                     |                     76 | A10                     | PA14                                  | I/O        | FT              | -       | JTCK-SWCLK, EVENTOUT                                                              | -                      |
| 38                      | 50                    | A2                     |                     77 | A9                      | PA15                                  | I/O        | FT              | -       | JTDI, TIM2_CH1/TIM2_ETR , SPI1_NSS/I2S1_WS, SPI3_NSS/I2S3_WS, USART1_TX, EVENTOUT | -                      |
| -                       | 51                    | -                      |                     78 | B11                     | PC10                                  | I/O        | FT              | -       | SPI3_SCK/I2S3_CK, SDIO_D2, EVENTOUT                                               | -                      |
| -                       | 52                    | -                      |                     79 | C10                     | PC11                                  | I/O        | FT              | -       | I2S3ext_SD, SPI3_MISO, SDIO_D3, EVENTOUT                                          | -                      |
| -                       | 53                    | -                      |                     80 | B10                     | PC12                                  | I/O        | FT              | -       | SPI3_MOSI/I2S3_SD, SDIO_CK, EVENTOUT                                              | -                      |

![Image](DS_stm32f411ce_artifacts/image_000059_20a1ef742a7c5a1aa1949371c0502f7323a6dcc9079af0054286e340ae0f8bb2.png)

57

Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   |   Pin number - LQFP100 | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                                   | Additional functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|---------------------------------------------------------------------------------------|------------------------|
| -                       | -                     | -                      |                     81 | C9                      | PD0                                   | I/O        | FT              | -       | EVENTOUT                                                                              | -                      |
| -                       | -                     | -                      |                     82 | B9                      | PD1                                   | I/O        | FT              | -       | EVENTOUT                                                                              | -                      |
| -                       | 54                    | -                      |                     83 | C8                      | PD2                                   | I/O        | FT              | -       | TIM3_ETR, SDIO_CMD, EVENTOUT                                                          | -                      |
| -                       | -                     | -                      |                     84 | B8                      | PD3                                   | I/O        | FT              | -       | SPI2_SCK/I2S2_CK, USART2_CTS, EVENTOUT                                                | -                      |
| -                       | -                     | -                      |                     85 | B7                      | PD4                                   | I/O        | FT              | -       | USART2_RTS, EVENTOUT                                                                  | -                      |
| -                       | -                     | -                      |                     86 | A6                      | PD5                                   | I/O        | FT              | -       | USART2_TX, EVENTOUT                                                                   | -                      |
| -                       | -                     | -                      |                     87 | B6                      | PD6                                   | I/O        | FT              | -       | SPI3_MOSI/I2S3_SD, USART2_RX, EVENTOUT                                                | -                      |
| -                       | -                     | -                      |                     88 | A5                      | PD7                                   | I/O        | FT              | -       | USART2_CK, EVENTOUT                                                                   | -                      |
| 39                      | 55                    | A3                     |                     89 | A8                      | PB3                                   | I/O        | FT              | -       | JTDO-SWO, TIM2_CH2, SPI1_SCK/I2S1_CK, SPI3_SCK/I2S3_CK, USART1_RX, I2C2_SDA, EVENTOUT | -                      |
| 40                      | 56                    | A4                     |                     90 | A7                      | PB4                                   | I/O        | FT              | -       | JTRST, TIM3_CH1, SPI1_MISO, SPI3_MISO, I2S3ext_SD, I2C3_SDA, SDIO_D0, EVENTOUT        | -                      |
| 41                      | 57                    | B4                     |                     91 | C5                      | PB5                                   | I/O        | TC              | -       | TIM3_CH2, I2C1_SMBA, SPI1_MOSI/I2S1_SD, SPI3_MOSI/I2S3_SD, SDIO_D3, EVENTOUT          | -                      |
| 42                      | 58                    | C4                     |                     92 | B5                      | PB6                                   | I/O        | FT              | -       | TIM4_CH1, I2C1_SCL, USART1_TX, EVENTOUT                                               | -                      |

![Image](DS_stm32f411ce_artifacts/image_000060_82e0ecb10044ef00b10543658a00373dd29ecd36830acf34962c1227ac0de539.png)

## Table 8. STM32F411xC/xE pin definitions (continued)

| Pin number - UFQFPN48   | Pin number - LQFP64   | Pin number - WLCSP49   | Pin number - LQFP100   | Pin number - UFBGA100   | Pin name (function after reset) (1)   | Pin type   | I/O structure   | Notes   | Alternate functions                                                           | Additional functions   |
|-------------------------|-----------------------|------------------------|------------------------|-------------------------|---------------------------------------|------------|-----------------|---------|-------------------------------------------------------------------------------|------------------------|
| 43                      | 59                    | D4                     | 93                     | B4                      | PB7                                   | I/O        | FT              | -       | TIM4_CH2, I2C1_SDA, USART1_RX, SDIO_D0, EVENTOUT                              | -                      |
| 44                      | 60                    | A5                     | 94                     | A4                      | BOOT0                                 | I          | B               | -       | -                                                                             | VPP                    |
| 45                      | 61                    | B5                     | 95                     | A3                      | PB8                                   | I/O        | FT              | -       | TIM4_CH3, TIM10_CH1, I2C1_SCL, SPI5_MOSI/I2S5_SD, I2C3_SDA, SDIO_D4, EVENTOUT | -                      |
| 46                      | 62                    | C5                     | 96                     | B3                      | PB9                                   | I/O        | FT              | -       | TIM4_CH4, TIM11_CH1, I2C1_SDA, SPI2_NSS/I2S2_WS, I2C2_SDA, SDIO_D5, EVENTOUT  | -                      |
| -                       | -                     | -                      | 97                     | C3                      | PE0                                   | I/O        | FT              | -       | TIM4_ETR, EVENTOUT                                                            | -                      |
| -                       | -                     | -                      | 98                     | A2                      | PE1                                   | I/O        | FT              | -       | EVENTOUT                                                                      | -                      |
| 47                      | 63                    | A6                     | 99                     | -                       | VSS                                   | S          | -               | -       | -                                                                             | -                      |
| -                       | -                     | B6                     | -                      | H3                      | PDR_ON                                | I          | FT              | -       | -                                                                             | -                      |
| 48                      | 64                    | A7                     | 100                    | -                       | VDD                                   | S          | -               | -       | -                                                                             | -                      |

1. Function availability depends on the chosen device.

2. PC13, PC14 and PC15 are supplied through the power switch. Since the switch only sinks a limited amount of current (3 mA), the use of GPIOs PC13 to PC15 in output mode is limited:
- The speed should not exceed 2 MHz with a maximum load of 30 pF.
- These I/Os must not be used as a current source (e.g. to drive an LED).
3. Main function after the first backup domain power-up. Later on, it depends on the contents of the RTC registers even after reset (because these registers are not reset by the main reset). For details on how to manage these I/Os, refer to the RTC register description sections in the STM32F411xx reference manual.
4. FT = 5 V tolerant except when in analog mode or oscillator mode (for PC14, PC15, PH0 and PH1).
5. If the device is delivered in an UFBGA100 and the BYPASS\_REG pin is set to VDD (Regulator off/internal reset ON mode), then PA0 is used as an internal Reset (active low)

![Image](DS_stm32f411ce_artifacts/image_000061_3df15522d11d1efc93dbf4d8c25c9751a26c96d2faff266db55d9e0d7eac60f3.png)

57

![Image](DS_stm32f411ce_artifacts/image_000062_7c8de7fc21b6bf38504d000dfff9c76b075a718119960ceb15f06c2cbccfd295.png)

## Table 9. Alternate function mapping

| Port   | AF00 - Port      | AF01 - SYS_AF TIM1/TIM2   | AF02 - TIM3/ TIM4/ TIM5   | AF03 - TIM9/ TIM10/ TIM11   | AF04 - I2C1/I2C2/ I2C3   | AF05 - SPI1/I2S1S PI2/ I2S2/SPI3/ I2S3   | AF06 - SPI2/I2S2/ SPI3/ I2S3/SPI4/ I2S4/SPI5/ I2S5   | AF07 - SPI3/I2S3/ USART1/ USART2   | AF08 - USART6   | AF09 - I2C2/ I2C3   | AF10 - OTG1_FS   | AF11   | AF12 - SDIO   | AF13   | AF14   | AF15      |
|--------|------------------|---------------------------|---------------------------|-----------------------------|--------------------------|------------------------------------------|------------------------------------------------------|------------------------------------|-----------------|---------------------|------------------|--------|---------------|--------|--------|-----------|
|        | PA0 -            | TIM2_CH1/ TIM2_ETR        | TIM5_CH1                  | -                           | -                        | -                                        | -                                                    | USART2_ CTS                        | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA1 -            | TIM2_CH2                  | TIM5_CH2                  | -                           | -                        | SPI4_MOSI /I2S4_SD                       | -                                                    | USART2_ RTS                        | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA2 -            | TIM2_CH3                  | TIM5_CH3                  | TIM9_CH1                    | -                        | I2S2_CKIN                                | -                                                    | USART2_ TX                         | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA3 -            | TIM2_CH4                  | TIM5_CH4                  | TIM9_CH2                    | -                        | I2S2_MCK                                 | -                                                    | USART2_ RX                         | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA4 -            | -                         | -                         | -                           | -                        | SPI1_NSS/I 2S1_WS                        | SPI3_NSS/I2 S3_WS                                    | USART2_ CK                         | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA5 -            | TIM2_CH1/ TIM2_ETR        | -                         | -                           | -                        | SPI1_SCK/I 2S1_CK                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA6 -            | TIM1_BKIN                 | TIM3_CH1                  | -                           | -                        | SPI1_MISO                                | I2S2_MCK                                             | -                                  | -               | -                   | -                | -      | SDIO_ CMD     | -      | -      | EVENT OUT |
|        | A PA7 -          | TIM1_CH1N                 | TIM3_CH2                  | -                           | -                        | SPI1_MOSI /I2S1_SD                       | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | Port PA8 MCO_1   | TIM1_CH1                  | -                         | -                           | I2C3_ SCL                | -                                        | -                                                    | USART1_ CK                         | -               | -                   | USB_FS_ SOF      | -      | SDIO_ D1      | -      | -      | EVENT OUT |
|        | PA9 -            | TIM1_CH2                  | -                         | -                           | I2C3_ SMBA               | -                                        | -                                                    | USART1_ TX                         | -               | -                   | USB_FS_ VBUS     | -      | SDIO_ D2      | -      | -      | EVENT OUT |
|        | PA10 -           | TIM1_CH3                  | -                         | -                           | -                        | -                                        | SPI5_MOSI/I 2S5_SD                                   | USART1_ RX                         | -               | -                   | USB_FS_ ID       | -      | -             | -      | -      | EVENT OUT |
|        | PA11 -           | TIM1_CH4                  | -                         | -                           | -                        | -                                        | SPI4_MISO                                            | USART1_ CTS                        | USART6_ TX      | -                   | USB_FS_ DM       | -      | -             | -      | -      | EVENT OUT |
|        | PA12 -           | TIM1_ETR                  | -                         | -                           | -                        | -                                        | SPI5_MISO                                            | USART1_ RTS                        | USART6_ RX      | -                   | USB_FS_ DP       | -      | -             | -      | -      | EVENT OUT |
|        | PA13 JTMS- SWDIO | -                         | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA14 JTCK- SWCLK | -                         | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
|        | PA15 JTDI        | TIM2_CH1/ TIM2_ETR        | -                         | -                           | -                        | SPI1_NSS/I 2S1_WS                        | SPI3_NSS/I2 S3_WS                                    | USART1_ TX                         | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |

![Image](DS_stm32f411ce_artifacts/image_000063_32df3430712309e32db0a2e6c81809176fd67296ce0ff5021fd6c1193f2cd113.png)

Table 9. Alternate function mapping (continued)

| Port   | Port     | AF00 - SYS_AF TIM1/TIM2   | AF01 - TIM3/ TIM4/ TIM5   | AF02 - TIM9/ TIM10/ TIM11   | AF03 - I2C1/I2C2/ I2C3   | AF04 AF05 - SPI1/I2S1S PI2/ I2S2/SPI3/ I2S3   | AF06 - SPI2/I2S2/ SPI3/ I2S3/SPI4/ I2S4/SPI5/ I2S5   | AF07 - SPI3/I2S3/ USART1/ USART2   | AF08 - USART6   | AF09 - I2C2/ I2C3   | AF10 - OTG1_FS   | AF11   | AF12 - SDIO   |    | AF13 AF14   | AF15      |
|--------|----------|---------------------------|---------------------------|-----------------------------|--------------------------|-----------------------------------------------|------------------------------------------------------|------------------------------------|-----------------|---------------------|------------------|--------|---------------|----|-------------|-----------|
|        | PB0      | - TIM1_CH2N               | TIM3_CH3                  | -                           | -                        | -                                             | SPI5_SCK /I2S5_CK                                    |                                    | -               | -                   | -                | -      | -             | -  | -           | EVENT OUT |
|        | PB1      | - TIM1_CH3N               | TIM3_CH4                  | -                           | -                        | -                                             | SPI5_NSS /I2S5_WS                                    |                                    | -               | -                   | -                | -      | -             | -  | -           | EVENT OUT |
|        | PB2      | - -                       | -                         | -                           | -                        | -                                             | -                                                    | -                                  | -               | -                   | -                | -      | -             | -  | -           | EVENT OUT |
|        | PB3      | JTDO- SWO TIM2_CH2        | -                         | -                           | -                        | SPI1_SCK/I 2S1_CK                             | SPI3_SCK /I2S3_CK                                    | USART1_ RX                         | -               | I2C2_SDA            | -                | -      | -             | -  | -           | EVENT OUT |
|        | PB4      | JTRST                     | TIM3_CH1                  | -                           | -                        | SPI1_MISO                                     | SPI3_MISO                                            | I2S3ext_S D                        | -               | I2C3_SDA            |                  |        | SDIO_ D0      | -  | -           | EVENT OUT |
|        | PB5      | - -                       | TIM3_CH2                  | -                           | I2C1_SMB A               | SPI1_MOSI /I2S1_SD                            | SPI3_MOSI/ I2S3_SD                                   |                                    | -               | -                   | -                | -      | SDIO_ D3      | -  | -           | EVENT OUT |
|        | PB6      | - -                       | TIM4_CH1                  | -                           | I2C1_SCL                 | -                                             | -                                                    | USART1_ TX                         | -               | -                   | -                | -      |               | -  | -           | EVENT OUT |
|        | B PB7    | - -                       | TIM4_CH2                  | -                           | I2C1_SDA                 | -                                             | -                                                    | USART1_ RX                         | -               | -                   | -                | -      | SDIO_ D0      | -  | -           | EVENT OUT |
|        | Port PB8 | - -                       | TIM4_CH3                  | TIM10_CH1                   | I2C1_SCL                 | -                                             | SPI5_MOSI/ I2S5_SD                                   | -                                  | -               | I2C3_SDA            | -                | -      | SDIO_ D4      | -  | -           | EVENT OUT |
|        | PB9      | - -                       | TIM4_CH4                  | TIM11_CH1                   | I2C1_SDA                 | SPI2_NSS/I 2S2_WS                             | -                                                    | -                                  | -               | I2C2_SDA            | -                | -      | SDIO_ D5      | -  | -           | EVENT OUT |
|        | PB10     | - TIM2_CH3                | -                         | -                           | I2C2_SCL                 | SPI2_SCK/I 2S2_CK                             | I2S3_MCK                                             | -                                  | -               | -                   | -                | -      | SDIO_ D7      | -  | -           | EVENT OUT |
|        | PB11     | - TIM2_CH4                | -                         | -                           | I2C2_SDA                 | I2S2_CKIN                                     | -                                                    | -                                  | -               | -                   | -                | -      | -             | -  | -           | EVENT OUT |
|        | PB12     | - TIM1_BKIN               | -                         | -                           | I2C2_SMB A               | SPI2_NSS/I 2S2_WS                             | SPI4_NSS /I2S4_WS                                    | SPI3_SCK /I2S3_CK                  | -               | -                   | -                | -      | -             | -  | -           | EVENT OUT |
|        | PB13     | - TIM1_CH1N               | -                         | -                           | -                        | SPI2_SCK/I 2S2_CK                             | SPI4_SCK/ I2S4_CK                                    | -                                  | -               | -                   | -                | -      | -             | -  | -           | EVENT OUT |
|        | PB14     | - TIM1_CH2N               | -                         | -                           | -                        | SPI2_MISO                                     | I2S2ext_SD                                           | -                                  | -               | -                   | -                | -      | SDIO_ D6      | -  | -           | EVENT OUT |
|        | PB15     | RTC_50H z TIM1_CH3N       | -                         | -                           | -                        | SPI2_MOSI /I2S2_SD                            | -                                                    | -                                  | -               | -                   | -                | -      | SDIO_ CK      | -  | -           | EVENT OUT |

Table 9. Alternate function mapping (continued)

| Port             | AF00 - SYS_AF   | AF01 - TIM1/TIM2   | AF02 - TIM3/ TIM4/ TIM5   | AF03 - TIM9/ TIM10/ TIM11   | AF04 - I2C1/I2C2/ I2C3   | AF05 - SPI1/I2S1S PI2/ I2S2/SPI3/ I2S3   | AF06 - SPI2/I2S2/ SPI3/ I2S3/SPI4/ I2S4/SPI5/ I2S5   | AF07 - SPI3/I2S3/ USART1/ USART2   | AF08 - USART6   | AF09 - I2C2/ I2C3   | AF10 - OTG1_FS   | AF11   | AF12 - SDIO   | AF13   | AF14   | AF15      |
|------------------|-----------------|--------------------|---------------------------|-----------------------------|--------------------------|------------------------------------------|------------------------------------------------------|------------------------------------|-----------------|---------------------|------------------|--------|---------------|--------|--------|-----------|
| PC0              | -               | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PC1              | -               | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PC2              | -               | -                  | -                         | -                           | -                        | SPI2_MISO                                | I2S2ext_SD                                           | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PC3              | -               | -                  | -                         | -                           | -                        | SPI2_MOSI /I2S2_SD                       | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PC4              | -               | -                  | -                         | -                           | -                        |                                          | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PC5              | -               | -                  | -                         | -                           | -                        |                                          | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| DS10314 PC6      | -               | -                  | TIM3_CH1                  | -                           | -                        | I2S2_MCK                                 | -                                                    | -                                  | USART6_ TX      | -                   | -                | -      | SDIO_ D6      | -      | -      | EVENT OUT |
| Rev 8 Port C PC7 | -               | -                  | TIM3_CH2                  | -                           | -                        | SPI2_SCK/I 2S2_CK                        | I2S3_MCK                                             | -                                  | USART6_ RX      | -                   | -                | -      | SDIO_ D7      | -      | -      | EVENT OUT |
| PC8              | -               | -                  | TIM3_CH3                  | -                           | -                        | -                                        | -                                                    | -                                  | USART6_ CK      | -                   | -                | -      | SDIO_ D0      | -      | -      | EVENT OUT |
| PC9              | MCO_2           | -                  | TIM3_CH4                  | -                           | I2C3_SDA                 | I2S2_CKIN                                | -                                                    | -                                  |                 | -                   | -                | -      | SDIO_ D1      | -      | -      | EVENT OUT |
| PC10             | -               | -                  | -                         | -                           | -                        | -                                        | SPI3_SCK/I2 S3_CK                                    | -                                  | -               | -                   | -                | -      | SDIO_ D2      | -      | -      | EVENT OUT |
| PC11             | -               | -                  | -                         | -                           | -                        | I2S3ext_SD                               | SPI3_MISO                                            | -                                  | -               | -                   | -                | -      | SDIO_ D3      | -      | -      | EVENT OUT |
| PC12             | -               | -                  | -                         | -                           | -                        | -                                        | SPI3_MOSI/I 2S3_SD                                   | -                                  | -               | -                   | -                | -      | SDIO_ CK      | -      | -      | EVENT OUT |
| PC13             | -               | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | -         |
| PC14             | -               | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | -         |
| PC15             | -               | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | -         |

![Image](DS_stm32f411ce_artifacts/image_000064_f42a64af65aff2ff63df432db128de806b933c66f15e4668da41ef0f1a40be85.png)

![Image](DS_stm32f411ce_artifacts/image_000065_32df3430712309e32db0a2e6c81809176fd67296ce0ff5021fd6c1193f2cd113.png)

Table 9. Alternate function mapping (continued)

| AF00 - Port SYS_AF   | AF01 - TIM1/TIM2   | AF02 - TIM3/ TIM4/ TIM5   | AF03 - TIM9/ TIM10/ TIM11   | AF04 - I2C1/I2C2/ I2C3   | AF05 - SPI1/I2S1S PI2/ I2S2/SPI3/ I2S3   | AF06 - SPI2/I2S2/ SPI3/ I2S3/SPI4/ I2S4/SPI5/ I2S5   | AF07 - SPI3/I2S3/ USART1/ USART2   | AF08 - USART6   | AF09 - I2C2/ I2C3   | AF10 - OTG1_FS   | AF11   | AF12 - SDIO   | AF13   | AF14   | AF15      |
|----------------------|--------------------|---------------------------|-----------------------------|--------------------------|------------------------------------------|------------------------------------------------------|------------------------------------|-----------------|---------------------|------------------|--------|---------------|--------|--------|-----------|
| PD0 -                | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD1 -                | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD2 -                | -                  | TIM3_ETR                  | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | SDIO_ CMD     |        |        | EVENT OUT |
| PD3 -                | -                  | -                         | -                           | -                        | SPI2_SCK/I 2S2_CK                        |                                                      | USART2_ CTS                        | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD4 -                | -                  | -                         | -                           | -                        | -                                        | -                                                    | USART2_ RTS                        | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD5 -                | -                  | -                         | -                           | -                        | -                                        | -                                                    | USART2_ TX                         | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD6 -                | -                  | -                         | -                           | -                        | SPI3_MOSI /I2S3_SD                       | -                                                    | USART2_ RX                         | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| D PD7 -              | -                  | -                         | -                           | -                        | -                                        | -                                                    | USART2_ CK                         | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| Port PD8 -           | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD9 -                | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD10 -               | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD11 -               | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD12 -               | -                  | TIM4_CH1                  | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD13 -               | -                  | TIM4_CH2                  | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD14 -               | -                  | TIM4_CH3                  | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PD15 -               | -                  | TIM4_CH4                  | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |

![Image](DS_stm32f411ce_artifacts/image_000066_7c8de7fc21b6bf38504d000dfff9c76b075a718119960ceb15f06c2cbccfd295.png)

Table 9. Alternate function mapping (continued)

| Port     | AF00 - SYS_AF   | AF01 - TIM1/TIM2   | AF02 - TIM3/ TIM4/ TIM5   | AF03 - TIM9/ TIM10/ TIM11   | AF04 - I2C1/I2C2/ I2C3   | AF05 - SPI1/I2S1S PI2/ I2S2/SPI3/ I2S3   | AF06 - SPI2/I2S2/ SPI3/ I2S3/SPI4/ I2S4/SPI5/ I2S5   | AF07 - SPI3/I2S3/ USART1/ USART2   | AF08 - USART6   | AF09 - I2C2/ I2C3   | AF10 - OTG1_FS   | AF11   | AF12 - SDIO   | AF13   | AF14   | AF15      |
|----------|-----------------|--------------------|---------------------------|-----------------------------|--------------------------|------------------------------------------|------------------------------------------------------|------------------------------------|-----------------|---------------------|------------------|--------|---------------|--------|--------|-----------|
| PE0      | -               | -                  | TIM4_ETR                  | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE1      | -               | -                  |                           | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE2      | TRACECL K       | -                  | -                         | -                           | -                        | SPI4_SCK/I 2S4_CK                        | SPI5_SCK/I2 S5_CK                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE3      | TRACED0         | -                  | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE4      | TRACED1         | -                  | -                         | -                           | -                        | SPI4_NSS/I 2S4_WS                        | SPI5_NSS/I2 S5_WS                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE5      | TRACED2         | -                  | -                         | TIM9_CH1                    | -                        | SPI4_MISO                                | SPI5_MISO                                            | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE6      | TRACED3         | -                  | -                         | TIM9_CH2                    | -                        | SPI4_MOSI /I2S4_SD                       | SPI5_MOSI/I 2S5_SD                                   | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| E PE7    | -               | TIM1_ETR           | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| Port PE8 | -               | TIM1_CH1N          | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE9      | -               | TIM1_CH1           | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE10     | -               | TIM1_CH2N          | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE11     | -               | TIM1_CH2           | -                         | -                           | -                        | SPI4_NSS/I 2S4_WS                        | SPI5_NSS/I2 S5_WS                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE12     | -               | TIM1_CH3N          | -                         | -                           | -                        | SPI4_SCK/I 2S4_CK                        | SPI5_SCK/I2 S5_CK                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE13     | -               | TIM1_CH3           | -                         | -                           | -                        | SPI4_MISO                                | SPI5_MISO                                            | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE14     | -               | TIM1_CH4           | -                         | -                           | -                        | SPI4_MOSI /I2S4_SD                       | SPI5_MOSI/I 2S5_SD                                   | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |
| PE15     | -               | TIM1_BKIN          | -                         | -                           | -                        | -                                        | -                                                    | -                                  | -               | -                   | -                | -      | -             | -      | -      | EVENT OUT |

![Image](DS_stm32f411ce_artifacts/image_000067_eec3948adbb0a75326bc5d0af10468133f1c5132f6845e50b5294f094142211a.png)

Table 9. Alternate function mapping (continued)

|          | AF00   | AF01      | AF02             | AF03               | AF04            | AF05                            | AF06                                        | AF07                      | AF08   | AF09       | AF10    | AF11   | AF12   | AF13   | AF14   | AF15   |
|----------|--------|-----------|------------------|--------------------|-----------------|---------------------------------|---------------------------------------------|---------------------------|--------|------------|---------|--------|--------|--------|--------|--------|
| Port     | SYS_AF | TIM1/TIM2 | TIM3/ TIM4/ TIM5 | TIM9/ TIM10/ TIM11 | I2C1/I2C2/ I2C3 | SPI1/I2S1S PI2/ I2S2/SPI3/ I2S3 | SPI2/I2S2/ SPI3/ I2S3/SPI4/ I2S4/SPI5/ I2S5 | SPI3/I2S3/ USART1/ USART2 | USART6 | I2C2/ I2C3 | OTG1_FS |        | SDIO   |        |        |        |
| H PH0    | -      | -         | -                | -                  | -               | -                               | -                                           | -                         | -      | -          | -       | -      | -      | -      | -      | -      |
| Port PH1 | -      | -         | -                | -                  | -               | -                               | -                                           | -                         | -      | -          | -       | -      | -      | -      | -      | -      |

## 5 Memory mapping

The memory map is shown in Figure 14.

Figure 14. Memory map

![Image](DS_stm32f411ce_artifacts/image_000068_206dc7605b43192da4b7d4cb323fb061697b59d21b73c40b26f2e56b33eb8285.png)

Table 10. STM32F411xC/xE register boundary addresses

| Bus        | Boundary address          | Peripheral                     |
|------------|---------------------------|--------------------------------|
|            | 0xE010 0000 - 0xFFFF FFFF | Reserved                       |
| Cortex®-M4 | 0xE000 0000 - 0xE00F FFFF | Cortex-M4 internal peripherals |
|            | 0x5004 0000 - 0xDFFF FFFF | Reserved                       |

![Image](DS_stm32f411ce_artifacts/image_000069_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

![Image](DS_stm32f411ce_artifacts/image_000070_6d82ef6ac500f12c6af7d3254a778149fbb6d4f6ade47e49b488090ffc194fc9.png)

Table 10. STM32F411xC/xE register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral               |
|-------|---------------------------|--------------------------|
| AHB2  | 0x5000 0000 - 0x5003 FFFF | USB OTG FS               |
| AHB1  | 0x4002 6800 - 0x4FFF FFFF | Reserved                 |
| AHB1  | 0x4002 6400 - 0x4002 67FF | DMA2                     |
| AHB1  | 0x4002 6000 - 0x4002 63FF | DMA1                     |
| AHB1  | 0x4002 5000 - 0x4002 4FFF | Reserved                 |
| AHB1  | 0x4002 3C00 - 0x4002 3FFF | Flash interface register |
| AHB1  | 0x4002 3800 - 0x4002 3BFF | RCC                      |
| AHB1  | 0x4002 3400 - 0x4002 37FF | Reserved                 |
| AHB1  | 0x4002 3000 - 0x4002 33FF | CRC                      |
| AHB1  | 0x4002 2000 - 0x4002 2FFF | Reserved                 |
| AHB1  | 0x4002 1C00 - 0x4002 1FFF | GPIOH                    |
| AHB1  | 0x4002 1400 - 0x4002 1BFF | Reserved                 |
| AHB1  | 0x4002 1000 - 0x4002 13FF | GPIOE                    |
| AHB1  | 0x4002 0C00 - 0x4002 0FFF | GPIOD                    |
| AHB1  | 0x4002 0800 - 0x4002 0BFF | GPIOC                    |
| AHB1  | 0x4002 0400 - 0x4002 07FF | GPIOB                    |
| AHB1  | 0x4002 0000 - 0x4002 03FF | GPIOA                    |

57

Table 10. STM32F411xC/xE register boundary addresses (continued)

| Bus   | Boundary address           | Peripheral   |
|-------|----------------------------|--------------|
| APB2  | 0x4001 5400- 0x4001 FFFF   | Reserved     |
| APB2  | 0x4001 5000 - 0x4001 53FFF | SPI5/I2S5    |
| APB2  | 0x4001 4800 - 0x4001 4BFF  | TIM11        |
| APB2  | 0x4001 4400 - 0x4001 47FF  | TIM10        |
| APB2  | 0x4001 4000 - 0x4001 43FF  | TIM9         |
| APB2  | 0x4001 3C00 - 0x4001 3FFF  | EXTI         |
| APB2  | 0x4001 3800 - 0x4001 3BFF  | SYSCFG       |
| APB2  | 0x4001 3400 - 0x4001 37FF  | SPI4/I2S4    |
| APB2  | 0x4001 3000 - 0x4001 33FF  | SPI1/I2S1    |
| APB2  | 0x4001 2C00 - 0x4001 2FFF  | SDIO         |
| APB2  | 0x4001 2400 - 0x4001 2BFF  | Reserved     |
| APB2  | 0x4001 2000 - 0x4001 23FF  | ADC1         |
| APB2  | 0x4001 1800 - 0x4001 1FFF  | Reserved     |
| APB2  | 0x4001 1400 - 0x4001 17FF  | USART6       |
| APB2  | 0x4001 1000 - 0x4001 13FF  | USART1       |
| APB2  | 0x4001 0400 - 0x4001 0FFF  | Reserved     |
| APB2  | 0x4001 0000 - 0x4001 03FF  | TIM1         |
| APB2  | 0x4000 7400 - 0x4000 FFFF  | Reserved     |

![Image](DS_stm32f411ce_artifacts/image_000071_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

![Image](DS_stm32f411ce_artifacts/image_000072_6d82ef6ac500f12c6af7d3254a778149fbb6d4f6ade47e49b488090ffc194fc9.png)

Table 10. STM32F411xC/xE register boundary addresses (continued)

| Bus   | Boundary address          | Peripheral          |
|-------|---------------------------|---------------------|
| APB1  | 0x4000 7000 - 0x4000 73FF | PWR                 |
| APB1  | 0x4000 6000 - 0x4000 6FFF | Reserved            |
| APB1  | 0x4000 5C00 - 0x4000 5FFF | I2C3                |
| APB1  | 0x4000 5800 - 0x4000 5BFF | I2C2                |
| APB1  | 0x4000 5400 - 0x4000 57FF | I2C1                |
| APB1  | 0x4000 4800 - 0x4000 53FF | Reserved            |
| APB1  | 0x4000 4400 - 0x4000 47FF | USART2              |
| APB1  | 0x4000 4000 - 0x4000 43FF | I2S3ext             |
| APB1  | 0x4000 3C00 - 0x4000 3FFF | SPI3 / I2S3         |
| APB1  | 0x4000 3800 - 0x4000 3BFF | SPI2 / I2S2         |
| APB1  | 0x4000 3400 - 0x4000 37FF | I2S2ext             |
| APB1  | 0x4000 3000 - 0x4000 33FF | IWDG                |
| APB1  | 0x4000 2C00 - 0x4000 2FFF | WWDG                |
| APB1  | 0x4000 2800 - 0x4000 2BFF | RTC & BKP Registers |
| APB1  | 0x4000 1000 - 0x4000 27FF | Reserved            |
| APB1  | 0x4000 0C00 - 0x4000 0FFF | TIM5                |
| APB1  | 0x4000 0800 - 0x4000 0BFF | TIM4                |
| APB1  | 0x4000 0400 - 0x4000 07FF | TIM3                |
| APB1  | 0x4000 0000 - 0x4000 03FF | TIM2                |

57

## 6 Electrical characteristics

## 6.1 Parameter conditions

Unless otherwise specified, all voltages are referenced to VSS.

## 6.1.1 Minimum and maximum values

Unless otherwise specified the minimum and maximum values are guaranteed in the worst conditions of ambient temperature, supply voltage and frequencies by tests in production on 100% of the devices with an ambient temperature at TA = 25 °C and TA = TAmax (given by the selected temperature range).

Data based on characterization results, design simulation and/or technology characteristics are indicated in the table footnotes and are not tested in production. Based on characterization, the minimum and maximum values refer to sample tests and represent the mean value plus or minus three times the standard deviation (mean ±3 σ).

## 6.1.2 Typical values

Unless otherwise specified, typical data are based on TA = 25 °C, VDD = 3.3 V (for the 1.7 V ≤ VDD ≤ 3.6 V voltage range). They are given only as design guidelines and are not tested.

Typical ADC accuracy values are determined by characterization of a batch of samples from a standard diffusion lot over the full temperature range, where 95% of the devices have an error less than or equal to the value indicated (mean ±2 σ).

## 6.1.3 Typical curves

Unless otherwise specified, all typical curves are given only as design guidelines and are not tested.

## 6.1.4 Loading capacitor

The loading conditions used for pin parameter measurement are shown in Figure 15.

Figure 15. Pin loading conditions

![Image](DS_stm32f411ce_artifacts/image_000073_46e777569a9a025da051226c67c0c0eae53e46803e055c8592be9884c8950903.png)

![Image](DS_stm32f411ce_artifacts/image_000074_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 6.1.5 Pin input voltage

The input voltage measurement on a pin of the device is described in Figure 16.

Figure 16. Input voltage measurement

![Image](DS_stm32f411ce_artifacts/image_000075_3ca9d949aeb9ddd81c028d911ed8f376e5087ef18add36817f008a8e56b086c7.png)

![Image](DS_stm32f411ce_artifacts/image_000076_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

124

## 6.1.6 Power supply scheme

Figure 17. Power supply scheme

![Image](DS_stm32f411ce_artifacts/image_000077_ddb312fa08e4ed80f42e6b3cbba9a7d13a73e880c7813e73148efdb3fbf6ae27.png)

1. To connect PDR\_ON pin, refer to Section 3.15: Power supply supervisor.
2. The 4.7 µF ceramic capacitor must be connected to one of the VDD pin.
3. VCAP\_2 pad is only available on LQFP100 and UFBGA100 packages.
4. VDDA=VDD and VSSA=VSS.

Caution: Each power supply pair (for example VDD/VSS, VDDA/VSSA) must be decoupled with filtering ceramic capacitors as shown above. These capacitors must be placed as close as possible to, or below, the appropriate pins on the underside of the PCB to ensure good operation of the device. It is not recommended to remove filtering capacitors to reduce PCB size or cost. This might cause incorrect operation of the device.

![Image](DS_stm32f411ce_artifacts/image_000078_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

## 6.1.7 Current consumption measurement

Figure 18. Current consumption measurement scheme

![Image](DS_stm32f411ce_artifacts/image_000079_4738d4dd97ce3bf549175f6ff6afd74ce6a90512932bb25e21c213db3e0df7fa.png)

## 6.2 Absolute maximum ratings

Stresses above the absolute maximum ratings listed in Table 11: Voltage characteristics, Table 12: Current characteristics, and Table 13: Thermal characteristics may cause permanent damage to the device. These are stress ratings only and functional operation of the device at these conditions is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

Table 11. Voltage characteristics

| Symbol                | Ratings                                                         | Min                                                                   | Max                                                                   | Unit   |
|-----------------------|-----------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|--------|
| VDD-VSS               | External main supply voltage (including VDDA, VDD and VBAT) (1) | -0.3                                                                  | 4.0                                                                   |        |
|                       | Input voltage on FT and TC pins (2)                             | VSS-0.3                                                               | VDD+4.0                                                               | V      |
| VIN                   | Input voltage on any other pin                                  | VSS-0.3                                                               | 4.0                                                                   |        |
|                       | Input voltage for BOOT0                                         | VSS                                                                   | 9.0                                                                   |        |
| &#124;ΔVDDx&#124;     | Variations between different VDD power pins                     | -                                                                     | 50                                                                    | mV     |
| &#124;VSSX -VSS&#124; | Variations between all the different ground pins                | -                                                                     | 50                                                                    |        |
| VESD(HBM)             | Electrostatic discharge voltage (human body model)              | see Section 6.3.14: Absolute maximum ratings (electrical sensitivity) | see Section 6.3.14: Absolute maximum ratings (electrical sensitivity) |        |

1. All main power (VDD, VDDA) and ground (VSS, VSSA) pins must always be connected to the external power supply, in the permitted range.

2. VIN maximum value must always be respected. Refer to Table 12 for the values of the maximum allowed injected current.

![Image](DS_stm32f411ce_artifacts/image_000080_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

124

Table 12. Current characteristics

| Symbol        | Ratings                                                              | Max.   | Unit   |
|---------------|----------------------------------------------------------------------|--------|--------|
| ΣIVDD         | Total current into sum of all VDD_x power lines (source) (1)         | 160    | mA     |
| Σ IVSS        | Total current out of sum of all VSS_x ground lines (sink) (1)        | -160   | mA     |
| IVDD          | Maximum current into each VDD_x power line (source) (1)              | 100    | mA     |
| IVSS          | Maximum current out of each VSS_x ground line (sink) (1)             | -100   | mA     |
| IIO           | Output current sunk by any I/O and control pin                       | 25     | mA     |
| IIO           | Output current sourced by any I/O and control pin                    | -25    | mA     |
| ΣIIO          | Total output current sunk by sum of all I/O and control pins (2)     | 120    | mA     |
| ΣIIO          | Total output current sourced by sum of all I/Os and control pins (2) | -120   | mA     |
| IINJ(PIN) (3) | Injected current on FT and TC pins (4)                               | -5/+0  | mA     |
| IINJ(PIN) (3) | Injected current on NRST and B pins (4)                              | -5/+0  | mA     |
| ΣIINJ(PIN)    | Total injected current (sum of all I/O and control pins) (5)         | ±25    | mA     |

1. All main power (VDD, VDDA) and ground (VSS, VSSA) pins must always be connected to the external power supply, in the permitted range.

2. This current consumption must be correctly distributed over all I/Os and control pins.
3. Negative injection disturbs the analog performance of the device. See note in Section 6.3.20: 12-bit ADC characteristics.
4. Positive injection is not possible on these I/Os and does not occur for input voltages lower than the specified maximum value.
5. When several inputs are submitted to a current injection, the maximum ΣIINJ(PIN) is the absolute sum of the positive and negative injected currents (instantaneous values).

Table 13. Thermal characteristics

| Symbol   | Ratings                                                                             | Value        | Unit   |
|----------|-------------------------------------------------------------------------------------|--------------|--------|
| TSTG     | Storage temperature range                                                           | -65 to +150  | °C     |
| TJ       | Maximum junction temperature                                                        | 130          | °C     |
| TLEAD    | Maximum lead temperature during soldering (WLCSP49, LQFP64/100, UFQFPN48, UFBGA100) | see note (1) | °C     |

1. Compliant with JEDEC Std J-STD-020D (for small body, Sn-Pb or Pb assembly), the ST ECOPACK ® 7191395 specification, and the European directive on Restrictions on Hazardous Substances (ROHS directive 2011/65/EU, July 2011).

![Image](DS_stm32f411ce_artifacts/image_000081_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 6.3 Operating conditions

## 6.3.1 General operating conditions

Table 14. General operating conditions

| Symbol      | Parameter                                                                                   | Conditions                                                          | Min      | Typ   | Max      | Unit   |
|-------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------|----------|-------|----------|--------|
| fHCLK       | Internal AHB clock frequency                                                                | Power Scale3: Regulator ON, VOS[1:0] bits in PWR_CR register = 0x01 | 0        | -     | 64       | MHz    |
| fHCLK       | Internal AHB clock frequency                                                                | Power Scale2: Regulator ON, VOS[1:0] bits in PWR_CR register = 0x10 | 0        | -     | 84       | MHz    |
| fHCLK       | Internal AHB clock frequency                                                                | Power Scale1: Regulator ON, VOS[1:0] bits in PWR_CR register = 0x11 | 0        | -     | 100      | MHz    |
| fPCLK1      | Internal APB1 clock frequency                                                               |                                                                     | 0        | -     | 50       | MHz    |
| fPCLK2      | Internal APB2 clock frequency                                                               |                                                                     | 0        | -     | 100      | MHz    |
| VDD         | Standard operating voltage                                                                  |                                                                     | 1.7 (1)  | -     | 3.6      | V      |
| VDDA (2)(3) | Analog operating voltage (ADC limited to 1.2 M samples)                                     | Must be the same potential as VDD (4)                               | 1.7 (1)  | -     | 2.4      | V      |
| VDDA (2)(3) | Analog operating voltage (ADC limited to 2.4 M samples)                                     | Must be the same potential as VDD (4)                               | 2.4      | -     | 3.6      | V      |
| VBAT        | Backup operating voltage                                                                    |                                                                     | 1.65     | -     | 3.6      | V      |
| V12         | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                  | VOS[1:0] bits in PWR_CR register = 0x01 Max frequency 64 MHz        | 1.08 (5) | 1.14  | 1.20 (5) | V      |
| V12         | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                  | VOS[1:0] bits in PWR_CR register = 0x10 Max frequency 84 MHz        | 1.20 (5) | 1.26  | 1.32 (5) | V      |
| V12         | Regulator ON: 1.2 V internal voltage on VCAP_1/VCAP_2 pins                                  | VOS[1:0] bits in PWR_CR register = 0x11 Max frequency 100 MHz       | 1.26     | 1.32  | 1.38     | V      |
| V12         | Regulator OFF: 1.2 V external voltage must be supplied on VCAP_1/VCAP_2 pins                | Max frequency 64 MHz                                                | 1.10     | 1.14  | 1.20     | V      |
| V12         | Regulator OFF: 1.2 V external voltage must be supplied on VCAP_1/VCAP_2 pins                | Max frequency 84 MHz                                                | 1.20     | 1.26  | 1.32     | V      |
| V12         | Regulator OFF: 1.2 V external voltage must be supplied on VCAP_1/VCAP_2 pins                | Max frequency 100 MHz                                               | 1.26     | 1.32  | 1.38     | V      |
| VIN         | Input voltage on RST, FT and TC pins (6)                                                    | 2 V ≤ VDD ≤ 3.6 V                                                   | -0.3     | -     | 5.5      | V      |
| VIN         | Input voltage on RST, FT and TC pins (6)                                                    | VDD ≤ 2 V                                                           | -0.3     | -     | 5.2      | V      |
| PD          | Input voltage on BOOT0 pin Power dissipation at TA = 85°C (range 6) or 105 °C (range 7) (7) | -                                                                   | 0        | -     | 9        |        |
| PD          | Input voltage on BOOT0 pin Power dissipation at TA = 85°C (range 6) or 105 °C (range 7) (7) | UFQFPN48 WLCSP49                                                    | - -      | - -   | 625 392  | mW     |
| PD          | Input voltage on BOOT0 pin Power dissipation at TA = 85°C (range 6) or 105 °C (range 7) (7) | LQFP64                                                              | -        |       |          | mW     |
| PD          | Input voltage on BOOT0 pin Power dissipation at TA = 85°C (range 6) or 105 °C (range 7) (7) | LQFP100                                                             | -        | - -   | 425 465  | mW     |
| PD          | Input voltage on BOOT0 pin Power dissipation at TA = 85°C (range 6) or 105 °C (range 7) (7) | UFBGA100                                                            | -        | -     | 323      | mW     |

![Image](DS_stm32f411ce_artifacts/image_000082_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

124

Table 14. General operating conditions (continued)

| Symbol   | Parameter                                      | Conditions                | Min   | Typ   |   Max | Unit   |
|----------|------------------------------------------------|---------------------------|-------|-------|-------|--------|
| PD       | Power dissipation at TA = 125 °C (range 3) (7) | UFQFPN48                  | -     | -     |   156 | mW     |
| PD       | Power dissipation at TA = 125 °C (range 3) (7) | WLCSP49                   | -     | -     |    98 | mW     |
| PD       | Power dissipation at TA = 125 °C (range 3) (7) | LQFP64                    | -     | -     |   106 | mW     |
| PD       | Power dissipation at TA = 125 °C (range 3) (7) | LQFP100                   | -     | -     |   116 | mW     |
| PD       | Power dissipation at TA = 125 °C (range 3) (7) | UFBGA100                  | -     | -     |    81 | mW     |
| TA       | Ambient temperature for range 6                | Maximum power dissipation | - 40  | -     |    85 | °C     |
| TA       | Ambient temperature for range 6                | Low power dissipation (8) | - 40  | -     |   105 | °C     |
| TA       | Ambient temperature for range 7                | Maximum power dissipation | - 40  | -     |   105 | °C     |
| TA       | Ambient temperature for range 7                | Low power dissipation (8) | - 40  | -     |   125 | °C     |
| TA       | Ambient temperature for range 3                | Maximum power dissipation | - 40  | -     |   110 | °C     |
| TA       | Ambient temperature for range 3                | Low power dissipation (8) | - 40  | -     |   130 | °C     |
| TJ       | Junction temperature range                     | Range 6                   | - 40  | -     |   105 | °C     |
| TJ       | Junction temperature range                     | Range 7                   | - 40  | -     |   125 | °C     |
| TJ       | Junction temperature range                     | Range 3                   | - 40  | -     |   130 | °C     |

1. VDD/VDDA minimum value of 1.7 V with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).

2. When the ADC is used, refer to Table 65: ADC characteristics.
3. If VREF+ pin is present, it must respect the following condition: VDDA-VREF+ &lt; 1.2 V.
4. It is recommended to power VDD and VDDA from the same source. A maximum difference of 300 mV between VDD and VDDA can be tolerated during power-up and power-down operation.
5. Guaranteed by test in production.
6. To sustain a voltage higher than VDD+0.3, the internal Pull-up and Pull-Down resistors must be disabled
7. If TA is lower, higher PD values are allowed as long as TJ does not exceed TJmax.
8. In low power dissipation state, TA can be extended to this range as long as TJ does not exceed TJmax.

Table 15. Features depending on the operating power supply range

| Operating power supply range   | ADC operation                  | Maximum flash memory access frequency with no wait states (fFlashmax)   | Maximum flash memory access frequency with wait states (1)(2)   | I/O operation         | Clock output frequency on I/O pins (3)   | Possible flash memory operations        |
|--------------------------------|--------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------|-----------------------|------------------------------------------|-----------------------------------------|
| VDD =1.7 to 2.1 V (4)          | Conversion time up to 1.2 Msps | 16 MHz (5)                                                              | 100 MHz with 6 wait states                                      | - No I/O compensation | up to 30 MHz                             | 8-bit erase and program operations only |
| VDD = 2.1 to 2.4 V             | Conversion time up to 1.2 Msps | 18 MHz                                                                  | 100 MHz with 5 wait states                                      | - No I/O compensation | up to 30 MHz                             | 16-bit erase and program operations     |

![Image](DS_stm32f411ce_artifacts/image_000083_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

Table 15. Features depending on the operating power supply range (continued)

| Operating power supply range   | ADC operation                  | Maximum flash memory access frequency with no wait states (fFlashmax)   | Maximum flash memory access frequency with wait states (1)(2)   | I/O operation            | Clock output frequency on I/O pins (3)                                         | Possible flash memory operations    |
|--------------------------------|--------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------|--------------------------|--------------------------------------------------------------------------------|-------------------------------------|
| VDD = 2.4 to 2.7 V             | Conversion time up to 2.4 Msps | 24 MHz                                                                  | 100 MHz with 4 wait states                                      | - I/O compensation works | up to 50 MHz                                                                   | 16-bit erase and program operations |
| VDD = 2.7 to 3.6 V (6)         | Conversion time up to 2.4 Msps | 30 MHz                                                                  | 100 MHz with 3 wait states                                      | - I/O compensation works | - up to 100 MHz when VDD = 3.0 to 3.6 V - up to 50 MHz when VDD = 2.7 to 3.0 V | 32-bit erase and program operations |

1. Applicable only when the code is executed from flash memory. When the code is executed from RAM, no wait state is required.
2. Thanks to the ART accelerator and the 128-bit flash memory, the number of wait states given here does not impact the execution speed from flash memory since the ART accelerator allows to achieve a performance equivalent to 0 wait state program execution.
3. Refer to Table 55: I/O AC characteristics for frequencies vs. external load.
4. VDD/VDDA minimum value of 1.7 V, with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).
5. Prefetch is not available. Refer to AN3430 application note for details on how to adjust performance and power.
6. The voltage range for the USB full speed embedded PHY can drop down to 2.7 V. However the electrical characteristics of D- and D+ pins will be degraded between 2.7 and 3 V.

## 6.3.2 VCAP\_1/VCAP\_2 external capacitors

Stabilization for the main regulator is achieved by connecting the external capacitor CEXT to the VCAP\_1 and VCAP\_2 pins. For packages supporting only 1 VCAP pin, the 2 CEXT capacitors are replaced by a single capacitor.

CEXT is specified in Table 16.

Figure 19. External capacitor CEXT

![Image](DS_stm32f411ce_artifacts/image_000084_82420455f3ecfa56c1b779ff465d66f96566477f500b115f308087c9313fdac6.png)

1. Legend: ESR is the equivalent series resistance.

![Image](DS_stm32f411ce_artifacts/image_000085_237e52430cf6bfec858ad77d4e1f89d621f75beebca9fca099027136b5b8ab56.png)

124

Table 16. VCAP\_1/VCAP\_2 operating conditions (1)

| Symbol   | Parameter                                                          | Conditions   |
|----------|--------------------------------------------------------------------|--------------|
| CEXT     | Capacitance of external capacitor with a single VCAP pin available | 4.7 µF       |
| ESR      | ESR of external capacitor with a single VCAP pin available         | < 1 Ω        |

1. When bypassing the voltage regulator, the two 2.2 µF VCAP capacitors are not required and should be replaced by two 100 nF decoupling capacitors.

## 6.3.3 Operating conditions at power-up/power-down (regulator ON)

Subject to general operating conditions for TA.

Table 17. Operating conditions at power-up / power-down (regulator ON)

| Symbol   | Parameter          |   Min | Max   | Unit   |
|----------|--------------------|-------|-------|--------|
| tVDD     | VDD rise time rate |    20 | ∞     | µs/V   |
| tVDD     | VDD fall time rate |    20 | ∞     | µs/V   |

## 6.3.4 Operating conditions at power-up / power-down (regulator OFF)

Subject to general operating conditions for TA.

Table 18. Operating conditions at power-up / power-down (regulator OFF) (1)

| Symbol   | Parameter                        | Conditions   |   Min | Max   | Unit   |
|----------|----------------------------------|--------------|-------|-------|--------|
| tVDD     | VDD rise time rate               | Power-up     |    20 | ∞     | µs/V   |
| tVDD     | VDD fall time rate               | Power-down   |    20 | ∞     | µs/V   |
| tVCAP    | VCAP_1 and VCAP_2 rise time rate | Power-up     |    20 | ∞     | µs/V   |
| tVCAP    | VCAP_1 and VCAP_2 fall time rate | Power-down   |    20 | ∞     | µs/V   |

1. To reset the internal logic at power-down, a reset must be applied on pin PA0 when VDD reach below 1.08 V.

Note: This feature is only available for UFBGA100 package.

![Image](DS_stm32f411ce_artifacts/image_000086_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 6.3.5 Embedded reset and power control block characteristics

The parameters given in Table 19 are derived from tests performed under ambient temperature and VDD supply voltage @ 3.3V.

Table 19. Embedded reset and power control block characteristics

| Symbol           | Parameter                           | Conditions                  | Min      |   Typ | Max   | Unit   |
|------------------|-------------------------------------|-----------------------------|----------|-------|-------|--------|
| VPVD             | Programmable detector level         | PLS[2:0]=000 (rising edge)  | 2.09     |  2.14 | 2.19  | V      |
| VPVD             |                                     | PLS[2:0]=000 (falling edge) | 1.98     |  2.04 | 2.08  | V      |
| VPVD             |                                     | PLS[2:0]=001 (rising edge)  | 2.23     |  2.30 | 2.37  | V      |
| VPVD             |                                     | PLS[2:0]=001 (falling edge) | 2.13     |  2.19 | 2.25  | V      |
| VPVD             |                                     | PLS[2:0]=010 (rising edge)  | 2.39     |  2.45 | 2.51  | V      |
| VPVD             |                                     | PLS[2:0]=010 (falling edge) | 2.29     |  2.35 | 2.39  | V      |
| VPVD             |                                     | PLS[2:0]=011 (rising edge)  | 2.54     |  2.60 | 2.65  | V      |
| VPVD             | voltage                             | PLS[2:0]=011 (falling edge) | 2.44     |  2.51 | 2.56  | V      |
| VPVD             | selection                           | PLS[2:0]=100 (rising edge)  | 2.70     |  2.76 | 2.82  | V      |
| VPVD             |                                     | PLS[2:0]=100 (falling edge) | 2.59     |  2.66 | 2.71  | V      |
| VPVD             |                                     | PLS[2:0]=101 (rising edge)  | 2.86     |  2.93 | 2.99  | V      |
| VPVD             |                                     | PLS[2:0]=101 (falling edge) | 2.77     |  2.82 | 2.89  | V      |
| VPVD             |                                     | PLS[2:0]=110 (rising edge)  | 2.96     |  3.03 | 3.10  | V      |
| VPVD             |                                     | PLS[2:0]=110 (falling edge) | 2.85     |  2.93 | 2.99  | V      |
| VPVD             |                                     | PLS[2:0]=111 (rising edge)  | 3.07     |  3.14 | 3.21  | V      |
| VPVD             |                                     | PLS[2:0]=111 (falling edge) | 2.95     |  3.03 | 3.09  | V      |
| VPVDhyst (2)     | PVD hysteresis                      | -                           | -        |   100 | -     | mV     |
| VPOR/PDR         | Power-on/power-down reset threshold | Falling edge                | 1.60 (1) |  1.68 | 1.76  | V      |
| VPOR/PDR         |                                     | Rising edge                 | 1.64     |  1.72 | 1.80  | V      |
| VPDRhyst (2)     | PDR hysteresis                      | -                           | -        |    40 | -     | mV     |
| VBOR1            | Brownout level 1                    | Falling edge                | 2.13     |  2.19 | 2.24  | V      |
| VBOR1            | threshold                           | Rising edge                 | 2.23     |  2.29 | 2.33  | V      |
| VBOR2            | Brownout level 2 threshold          | Falling edge                | 2.44     |  2.50 | 2.56  | V      |
| VBOR2            |                                     | Rising edge                 | 2.53     |  2.59 | 2.63  | V      |
| VBOR3            | Brownout level 3                    | Falling edge                | 2.75     |  2.83 | 2.88  |        |
| VBOR3            | threshold                           | Rising edge                 | 2.85     |  2.92 | 2.97  |        |
| VBORhyst (2)     | BOR hysteresis                      | -                           | -        |   100 | -     | mV     |
| TRSTTEMPO (2)(3) | POR reset timing                    | -                           | 0.5      |   1.5 | 3.0   | ms     |

![Image](DS_stm32f411ce_artifacts/image_000087_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

124

Table 19. Embedded reset and power control block characteristics (continued)

| Symbol    | Parameter                                                                   | Conditions                                         | Min   | Typ   |   Max | Unit   |
|-----------|-----------------------------------------------------------------------------|----------------------------------------------------|-------|-------|-------|--------|
| IRUSH (2) | In-Rush current on voltage regulator power- on (POR or wakeup from Standby) | -                                                  | -     | 160   |   200 | mA     |
| ERUSH (2) | In-Rush energy on voltage regulator power- on (POR or wakeup from Standby)  | VDD = 1.7 V, TA = 125 °C, IRUSH = 171 mA for 31 µs | -     | -     |   5.4 | µC     |

1. The product behavior is guaranteed by design down to the minimum VPOR/PDR value.

2. Guaranteed by design - Not tested in production.
3. The reset timing is measured from the power-on (POR reset or wakeup from VBAT) to the instant when first instruction is fetched by the user application code.

## 6.3.6 Supply current characteristics

The current consumption is a function of several parameters and factors such as the operating voltage, ambient temperature, I/O pin loading, device software configuration, operating frequencies, I/O pin switching rate, program location in memory and executed binary code.

The current consumption is measured as described in Figure 18: Current consumption measurement scheme.

All the run-mode current consumption measurements given in this section are performed with a reduced code that gives a consumption equivalent to CoreMark code.

## Typical and maximum current consumption

The MCU is placed under the following conditions:

- All I/O pins are in input mode with a static value at VDD or VSS (no load).
- All peripherals are disabled except if it is explicitly mentioned.
- The flash memory access time is adjusted to both fHCLK frequency and VDD ranges (refer to Table 15: Features depending on the operating power supply range).
- The voltage scaling is adjusted to fHCLK frequency as follows:
- Scale 3 for fHCLK ≤ 64 MHz
- Scale 2 for 64 MHz &lt; fHCLK ≤ 84 MHz
- Scale 1 for 84 MHz &lt; fHCLK ≤ 100 MHz
- The system clock is HCLK, fPCLK1 = fHCLK/2, and fPCLK2 = fHCLK.
- External clock is 4 MHz and PLL is ON except if it is explicitly mentioned.
- The maximum values are obtained for VDD = 3.6 V and a maximum ambient temperature (TA), and the typical values for TA= 25 °C and VDD = 3.3 V unless otherwise specified.

![Image](DS_stm32f411ce_artifacts/image_000088_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 20. Typical and maximum current consumption, code with data processing (ART accelerator disabled) running from SRAM - VDD = 1.7 V

| Symbol   |                            |                                                             |   fHCLK (MHz) |   Typ - TA= 25 °C | Max (1) - TA= 25 °C   |   Max (1) - TA= 85 °C |   Max (1) - TA= 105 °C |   Max (1) - Unit TA= 125 °C |    |
|----------|----------------------------|-------------------------------------------------------------|---------------|-------------------|-----------------------|-----------------------|------------------------|-----------------------------|----|
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |           100 |              21.4 | 23.0                  |                  23.6 |                   24.0 |                        25.0 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            84 |              17.2 | 18.9 (5)              |                  19.1 |                   19.2 |                        20.2 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            64 |              11.9 | 12.9                  |                  13.2 |                   13.7 |                        14.6 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            50 |               9.4 | 10.1                  |                  10.4 |                   11.0 |                        11.9 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            20 |               4.3 | 4.8                   |                   5.0 |                    5.6 |                         6.5 | mA |
| IDD      | Supply current in Run mode | HSI, PLL off, all peripherals enabled (4)                   |            16 |               3.0 | 3.3                   |                   3.6 |                    4.3 |                         5.2 | mA |
| IDD      | Supply current in Run mode | HSI, PLL off, all peripherals enabled (4)                   |             1 |               0.5 | 0.7                   |                   1.0 |                    1.7 |                         2.6 | mA |
| IDD      | Supply current in Run mode | External clock, PLL on (2) )all peripherals disabled (3)    |           100 |              12.7 | 14.0                  |                  14.4 |                   14.8 |                        15.8 | mA |
| IDD      | Supply current in Run mode | External clock, PLL on (2) )all peripherals disabled (3)    |            84 |              10.2 | 11.6 (5)              |                  11.8 |                   12.0 |                        13.0 | mA |
| IDD      | Supply current in Run mode | External clock, PLL on (2) )all peripherals disabled (3)    |            64 |               7.1 | 7.9                   |                   8.2 |                    8.7 |                         9.7 | mA |
| IDD      | Supply current in Run mode | External clock, PLL on (2) )all peripherals disabled (3)    |            50 |               5.6 | 6.3                   |                   6.5 |                    7.1 |                         8.0 | mA |
| IDD      | Supply current in Run mode | External clock, PLL on (2) )all peripherals disabled (3)    |            20 |               2.5 | 3.0                   |                   3.3 |                    3.9 |                         4.8 | mA |
| IDD      | Supply current in Run mode | HSI, PLL off, all peripherals disabled (4)                  |            16 |               1.9 | 2.1                   |                   2.4 |                    3.0 |                         3.9 | mA |
| IDD      | Supply current in Run mode | HSI, PLL off, all peripherals disabled (4)                  |             1 |               0.4 | 0.5                   |                   0.9 |                    1.6 |                         2.5 | mA |

1. Evaluated by characterization - Not tested in production.
2. Refer to Table 41 and RM0383 for the possible PLL VCO setting
3. When analog peripheral blocks such as ADC, HSE, LSE, HSI, or LSI are ON, an additional power consumption has to be considered.
4. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.6 mA for the analog part.
5. Guaranteed by test in production.

![Image](DS_stm32f411ce_artifacts/image_000089_18f3e313c847a8a17eedfc7aabea2517cdc0d41ced674f5c1c34778ac240bfde.png)

124

Table 21. Typical and maximum current consumption, code with data processing (ART accelerator disabled) running from SRAM - VDD = 3.6 V

| Symbol   |                            |                                                             |   fHCLK (MHz) |   Typ | Max (1) - TA= 25 °C   |   Max (1) - TA= 85 °C |   Max (1) - TA= 105 °C |   Max (1) - Unit TA= 125 °C |    |
|----------|----------------------------|-------------------------------------------------------------|---------------|-------|-----------------------|-----------------------|------------------------|-----------------------------|----|
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |           100 |  21.7 | 23.3                  |                  23.9 |                   24.3 |                        25.3 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            84 |  17.5 | 19.2 (5)              |                  19.4 |                   19.5 |                        20.5 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            64 |  12.2 | 13.2                  |                  13.5 |                   14.0 |                        14.9 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            50 |   9.6 | 10.4                  |                  10.7 |                   11.2 |                        12.1 | mA |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |            20 |   4.5 | 5.0                   |                   5.3 |                    5.9 |                         6.8 | mA |
| IDD      | Supply current in Run mode | HSI, PLL OFF, all peripherals enabled (3)                   |            16 |   3.0 | 3.3                   |                   3.6 |                    4.3 |                         5.2 | mA |
| IDD      | Supply current in Run mode | HSI, PLL OFF, all peripherals enabled (3)                   |             1 |   0.5 | 0.7                   |                   1.0 |                    1.7 |                         2.6 | mA |
| IDD      | Supply current in Run mode | External clock, PLL OFF (2) , all peripherals disabled (3)  |           100 |  13.0 | 14.6 (5)              |                  14.6 |                   14.9 |                        16.0 | mA |
| IDD      | Supply current in Run mode | External clock, PLL OFF (2) , all peripherals disabled (3)  |            84 |  10.5 | 11.9 (5)              |                  12.1 |                   12.2 |                        13.2 | mA |
| IDD      | Supply current in Run mode | External clock, PLL OFF (2) , all peripherals disabled (3)  |            64 |   7.4 | 8.4 (5)               |                   8.8 |                    8.9 |                         9.9 | mA |
| IDD      | Supply current in Run mode | External clock, PLL OFF (2) , all peripherals disabled (3)  |            50 |   5.9 | 6.6                   |                   6.8 |                    7.3 |                         8.2 | mA |
| IDD      | Supply current in Run mode | External clock, PLL OFF (2) , all peripherals disabled (3)  |            20 |   2.8 | 3.3                   |                   3.5 |                    4.2 |                         5.1 | mA |
| IDD      | Supply current in Run mode | HSI, PLL OFF, all peripherals disabled (3)                  |            16 |   1.9 | 2.1                   |                   2.4 |                    3.1 |                         4.0 | mA |
| IDD      | Supply current in Run mode | HSI, PLL OFF, all peripherals disabled (3)                  |             1 |   0.4 | 0.5                   |                   0.9 |                    1.6 |                         2.5 | mA |

1. Evaluated by characterization - Not tested in production.
2. Refer to Table 41 and RM0383 for the possible PLL VCO setting
3. When analog peripheral blocks such as ADC, HSE, LSE, HSI, or LSI are ON, an additional power consumption has to be considered.
4. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.6 mA for the analog part.
5. Guaranteed by test in production.

![Image](DS_stm32f411ce_artifacts/image_000090_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 22. Typical and maximum current consumption in run mode, code with data processing (ART accelerator enabled except prefetch) running from flash memory- VDD = 1.7 V

| Symbol   | Parameter                  | Conditions                                                  |   fHCLK - (MHz) |   Typ |   Max (1) - TA = 25 °C |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C |   Max (1) - TA= 125 °C | Unit   |
|----------|----------------------------|-------------------------------------------------------------|-----------------|-------|------------------------|------------------------|-------------------------|------------------------|--------|
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |             100 |  20.4 |                   21.8 |                   22.1 |                    22.8 |                   23.8 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              84 |  16.5 |                   17.6 |                   17.8 |                    18.6 |                   19.6 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              64 |  11.4 |                   12.3 |                   12.5 |                    13.1 |                   14.1 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              50 |   9.0 |                    9.7 |                   10.0 |                    10.6 |                   11.6 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              20 |   4.6 |                    5.0 |                    5.3 |                     6.0 |                    7.0 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |              16 |   2.9 |                    3.2 |                    3.6 |                     4.3 |                    5.3 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |               1 |   0.7 |                    0.8 |                    1.3 |                     1.9 |                    2.9 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |             100 |  11.2 |                   12.2 |                   12.4 |                    13.2 |                   14.2 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              84 |   9.1 |                    9.9 |                   10.1 |                    10.9 |                   11.9 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              64 |   6.4 |                    7.0 |                    7.3 |                     7.9 |                    8.9 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              50 |   5.1 |                    5.6 |                    5.9 |                     6.6 |                    7.6 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              20 |   2.6 |                    3.0 |                    3.3 |                     4.0 |                    5.0 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |              16 |   1.8 |                    2.0 |                    2.4 |                     3.0 |                    4.0 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |               1 |   0.6 |                    0.7 |                    1.2 |                     1.9 |                    2.9 | mA     |

1. Evaluated by characterization - Not tested in production.
2. Refer to Table 41 and RM0383 for the possible PLL VCO setting
3. Add an additional power consumption of 1.6 mA per ADC for the analog part. In applications, this consumption occurs only while the ADC is ON (ADON bit is set in the ADC\_CR2 register).
4. When the ADC is ON (ADON bit set in the ADC\_CR2), add an additional power consumption of 1.6mA per ADC for the analog part.

![Image](DS_stm32f411ce_artifacts/image_000091_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

124

Table 23. Typical and maximum current consumption in run mode, code with data processing (ART accelerator enabled except prefetch) running from flash memory - VDD = 3.6 V

| Symbol   | Parameter                  | Conditions                                                  |   fHCLK - (MHz) |   Typ | Max (1) - TA = 25 °C   |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C |   Max (1) - TA = 125 °C | Unit   |
|----------|----------------------------|-------------------------------------------------------------|-----------------|-------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |             100 |  20.7 | 22.2                   |                   22.5 |                    23.2 |                    24.4 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              84 |  16.8 | 18.0                   |                   18.3 |                    19.0 |                    20.1 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              64 |  11.8 | 12.7                   |                   12.9 |                    13.6 |                    14.6 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              50 |   9.3 | 10.2                   |                   10.4 |                    11.1 |                    12.0 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              20 |   4.8 | 5.5                    |                    5.8 |                     6.5 |                     7.4 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |              16 |   3.0 | 3.3                    |                    3.8 |                     4.5 |                     5.4 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |               1 |   0.7 | 1.0                    |                    1.4 |                     2.1 |                     3.0 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |             100 |  11.6 | 12.6                   |                   12.9 |                    13.6 |                    14.8 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              84 |   9.7 | 10.2 (5)               |                   11.1 |                    11.3 |                    12.5 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              64 |   6.7 | 7.4                    |                    7.7 |                     8.3 |                     9.4 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              50 |   5.4 | 6.0                    |                    6.3 |                     7.0 |                     8.0 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              20 |   2.9 | 3.4                    |                    3.7 |                     4.4 |                     5.4 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |              16 |   1.9 | 2.2                    |                    2.6 |                     3.3 |                     4.3 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |               1 |   0.7 | 0.9                    |                    1.3 |                     2.1 |                     3.1 | mA     |

1. Evaluated by characterization - Not tested in production.
2. Refer to Table 41 and RM0383 for the possible PLL VCO setting
3. Add an additional power consumption of 1.6 mA per ADC for the analog part. In applications, this consumption occurs only while the ADC is ON (ADON bit is set in the ADC\_CR2 register).
4. When the ADC is ON (ADON bit set in the ADC\_CR2), add an additional power consumption of 1.6mA per ADC for the analog part.
5. Guaranteed by test in production.

![Image](DS_stm32f411ce_artifacts/image_000092_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 24. Typical and maximum current consumption in run mode, code with data processing (ART accelerator disabled) running from flash memory - VDD = 3.6 V

| Symbol   | Parameter                  | Conditions                                                  |   fHCLK - (MHz) |   Typ | Max (1) - TA = 25 °C   |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C |   Max (1) - TA = 125 °C | Unit   |
|----------|----------------------------|-------------------------------------------------------------|-----------------|-------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |             100 |  29.5 | 31.5                   |                   32.3 |                    33.3 |                    34.7 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              84 |  25.5 | 27.1                   |                   27.9 |                    28.9 |                    30.2 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              64 |  18.6 | 19.8                   |                   20.4 |                    21.2 |                    22.4 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              50 |  15.2 | 16.4                   |                   16.9 |                    17.7 |                    18.7 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              20 |   7.6 | 8.4                    |                    8.8 |                     9.5 |                    10.5 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |              16 |   4.8 | 5.2                    |                    5.7 |                     6.5 |                     7.5 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |               1 |   0.9 | 1.3                    |                    1.6 |                     2.4 |                     3.4 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |             100 |  20.4 | 21.8                   |                   22.7 |                    23.8 |                    25.1 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              84 |  18.4 | 19.2 (5)               |                   20.9 |                    21.1 |                    22.4 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              64 |  13.5 | 14.5                   |                   15.2 |                    15.9 |                    17.2 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              50 |  11.3 | 12.2                   |                   12.8 |                    13.6 |                    14.7 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              20 |   5.6 | 6.4                    |                    6.7 |                     7.4 |                     8.5 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |              16 |   3.6 | 4.1                    |                    4.5 |                     5.2 |                     6.3 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |               1 |   0.9 | 1.2                    |                    1.6 |                     2.3 |                     3.4 | mA     |

1. Evaluated by characterization - Not tested in production.
2. Refer to Table 41 and RM0383 for the possible PLL VCO setting
3. Add an additional power consumption of 1.6 mA per ADC for the analog part. In applications, this consumption occurs only while the ADC is ON (ADON bit is set in the ADC\_CR2 register).
4. When the ADC is ON (ADON bit set in the ADC\_CR2), add an additional power consumption of 1.6mA per ADC for the analog part.
5. Guaranteed by test in production.

![Image](DS_stm32f411ce_artifacts/image_000093_503944ce7fd4e2f14fa2cb922d12aec77079184d0c554ed7c0b19c8495767488.png)

124

Table 25. Typical and maximum current consumption in run mode, code with data processing (ART accelerator enabled with prefetch) running from flash memory - VDD = 3.6 V

| Symbol   | Parameter                  | Conditions                                                  |   fHCLK - (MHz) |   Typ | Max (1) - TA = 25 °C   |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C |   Max (1) - TA = 125 °C | Unit   |
|----------|----------------------------|-------------------------------------------------------------|-----------------|-------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |             100 |  31.7 | 33.6                   |                   34.5 |                    35.5 |                    37.0 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              84 |  26.9 | 28.6                   |                   29.4 |                    30.3 |                    31.6 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              64 |  19.6 | 20.9                   |                   21.5 |                    22.3 |                    23.5 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              50 |  15.6 | 16.7                   |                   17.2 |                    18.0 |                    19.1 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              20 |   7.6 | 8.4                    |                    8.8 |                     9.5 |                    10.6 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |              16 |   5.1 | 5.6                    |                    6.1 |                     6.8 |                     7.9 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |               1 |   1.0 | 1.3                    |                    1.7 |                     2.3 |                     3.4 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |             100 |  22.5 | 24.2                   |                   24.9 |                    26.0 |                    27.3 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              84 |  19.5 | 21.1 (5)               |                   21.8 |                    22.8 |                    24.1 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              64 |  14.5 | 15.7                   |                   16.3 |                    17.1 |                    18.3 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              50 |  11.7 | 12.7                   |                   13.2 |                    14.0 |                    15.1 | mA     |
| IDD      | Supply current in Run mode | External clock, PLL ON (2) all peripherals disabled (3)     |              20 |   5.6 | 6.4                    |                    6.8 |                     7.4 |                     8.5 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |              16 |   4.0 | 4.5                    |                    4.9 |                     5.6 |                     6.7 | mA     |
| IDD      | Supply current in Run mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |               1 |   0.9 | 1.2                    |                    1.6 |                     2.2 |                     3.3 | mA     |

1. Evaluated by characterization - Not tested in production.
2. Refer to Table 41 and RM0383 for the possible PLL VCO setting
3. Add an additional power consumption of 1.6 mA per ADC for the analog part. In applications, this consumption occurs only while the ADC is ON (ADON bit is set in the ADC\_CR2 register).
4. When the ADC is ON (ADON bit set in the ADC\_CR2), add an additional power consumption of 1.6mA per ADC for the analog part.
5. Guaranteed by test in production.

![Image](DS_stm32f411ce_artifacts/image_000094_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 26. Typical and maximum current consumption in Sleep mode - VDD = 3.6 V

| Symbol   | Parameter                    | Conditions                                                  |   fHCLK - (MHz) |   Typ |   Max (1) - TA = 25 °C |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C |   Max (1) - TA = 125 °C | Unit   |
|----------|------------------------------|-------------------------------------------------------------|-----------------|-------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |             100 |  12.2 |                   13.2 |                   13.4 |                    14.1 |                    15.3 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              84 |   9.8 |                   10.6 |                   10.9 |                    11.6 |                    12.8 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              64 |   6.9 |                    7.4 |                    7.7 |                     8.3 |                     9.5 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              50 |   5.4 |                    5.9 |                    6.2 |                     6.8 |                     8.0 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) , all peripherals enabled (3)(4) |              20 |   2.8 |                    3.2 |                    3.5 |                     4.1 |                     5.3 | mA     |
| IDD      | Supply current in Sleep mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |              16 |   1.3 |                    1.7 |                    2.2 |                     2.8 |                     4.0 | mA     |
| IDD      | Supply current in Sleep mode | HSI, PLL OFF (2) , all peripherals enabled (3)              |               1 |   0.4 |                    0.5 |                    0.9 |                     1.6 |                     2.8 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) all peripherals disabled (3)     |             100 |   3.0 |                    3.6 |                    3.9 |                     4.5 |                     5.7 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) all peripherals disabled (3)     |              84 |   2.5 |                    3.0 |                    3.2 |                     3.9 |                     5.1 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) all peripherals disabled (3)     |              64 |   1.9 |                    2.2 |                    2.5 |                     3.0 |                     4.2 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) all peripherals disabled (3)     |              50 |   1.6 |                    1.9 |                    2.1 |                     2.7 |                     3.9 | mA     |
| IDD      | Supply current in Sleep mode | External clock, PLL ON (2) all peripherals disabled (3)     |              20 |   1.1 |                    1.4 |                    1.7 |                     2.3 |                     3.5 | mA     |
| IDD      | Supply current in Sleep mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |              16 |   0.4 |                    0.5 |                    0.9 |                     1.6 |                     2.8 | mA     |
| IDD      | Supply current in Sleep mode | HSI, PLL OFF (2) , all peripherals disabled (3)             |               1 |   0.3 |                    0.4 |                    0.8 |                     1.5 |                     2.7 | mA     |

1. Evaluated by characterization - Not tested in production.
2. Refer to Table 41 and RM0383 for the possible PLL VCO setting.
3. Add an additional power consumption of 1.6 mA per ADC for the analog part. In applications, this consumption occurs only while the ADC is ON (ADON bit is set in the ADC\_CR2 register).
4. When the ADC is ON (ADON bit set in the ADC\_CR2), add an additional power consumption of 1.6mA per ADC for the analog part.

Table 27. Typical and maximum current consumptions in Stop mode - VDD = 1.7 V

| Symbol   | Conditions                                                                  | Parameter                             |   Typ (1) - TA = 25 °C | Max (1) - TA = 25 °C   |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C | Max (1) - TA = 125 °C   | Unit   |
|----------|-----------------------------------------------------------------------------|---------------------------------------|------------------------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD_STOP | Flash in Stop mode, all oscillators OFF, no independent watchdog            | Main regulator usage                  |                    112 | 142 (2)                |                    400 |                     710 | 1200 (2)                | µA     |
| IDD_STOP | Flash in Stop mode, all oscillators OFF, no independent watchdog            | Low power regulator usage             |                   42.6 | 67 (2)                 |                    300 |                     580 | 1044 (2)                | µA     |
| IDD_STOP | Flash in Deep power down mode, all oscillators OFF, no independent watchdog | Main regulator usage                  |                     75 | 99 (2)                 |                    310 |                     580 | 993 (2)                 | µA     |
| IDD_STOP | Flash in Deep power down mode, all oscillators OFF, no independent watchdog | Low power regulator usage             |                   13.6 | 37 (2)                 |                    265 |                     550 | 1007 (2)                | µA     |
| IDD_STOP | Flash in Deep power down mode, all oscillators OFF, no independent watchdog | Low power low voltage regulator usage |                      9 | 28 (2)                 |                    230 |                     500 | 910 (2)                 | µA     |

1. Evaluated by characterization - Not tested in production.

2. Guaranteed by test in production.

![Image](DS_stm32f411ce_artifacts/image_000095_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

124

Table 28. Typical and maximum current consumption in Stop mode - VDD=3.6 V

| Symbol   | Conditions                                                                  | Parameter                             |   Typ - TA = 25 °C | Max (1) - TA = 25 °C   |   Max (1) - TA = 85 °C |   Max (1) - TA = 105 °C | Max (1) - TA = 125 °C   | Unit   |
|----------|-----------------------------------------------------------------------------|---------------------------------------|--------------------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD_STOP | Flash in Stop mode, all oscillators OFF, no independent watchdog            | Main regulator usage                  |              113.7 | 145 (2)                |                    410 |                     720 | 1217 (2)                | µA     |
| IDD_STOP | Flash in Stop mode, all oscillators OFF, no independent watchdog            | Low power regulator usage             |               43.1 | 68 (2)                 |                    310 |                     600 | 1073 (2)                | µA     |
| IDD_STOP | Flash in Deep power down mode, all oscillators OFF, no independent watchdog | Main regulator usage                  |               76.2 | 105 (2)                |                    320 |                     600 | 1019 (2)                | µA     |
| IDD_STOP | Flash in Deep power down mode, all oscillators OFF, no independent watchdog | Low power regulator usage             |                 14 | 38 (2)                 |                    275 |                     560 | 1025 (2)                | µA     |
| IDD_STOP | Flash in Deep power down mode, all oscillators OFF, no independent watchdog | Low power low voltage regulator usage |                 10 | 30 (2)                 |                    235 |                     510 | 928 (2)                 | µA     |

1. Evaluated by characterization - Not tested in production.

2. Guaranteed by test in production.

Table 29. Typical and maximum current consumption in Standby mode - VDD= 1.7 V

| Symbol   | Parameter                 | Conditions                            |   Typ (1) - TA = 25 °C | Max (2) - TA = 25 °C   |   Max (2) - TA = 85 °C |   Max (2) - TA = 105 °C | Max (2) - TA = 125 °C   | Unit   |
|----------|---------------------------|---------------------------------------|------------------------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD_STBY | Supply current in Standby | Low-speed oscillator (LSE) and RTC ON |                    2.4 | 4                      |                     12 |                      25 | 50                      | µA     |
| IDD_STBY | mode RTC and LSE OFF      | mode RTC and LSE OFF                  |                    1.8 | 3 (3)                  |                     11 |                      24 | 49 (3)                  | µA     |

1. When the PDR is OFF (internal reset is OFF), the typical current consumption is reduced by 1.2 µA.

2. Evaluated by characterization - Not tested in production.
3. Guaranteed by test in production.
2. Evaluated by characterization - Not tested in production.
3. Guaranteed by test in production.

Table 30. Typical and maximum current consumption in Standby mode - VDD= 3.6 V

| Symbol   | Parameter                      | Conditions                            |   Typ (1) - TA = 25 °C | Max (2) - TA = 25 °C   |   Max (2) - TA = 85 °C |   Max (2) - TA = 105 °C | Max (2) - TA = 125 °C   | Unit   |
|----------|--------------------------------|---------------------------------------|------------------------|------------------------|------------------------|-------------------------|-------------------------|--------|
| IDD_STBY | Supply current in Standby mode | Low-speed oscillator (LSE) and RTC ON |                    2.8 | 5                      |                     14 |                      29 | 59                      | µA     |
| IDD_STBY | Supply current in Standby mode | RTC and LSE OFF                       |                    2.1 | 4 (3)                  |                   13.5 |                      28 | 58 (3)                  | µA     |

1. When the PDR is OFF (internal reset is OFF), the typical current consumption is reduced by 1.2 µA.

![Image](DS_stm32f411ce_artifacts/image_000096_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 31. Typical and maximum current consumptions in VBAT mode

| Symbol   | Parameter            | Conditions (1)                                            |   Typ - TA = 25 °C - VBAT = 1.7 V |   Typ - TA = 25 °C - VBAT= 2.4 V |   Typ - TA = 25 °C - VBAT = 3.3 V |   Max (2) - TA = 85 °C - VBAT = 3.6 V |   Max (2) - TA = 105 °C - VBAT = 3.6 V |   Max (2) - TA = 125 °C - VBAT = 3.6 V | Unit   |
|----------|----------------------|-----------------------------------------------------------|-----------------------------------|----------------------------------|-----------------------------------|---------------------------------------|----------------------------------------|----------------------------------------|--------|
| IDD_VBAT | Backup domain supply | Low-speed oscillator (LSE in low- drive mode) and RTC ON  |                               0.7 |                              0.8 |                               1.0 |                                     3 |                                      5 |                                    6.8 | µA     |
| IDD_VBAT | current              | Low-speed oscillator (LSE in high- drive mode) and RTC ON |                               1.5 |                              1.6 |                               1.9 |                                   3.8 |                                    5.8 |                                    8.6 |        |
| IDD_VBAT |                      | RTC and LSE OFF                                           |                               0.1 |                              0.1 |                               0.1 |                                     2 |                                      4 |                                    5.8 |        |

1. Crystal used: Abracon ABS07-120-32.768 kHz-T with a CL of 6 pF for typical values.

2. Evaluated by characterization - Not tested in production.

Figure 20. Typical VBAT current consumption (LSE in low-drive mode and RTC ON)

![Image](DS_stm32f411ce_artifacts/image_000097_99fea74c08f2ec8bfb258408b58ccd86777e3ed784d7debba49992d1649a81e9.png)

![Image](DS_stm32f411ce_artifacts/image_000098_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

124

## I/O system current consumption

The current consumption of the I/O system has two components: static and dynamic.

## I/O static current consumption

All the I/Os used as inputs with pull-up generate current consumption when the pin is externally held low. The value of this current consumption can be simply computed by using the pull-up/pull-down resistors values given in Table 53: I/O static characteristics.

For the output pins, any external pull-down or external load must also be considered to estimate the current consumption.

Additional I/O current consumption is due to I/Os configured as inputs if an intermediate voltage level is externally applied. This current consumption is caused by the input Schmitt trigger circuits used to discriminate the input value. Unless this specific configuration is required by the application, this supply current consumption can be avoided by configuring these I/Os in analog mode. This is notably the case of ADC input pins which should be configured as analog inputs.

Caution: Any floating input pin can also settle to an intermediate voltage level or switch inadvertently, as a result of external electromagnetic noise. To avoid current consumption related to floating pins, they must either be configured in analog mode, or forced internally to a definite digital value. This can be done either by using pull-up/down resistors or by configuring the pins in output mode.

## I/O dynamic current consumption

In addition to the internal peripheral current consumption (see Table 33: Peripheral current consumption), the I/Os used by an application also contribute to the current consumption. When an I/O pin switches, it uses the current from the MCU supply voltage to supply the I/O pin circuitry and to charge/discharge the capacitive load (internal or external) connected to the pin:

<!-- formula-not-decoded -->

where

ISW is the current sunk by a switching I/O to charge/discharge the capacitive load

VDD is the MCU supply voltage

fSW is the I/O switching frequency

C is the total capacitance seen by the I/O pin: C = CINT+ CEXT

The test pin is configured in push-pull output mode and is toggled by software at a fixed frequency.

![Image](DS_stm32f411ce_artifacts/image_000099_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

![Image](DS_stm32f411ce_artifacts/image_000100_3df15522d11d1efc93dbf4d8c25c9751a26c96d2faff266db55d9e0d7eac60f3.png)

Table 32. Switching output I/O current consumption

| Symbol   | Parameter             | Conditions (1)                                | I/O toggling frequency (fSW)   | Typ            | Unit   |
|----------|-----------------------|-----------------------------------------------|--------------------------------|----------------|--------|
| IDDIO    | I/O switching current | VDD = 3.3 V C = CINT                          | 2 MHz 50 MHz                   | 0.05 1.05 2.20 | mA     |
|          |                       | VDD = 3.3 V C = CINT                          | 8 MHz                          | 0.15           |        |
|          |                       | VDD = 3.3 V C = CINT                          | 25 MHz                         | 0.45           |        |
|          |                       | VDD = 3.3 V C = CINT                          | 50 MHz                         | 0.85           |        |
|          |                       | VDD = 3.3 V C = CINT                          | 60 MHz                         | 1.00           |        |
|          |                       | VDD = 3.3 V C = CINT                          | 84 MHz                         | 1.40           |        |
|          |                       | VDD = 3.3 V C = CINT                          | 90 MHz                         | 1.67           |        |
|          |                       | VDD = 3.3 V CEXT = 0 pF C = CINT + CEXT + CS  | 2 MHz                          | 0.10           |        |
|          |                       | VDD = 3.3 V CEXT = 0 pF C = CINT + CEXT + CS  | 8 MHz                          | 0.35           |        |
|          |                       | VDD = 3.3 V CEXT = 0 pF C = CINT + CEXT + CS  | 25 MHz                         |                |        |
|          |                       | VDD = 3.3 V CEXT = 0 pF C = CINT + CEXT + CS  | 60 MHz                         | 2.40           |        |
|          |                       | VDD = 3.3 V CEXT = 0 pF C = CINT + CEXT + CS  | 84 MHz                         | 3.55           |        |
|          |                       | VDD = 3.3 V CEXT = 0 pF C = CINT + CEXT + CS  | 90 MHz                         | 4.23           |        |
|          |                       |                                               | 2 MHz                          | 0.20           |        |
|          |                       | VDD = 3.3 V CEXT =10 pF C = CINT + CEXT + CS  | 8 MHz                          | 0.65           |        |
|          |                       | VDD = 3.3 V CEXT =10 pF C = CINT + CEXT + CS  | 25 MHz                         | 1.85           |        |
|          |                       | VDD = 3.3 V CEXT =10 pF C = CINT + CEXT + CS  | 50 MHz                         | 2.45           |        |
|          |                       | VDD = 3.3 V CEXT =10 pF C = CINT + CEXT + CS  | 60 MHz                         | 4.70           |        |
|          |                       | VDD = 3.3 V CEXT =10 pF C = CINT + CEXT + CS  | 84 MHz                         | 8.80           |        |
|          |                       | VDD = 3.3 V CEXT =10 pF C = CINT + CEXT + CS  | 90 MHz                         | 10.47          |        |
|          |                       | VDD = 3.3 V CEXT = 22 pF C = CINT + CEXT + CS | 2 MHz                          | 0.25           |        |
|          |                       | VDD = 3.3 V CEXT = 22 pF C = CINT + CEXT + CS | 8 MHz                          | 1.00           |        |
|          |                       | VDD = 3.3 V CEXT = 22 pF C = CINT + CEXT + CS | 25 MHz                         | 3.45           |        |
|          |                       | VDD = 3.3 V CEXT = 22 pF C = CINT + CEXT + CS | 50 MHz                         | 7.15           |        |
|          |                       |                                               | 60 MHz                         | 11.55          |        |
|          |                       | VDD = 3.3 V CEXT = 33 pF C = CINT + CEXT + CS | 2 MHz                          | 0.32           |        |
|          |                       | VDD = 3.3 V CEXT = 33 pF C = CINT + CEXT + CS | 8 MHz                          | 1.27           |        |
|          |                       | VDD = 3.3 V CEXT = 33 pF C = CINT + CEXT + CS | 25 MHz                         | 3.88           |        |
|          |                       | VDD = 3.3 V CEXT = 33 pF C = CINT + CEXT + CS | 50 MHz                         | 12.34          |        |

1. CS is the PCB board capacitance including the pad pin. CS = 7 pF (estimated value).

124

## On-chip peripheral current consumption

The MCU is placed under the following conditions:

- At startup, all I/O pins are in analog input configuration.
- All peripherals are disabled unless otherwise mentioned.
- The ART accelerator is ON.
- Voltage Scale 2 mode selected, internal digital voltage V12 = 1.26 V.
- HCLK is the system clock at 84 MHz. fPCLK1 = fHCLK/2, and fPCLK2 = fHCLK.

The given value is calculated by measuring the difference of current consumption

- with all peripherals clocked off
- with only one peripheral clocked on
- Ambient operating temperature is 25 °C and VDD=3.3 V.

Table 33. Peripheral current consumption

| Peripheral   | Peripheral                    | IDD (Typ)   | Unit   |
|--------------|-------------------------------|-------------|--------|
|              | GPIOA                         | 1.55        | µA/MHz |
|              | GPIOB                         | 1.55        | µA/MHz |
|              | GPIOC                         | 1.55        | µA/MHz |
|              | GPIOD                         | 1.55        | µA/MHz |
|              | GPIOE                         | 1.55        | µA/MHz |
|              | GPIOH                         | 1.55        | µA/MHz |
|              | CRC                           | 0.36        | µA/MHz |
|              | AHB1 (up to 100 MHz) DMA1 (1) | 14.96       | µA/MHz |
|              | DMA1 (2)                      | 1.54N+2.66  | µA/MHz |
|              | DMA2 (1)                      | 14.96       | µA/MHz |
|              | DMA2 (2)                      | 1.54N+2.66  | µA/MHz |
|              | TIM2                          | 11.19       | µA/MHz |
|              | TIM3                          | 8.57        | µA/MHz |
|              | TIM4                          | 8.33        | µA/MHz |
|              | TIM5                          | 11.19       | µA/MHz |
|              | PWR                           | 0.71        | µA/MHz |
|              | APB1 USART2                   | 3.33        | µA/MHz |
|              | (up to 50 MHz) I2C1/2/3       | 3.10        | µA/MHz |
|              | SPI2 (3)                      | 2.62        | µA/MHz |
|              | SPI3 (3)                      | 2.86        | µA/MHz |
|              | I2S2                          | 1.90        | µA/MHz |
|              | I2S3                          | 1.67        | µA/MHz |
|              | WWDG                          | 0.71        | µA/MHz |

![Image](DS_stm32f411ce_artifacts/image_000101_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

![Image](DS_stm32f411ce_artifacts/image_000102_6d82ef6ac500f12c6af7d3254a778149fbb6d4f6ade47e49b488090ffc194fc9.png)

Table 33. Peripheral current consumption (continued)

| Peripheral           | Peripheral   |   IDD (Typ) | Unit   |
|----------------------|--------------|-------------|--------|
| APB2 (up to 100 MHz) | TIM1         |        5.71 | µA/MHz |
| APB2 (up to 100 MHz) | TIM9         |        2.86 | µA/MHz |
| APB2 (up to 100 MHz) | TIM10        |        1.79 | µA/MHz |
| APB2 (up to 100 MHz) | TIM11        |        2.02 | µA/MHz |
| APB2 (up to 100 MHz) | OTG_FS       |       23.93 | µA/MHz |
| APB2 (up to 100 MHz) | ADC1 (4)     |        2.98 | µA/MHz |
| APB2 (up to 100 MHz) | SPI1         |        1.19 | µA/MHz |
| APB2 (up to 100 MHz) | USART1       |        3.10 | µA/MHz |
| APB2 (up to 100 MHz) | USART6       |        2.86 | µA/MHz |
| APB2 (up to 100 MHz) | SDIO         |        5.95 | µA/MHz |
| APB2 (up to 100 MHz) | SPI4         |        1.31 | µA/MHz |
| APB2 (up to 100 MHz) | SYSCFG       |        0.71 | µA/MHz |

1. Valid if all the DMA streams are activated (please refer to the reference manual RM0383).
2. For N DMA streams activated (up to 8 activated streams, refer to the reference manual RM0383).
3. I2SMOD bit set in SPI\_I2SCFGR register, and then the I2SE bit set to enable I2S peripheral.
4. When the ADC is ON (ADON bit set in the ADC\_CR2 register), add an additional power consumption of 1.6 mA for the analog part.

124

## 6.3.7 Wakeup time from low-power modes

The wakeup times given in Table 34 are measured starting from the wakeup event trigger up to the first instruction executed by the CPU:

- For Stop or Sleep modes: the wakeup event is WFE.
- WKUP (PA0) pin is used to wakeup from Standby, Stop and Sleep modes.

Figure 21. Low-power mode wakeup

![Image](DS_stm32f411ce_artifacts/image_000103_bd944f97c41230d99a222aeb49eb946ddba20ea95c88172fbae57eba223fc47e.png)

All timings are derived from tests performed under ambient temperature and VDD=3.3 V.

![Image](DS_stm32f411ce_artifacts/image_000104_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

Table 34. Low-power mode wakeup timings (1)

| Symbol          | Parameter                                                                                | Min (1)   | Typ (1)   |   Max (1) | Unit            |
|-----------------|------------------------------------------------------------------------------------------|-----------|-----------|-----------|-----------------|
| tWUSLEEP (2)    | Wakeup from Sleep mode                                                                   | -         | 4         |         6 | CPU clock cycle |
| tWUSTOP (2)     | Wakeup from Stop mode, usage of main regulator                                           | -         | 13.5      |      14.5 | µs              |
| tWUSTOP (2)     | Wakeup from Stop mode, usage of main regulator, flash memory in Deep power down mode     | -         | 105       |       111 | µs              |
| tWUSTOP (2)     | Wakeup from Stop mode, regulator in low power mode                                       | -         | 21        |        33 | µs              |
| tWUSTOP (2)     | Wakeup from Stop mode, regulator in low power mode, flash memory in Deep power down mode | -         | 113       |       130 | µs              |
| tWUSTDBY (2)(3) | Wakeup from Standby mode                                                                 | -         | 314       |       407 | µs              |
| tWUFLASH        | Wakeup of Flash from Flash_Stop mode                                                     | -         | -         |         8 | µs              |
| tWUFLASH        | Wakeup of Flash from Flash Deep power down mode                                          | -         | -         |       100 | µs              |

1. Evaluated by characterization - Not tested in production.

2. The wakeup times are measured from the wakeup event to the point in which the application code reads the first instruction.

3. tWUSTDBY maximum value is given at -40 °C.

## 6.3.8 External clock source characteristics

## High-speed external user clock generated from an external source

In bypass mode the HSE oscillator is switched off and the input pin is a standard I/O. The external clock signal has to respect the Table 53. However, the recommended clock input waveform is shown in Figure 22.

The characteristics given in Table 35 result from tests performed using an high-speed external clock source, and under ambient temperature and supply voltage conditions summarized in Table 14.

Table 35. High-speed external user clock characteristics

| Symbol            | Parameter                                | Conditions      | Min    | Typ   | Max    | Unit   |
|-------------------|------------------------------------------|-----------------|--------|-------|--------|--------|
| fHSE_ext          | External user clock source frequency (1) | -               | 1      | -     | 50     | MHz    |
| VHSEH             | OSC_IN input pin high level voltage      | -               | 0.7VDD | -     | VDD    | V      |
| VHSEL             | OSC_IN input pin low level voltage       | -               | VSS    | -     | 0.3VDD | V      |
| tw(HSEH) tw(HSEL) | OSC_IN high or low time (1)              | -               | 5      | -     | -      | ns     |
| tr(HSE) tf(HSE)   | OSC_IN rise or fall time (1)             | -               | -      | -     | 10     | ns     |
| Cin(HSE)          | OSC_IN input capacitance (1)             | -               | -      | 5     | -      | pF     |
| DuCy(HSE)         | Duty cycle                               | -               | 45     | -     | 55     | %      |
| IL                | OSC_IN Input leakage current             | VSS ≤ VIN ≤ VDD | -      | -     | ±1     | µA     |

1. Guaranteed by design - Not tested in production.

![Image](DS_stm32f411ce_artifacts/image_000105_3564b65c045671df7c9b8d060fd7424b567be93241a729cd5e4181cfe09db8fc.png)

124

Figure 22. High-speed external clock source AC timing diagram

![Image](DS_stm32f411ce_artifacts/image_000106_688217dc88779a91ca7c70dc48e0d37083c4ae2e1c6558580a8819aa82c86245.png)

## Low-speed external user clock generated from an external source

In bypass mode the LSE oscillator is switched off and the input pin is a standard I/O. The external clock signal has to respect the Table 53. However, the recommended clock input waveform is shown in Figure 23.

The characteristics given in Table 36 result from tests performed using an low-speed external clock source, and under ambient temperature and supply voltage conditions summarized in Table 14.

Table 36. Low-speed external user clock characteristics

| Symbol            | Parameter                                | Conditions      | Min    | Typ    | Max    | Unit   |
|-------------------|------------------------------------------|-----------------|--------|--------|--------|--------|
| fLSE_ext          | User External clock source frequency (1) | -               | -      | 32.768 | 1000   | kHz    |
| VLSEH             | OSC32_IN input pin high level voltage    | -               | 0.7VDD | -      | VDD    | V      |
| VLSEL             | OSC32_IN input pin low level voltage     | -               | VSS    | -      | 0.3VDD | V      |
| tw(LSEH) tw(LSEL) | OSC32_IN high or low time (1)            | -               | 450    | -      | -      | ns     |
| tr(LSE) tf(LSE)   | OSC32_IN rise or fall time (1)           | -               | -      | -      | 50     | ns     |
| Cin(LSE)          | OSC32_IN input capacitance (1)           | -               | -      | 5      | -      | pF     |
| DuCy(LSE)         | Duty cycle                               | -               | 30     | -      | 70     | %      |
| IL                | OSC32_IN Input leakage current           | VSS ≤ VIN ≤ VDD | -      | -      | ±1     | µA     |

1. Guaranteed by design - Not tested in production.

![Image](DS_stm32f411ce_artifacts/image_000107_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Note:

![Image](DS_stm32f411ce_artifacts/image_000108_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

Figure 23. Low-speed external clock source AC timing diagram

![Image](DS_stm32f411ce_artifacts/image_000109_a3cbc8246db8867157d9fb09e0ef3f389a23b719688203f5741705469dd7b46b.png)

## High-speed external clock generated from a crystal/ceramic resonator

The high-speed external (HSE) clock can be supplied with a 4 to 26 MHz crystal/ceramic resonator oscillator. All the information given in this paragraph are based on characterization results obtained with typical external components specified in Table 37. In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins in order to minimize output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

Table 37. HSE 4-26 MHz oscillator characteristics (1)

| Symbol       | Parameter                   | Conditions                             | Min   | Typ   | Max   | Unit   |
|--------------|-----------------------------|----------------------------------------|-------|-------|-------|--------|
| fOSC_IN      | Oscillator frequency        |                                        | 4     | -     | 26    | MHz    |
| RF           | Feedback resistor           |                                        | -     | 200   | -     | kΩ     |
| IDD          | HSE current consumption     | VDD=3.3 V, ESR= 30 Ω, CL=5 pF @25 MHz  | -     | 450   | -     | µA     |
| IDD          | HSE current consumption     | VDD=3.3 V, ESR= 30 Ω, CL=10 pF @25 MHz | -     | 530   | -     | µA     |
| Gm_crit_max  | Maximum critical crystal gm | Startup                                | -     | -     | 1     | mA/V   |
| tSU(HSE) (2) | Startup time                | VDD is stabilized                      | -     | 2     | -     | ms     |

1. Guaranteed by design - Not tested in production.

2. tSU(HSE) is the startup time measured from the moment it is enabled (by software) to a stabilized 8 MHz oscillation is reached. This value is measured for a standard crystal resonator and it can vary significantly with the crystal manufacturer

For CL1 and CL2, it is recommended to use high-quality external ceramic capacitors in the 5 pF to 25 pF range (Typ.), designed for high-frequency applications, and selected to match the requirements of the crystal or resonator (see Figure 24). CL1 and CL2 are usually the same size. The crystal manufacturer typically specifies a load capacitance which is the series combination of CL1 and CL2. PCB and MCU pin capacitance must be included (10 pF can be used as a rough estimate of the combined pin and board capacitance) when sizing CL1 and CL2.

For information on selecting the crystal, refer to the application note AN2867 "Oscillator design guide for ST microcontrollers" available from the ST website www.st.com.

124

Figure 24. Typical application with an 8 MHz crystal

![Image](DS_stm32f411ce_artifacts/image_000110_ac623ae9941774cc50b0d234f127627a6b5f0f3c44042bef247aa8d98fc07942.png)

1. REXT value depends on the crystal characteristics.

## Low-speed external clock generated from a crystal/ceramic resonator

The low-speed external (LSE) clock can be supplied with a 32.768 kHz crystal/ceramic resonator oscillator. All the information given in this paragraph are based on characterization results obtained with typical external components specified in Table 38. In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins in order to minimize output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

The LSE high-power mode allows to cover a wider range of possible crystals but with a cost of higher power consumption.

Table 38. LSE oscillator characteristics (fLSE = 32.768 kHz) (1)

| Symbol       | Parameter                   | Conditions               | Min   | Typ   | Max   | Unit   |
|--------------|-----------------------------|--------------------------|-------|-------|-------|--------|
| RF           | Feedback resistor           | -                        | -     | 18.4  | -     | MΩ     |
| IDD          | LSE current consumption     | Low-power mode (default) | -     | -     | 1     | µA     |
| IDD          | LSE current consumption     | High-drive mode          | -     | -     | 3     | µA     |
| Gm_crit_max  | Maximum critical crystal gm | Startup, low-power mode  | -     | -     | 0.56  | µA/V   |
| Gm_crit_max  | Maximum critical crystal gm | Startup, high-drive mode | -     | -     | 1.50  | µA/V   |
| tSU(LSE) (2) | startup time                | VDD is stabilized        | -     | 2     | -     | s      |

1. Guaranteed by design - Not tested in production.

2. tSU(LSE) is the startup time measured from the moment it is enabled (by software) to a stabilized 32.768 kHz oscillation is reached. This value is guaranteed by characterization. It is measured for a standard crystal resonator and it can vary significantly with the crystal manufacturer.

Note: For information on selecting the crystal, refer to the application note AN2867 "Oscillator design guide for ST microcontrollers" available from the ST website www.st.com. For information about the LSE high-power mode, refer to the reference manual RM0383.

![Image](DS_stm32f411ce_artifacts/image_000111_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

Figure 25. Typical application with a 32.768 kHz crystal

![Image](DS_stm32f411ce_artifacts/image_000112_8361b03c9316ec47b8d653092e211d1a978ee749a3113345e3e8147d10b83825.png)

## 6.3.9 Internal clock source characteristics

The parameters given in Table 39 and Table 40 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 14.

## High-speed internal (HSI) RC oscillator

Table 39. HSI oscillator characteristics (1)

| Symbol       | Parameter                        | Conditions                                |                                           | Min   | Typ   | Max   | Unit   |
|--------------|----------------------------------|-------------------------------------------|-------------------------------------------|-------|-------|-------|--------|
| fHSI         | Frequency                        | -                                         | -                                         | -     | 16    | -     | MHz    |
| ACCHSI       | Accuracy of the HSI oscillator   | User-trimmed with the RCC_CR register (2) | User-trimmed with the RCC_CR register (2) | -     | -     | 1     | %      |
| ACCHSI       | Accuracy of the HSI oscillator   | Factory- calibrated                       | TA = - 40 to 125 °C (3)                   | - 8   | -     | 5.5   |        |
| ACCHSI       | Accuracy of the HSI oscillator   | Factory- calibrated                       | TA = - 40 to 105 °C (3)                   | - 8   | -     | 4.5   | %      |
| ACCHSI       | Accuracy of the HSI oscillator   | Factory- calibrated                       | TA = - 10 to 85 °C (3)                    | - 4   | -     | 4     | %      |
| ACCHSI       | Accuracy of the HSI oscillator   | Factory- calibrated                       | TA = 25 °C (4)                            | - 1   | -     | 1     | %      |
| tsu(HSI) (2) | HSI oscillator startup time      |                                           |                                           | -     | 2.2   | 4     | µs     |
| IDD(HSI) (2) | HSI oscillator power consumption |                                           |                                           | -     | 60    | 80    | µA     |

1. VDD = 3.3 V, TA = - 40 to 125 °C unless otherwise specified.
2. Guaranteed by design - Not tested in production.
3. Evaluated by characterization - Not tested in production.
4. Factory calibrated non-soldered parts.

L

![Image](DS_stm32f411ce_artifacts/image_000113_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

124

Figure 26. ACCHSI versus temperature

![Image](DS_stm32f411ce_artifacts/image_000114_b9408a997f733f93ca37d5b4050acf58a0203717470c4e72dc316174d96aa880.png)

1. Evaluated by characterization - Not tested in production.

## Low-speed internal (LSI) RC oscillator

Table 40. LSI oscillator characteristics (1)

| Symbol       | Parameter                        | Min   |   Typ |   Max | Unit   |
|--------------|----------------------------------|-------|-------|-------|--------|
| fLSI (2)     | Frequency                        | 17    |    32 |    47 | kHz    |
| tsu(LSI) (3) | LSI oscillator startup time      | -     |    15 |    40 | µs     |
| IDD(LSI) (3) | LSI oscillator power consumption | -     |   0.4 |   0.6 | µA     |

1. VDD = 3 V, TA = -40 to 125 °C unless otherwise specified.
2. Evaluated by characterization - Not tested in production.
3. Guaranteed by design - Not tested in production.

![Image](DS_stm32f411ce_artifacts/image_000115_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

Figure 27. ACCLSI versus temperature

![Image](DS_stm32f411ce_artifacts/image_000116_0b61128d39a9a6b5fa097a9f832ce4435b34862ef422b4e0d23ebb759c7dc43b.png)

## 6.3.10 PLL characteristics

The parameters given in Table 41 and Table 42 are derived from tests performed under temperature and VDD supply voltage conditions summarized in Table 14.

Table 41. Main PLL characteristics

| Symbol     | Parameter                          | Conditions           | Conditions         | Min      | Typ   | Max   | Unit   |
|------------|------------------------------------|----------------------|--------------------|----------|-------|-------|--------|
| fPLL_IN    | PLL input clock (1)                |                      |                    | 0.95 (2) | 1     | 2.10  | MHz    |
| fPLL_OUT   | PLL multiplier output clock        |                      |                    | 24       | -     | 100   | MHz    |
| fPLL48_OUT | 48 MHz PLL multiplier output clock |                      |                    | -        | 48    | 75    | MHz    |
| fVCO_OUT   | PLL VCO output                     |                      |                    | 100      | -     | 432   | MHz    |
| tLOCK      | PLL lock time                      | VCO freq = 100 MHz   | VCO freq = 100 MHz | 75       | -     | 200   | µs     |
| tLOCK      | PLL lock time                      | VCO freq = 432 MHz   | VCO freq = 432 MHz | 100      | -     | 300   | µs     |
| Jitter (3) |                                    | System clock 100 MHz | RMS                | -        | 25    | -     | ps     |
| Jitter (3) | Cycle-to-cycle jitter              | System clock 100 MHz | peak to peak       | -        | ±150  | -     | ps     |
| Jitter (3) | Period Jitter                      | System clock 100 MHz | RMS                | -        | 15    | -     | ps     |
| Jitter (3) | Period Jitter                      | System clock 100 MHz | peak to peak       | -        | ±200  | -     | ps     |

![Image](DS_stm32f411ce_artifacts/image_000117_0d601db66083c037cc79e75136d53b08cb971454432f09ab37afe220da22c62a.png)

124

Table 41. Main PLL characteristics (continued)

| Symbol        | Parameter                     | Conditions                            | Min       | Typ   | Max       | Unit   |
|---------------|-------------------------------|---------------------------------------|-----------|-------|-----------|--------|
| IDD(PLL) (4)  | PLL power consumption on VDD  | VCO freq = 100 MHz VCO freq = 432 MHz | 0.15 0.45 | -     | 0.40 0.75 | mA     |
| IDDA(PLL) (4) | PLL power consumption on VDDA | VCO freq = 100 MHz VCO freq = 432 MHz | 0.30 0.55 | -     | 0.40 0.85 | mA     |

1. Take care of using the appropriate division factor M to obtain the specified PLL input clock values. The M factor is shared between PLL and PLLI2S.

2. Guaranteed by design - Not tested in production.
3. The use of two PLLs in parallel could degraded the Jitter up to +30%.
4. Evaluated by characterization - Not tested in production.
1. Take care of using the appropriate division factor M to have the specified PLL input clock values.
2. Guaranteed by design - Not tested in production.
3. Value given with main PLL running.
4. Evaluated by characterization - Not tested in production.

Table 42. PLLI2S (audio PLL) characteristics

| Symbol           | Parameter                        | Conditions                                                                         | Conditions                                                                         | Min       | Typ    | Max       | Unit   |
|------------------|----------------------------------|------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|-----------|--------|-----------|--------|
| fPLLI2S_IN       | PLLI2S input clock (1)           | -                                                                                  | -                                                                                  | 0.95 (2)  | 1      | 2.10      | MHz    |
| fPLLI2S_OUT      | PLLI2S multiplier output clock   | -                                                                                  | -                                                                                  | -         | -      | 216       | MHz    |
| fVCO_OUT         | PLLI2S VCO output                | -                                                                                  | -                                                                                  | 100       | -      | 432       | MHz    |
| tLOCK            | PLLI2S lock time                 | VCO freq = 100 MHz                                                                 | VCO freq = 100 MHz                                                                 | 75        | -      | 200       | µs     |
| tLOCK            | PLLI2S lock time                 | VCO freq = 432 MHz                                                                 | VCO freq = 432 MHz                                                                 | 100       | -      | 300       | µs     |
| Jitter (3)       | Master I2S clock jitter          | Cycle to cycle at 12.288 MHz on                                                    | RMS                                                                                | -         | 90     | -         | ps     |
| Jitter (3)       | Master I2S clock jitter          | 48 kHz period, N=432, R=5 peak to peak Average frequency of                        | 48 kHz period, N=432, R=5 peak to peak Average frequency of                        | -         | ±280   | -         | ps     |
| Jitter (3)       | WS I2S clock jitter              | 12.288 MHz N = 432, R = 5 on 1000 samples Cycle to cycle at 48 KHz on 1000 samples | 12.288 MHz N = 432, R = 5 on 1000 samples Cycle to cycle at 48 KHz on 1000 samples | - -       | 90 400 | - -       | ps     |
| IDD(PLLI2S) (4)  | PLLI2S power consumption on VDD  | VCO freq = 100 MHz VCO freq = 432 MHz                                              | VCO freq = 100 MHz VCO freq = 432 MHz                                              | 0.15 0.45 | -      | 0.40 0.75 | mA     |
| IDDA(PLLI2S) (4) | PLLI2S power consumption on VDDA | VCO freq = 100 MHz VCO freq = 432 MHz                                              | VCO freq = 100 MHz VCO freq = 432 MHz                                              | 0.30 0.55 | -      | 0.40 0.85 | mA     |

![Image](DS_stm32f411ce_artifacts/image_000118_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 6.3.11 PLL spread spectrum clock generation (SSCG) characteristics

The spread spectrum clock generation (SSCG) feature allows to reduce electromagnetic interferences (see Table 49: EMI characteristics for LQFP100). It is available only on the main PLL.

Table 43. SSCG parameter constraints

| Symbol            | Parameter                              | Min   | Typ   | Max (1)   | Unit   |
|-------------------|----------------------------------------|-------|-------|-----------|--------|
| fMod              | Modulation frequency                   | -     | -     | 10        | kHz    |
| md                | Peak modulation depth                  | 0.25  | -     | 2         | %      |
| MODEPER * INCSTEP | (Modulation period) * (Increment Step) | -     | -     | 2 15 -1   | -      |

1. Guaranteed by design - Not tested in production.

## Equation 1

The frequency modulation period (MODEPER) is given by the equation below:

<!-- formula-not-decoded -->

fPLL\_IN and fMod must be expressed in Hz.

As an example:

If fPLL\_IN = 1 MHz, and fMOD = 1 kHz, the modulation depth (MODEPER) is given by equation 1:

<!-- formula-not-decoded -->

![Image](DS_stm32f411ce_artifacts/image_000119_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

## Equation 2

Equation 2 allows to calculate the increment step (INCSTEP):

<!-- formula-not-decoded -->

fVCO\_OUT must be expressed in MHz.

With a modulation depth (md) = ±2 % (4 % peak to peak), and PLLN = 240 (in MHz):

<!-- formula-not-decoded -->

An amplitude quantization error may be generated because the linear modulation profile is obtained by taking the quantized values (rounded to the nearest integer) of MODPER and INCSTEP. As a result, the achieved modulation depth is quantized. The percentage quantized modulation depth is given by the following formula:

<!-- formula-not-decoded -->

As a result:

<!-- formula-not-decoded -->

124

Figure 28 and Figure 29 show the main PLL output clock waveforms in center spread and down spread modes, where:

F0 is fPLL\_OUT nominal.

Tmode is the modulation period.

md is the modulation depth.

Figure 28. PLL output clock waveforms in center spread mode

![Image](DS_stm32f411ce_artifacts/image_000120_c293628cbdd96bb7f28fae42e7a873b6b0c429afbc3720f2e03a7f43e8cca68e.png)

Figure 29. PLL output clock waveforms in down spread mode

![Image](DS_stm32f411ce_artifacts/image_000121_ced3ac2f85253324c87402db394915419733a64406f3919d6ddc90db1c3982b9.png)

## 6.3.12 Memory characteristics

## Flash memory

The characteristics are given at TA = - 40 to 125 °C unless otherwise specified.

The devices are shipped to customers with the flash memory erased.

Table 44. Flash memory characteristics

| Symbol   | Parameter      | Conditions                             | Min   |   Typ | Max   | Unit   |
|----------|----------------|----------------------------------------|-------|-------|-------|--------|
| IDD      | Supply current | Write / Erase 8-bit mode, VDD = 1.7 V  | -     |     5 | -     | mA     |
| IDD      | Supply current | Write / Erase 16-bit mode, VDD = 2.1 V | -     |     8 | -     | mA     |
| IDD      | Supply current | Write / Erase 32-bit mode, VDD = 3.3 V | -     |    12 | -     | mA     |

![Image](DS_stm32f411ce_artifacts/image_000122_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

![Image](DS_stm32f411ce_artifacts/image_000123_6d82ef6ac500f12c6af7d3254a778149fbb6d4f6ade47e49b488090ffc194fc9.png)

Table 45. Flash memory programming

| Symbol      | Parameter                  | Conditions                                    | Min (1)   | Typ   | Max (1)   | Unit   |
|-------------|----------------------------|-----------------------------------------------|-----------|-------|-----------|--------|
| tprog       | Word programming time      | Program/erase parallelism (PSIZE) = x 8/16/32 | -         | 16    | 100 (2)   | µs     |
| tERASE16KB  | Sector (16 KB) erase time  | Program/erase parallelism (PSIZE) = x 8       | -         | 400   | 800       | ms     |
| tERASE16KB  | Sector (16 KB) erase time  | Program/erase parallelism (PSIZE) = x 16      | -         | 300   | 600       | ms     |
| tERASE16KB  | Sector (16 KB) erase time  | Program/erase parallelism (PSIZE) = x 32      | -         | 250   | 500       | ms     |
| tERASE64KB  | Sector (64 KB) erase time  | Program/erase parallelism (PSIZE) = x 8       | -         | 1200  | 2400      | ms     |
| tERASE64KB  | Sector (64 KB) erase time  | Program/erase parallelism (PSIZE) = x 16      | -         | 700   | 1400      | ms     |
| tERASE64KB  | Sector (64 KB) erase time  | Program/erase parallelism (PSIZE) = x 32      | -         | 550   | 1100      | ms     |
| tERASE128KB | Sector (128 KB) erase time | Program/erase parallelism (PSIZE) = x 8       | -         | 2     | 4         | s      |
| tERASE128KB | Sector (128 KB) erase time | Program/erase parallelism (PSIZE) = x 16      | -         | 1.3   | 2.6       | s      |
| tERASE128KB | Sector (128 KB) erase time | Program/erase parallelism (PSIZE) = x 32      | -         | 1     | 2         | s      |
| tME         | Mass erase time            | Program/erase parallelism (PSIZE) = x 8       | -         | 8     | 16        | s      |
| tME         | Mass erase time            | Program/erase parallelism (PSIZE) = x 16      | -         | 5.5   | 11        | s      |
| tME         | Mass erase time            | Program/erase parallelism (PSIZE) = x 32      | -         | 4     | 8         | s      |
| Vprog       | Programming voltage        | 32-bit program operation                      | 2.7       | -     | 3.6       | V      |
| Vprog       | Programming voltage        | 16-bit program operation                      | 2.1       | -     | 3.6       | V      |
| Vprog       | Programming voltage        | 8-bit program operation                       | 1.7       | -     | 3.6       | V      |

1. Evaluated by characterization - Not tested in production.

2. The maximum programming time is measured after 100K erase operations.

Table 46. Flash memory programming with VPP voltage

| Symbol      | Parameter                  | Conditions                               | Min (1)   |   Typ | Max (1)   | Unit   |
|-------------|----------------------------|------------------------------------------|-----------|-------|-----------|--------|
| tprog       | Double word programming    | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         |    16 | 100 (2)   | µs     |
| tERASE16KB  | Sector (16 KB) erase time  | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         |   230 | -         | ms     |
| tERASE64KB  | Sector (64 KB) erase time  | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         |   490 | -         | ms     |
| tERASE128KB | Sector (128 KB) erase time | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         |   875 | -         | ms     |
| tME         | Mass erase time            | TA = 0 to +40 °C VDD = 3.3 V VPP = 8.5 V | -         |  3.50 | -         | s      |

124

Table 46. Flash memory programming with VPP voltage (continued)

| Symbol   | Parameter                                   | Conditions   | Min (1)   | Typ   | Max (1)   | Unit   |
|----------|---------------------------------------------|--------------|-----------|-------|-----------|--------|
| Vprog    | Programming voltage                         |              | 2.7       | -     | 3.6       | V      |
| VPP      | VPP voltage range                           |              | 7         | -     | 9         | V      |
| IPP      | Minimum current sunk on the VPP pin         |              | 10        | -     | -         | mA     |
| tVPP (3) | Cumulative time during which VPP is applied |              | -         | -     | 1         | hour   |

1. Guaranteed by design - Not tested in production.

2. The maximum programming time is measured after 100K erase operations.
3. VPP should only be connected during programming/erasing.

Table 47. Flash memory endurance and data retention

| Symbol   | Parameter      | Conditions                                                                                                       |   Value Min (1) | Unit    |
|----------|----------------|------------------------------------------------------------------------------------------------------------------|-----------------|---------|
| NEND     | Endurance      | TA = - 40 to + 85 °C (temp. range 6) TA = - 40 to + 105 °C (temp. range 7) TA = - 40 to + 125 °C (temp. range 3) |              10 | kcycles |
| tRET     | Data retention | 1 kcycle (2) at TA = 85 °C                                                                                       |              30 | Years   |
| tRET     | Data retention | 1 kcycle (2) at TA = 105 °C                                                                                      |              10 | Years   |
| tRET     | Data retention | 1 kcycle (2) at TA = 125 °C                                                                                      |               3 | Years   |
| tRET     | Data retention | 10 kcycle (2) at TA = 55 °C                                                                                      |              20 | Years   |

1. Evaluated by characterization - Not tested in production.

2. Cycling performed over the whole temperature range.

## 6.3.13 EMC characteristics

Susceptibility tests are performed on a sample basis during device characterization.

## Functional EMS (electromagnetic susceptibility)

While a simple application is executed on the device (toggling 2 LEDs through I/O ports). the device is stressed by two electromagnetic events until a failure occurs. The failure is indicated by the LEDs:

- Electrostatic discharge (ESD) (positive and negative) is applied to all device pins until a functional disturbance occurs. This test is compliant with the IEC 61000-4-2 standard.
- FTB: A burst of fast transient voltage (positive and negative) is applied to VDD and VSS through a 100 pF capacitor, until a functional disturbance occurs. This test is compliant with the IEC 61000-4-4 standard.

A device reset allows normal operations to be resumed.

The test results are given in Table 49. They are based on the EMS levels and classes defined in application note AN1709.

![Image](DS_stm32f411ce_artifacts/image_000124_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

![Image](DS_stm32f411ce_artifacts/image_000125_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

Table 48. EMS characteristics for LQFP100 package

| Symbol   | Parameter                                                                                                               | Conditions                                                                             | Level/ Class   |
|----------|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------|
| VFESD    | Voltage limits to be applied on any I/O pin to induce a functional disturbance                                          | VDD = 3.3 V, LQFP100, WLCSP49, TA = +25 °C, fHCLK = 100 MHz, conforms to IEC 61000-4-2 | 2B             |
| VEFTB    | Fast transient voltage burst limits to be applied through 100 pF on VDD and VSS pins to induce a functional disturbance | VDD = 3.3 V, LQFP100, WLCSP49, TA = +25 °C, fHCLK = 100 MHz, conforms to IEC 61000-4-4 | 4A             |

When the application is exposed to a noisy environment, it is recommended to avoid pin exposition to disturbances. The pins showing a middle range robustness are: PA0, PA1, PA2, on LQFP100 packages and PDR\_ON on WLCSP49.

As a consequence, it is recommended to add a serial resistor (1 kΩ maximum) located as close as possible to the MCU to the pins exposed to noise (connected to tracks longer than 50 mm on PCB).

## Designing hardened software to avoid noise problems

EMC characterization and optimization are performed at component level with a typical application environment and simplified MCU software. It should be noted that good EMC performance is highly dependent on the user application and the software in particular.

Therefore it is recommended that the user applies EMC software optimization and prequalification tests in relation with the EMC level requested for his application.

## Software recommendations

The software flowchart must include the management of runaway conditions such as:

- Corrupted program counter
- Unexpected reset
- Critical Data corruption (control registers...)

## Prequalification trials

Most of the common failures (unexpected reset and program counter corruption) can be reproduced by manually forcing a low state on the NRST pin or the Oscillator pins for 1 second.

To complete these trials, ESD stress can be applied directly on the device, over the range of specification values. When unexpected behavior is detected, the software can be hardened to prevent unrecoverable errors occurring (see application note AN1015).

124

## Electromagnetic Interference (EMI)

The electromagnetic field emitted by the device are monitored while a simple application, executing EEMBC code, is running. This emission test is compliant with SAE IEC61967-2 standard which specifies the test board and the pin loading.

Table 49. EMI characteristics for LQFP100

| Symbol   | Parameter   | Conditions                                        | Monitored frequency band   |   Max vs. [fHSE/fCPU] 8/84 MHz | Unit   |
|----------|-------------|---------------------------------------------------|----------------------------|--------------------------------|--------|
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 | 0.1 to 30 MHz              |                             19 | dBµV   |
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 | 30 to 130 MHz              |                             17 | dBµV   |
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 | 130 MHz to 1 GHz           |                             12 | dBµV   |
| SEMI     | Peak level  | VDD = 3.6 V, TA = 25 °C, conforming to IEC61967-2 | SAE EMI Level              |                            3.5 | -      |

## 6.3.14 Absolute maximum ratings (electrical sensitivity)

Based on three different tests (ESD, LU) using specific measurement methods, the device is stressed in order to determine its performance in terms of electrical sensitivity.

## Electrostatic discharge (ESD)

Electrostatic discharges (a positive then a negative pulse separated by 1 second) are applied to the pins of each sample according to each pin combination. The sample size depends on the number of supply pins in the device (3 parts × (n+1) supply pins). This test conforms to the JESD22-A114/C101 standard.

Table 50. ESD absolute maximum ratings

| Symbol    | Ratings                                               | Conditions                                  |                                       |   Class |   Maximum value (1) | Unit   |
|-----------|-------------------------------------------------------|---------------------------------------------|---------------------------------------|---------|---------------------|--------|
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | TA = +25 °C conforming to JESD22-A114       | TA = +25 °C conforming to JESD22-A114 |       2 |                2000 | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = +25 °C conforming to ANSI/ESD STM5.3.1 | UFBGA100, UFQFPN48                    |       4 |                 500 | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = +25 °C conforming to ANSI/ESD STM5.3.1 | WLCSP49                               |       3 |                 400 | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | TA = +25 °C conforming to ANSI/ESD STM5.3.1 | LQPF64, LQFP100                       |       3 |                 250 | V      |

1. Evaluated by characterization - Not tested in production.

![Image](DS_stm32f411ce_artifacts/image_000126_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## Static latchup

Two complementary static tests are required on six parts to assess the latchup performance:

- A supply overvoltage is applied to each power supply pin
- A current injection is applied to each input, output and configurable I/O pin

These tests are compliant with EIA/JESD 78A IC latchup standard.

Table 51. Electrical sensitivities

| Symbol   | Parameter             | Conditions                          | Class      |
|----------|-----------------------|-------------------------------------|------------|
| LU       | Static latch-up class | TA = + 125 °C conforming to JESD78A | II level A |

## 6.3.15 I/O current injection characteristics

As a general rule, current injection to the I/O pins, due to external voltage below VSS or above VDD (for standard, 3 V-capable I/O pins) should be avoided during normal product operation. However, in order to give an indication of the robustness of the microcontroller in cases when abnormal injection accidentally happens, susceptibility tests are performed on a sample basis during device characterization.

## Functional susceptibility to I/O current injection

While a simple application is executed on the device, the device is stressed by injecting current into the I/O pins programmed in floating input mode. While current is injected into the I/O pin, one at a time, the device is checked for functional failures.

The failure is indicated by an out of range parameter: ADC error above a certain limit (&gt;5 LSB TUE), out of conventional limits of induced leakage current on adjacent pins (out of -5 µA/+0 µA range), or other functional failure (for example reset, oscillator frequency deviation).

Negative induced leakage current is caused by negative injection and positive induced leakage current by positive injection.

The test results are given in Table 52.

Table 52. I/O current injection susceptibility (1)

| Symbol   | Description                                                                                                                                               |   Functional susceptibility - Negative injection | Functional susceptibility - Positive injection   | Unit   |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|--------------------------------------------------|--------|
| IINJ     | Injected current on BOOT0 pin                                                                                                                             |                                               -0 | NA                                               | mA     |
| IINJ     | Injected current on NRST pin                                                                                                                              |                                               -0 | NA                                               | mA     |
| IINJ     | Injected current on PB3, PB4, PB5, PB6, PB7, PB8, PB9, PC13, PC14, PC15, PH1, PDR_ON, PC0, PC1,PC2, PC3, PD1, PD5, PD6, PD7, PE0, PE2, PE3, PE4, PE5, PE6 |                                               -0 | NA                                               | mA     |
| IINJ     | Injected current on any other FT pin                                                                                                                      |                                               -5 | NA                                               | mA     |
| IINJ     | Injected current on any other pins                                                                                                                        |                                               -5 | +5                                               | mA     |

1. NA = not applicable.

![Image](DS_stm32f411ce_artifacts/image_000127_237e52430cf6bfec858ad77d4e1f89d621f75beebca9fca099027136b5b8ab56.png)

124

Note:

It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative currents.

## 6.3.16 I/O port characteristics

## General input/output characteristics

Unless otherwise specified, the parameters given in Table 53 are derived from tests performed under the conditions summarized in Table 14. All I/Os are CMOS and TTL compliant.

Table 53. I/O static characteristics

| Symbol   | Parameter                                        | Conditions                               | Min              | Typ         | Max            | Unit   |
|----------|--------------------------------------------------|------------------------------------------|------------------|-------------|----------------|--------|
| VIL      | FT, TC and NRST I/O input low level voltage      | 1.7 V≤ VDD≤ 3.6 V                        | -                | -           | 0.3VDD (1)     | V      |
| VIL      | BOOT0 I/O input low level voltage                | 1.75 V≤ VDD ≤ 3.6 V, -40 °C≤ TA ≤ 125 °C | -                | -           | 0.1VDD+0.1 (2) | V      |
| VIL      | BOOT0 I/O input low level voltage                | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 125 °C    | -                | -           | 0.1VDD+0.1 (2) | V      |
| VIH      | FT, TC and NRST I/O input high level voltage (5) | 1.7 V≤ VDD≤ 3.6 V                        | 0.7VDD (1 )      | -           | -              | V      |
| VIH      | BOOT0 I/O input high level voltage               | 1.75 V≤ VDD ≤ 3.6 V, -40 °C≤ TA ≤ 125 °C | 0.17VDD +0.7 (2) | -           | -              | V      |
| VIH      | BOOT0 I/O input high level voltage               | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 125 °C    | 0.17VDD +0.7 (2) | -           | -              | V      |
| VHYS     | FT, TC and NRST I/O input hysteresis             | 1.7 V≤ VDD≤ 3.6 V                        | -                | 10% VDD (3) | -              | V      |
| VHYS     | BOOT0 I/O input hysteresis                       | 1.75 V≤ VDD ≤ 3.6 V, -40 °C≤ TA ≤ 125 °C | -                | 100         | -              | mV     |
| VHYS     | BOOT0 I/O input hysteresis                       | 1.7 V≤ VDD ≤ 3.6 V, 0 °C≤ TA ≤ 125 °C    | -                | 100         | -              | mV     |
| Ilkg     | I/O input leakage current (4)                    | VSS ≤ VIN ≤ VDD                          | -                | -           | ±1             | µA     |
| Ilkg     | I/O FT/TC input leakage current (5)              | VIN = 5 V                                | -                | -           | 3              | µA     |

![Image](DS_stm32f411ce_artifacts/image_000128_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

Table 53. I/O static characteristics (continued)

| Symbol   | Parameter                              | Parameter                            | Conditions   | Min   |   Typ | Max   | Unit   |
|----------|----------------------------------------|--------------------------------------|--------------|-------|-------|-------|--------|
| RPU      | Weak pull-up equivalent resistor (6)   | All pins except for PA10 (OTG_FS_ID) | VIN = VSS    | 30    |    40 | 50    | kΩ     |
| RPU      | Weak pull-up equivalent resistor (6)   | PA10 (OTG_FS_ID)                     | -            | 7     |    10 | 14    | kΩ     |
| RPD      | Weak pull-down equivalent resistor (7) | All pins except for PA10 (OTG_FS_ID) | VIN = VDD    | 30    |    40 | 50    | kΩ     |
| RPD      | Weak pull-down equivalent resistor (7) | PA10 (OTG_FS_ID)                     | -            | 7     |    10 | 14    | kΩ     |
| CIO (8)  | I/O pin capacitance                    | I/O pin capacitance                  | -            | -     |     5 | -     | pF     |

1. Guaranteed by test in production.
2. Guaranteed by design - Not tested in production.
3. With a minimum of 200 mV.
4. Leakage could be higher than the maximum value, if negative current is injected on adjacent pins, Refer to Table 52: I/O current injection susceptibility
5. To sustain a voltage higher than VDD +0.3 V, the internal pull-up/pull-down resistors must be disabled. Leakage could be higher than the maximum value, if negative current is injected on adjacent pins.Refer to Table 52: I/O current injection susceptibility
6. Pull-up resistors are designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance is minimum (~10% order).
7. Pull-down resistors are designed with a true resistance in series with a switchable NMOS. This NMOS contribution to the series resistance is minimum (~10% order).
8. Hysteresis voltage between Schmitt trigger switching levels. Evaluated by characterization - Not tested in production.

All I/Os are CMOS and TTL compliant (no software configuration required). Their characteristics cover more than the strict CMOS-technology or TTL parameters. The coverage of these requirements for FT and TC I/Os is shown in Figure 30.

![Image](DS_stm32f411ce_artifacts/image_000129_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

124

Figure 30. FT/TC I/O input characteristics

![Image](DS_stm32f411ce_artifacts/image_000130_cd87e403c788f7cb3b738f098c7e37d9168e4bda5ebebdb4b584007128abca53.png)

## Output driving current

The GPIOs (general purpose input/outputs) can sink or source up to ±8 mA, and sink or source up to ±20 mA (with a relaxed VOL/VOH) except PC13, PC14 and PC15 which can sink or source up to ±3mA. When using the PC13 to PC15 GPIOs in output mode, the speed should not exceed 2 MHz with a maximum load of 30 pF.

In the user application, the number of I/O pins which can drive current must be limited to respect the absolute maximum rating specified in Section 6.2. In particular:

- The sum of the currents sourced by all the I/Os on VDD, plus the maximum Run consumption of the MCU sourced on VDD, cannot exceed the absolute maximum rating ΣIVDD (see Table 12).
- The sum of the currents sunk by all the I/Os on VSS plus the maximum Run consumption of the MCU sunk on VSS cannot exceed the absolute maximum rating ΣIVSS (see Table 12).

![Image](DS_stm32f411ce_artifacts/image_000131_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

![Image](DS_stm32f411ce_artifacts/image_000132_18f3e313c847a8a17eedfc7aabea2517cdc0d41ced674f5c1c34778ac240bfde.png)

## Output voltage levels

Unless otherwise specified, the parameters given in Table 54 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 14. All I/Os are CMOS and TTL compliant.

Table 54. Output voltage characteristics

| Symbol   | Parameter                                | Conditions                                    | Min         | Max     | Unit   |
|----------|------------------------------------------|-----------------------------------------------|-------------|---------|--------|
| VOL (1)  | Output low level voltage for an I/O pin  | CMOS port (2) IIO = +8 mA 2.7 V ≤ VDD ≤ 3.6 V | -           | 0.4     | V      |
| VOH (3)  | Output high level voltage for an I/O pin | CMOS port (2) IIO = +8 mA 2.7 V ≤ VDD ≤ 3.6 V | VDD-0.4     | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin  | TTL port (2) IIO =+8 mA 2.7 V ≤ VDD ≤ 3.6 V   | -           | 0.4     | V      |
| VOH (3)  | Output high level voltage for an I/O pin | TTL port (2) IIO =+8 mA 2.7 V ≤ VDD ≤ 3.6 V   | 2.4         | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin  | IIO = +20 mA 2.7 V ≤ VDD ≤ 3.6 V              | -           | 1.3 (4) | V      |
| VOH (3)  | Output high level voltage for an I/O pin | IIO = +20 mA 2.7 V ≤ VDD ≤ 3.6 V              | VDD-1.3 (4) | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin  | IIO = +6 mA 1.8 V ≤ VDD ≤ 3.6 V               | -           | 0.4 (4) | V      |
| VOH (3)  | Output high level voltage for an I/O pin | IIO = +6 mA 1.8 V ≤ VDD ≤ 3.6 V               | VDD-0.4 (4) | -       | V      |
| VOL (1)  | Output low level voltage for an I/O pin  | IIO = +4 mA 1.7 V ≤ VDD ≤ 3.6 V               | -           | 0.4 (5) | V      |
| VOH (3)  | Output high level voltage for an I/O pin | IIO = +4 mA 1.7 V ≤ VDD ≤ 3.6 V               | VDD-0.4 (5) | -       | V      |

1. The IIO current sunk by the device must always respect the absolute maximum rating specified in Table 12. and the sum of IIO (I/O ports and control pins) must not exceed IVSS.

2. TTL and CMOS outputs are compatible with JEDEC standards JESD36 and JESD52.

3. The IIO current sourced by the device must always respect the absolute maximum rating specified in Table 12 and the sum of IIO (I/O ports and control pins) must not exceed IVDD.

4. Evaluated by characterization - Not tested in production.
5. Guaranteed by design - Not tested in production.

124

## Input/output AC characteristics

The definition and values of input/output AC characteristics are given in Figure 31 and Table 55, respectively.

Unless otherwise specified, the parameters given in Table 55 are derived from tests performed under the ambient temperature and VDD supply voltage conditions summarized in Table 14.

Table 55. I/O AC characteristics (1)(2)

|   OSPEEDRy [1:0] bit value (1) | Symbol               | Parameter                                                                 | Conditions                       | Min   | Typ   | Max     | Unit   |
|--------------------------------|----------------------|---------------------------------------------------------------------------|----------------------------------|-------|-------|---------|--------|
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD ≥ 2.70 V         | -     | -     | 4       | MHz    |
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD≥ 1.7 V           | -     | -     | 2       | MHz    |
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 2.70 V         | -     | -     | 8       | MHz    |
|                             00 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 4       | MHz    |
|                             00 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 50 pF, VDD = 1.7 V to 3.6 V | -     | -     | 100     | ns     |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD ≥ 2.70 V         | -     | -     | 25      | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 50 pF, VDD ≥ 1.7 V          | -     | -     | 12.5    | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 2.70 V         | -     | -     | 50      | MHz    |
|                             01 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 20      | MHz    |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 50 pF, VDD ≥2.7 V           | -     | -     | 10      | ns     |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 50 pF, VDD ≥ 1.7 V          | -     | -     | 20      | ns     |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥ 2.70 V         | -     | -     | 6       | ns     |
|                             01 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 10      | ns     |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 40 pF, VDD ≥ 2.70 V         | -     | -     | 50 (4)  | MHz    |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 40 pF, VDD ≥ 1.7 V          | -     | -     | 25      | MHz    |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 2.70 V         | -     | -     | 100 (4) | MHz    |
|                             10 | fmax(IO)out          | Maximum frequency (3)                                                     | CL = 10 pF, VDD ≥ 1.7 V          | -     | -     | 50 (4)  | MHz    |
|                             10 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 40 pF, VDD≥ 2.70 V          | -     | -     | 6       | ns     |
|                             10 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 40 pF, VDD≥ 1.7 V           | -     | -     | 10      | ns     |
|                             10 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD≥ 2.70 V          | -     | -     | 4       | ns     |
|                             10 | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD≥ 1.7 V           | -     | -     | 6       | ns     |

![Image](DS_stm32f411ce_artifacts/image_000133_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

Table 55. I/O AC characteristics (1)(2) (continued)

| OSPEEDRy [1:0] bit value (1)   | Symbol               | Parameter                                                                 | Conditions               | Min   | Typ   | Max     | Unit   |
|--------------------------------|----------------------|---------------------------------------------------------------------------|--------------------------|-------|-------|---------|--------|
| 11                             | Fmax(IO)out          | Maximum frequency (3)                                                     | CL = 30 pF, VDD ≥ 2.70 V | -     | -     | 100 (4) | MHz    |
| 11                             | Fmax(IO)out          | Maximum frequency (3)                                                     | CL = 30 pF, VDD ≥ 1.7 V  | -     | -     | 50 (4)  | MHz    |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 30 pF, VDD ≥ 2.70 V | -     | -     | 4       | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 30 pF, VDD ≥ 1.7 V  | -     | -     | 6       | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD≥ 2.70 V  | -     | -     | 2.5     | ns     |
| 11                             | tf(IO)out/ tr(IO)out | Output high to low level fall time and output low to high level rise time | CL = 10 pF, VDD≥ 1.7 V   | -     | -     | 4       | ns     |
| -                              | tEXTIpw              | Pulse width of external signals detected by the EXTI controller           |                          | 10    | -     | -       | ns     |

1. Evaluated by characterization - Not tested in production.
2. The I/O speed is configured using the OSPEEDRy[1:0] bits. Refer to the STM32F4xx reference manual for a description of the GPIOx\_SPEEDR GPIO port output speed register.
3. The maximum frequency is defined in Figure 31.
4. For maximum frequencies above 50 MHz and VDD &gt; 2.4 V, the compensation cell should be used.

Figure 31. I/O AC characteristics definition

![Image](DS_stm32f411ce_artifacts/image_000134_431615750805ac44aa81651cb44ba7a2a5785ae22bda7cc96e18c49331e8753c.png)

![Image](DS_stm32f411ce_artifacts/image_000135_3df15522d11d1efc93dbf4d8c25c9751a26c96d2faff266db55d9e0d7eac60f3.png)

124

## 6.3.17 NRST pin characteristics

The NRST pin input driver uses CMOS technology. It is connected to a permanent pull-up resistor, RPU (see Table 53).

Unless otherwise specified, the parameters given in Table 56 are derived from tests performed under the ambient temperature and VDD supply voltage conditions summarized in Table 14. Refer to Table 53: I/O static characteristics for the values of VIH and VIL for NRST pin.

Table 56. NRST pin characteristics

| Symbol        | Parameter                            | Conditions            | Min   | Typ   | Max   | Unit   |
|---------------|--------------------------------------|-----------------------|-------|-------|-------|--------|
| RPU           | Weak pull-up equivalent resistor (1) | VIN = VSS             | 30    | 40    | 50    | kΩ     |
| VF(NRST) (2)  | NRST Input filtered pulse            |                       | -     | -     | 100   | ns     |
| VNF(NRST) (2) | NRST Input not filtered pulse        | VDD > 2.7 V           | 300   | -     | -     | ns     |
| TNRST_OUT     | Generated reset pulse duration       | Internal Reset source | 20    | -     | -     | µs     |

1. The pull-up is designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance must be minimum (~10% order).

2. Guaranteed by design - Not tested in production.
1. The reset network protects the device against parasitic resets.
2. The user must ensure that the level on the NRST pin can go below the VIL(NRST) max level specified in Table 56. Otherwise the reset is not taken into account by the device.

Figure 32. Recommended NRST pin protection

![Image](DS_stm32f411ce_artifacts/image_000136_3d06980e81cf8d982ac05edd26b15129ca3fb519980dd61662360bda41760ae0.png)

![Image](DS_stm32f411ce_artifacts/image_000137_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 6.3.18 TIM timer characteristics

The parameters given in Table 57 are guaranteed by design.

Refer to Section 6.3.16: I/O port characteristics for details on the input/output alternate function characteristics (output compare, input capture, external clock, PWM output).

Table 57. TIMx characteristics (1)(2)

| Symbol     | Parameter                                                   | Conditions (3)                                     | Min    | Max           | Unit     |
|------------|-------------------------------------------------------------|----------------------------------------------------|--------|---------------|----------|
| tres(TIM)  | Timer resolution time                                       | AHB/APBx prescaler=1 or 2 or 4, fTIMxCLK = 100 MHz | 1      | -             | tTIMxCLK |
| tres(TIM)  |                                                             | AHB/APBx prescaler=1 or 2 or 4, fTIMxCLK = 100 MHz | 11.9   | -             | ns       |
| tres(TIM)  |                                                             | AHB/APBx prescaler>4, fTIMxCLK = 100 MHz           | 1      | -             | tTIMxCLK |
| tres(TIM)  |                                                             | AHB/APBx prescaler>4, fTIMxCLK = 100 MHz           | 11.9   | -             | ns       |
| fEXT       | Timer external clock frequency on CH1 to CH4                | fTIMxCLK = 100 MHz                                 | 0      | fTIMxCLK/2    | MHz      |
| fEXT       |                                                             | fTIMxCLK = 100 MHz                                 | 0      | 50            | MHz      |
| ResTIM     | Timer resolution                                            | fTIMxCLK = 100 MHz                                 | -      | 16/32         | bit      |
| tCOUNTER   | 16-bit counter clock period when internal clock is selected | fTIMxCLK = 100 MHz                                 | 0.0119 | 780           | µs       |
| tMAX_COUNT | Maximum possible count with 32-bit counter                  |                                                    | -      | 65536 × 65536 | tTIMxCLK |
| tMAX_COUNT |                                                             | fTIMxCLK = 100 MHz                                 | -      | 51.1          | S        |

1. TIMx is used as a general term to refer to the TIM1 to TIM11 timers.

2. Guaranteed by design - Not tested in production.

3. The maximum timer frequency on APB1 is 50 MHz and on APB2 is up to 100 MHz, by setting the TIMPRE bit in the RCC\_DCKCFGR register, if APBx prescaler is 1 or 2 or 4, then TIMxCLK = HCKL, otherwise TIMxCLK &gt;= 4x PCLKx.

## 6.3.19 Communications interfaces

## I 2 C interface characteristics

The I 2 C interface meets the requirements of the standard I 2 C communication protocol with the following restrictions: the I/O pins SDA and SCL are mapped to are not "true" opendrain. When configured as open-drain, the PMOS connected between the I/O pin and VDD is disabled, but is still present.

The I 2 C characteristics are described in Table 58. Refer also to Section 6.3.16: I/O port characteristics for more details on the input/output alternate function characteristics (SDA and SCL).

The I 2 C bus interface supports standard mode (up to 100 kHz) and fast mode (up to 400 kHz). The I 2 C bus frequency can be increased up to 1 MHz. For more details about the complete solution, please contact your local ST sales representative.

![Image](DS_stm32f411ce_artifacts/image_000138_bcd7a4d890d399890c51ebbb96271e2b96c3b7126104d146c2b1673b5faf272b.png)

124

## Table 58. I 2 C characteristics

| Symbol          | Parameter                                                                                 | Standard mode I 2 C (1)(2) - Min   | Standard mode I 2 C (1)(2) - Max   | Fast mode I 2 C (1)(2) - Min   | Fast mode I 2 C (1)(2) - Max   | Unit   |
|-----------------|-------------------------------------------------------------------------------------------|------------------------------------|------------------------------------|--------------------------------|--------------------------------|--------|
| tw(SCLL)        | SCL clock low time                                                                        | 4.7                                | -                                  | 1.3                            | -                              | µs     |
| tw(SCLH)        | SCL clock high time                                                                       | 4.0                                | -                                  | 0.6                            | -                              | µs     |
| tsu(SDA)        | SDA setup time                                                                            | 250                                | -                                  | 100                            | -                              | ns     |
| th(SDA)         | SDA data hold time                                                                        | 0                                  | 3450 (3)                           | 0                              | 900 (4)                        | ns     |
| tr(SDA) tr(SCL) | SDA and SCL rise time                                                                     | -                                  | 1000                               | -                              | 300                            | ns     |
| tf(SDA) tf(SCL) | SDA and SCL fall time                                                                     | -                                  | 300                                | -                              | 300                            | ns     |
| th(STA)         | Start condition hold time                                                                 | 4.0                                | -                                  | 0.6                            | -                              | µs     |
| tsu(STA)        | Repeated Start condition setup time                                                       | 4.7                                | -                                  | 0.6                            | -                              | µs     |
| tsu(STO)        | Stop condition setup time                                                                 | 4.0                                | -                                  | 0.6                            | -                              | µs     |
| tw(STO:STA)     | Stop to Start condition time (bus free)                                                   | 4.7                                | -                                  | 1.3                            | -                              | µs     |
| tSP             | Pulse width of the spikes that are suppressed by the analog filter for standard fast mode | 0                                  | 50 (5)                             | 0                              | 50 (5)                         | ns     |
| Cb              | Capacitive load for each bus line                                                         | -                                  | 400                                | -                              | 400                            | pF     |

1. Guaranteed by design - Not tested in production.

2. fPCLK1 must be at least 2 MHz to achieve standard mode I 2 C frequencies. It must be at least 4 MHz to achieve fast mode I 2 C frequencies, and a multiple of 10 MHz to reach the 400 kHz maximum I 2 C fast mode clock.
3. The device must internally provide a hold time of at least 300 ns for the SDA signal in order to bridge the undefined region of the falling edge of SCL.
4. The maximum data hold time has only to be met if the interface does not stretch the low period of SCL signal.
5. The minimum width of the spikes filtered by the analog filter is above tSP (max)

![Image](DS_stm32f411ce_artifacts/image_000139_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

![Image](DS_stm32f411ce_artifacts/image_000140_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

Figure 33. I 2 C bus AC waveforms and measurement circuit

![Image](DS_stm32f411ce_artifacts/image_000141_bf40d41941e149846a03cbc25a919396f7d42a9dfa3d551daafeb7942cb7fd1f.png)

1. RS = series protection resistor.
2. RP = external pull-up resistor.
3. VDD\_I2C is the I2C bus power supply.
1. RP = External pull-up resistance, fSCL = I 2 C speed
2. For speeds around 200 kHz, the tolerance on the achieved speed is of ±5%. For other speed ranges, the tolerance on the achieved speed is ±2%. These variations depend on the accuracy of the external components used to design the application.

Table 59. SCL frequency (fPCLK1= 50 MHz, VDD = VDD\_I2C = 3.3 V) (1)(2)

|   fSCL (kHz) | I2C_CCR value - RP = 4.7 kΩ   |
|--------------|-------------------------------|
|          400 | 0x8019                        |
|          300 | 0x8021                        |
|          200 | 0x8032                        |
|          100 | 0x0096                        |
|           50 | 0x012C                        |
|           20 | 0x02EE                        |

124

## SPI interface characteristics

Unless otherwise specified, the parameters given in Table 60 for the SPI interface are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 14, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.16: I/O port characteristics for more details on the input/output alternate function characteristics (NSS, SCK, MOSI, MISO for SPI).

Table 60. SPI dynamic characteristics (1)

| Symbol            | Parameter                         | Conditions                                                      | Min       | Typ   | Max        | Unit   |
|-------------------|-----------------------------------|-----------------------------------------------------------------|-----------|-------|------------|--------|
| fSCK 1/tc(SCK)    | SPI clock frequency               | Master full duplex/receiver mode, 2.7 V < VDD < 3.6 V SPI1/4/5  | -         | -     | 42         | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency               | Master full duplex/receiver mode, 3.0 V < VDD < 3.6 V SPI1/4/5  | -         | -     | 50         | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency               | Master transmitter mode 1.7 V < VDD < 3.6 V SPI1/4/5            | -         | -     | 50         | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency               | Master mode 1.7 V < VDD < 3.6 V SPI1/2/3/4/5                    | -         | -     | 25         | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency               | Slave transmitter/full duplex mode 2.7 V < VDD < 3.6 V SPI1/4/5 | -         | -     | 38 (2)     | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency               | Slave receiver mode, 1.8 V < VDD < 3.6 V SPI1/4/5               | -         | -     | 50         | MHz    |
| fSCK 1/tc(SCK)    | SPI clock frequency               | Slave mode, 1.8 V < VDD < 3.6 V SPI1/2/3/4/5                    | -         | -     | 25         | MHz    |
| Duty(SCK)         | Duty cycle of SPI clock frequency | Slave mode                                                      | 30        | 50    | 70         | %      |
| tw(SCKH) tw(SCKL) | SCK high and low time             | Master mode, SPI presc = 2                                      | TPCLK-1.5 | TPCLK | TPCLK +1.5 | ns     |
| tsu(NSS)          | NSS setup time                    | Slave mode, SPI presc = 2                                       | 3TPCLK    | -     | -          | ns     |
| th(NSS)           | NSS hold time                     | Slave mode, SPI presc = 2                                       | 2TPCLK    | -     | -          | ns     |
| tsu(MI)           | Data input setup time             | Master mode                                                     | 4         | -     | -          | ns     |
| tsu(SI)           | Data input setup time             | Slave mode                                                      | 2.5       | -     | -          | ns     |
| th(MI)            | Data input hold time              | Master mode                                                     | 7.5       | -     | -          | ns     |
| th(SI)            | Data input hold time              | Slave mode                                                      | 3.5       | -     | -          | ns     |

![Image](DS_stm32f411ce_artifacts/image_000142_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

Table 60. SPI dynamic characteristics (1) (continued)

| Symbol   | Parameter                | Conditions                                          | Min   | Typ   | Max   | Unit   |
|----------|--------------------------|-----------------------------------------------------|-------|-------|-------|--------|
| ta(SO)   | Data output access time  | Slave mode                                          | 7     | -     | 21    | ns     |
| tdis(SO) | Data output disable time | Slave mode                                          | 5     | -     | 12    | ns     |
| tv(SO)   | Data output valid time   | Slave mode (after enable edge), 2.7 V < VDD < 3.6 V | -     | 11    | 13    | ns     |
| tv(SO)   | Data output valid time   | Slave mode (after enable edge), 1.7 V < VDD < 3.6 V | -     | 11    | 18.5  | ns     |
| th(SO)   | Data output hold time    | Slave mode (after enable edge), 1.7 V < VDD < 3.6 V | 8     | -     | -     | ns     |
| tv(MO)   | Data output valid time   | Master mode (after enable edge)                     | -     | 4     | 6     | ns     |
| th(MO)   | Data output hold time    | Master mode (after enable edge)                     | 0     | -     | -     | ns     |

1. Evaluated by characterization - Not tested in production.

2. Maximum frequency in Slave transmitter mode is determined by the sum of tv(SO) and tsu(MI) which has to fit into SCK low or high phase preceding the SCK sampling edge. This value can be achieved when the SPI communicates with a master having tsu(MI) = 0 while Duty(SCK) = 50%

Figure 34. SPI timing diagram - slave mode and CPHA = 0

![Image](DS_stm32f411ce_artifacts/image_000143_9ac96e4aa6410a0f7ee23014e32688fd056db43083d8c15df67efaf5edcb4ea6.png)

![Image](DS_stm32f411ce_artifacts/image_000144_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

124

Figure 35. SPI timing diagram - slave mode and CPHA = 1 (1)

![Image](DS_stm32f411ce_artifacts/image_000145_0504cfd60798ea834f572b65183a929d215fc2b9e3be403878db034c5a2426f5.png)

Figure 36. SPI timing diagram - master mode (1)

![Image](DS_stm32f411ce_artifacts/image_000146_342d44d74004e524705fb58e667b127b09c878c6c9668880b55dedd44201f767.png)

![Image](DS_stm32f411ce_artifacts/image_000147_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## I 2 S interface characteristics

Unless otherwise specified, the parameters given in Table 61 for the I 2 S interface are derived from tests performed under the ambient temperature, fPCLKx frequency and VDD supply voltage conditions summarized in Table 14, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.16: I/O port characteristics for more details on the input/output alternate function characteristics (CK, SD, WS).

Table 61. I 2 S dynamic characteristics (1)

| Symbol     | Parameter                      | Conditions                             | Min    | Max        | Unit   |
|------------|--------------------------------|----------------------------------------|--------|------------|--------|
| fMCK       | I2S Main clock output          | -                                      | 256x8K | 256xFs (2) | MHz    |
| fCK        | I2S clock frequency            | Master data: 32 bits                   | -      | 64xFs      | MHz    |
| fCK        | I2S clock frequency            | Slave data: 32 bits                    | -      | 64xFs      | MHz    |
| DCK        | I2S clock frequency duty cycle | Slave receiver                         | 30     | 70         | %      |
| tv(WS)     | WS valid time                  | Master mode                            | 0      | 7          | ns     |
| th(WS)     | WS hold time                   | Master mode                            | 1.5    | -          | ns     |
| tsu(WS)    | WS setup time                  | Slave mode                             | 1.5    | -          | ns     |
| th(WS)     | WS hold time                   | Slave mode                             | 3      | -          | ns     |
| tsu(SD_MR) | Data input setup time          | Master receiver                        | 1      | -          | ns     |
| tsu(SD_SR) | Data input setup time          | Slave receiver                         | 2.5    | -          | ns     |
| th(SD_MR)  | Data input hold time           | Master receiver                        | 7      | -          | ns     |
| th(SD_SR)  | Data input hold time           | Slave receiver                         | 2.5    | -          | ns     |
| tv(SD_ST)  | Data output valid time         | Slave transmitter (after enable edge)  | -      | 20         | ns     |
| tv(SD_MT)  | Data output valid time         | Master transmitter (after enable edge) | -      | 6          | ns     |
| th(SD_ST)  | Data output hold time          | Slave transmitter (after enable edge)  | 8      | -          | ns     |
| th(SD_MT)  | Data output hold time          | Master transmitter (after enable edge) | 2      | -          |        |

1. Evaluated by characterization - Not tested in production.

2. The maximum value of 256xFs is 50 MHz (APB1 maximum frequency).

## Note:

![Image](DS_stm32f411ce_artifacts/image_000148_bcd7a4d890d399890c51ebbb96271e2b96c3b7126104d146c2b1673b5faf272b.png)

Refer to the I2S section of RM0383 reference manual for more details on the sampling frequency (FS).

fMCK, fCK, and DCK values reflect only the digital peripheral behavior. The values of these parameters might be slightly impacted by the source clock precision. DCK depends mainly on the value of ODD bit. The digital contribution leads to a minimum value of (I2SDIV/(2*I2SDIV+ODD) and a maximum value of (I2SDIV+ODD)/(2*I2SDIV+ODD). FS maximum value is supported for each mode/condition.

124

## Figure 37. I 2 S slave timing diagram (Philips protocol) (1)

![Image](DS_stm32f411ce_artifacts/image_000149_369c030f5bcbaaecbdc9dd049591d0b75c975a1f236446eed4284fcc2568f6d5.png)

1. LSB transmit/receive of the previously transmitted byte. No LSB transmit/receive is sent before the first byte.
1. LSB transmit/receive of the previously transmitted byte. No LSB transmit/receive is sent before the first byte.

Figure 38. I 2 S master timing diagram (Philips protocol) (1)

![Image](DS_stm32f411ce_artifacts/image_000150_d41555d02a3aa2a0ae0724dbca127f197120a56077c564f59a7c809758bc200f.png)

![Image](DS_stm32f411ce_artifacts/image_000151_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## USB OTG full speed (FS) characteristics

This interface is present in USB OTG FS controller.

Table 62. USB OTG FS startup time

| Symbol       | Parameter                           |   Max | Unit   |
|--------------|-------------------------------------|-------|--------|
| tSTARTUP (1) | USB OTG FS transceiver startup time |     1 | µs     |

1. Guaranteed by design - Not tested in production.

Table 63. USB OTG FS DC electrical characteristics

| Symbol        | Symbol         | Parameter                       | Conditions                | Min. (1)   | Typ.   | Max. (1)   | Unit   |
|---------------|----------------|---------------------------------|---------------------------|------------|--------|------------|--------|
|               | VDD            | USB OTG FS operating voltage    |                           | 3.0 (2)    | -      | 3.6        | V      |
|               | Input VDI (3)  | Differential input sensitivity  | I(USB_FS_DP/DM)           | 0.2        | -      | -          | V      |
|               | levels VCM (3) | Differential common mode range  | Includes VDI range        | 0.8        | -      | 2.5        | V      |
|               | VSE (3)        | Single ended receiver threshold |                           | 1.3        | -      | 2.0        | V      |
| Output levels | VOL            | Static output level low         | RL of 1.5 kΩ to 3.6 V (4) | -          | -      | 0.3        | V      |
| Output levels | VOH            | Static output level high        | RL of 15 kΩ to VSS (4)    | 2.8        | -      | 3.6        | V      |
|               | RPD            | PA11, PA12 (USB_FS_DM/DP)       | VIN = VDD                 | 17         | 21     | 24         | kΩ     |
|               |                | PA9 (OTG_FS_VBUS)               | VIN = VDD                 | 0.65       | 1.1    | 2.0        | kΩ     |
|               | RPU            | PA11, PA12 (USB_FS_DM/DP)       | VIN = VSS                 | 1.5        | 1.8    | 2.1        | kΩ     |
|               |                | PA9 (OTG_FS_VBUS)               | VIN = VSS                 | 0.25       | 0.37   | 0.55       | kΩ     |

1. All the voltages are measured from the local ground potential.

2. The USB OTG FS functionality is ensured down to 2.7 V but not the full USB full speed electrical characteristics which are degraded in the 2.7-to-3.0 V VDD voltage range.
3. Guaranteed by design - Not tested in production.
4. RL is the load connected on the USB OTG FS drivers.

Note: When VBUS sensing feature is enabled, PA9 should be left at their default state (floating input), not as alternate function. A typical 200 µA current consumption of the embedded sensing block (current to voltage conversion to determine the different sessions) can be observed on PA9 when the feature is enabled.

![Image](DS_stm32f411ce_artifacts/image_000152_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

124

Figure 39. USB OTG FS timings: definition of data signal rise and fall time

![Image](DS_stm32f411ce_artifacts/image_000153_6544a59b8854de2f80bb88cbb248e248ab41ed2e689b25648d0ed8072b7aa0a4.png)

Table 64. USB OTG FS electrical characteristics (1)

| Driver characteristics - Symbol   | Driver characteristics - Parameter   | Driver characteristics - Conditions   |   Driver characteristics - Min |   Driver characteristics - Max | Driver characteristics - Unit   |
|-----------------------------------|--------------------------------------|---------------------------------------|--------------------------------|--------------------------------|---------------------------------|
| tr                                | Rise time (2)                        | CL = 50 pF                            |                              4 |                             20 | ns                              |
| tf                                | Fall time (2)                        | CL = 50 pF                            |                              4 |                             20 | ns                              |
| trfm                              | Rise/ fall time matching             | tr/tf                                 |                             90 |                            110 | %                               |
| VCRS                              | Output signal crossover voltage      |                                       |                            1.3 |                            2.0 | V                               |

1. Guaranteed by design - Not tested in production.

2. Measured from 10% to 90% of the data signal. For more detailed informations, please refer to USB Specification - Chapter 7 (version 2.0).

## 6.3.20 12-bit ADC characteristics

Unless otherwise specified, the parameters given in Table 65 are derived from tests performed under the ambient temperature, fPCLK2 frequency and VDDA supply voltage conditions summarized in Table 14.

Table 65. ADC characteristics

| Symbol      | Parameter                          | Conditions                       | Min                              | Typ   | Max   | Unit   |
|-------------|------------------------------------|----------------------------------|----------------------------------|-------|-------|--------|
| VDDA        | Power supply                       | VDDA - VREF+ < 1.2 V             | 1.7 (1)                          | -     | 3.6   | V      |
| VREF+       | Positive reference voltage         | VDDA - VREF+ < 1.2 V             | 1.7 (1)                          | -     | VDDA  | V      |
| fADC        | ADC clock frequency                | VDDA = 1.7 (1) to 2.4 V          | 0.6                              | 15    | 18    | MHz    |
| fADC        | ADC clock frequency                | VDDA = 2.4 to 3.6 V              | 0.6                              | 30    | 36    | MHz    |
| fTRIG (2)   | External trigger frequency         | fADC = 30 MHz, 12-bit resolution | -                                | -     | 1764  | kHz    |
| fTRIG (2)   | External trigger frequency         |                                  | -                                | -     | 17    | 1/fADC |
| VAIN        | Conversion voltage range (3)       |                                  | 0 (VSSA or VREF- tied to ground) | -     | VREF+ | V      |
| RAIN (2)    | External input impedance           | See Equation 1 for details       | -                                | -     | 50    | kΩ     |
| RADC (2)(4) | Sampling switch resistance         |                                  | -                                | -     | 6     | kΩ     |
| CADC (2)    | Internal sample and hold capacitor |                                  | -                                | 4     | 7     | pF     |

![Image](DS_stm32f411ce_artifacts/image_000154_bdc38ffc92762e595b797c457729e0036c79a3bf7d1acf369f74e8e668fa61ab.png)

## Table 65. ADC characteristics (continued)

| Symbol     | Parameter                                            | Conditions                                                                | Min                                                                       | Typ                                                                       | Max                                                                       | Unit   |
|------------|------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|--------|
| tlat (2)   | Injection trigger conversion latency                 | fADC = 30 MHz                                                             | -                                                                         | -                                                                         | 0.100                                                                     | µs     |
| tlat (2)   | Injection trigger conversion latency                 |                                                                           | -                                                                         | -                                                                         | 3 (5)                                                                     | 1/fADC |
| tlatr (2)  | Regular trigger conversion latency                   | fADC = 30 MHz                                                             | -                                                                         | -                                                                         | 0.067                                                                     | µs     |
| tlatr (2)  | Regular trigger conversion latency                   |                                                                           | -                                                                         | -                                                                         | 2 (5)                                                                     | 1/fADC |
| tS (2)     | Sampling time                                        | fADC = 30 MHz                                                             | 0.100                                                                     | -                                                                         | 16                                                                        | µs     |
| tS (2)     | Sampling time                                        |                                                                           | 3                                                                         | -                                                                         | 480                                                                       | 1/fADC |
| tSTAB (2)  | Power-up time                                        |                                                                           | -                                                                         | 2                                                                         | 3                                                                         | µs     |
| tCONV (2)  | Total conversion time (including sampling time)      | fADC = 30 MHz 12-bit resolution                                           | 0.50                                                                      | -                                                                         | 16.40                                                                     | µs     |
| tCONV (2)  | Total conversion time (including sampling time)      | fADC = 30 MHz 10-bit resolution                                           | 0.43                                                                      | -                                                                         | 16.34                                                                     | µs     |
| tCONV (2)  | Total conversion time (including sampling time)      | fADC = 30 MHz 8-bit resolution                                            | 0.37                                                                      | -                                                                         | 16.27                                                                     | µs     |
| tCONV (2)  | Total conversion time (including sampling time)      | fADC = 30 MHz 6-bit resolution                                            | 0.30                                                                      | -                                                                         | 16.20                                                                     | µs     |
| tCONV (2)  | Total conversion time (including sampling time)      | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 9 to 492 (tS for sampling +n-bit resolution for successive approximation) | 1/fADC |
| fS (2)     | Sampling rate (fADC = 30 MHz, and tS = 3 ADC cycles) | 12-bit resolution Single ADC                                              | -                                                                         | -                                                                         | 2                                                                         | Msps   |
| fS (2)     | Sampling rate (fADC = 30 MHz, and tS = 3 ADC cycles) | 12-bit resolution Interleave Dual ADC mode                                | -                                                                         | -                                                                         | 3.75                                                                      | Msps   |
| fS (2)     | Sampling rate (fADC = 30 MHz, and tS = 3 ADC cycles) | 12-bit resolution Interleave Triple ADC mode                              | -                                                                         | -                                                                         | 6                                                                         | Msps   |
| IVREF+ (2) | ADC VREF DC current consumption in conversion mode   |                                                                           | -                                                                         | 300                                                                       | 500                                                                       | µA     |
| IVDDA (2)  | ADC VDDA DC current consumption in conversion mode   |                                                                           | -                                                                         | 1.6                                                                       | 1.8                                                                       | mA     |

1. VDDA minimum value of 1.7 V is possible with the use of an external power supply supervisor (refer to Section 3.15.2: Internal reset OFF).

2. Evaluated by characterization - Not tested in production.
3. VREF+ is internally connected to VDDA and VREF- is internally connected to VSSA.
4. RADC maximum value is given for VDD=1.7 V, and minimum value for VDD=3.3 V.
5. For external triggers, a delay of 1/fPCLK2 must be added to the latency specified in Table 65.

![Image](DS_stm32f411ce_artifacts/image_000155_39ed2c9c1247b724e4f86f5c44b95037ac6691ee20777218fae1699fd249a752.png)

124

## Equation 1: RAIN max formula

<!-- formula-not-decoded -->

The formula above (Equation 1) is used to determine the maximum external impedance allowed for an error below 1/4 of LSB. N = 12 (from 12-bit resolution) and k is the number of sampling periods defined in the ADC\_SMPR1 register.

Table 66. ADC accuracy at fADC = 18 MHz (1)

| Symbol   | Parameter                    | Test conditions                                                          | Typ   | Max (2)   | Unit   |
|----------|------------------------------|--------------------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | fADC =18 MHz VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±4        | LSB    |
| EO       | Offset error                 | fADC =18 MHz VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EG       | Gain error                   | fADC =18 MHz VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±1    | ±3        | LSB    |
| ED       | Differential linearity error | fADC =18 MHz VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±1    | ±2        | LSB    |
| EL       | Integral linearity error     | fADC =18 MHz VDDA = 1.7 to 3.6 V VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |

1. Better performance could be achieved in restricted VDD, frequency and temperature ranges.
2. Evaluated by characterization - Not tested in production.
2. Evaluated by characterization - Not tested in production.
1. Better performance could be achieved in restricted VDD, frequency and temperature ranges.
2. Evaluated by characterization - Not tested in production.

Table 67. ADC accuracy at fADC = 30 MHz (1)

| Symbol   | Parameter                    | Test conditions                                                                            | Typ   | Max (2)   | Unit   |
|----------|------------------------------|--------------------------------------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±2    | ±5        | LSB    |
| EO       | Offset error                 | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±2.5      | LSB    |
| EG       | Gain error                   | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±4        | LSB    |
| ED       | Differential linearity error | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1    | ±2        | LSB    |
| EL       | Integral linearity error     | fADC = 30 MHz, RAIN < 10 kΩ, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V, VDDA - VREF < 1.2 V | ±1.5  | ±3        | LSB    |

1. Better performance could be achieved in restricted VDD, frequency and temperature ranges.

Table 68. ADC accuracy at fADC = 36 MHz (1)

| Symbol   | Parameter                    | Test conditions                                                            | Typ   | Max (2)   | Unit   |
|----------|------------------------------|----------------------------------------------------------------------------|-------|-----------|--------|
| ET       | Total unadjusted error       | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±4    | ±7        | LSB    |
| EO       | Offset error                 | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EG       | Gain error                   | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±6        | LSB    |
| ED       | Differential linearity error | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±2    | ±3        | LSB    |
| EL       | Integral linearity error     | fADC =36 MHz, VDDA = 2.4 to 3.6 V, VREF = 1.7 to 3.6 V VDDA - VREF < 1.2 V | ±3    | ±6        | LSB    |

![Image](DS_stm32f411ce_artifacts/image_000156_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

Table 69. ADC dynamic accuracy at fADC = 18 MHz - limited test conditions (1)

| Symbol   | Parameter                            | Test conditions                                                               | Min   |   Typ | Max   | Unit   |
|----------|--------------------------------------|-------------------------------------------------------------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | 10.3  |  10.4 | -     | bits   |
| SINAD    | Signal-to-noise and distortion ratio | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | 64    |  64.2 | -     | dB     |
| SNR      | Signal-to-noise ratio                | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | 64    |    65 | -     | dB     |
| THD      | Total harmonic distortion            | fADC =18 MHz VDDA = VREF+= 1.7 V Input Frequency = 20 KHz Temperature = 25 °C | -     |   -72 | -67   | dB     |

1. Evaluated by characterization - Not tested in production.

Table 70. ADC dynamic accuracy at fADC = 36 MHz - limited test conditions (1)

| Symbol   | Parameter                            | Test conditions                                                                 | Min   |   Typ | Max   | Unit   |
|----------|--------------------------------------|---------------------------------------------------------------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | fADC = 36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | 10.6  |  10.8 | -     | bits   |
| SINAD    | Signal-to noise and distortion ratio | fADC = 36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | 66    |    67 | -     | dB     |
| SNR      | Signal-to noise ratio                | fADC = 36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | 64    |    68 | -     | dB     |
| THD      | Total harmonic distortion            | fADC = 36 MHz VDDA = VREF+ = 3.3 V Input Frequency = 20 KHz Temperature = 25 °C | -     |   -72 | -70   | dB     |

1. Evaluated by characterization - Not tested in production.

## Note:

![Image](DS_stm32f411ce_artifacts/image_000157_bfa3c7f443155aca9d93a6b5bcdb80d7ab821b7af146cf815ac10842704408c3.png)

ADC accuracy vs. negative injection current: injecting a negative current on any analog input pins should be avoided as this significantly reduces the accuracy of the conversion being performed on another analog input. It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative currents.

Any positive injection current within the limits specified for IINJ(PIN) and ΣIINJ(PIN) in Section 6.3.16 does not affect the ADC accuracy.

124

Figure 40. ADC accuracy characteristics

![Image](DS_stm32f411ce_artifacts/image_000158_002d5759ecbb565fe9c8e5c5b59b68ee23cd7d75b14ca4df5b57c987555f6974.png)

1. See also Table 67.
2. Example of an actual transfer curve.
3. Ideal transfer curve.
4. End point correlation line.
5. ET = Total Unadjusted Error: maximum deviation between the actual and the ideal transfer curves.
6. EO = Offset Error: deviation between the first actual transition and the first ideal one.
7. EG = Gain Error: deviation between the last ideal transition and the last actual one.
8. ED = Differential Linearity Error: maximum deviation between actual steps and the ideal one.
9. EL = Integral Linearity Error: maximum deviation between any actual transition and the end point correlation line.
1. Refer to Table 65 for the values of RAIN, RADC and CADC.
2. Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (roughly 5 pF). A high Cparasitic value downgrades conversion accuracy. To remedy this, fADC should be reduced.

Figure 41. Typical connection diagram using the ADC

![Image](DS_stm32f411ce_artifacts/image_000159_d46c1151cb80e5347123c88111efa05db4947e625ea0f88b6724da13479e3c27.png)

![Image](DS_stm32f411ce_artifacts/image_000160_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

![Image](DS_stm32f411ce_artifacts/image_000161_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

## General PCB design guidelines

Power supply decoupling should be performed as shown in Figure 42 or Figure 43, depending on whether VREF+ is connected to VDDA or not. The 10 nF capacitors should be ceramic (good quality). They should be placed them as close as possible to the chip.

Figure 42. Power supply and reference decoupling (VREF+ not connected to VDDA)

![Image](DS_stm32f411ce_artifacts/image_000162_a441ea90566a9b4df27d5da34f718fcd7225c5737f7ea4a17a720ff0615ace12.png)

1. VREF+ and VREF- inputs are both available on UFBGA100. VREF+ is also available on LQFP100. When VREF+ and VREF- are not available, they are internally connected to VDDA and VSSA.

124

Figure 43. Power supply and reference decoupling (VREF+ connected to VDDA)

![Image](DS_stm32f411ce_artifacts/image_000163_c19506c160131ae870f9f444d6351c6041014cdcb57e096d515550d414bcde26.png)

1. VREF+ and VREF- inputs are both available on UFBGA100. VREF+ is also available on LQFP100. When VREF+ and VREF- are not available, they are internally connected to VDDA and VSSA.

## 6.3.21 Temperature sensor characteristics

Table 71. Temperature sensor characteristics

| Symbol        | Parameter                                                      | Min   | Typ   | Max   | Unit   |
|---------------|----------------------------------------------------------------|-------|-------|-------|--------|
| TL (1)        | VSENSE linearity with temperature                              | -     | ±1    | ±2    | °C     |
| Avg_Slope (1) | Average slope                                                  | -     | 2.5   | -     | mV/°C  |
| V25 (1)       | Voltage at 25 °C                                               | -     | 0.76  | -     | V      |
| tSTART (2)    | Startup time                                                   | -     | 6     | 10    | µs     |
| TS_temp (2)   | ADC sampling time when reading the temperature (1 °C accuracy) | 10    | -     | -     | µs     |

1. Evaluated by characterization - Not tested in production.

2. Guaranteed by design - Not tested in production.

Table 72. Temperature sensor calibration values

| Symbol   | Parameter                                                      | Memory address            |
|----------|----------------------------------------------------------------|---------------------------|
| TS_CAL1  | TS ADC raw data acquired at temperature of 30 °C, VDDA= 3.3 V  | 0x1FFF 7A2C - 0x1FFF 7A2D |
| TS_CAL2  | TS ADC raw data acquired at temperature of 110 °C, VDDA= 3.3 V | 0x1FFF 7A2E - 0x1FFF 7A2F |

![Image](DS_stm32f411ce_artifacts/image_000164_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

## 6.3.22 VBAT monitoring characteristics

Table 73. VBAT monitoring characteristics

| Symbol         | Parameter                                             | Min   | Typ   | Max   | Unit   |
|----------------|-------------------------------------------------------|-------|-------|-------|--------|
| R              | Resistor bridge for VBAT                              | -     | 50    | -     | KΩ     |
| Q              | Ratio on VBAT measurement                             | -     | 4     | -     |        |
| Er (1)         | Error on Q                                            | -1    | -     | +1    | %      |
| TS_vbat (2)(2) | ADC sampling time when reading the VBAT 1 mV accuracy | 5     | -     | -     | µs     |

1. Guaranteed by design - Not tested in production.

2. Shortest sampling time can be determined in the application by multiple iterations.

## 6.3.23 Embedded reference voltage

The parameters given in Table 74 are derived from tests performed under ambient temperature and VDD supply voltage conditions summarized in Table 14.

Table 74. Embedded internal reference voltage

| Symbol         | Parameter                                                     | Conditions              | Min   | Typ   | Max   | Unit   |
|----------------|---------------------------------------------------------------|-------------------------|-------|-------|-------|--------|
| VREFINT        | Internal reference voltage                                    | - 40 °C < TA < + 125 °C | 1.18  | 1.21  | 1.24  | V      |
| TS_vrefint (1) | ADC sampling time when reading the internal reference voltage | -                       | 10    | -     | -     | µs     |
| VRERINT_s (2)  | Internal reference voltage spread over the temperature range  | VDD = 3V ± 10mV         | -     | 3     | 5     | mV     |
| TCoeff (2)     | Temperature coefficient                                       | -                       | -     | 30    | 50    | ppm/°C |
| tSTART (2)     | Startup time                                                  | -                       | -     | 6     | 10    | µs     |

1. Shortest sampling time can be determined in the application by multiple iterations.

2. Guaranteed by design - Not tested in production.

Table 75. Internal reference voltage calibration values

| Symbol     | Parameter                                              | Memory address            |
|------------|--------------------------------------------------------|---------------------------|
| VREFIN_CAL | Raw data acquired at temperature of 30 °C VDDA = 3.3 V | 0x1FFF 7A2A - 0x1FFF 7A2B |

![Image](DS_stm32f411ce_artifacts/image_000165_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

124

## 6.3.24 SD/SDIO MMC/eMMC card host interface (SDIO) characteristics

Unless otherwise specified, the parameters given in Table 76 for the SDIO/MMC/eMMC interface are derived from tests performed under the ambient temperature, fPCLK2 frequency and VDD supply voltage conditions summarized in Table 14, with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 30 pF (for eMMC C = 20 pF)
- Measurement points are done at CMOS levels: 0.5VDD

Refer to Section 6.3.16: I/O port characteristics for more details on the input/output characteristics.

Figure 44. SDIO high-speed mode

![Image](DS_stm32f411ce_artifacts/image_000166_4fa267730ac0e8331516bccbf6ae7e9fdf56dd9532dbfcd207d6363b50c9c5f7.png)

Figure 45. SD default mode

![Image](DS_stm32f411ce_artifacts/image_000167_44826409b2a81f628b50c4bdfdcfe581a34574d90235d4fab168c873d4b6f19c.png)

![Image](DS_stm32f411ce_artifacts/image_000168_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

Table 76. Dynamic characteristics: SD / MMC characteristics (1)(2)

| Symbol                                                  | Parameter                                               | Conditions                                              | Min                                                     | Typ                                                     | Max                                                     | Unit                                                    |
|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| fPP                                                     | Clock frequency in data transfer mode                   | -                                                       | 0                                                       | -                                                       | 50                                                      | MHz                                                     |
| -                                                       | SDIO_CK/fPCLK2 frequency ratio                          | -                                                       | -                                                       | -                                                       | 8/3                                                     | -                                                       |
| tW(CKL)                                                 | Clock low time                                          | fpp = 50 MHz                                            | 10.5                                                    | 11                                                      | -                                                       | ns                                                      |
| tW(CKH)                                                 | Clock high time                                         | fpp = 50 MHz                                            | 8.5                                                     | 9                                                       | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  |
| tISU                                                    | Input setup time HS                                     | fpp = 50 MHz                                            | 2.5                                                     | -                                                       | -                                                       | ns                                                      |
| tIH                                                     | Input hold time HS                                      | fpp = 50 MHz -40°C<TA< 125°C                            | 5                                                       | -                                                       | -                                                       | ns                                                      |
| tIH                                                     | Input hold time HS                                      | fpp = 50 MHz -40°C<TA<+85°C                             | 2.5                                                     | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode |
| tOV                                                     | Output valid time HS                                    | fpp = 50 MHz                                            | -                                                       | 3.5                                                     | 4                                                       | ns                                                      |
| tOH                                                     | Output hold time HS                                     | fpp = 50 MHz                                            | 2                                                       | -                                                       | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     |
| tISUD                                                   | Input setup time SD                                     | fpp = 25 MHz                                            | 3                                                       | -                                                       | -                                                       | ns                                                      |
| tIHD                                                    | Input hold time SD                                      | fpp = 25 MHz                                            | 4                                                       | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    |
| tOVD                                                    | Output valid default time SD                            | fpp =25 MHz                                             | -                                                       | 5                                                       | 5.5                                                     | ns                                                      |
| tOHD                                                    | Output hold default time SD                             | fpp =25 MHz                                             | 4.5                                                     | -                                                       | -                                                       | ns                                                      |

1. Evaluated by characterization - Not tested in production.

2. VDD = 2.7 to 3.6 V.

![Image](DS_stm32f411ce_artifacts/image_000169_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

124

## 6.3.25 RTC characteristics

Table 77. Dynamic characteristics: eMMC characteristics VDD = 1.7 V to 1.9 V (1)(2)

| Symbol                                         | Parameter                                      | Conditions                                     | Min                                            | Typ                                            | Max                                            | Unit                                           |
|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|
| fPP                                            | Clock frequency in data transfer mode          | -                                              | 0                                              | -                                              | 50                                             | MHz                                            |
| -                                              | SDIO_CK/fPCLK2 frequency ratio                 | -                                              | -                                              | -                                              | 8/3                                            | -                                              |
| tW(CKL)                                        | Clock low time                                 | fpp = 50 MHz                                   | 10                                             | 10.5                                           | -                                              | ns                                             |
| tW(CKH)                                        | Clock high time                                | fpp = 50 MHz                                   | 9                                              | 9.5                                            | -                                              | ns                                             |
| CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  |
| tISU                                           | Input setup time HS                            | fpp = 50 MHz                                   | 0                                              | -                                              | -                                              | ns                                             |
| tIH                                            | Input hold time HS                             | fpp = 50 MHz                                   | 6                                              | -                                              | -                                              |                                                |
| CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode |
| tOV                                            | Output valid time HS                           | fpp = 50 MHz                                   | -                                              | 3.5                                            | 5                                              | ns                                             |
| tOH                                            | Output hold time HS                            | fpp = 50 MHz                                   | 2                                              | -                                              | -                                              | ns                                             |

1. Evaluated by characterization - Not tested in production.

2. Cload = 20 pF

Table 78. RTC characteristics

| Symbol   | Parameter                     | Conditions                                       |   Min | Max   |
|----------|-------------------------------|--------------------------------------------------|-------|-------|
| -        | fPCLK1/RTCCLK frequency ratio | Any read/write operation from/to an RTC register |     4 | -     |

![Image](DS_stm32f411ce_artifacts/image_000170_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 7 Package information

In order to meet environmental requirements, ST offers these devices in different grades of ECOPACK packages, depending on their level of environmental compliance. ECOPACK specifications, grade definitions and product status are available at: www.st.com. ECOPACK is an ST trademark.

## 7.1 Device marking

Refer to technical note "Reference device marking schematics for STM32 microcontrollers and microprocessors" (TN1433) available on www.st.com, for the location of pin 1 / ball A1 as well as the location and orientation of the marking areas versus pin 1 / ball A1.

Parts marked as "ES", "E" or accompanied by an engineering sample notification letter, are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

![Image](DS_stm32f411ce_artifacts/image_000171_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

141

## 7.2 WLCSP49 package information (A0ZV)

This WLCSP is a 49-ball, 2.999 x 3.185 mm, 0.4 mm pitch wafer level chip scale

Figure 46. WLCSP49 - Outline

![Image](DS_stm32f411ce_artifacts/image_000172_5564068ef8f5c55e1d98950bb5a621282bd9a83152c9bd519e87792ba42dad76.png)

1. Drawing is not to scale.

![Image](DS_stm32f411ce_artifacts/image_000173_5e673f49e2b2f2534ca77ae9bbff65aa8d2deebc60f9f9d8c932be556e0e925f.png)

![Image](DS_stm32f411ce_artifacts/image_000174_3df15522d11d1efc93dbf4d8c25c9751a26c96d2faff266db55d9e0d7eac60f3.png)

Table 79. WLCSP49 - Mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | 0.525               | 0.555               | 0.585               | 0.0207             | 0.0219             | 0.0230             |
| A1       | -                   | 0.175               | -                   | -                  | 0.0069             | -                  |
| A2       | -                   | 0.380               | -                   | -                  | 0.0150             | -                  |
| A3 (2)   | -                   | 0.025               | -                   | -                  | 0.0010             | -                  |
| b (3)    | 0.220               | 0.250               | 0.280               | 0.0087             | 0.0098             | 0.0110             |
| D        | 2.964               | 2.999               | 3.034               | 0.1167             | 0.1181             | 0.1194             |
| E        | 3.150               | 3.185               | 3.220               | 0.1240             | 0.1254             | 0.1268             |
| e        | -                   | 0.400               | -                   | -                  | 0.0157             | -                  |
| e1       | -                   | 2.400               | -                   | -                  | 0.0945             | -                  |
| e2       | -                   | 2.400               | -                   | -                  | 0.0945             | -                  |
| F        | -                   | 0.2995              | -                   | -                  | 0.0118             | -                  |
| G        | -                   | 0.3925              | -                   | -                  | 0.0155             | -                  |
| aaa      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| bbb      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| ccc      | -                   | -                   | 0.100               | -                  | -                  | 0.0039             |
| ddd      | -                   | -                   | 0.050               | -                  | -                  | 0.0020             |
| eee      | -                   | -                   | 0.050               | -                  | -                  | 0.0020             |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
2. Back side coating
3. Dimension is measured at the maximum bump diameter parallel to primary datum Z.

Figure 47. WLCSP49 - Footprint example

![Image](DS_stm32f411ce_artifacts/image_000175_6c6f6192b9b7a3f28b9b8d644f9a3d7acf963bc8577bc3dc17ddd4f178118f8d.png)

141

Table 80. WLCSP49 - Example of PCB design rules (0.4 mm pitch)

| Dimension      | Recommended values                             |
|----------------|------------------------------------------------|
| Pitch          | 0.4                                            |
| Dpad           | 260 µm max. (circular) 220 µm recommended      |
| Dsm            | 300 µm min. (for 260 µm diameter pad)          |
| PCB pad design | Non-solder mask defined via underbump allowed. |

## Device marking for WLCSP49

The following figure gives an example of topside marking orientation versus ball A1 identifier location. The printed markings may differ depending on the supply chain.

Other optional marking or inset/upset marks, which depend on supply chain operations, are not indicated below.

Figure 48. WLCSP49 marking (package top view)

![Image](DS_stm32f411ce_artifacts/image_000176_ed2006c89a786e9d9cfcc19e42da7b74ea63f7b6750150cf3694720cc5d3a374.png)

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

![Image](DS_stm32f411ce_artifacts/image_000177_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 7.3 UFQFPN48 package information (A0B9)

This UFQFPN is a 48-lead, 7 x 7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package.

Figure 49. UFQFPN48 - Outline

![Image](DS_stm32f411ce_artifacts/image_000178_6afbd6d572200c0e27696adbe9dcfc704573b9aa6cfb33951c27bbad4e9429fe.png)

1. Drawing is not to scale.
2. All leads/pads should also be soldered to the PCB to improve the lead/pad solder joint life.
3. There is an exposed die pad on the underside of the UFQFPN48 package. It is recommended to connect and solder this back-side pad to PCB ground.

![Image](DS_stm32f411ce_artifacts/image_000179_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

141

Table 81. UFQFPN48 - Mechanical data

| Symbol   | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (1) - Min   | inches (1) - Typ   | inches (1) - Max   |
|----------|---------------------|---------------------|---------------------|--------------------|--------------------|--------------------|
| A        | 0.500               | 0.550               | 0.600               | 0.0197             | 0.0217             | 0.0236             |
| A1       | 0.000               | 0.020               | 0.050               | 0.0000             | 0.0008             | 0.0020             |
| A3       | -                   | 0.152               | -                   | -                  | 0.0060             | -                  |
| b        | 0.200               | 0.250               | 0.300               | 0.0079             | 0.0098             | 0.0118             |
| D (2)    | 6.900               | 7.000               | 7.100               | 0.2717             | 0.2756             | 0.2795             |
| D1       | 5.400               | 5.500               | 5.600               | 0.2126             | 0.2165             | 0.2205             |
| D2 (3)   | 5.500               | 5.600               | 5.700               | 0.2165             | 0.2205             | 0.2244             |
| E (2)    | 6.900               | 7.000               | 7.100               | 0.2717             | 0.2756             | 0.2795             |
| E1       | 5.400               | 5.500               | 5.600               | 0.2126             | 0.2165             | 0.2205             |
| E2 (3)   | 5.500               | 5.600               | 5.700               | 0.2165             | 0.2205             | 0.2244             |
| e        | -                   | 0.500               | -                   | -                  | 0.0197             | -                  |
| L        | 0.300               | 0.400               | 0.500               | 0.0118             | 0.0157             | 0.0197             |
| ddd      | -                   | -                   | 0.080               | -                  | -                  | 0.0031             |

1. Values in inches are converted from mm and rounded to four decimal digits.
2. Dimensions D and E do not include mold protrusion, not exceed 0.15 mm.
3. Dimensions D2 and E2 are not in accordance with JEDEC.
1. Dimensions are expressed in millimeters.

Figure 50. UFQFPN48 - Footprint example

![Image](DS_stm32f411ce_artifacts/image_000180_069c7d942df222a514ea6b9ad6535e0c783067cdf96892c3dacd2552b22d49b7.png)

![Image](DS_stm32f411ce_artifacts/image_000181_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

## 7.4 LQFP64 package information (5W)

This LQFP is 64-pin, 10 x 10 mm low-profile quad flat package.

Note: See list of notes in the notes section.

Figure 51. LQFP64 - Outline (15)

![Image](DS_stm32f411ce_artifacts/image_000182_4e52bc0a1bb8b479d8e2f7b302b0b2593352db0670167082fedca5aef52faebd.png)

![Image](DS_stm32f411ce_artifacts/image_000183_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

141

Table 82. LQFP64 - Mechanical data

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

![Image](DS_stm32f411ce_artifacts/image_000184_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

![Image](DS_stm32f411ce_artifacts/image_000185_237e52430cf6bfec858ad77d4e1f89d621f75beebca9fca099027136b5b8ab56.png)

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
1. Dimensions are expressed in millimeters.

Figure 52. LQFP64 - Footprint example

![Image](DS_stm32f411ce_artifacts/image_000186_29bd02328e30f4c65e61f2c0635e2f9f59c63dcaadd06f4cc649b1805eab70be.png)

141

## 7.5 LQFP100 package information (1L)

This LQFP is 100 lead, 14 x 14 mm low-profile quad flat package.

Note: See list of notes in the notes section.

Figure 53. LQFP100 - Outline (15)

![Image](DS_stm32f411ce_artifacts/image_000187_de80bc48e63c402c0b8b3031011a34aa8138a7f791ddd8bdc2a44606e1cca08f.png)

![Image](DS_stm32f411ce_artifacts/image_000188_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

![Image](DS_stm32f411ce_artifacts/image_000189_3519906dc165b5f2e13b767abe1be0d0739812137947f8b12e33ac00ac4cab9a.png)

Table 83. LQFP100 - Mechanical data

| Symbol     | millimeters - Min   | millimeters - Typ   | millimeters - Max   | inches (14) - Min   | inches (14) - Typ   | inches (14) - Max   |
|------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| A          | -                   | 1.50                | 1.60                | -                   | 0.0590              | 0.0630              |
| A1 (12)    | 0.05                | -                   | 0.15                | 0.0019              | -                   | 0.0059              |
| A2         | 1.35                | 1.40                | 1.45                | 0.0531              | 0.0551              | 0.0570              |
| b (9)(11)  | 0.17                | 0.22                | 0.27                | 0.0067              | 0.0087              | 0.0106              |
| b1 (11)    | 0.17                | 0.20                | 0.23                | 0.0067              | 0.0079              | 0.0090              |
| c (11)     | 0.09                | -                   | 0.20                | 0.0035              | -                   | 0.0079              |
| c1 (11)    | 0.09                | -                   | 0.16                | 0.0035              | -                   | 0.0063              |
| D (4)      | 16.00 BSC           | 16.00 BSC           | 16.00 BSC           | 0.6299 BSC          | 0.6299 BSC          | 0.6299 BSC          |
| D1 (2)(5)  | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC          | 0.5512 BSC          | 0.5512 BSC          |
| E (4)      | 16.00 BSC           | 16.00 BSC           | 16.00 BSC           | 0.6299 BSC          | 0.6299 BSC          | 0.6299 BSC          |
| E1 (2)(5)  | 14.00 BSC           | 14.00 BSC           | 14.00 BSC           | 0.5512 BSC          | 0.5512 BSC          | 0.5512 BSC          |
| e          | 0.50 BSC            | 0.50 BSC            | 0.50 BSC            | 0.0197 BSC          | 0.0197 BSC          | 0.0197 BSC          |
| L          | 0.45                | 0.60                | 0.75                | 0.177               | 0.0236              | 0.0295              |
| L1 (1)(11) |                     | 1.00                |                     | -                   | 0.0394              | -                   |
| N (13)     | 100                 | 100                 | 100                 | 100                 | 100                 | 100                 |
| θ          | 0°                  | 3.5°                | 7°                  | 0°                  | 3.5°                | 7°                  |
| θ1         | 0°                  | -                   | -                   | 0°                  | -                   | -                   |
| θ2         | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| θ3         | 10°                 | 12°                 | 14°                 | 10°                 | 12°                 | 14°                 |
| R1         | 0.08                | -                   | -                   | 0.0031              | -                   | -                   |
| R2         | 0.08                | -                   | 0.20                | 0.0031              | -                   | 0.0079              |
| S          | 0.20                | -                   | -                   | 0.0079              | -                   | -                   |
| aaa (1)    | 0.20                | 0.20                | 0.20                | 0.0079              | 0.0079              | 0.0079              |
| bbb (1)    | 0.20                | 0.20                | 0.20                | 0.0079              | 0.0079              | 0.0079              |
| ccc (1)    | 0.08                | 0.08                | 0.08                | 0.0031              | 0.0031              | 0.0031              |
| ddd (1)    | 0.08                | 0.08                | 0.08                | 0.0031              | 0.0031              | 0.0031              |

141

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
1. Dimensions are expressed in millimeters.

Figure 54. LQFP100 - Footprint example

![Image](DS_stm32f411ce_artifacts/image_000190_99996dc3b6f5971d4c698be68d4764c6ef0889181f2c1b66a28334f4c08ee07f.png)

![Image](DS_stm32f411ce_artifacts/image_000191_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

## 7.6 UFBGA100 package information (A0C2)

This UFBGA is a 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package. Note: See list of notes in the notes section.

Figure 55. UFBGA100 - Outline (13)

![Image](DS_stm32f411ce_artifacts/image_000192_a9db31e1279279fcfe386bd1ed04a163cf8ada464b7e15f60bcfe5d476fcb01e.png)

![Image](DS_stm32f411ce_artifacts/image_000193_d84afb311e3b60d7f2fd1956f31aa6bcd6038e6540289dad21b0a8ccaba90e82.png)

141

Table 84. UFBGA100 - Mechanical data

| Symbol   | millimeters (1) - Min.   | millimeters (1) - Typ.   | millimeters (1) - Max.   | inches (12) - Min.   | inches (12) - Typ.   | inches (12) - Max.   |
|----------|--------------------------|--------------------------|--------------------------|----------------------|----------------------|----------------------|
| A (2)(3) | -                        | -                        | 0.60                     | -                    | -                    | 0.0236               |
| A1 (4)   | 0.05                     | -                        | -                        | 0.0020               | -                    | -                    |
| A2       | -                        | 0.43                     | -                        | -                    | 0.0169               | -                    |
| b (5)    | 0.23                     | 0.28                     | 0.33                     | 0.0090               | 0.0110               | 0.0130               |
| D (6)    | 7.00 BSC                 | 7.00 BSC                 | 7.00 BSC                 | 0.2756 BSC           | 0.2756 BSC           | 0.2756 BSC           |
| D1       | 5.50 BSC                 | 5.50 BSC                 | 5.50 BSC                 | 0.2165 BSC           | 0.2165 BSC           | 0.2165 BSC           |
| E        | 7.00 BSC                 | 7.00 BSC                 | 7.00 BSC                 | 0.2756 BSC           | 0.2756 BSC           | 0.2756 BSC           |
| E1       | 5.50 BSC                 | 5.50 BSC                 | 5.50 BSC                 | 0.2165 BSC           | 0.2165 BSC           | 0.2165 BSC           |
| e (9)    | 0.50 BSC                 | 0.50 BSC                 | 0.50 BSC                 | 0.0197 BSC           | 0.0197 BSC           | 0.0197 BSC           |
| N (11)   | 100                      | 100                      | 100                      | 100                  | 100                  | 100                  |
| SD (12)  | 0.25 BSC                 | 0.25 BSC                 | 0.25 BSC                 | 0.0098 BSC           | 0.0098 BSC           | 0.0098 BSC           |
| SE (12)  | 0.25 BSC                 | 0.25 BSC                 | 0.25 BSC                 | 0.0098 BSC           | 0.0098 BSC           | 0.0098 BSC           |
| aaa      | 0.15                     | 0.15                     | 0.15                     | 0.0059               | 0.0059               | 0.0059               |
| ccc      | 0.20                     | 0.20                     | 0.20                     | 0.0079               | 0.0079               | 0.0079               |
| ddd      | 0.08                     | 0.08                     | 0.08                     | 0.0031               | 0.0031               | 0.0031               |
| eee      | 0.15                     | 0.15                     | 0.15                     | 0.0059               | 0.0059               | 0.0059               |
| fff      | 0.05                     | 0.05                     | 0.05                     | 0.0020               | 0.0020               | 0.0020               |

## Notes:

1. Dimensioning and tolerancing schemes conform to ASME Y14.5M-2009 apart European projection.
2. UFBGA stands for ulta profile fine pitch ball grid array: 0.50 mm &lt; A ≤ 0.65 mm / fine pitch e &lt; 1.00 mm.
3. The profile height, A, is the distance from the seating plane to the highest point on the package. It is measured perpendicular to the seating plane.
4. A1 is defined as the distance from the seating plane to the lowest point on the package body.
5. Dimension b is measured at the maximum diameter of the terminal (ball) in a plane parallel to primary datum C.
6. BSC stands for BASIC dimensions. It corresponds to the nominal value and has no tolerance. For tolerances refer to form and position table. On the drawing these dimensions are framed.
7. Primary datum C is defined by the plane established by the contact points of three or more solder balls that support the device when it is placed on top of a planar surface.
8. The terminal (ball) A1 corner must be identified on the top surface of the package by using a corner chamfer, ink or metalized markings, or other feature of package body or

![Image](DS_stm32f411ce_artifacts/image_000194_59bb66341dcd01c06b8b52c27864b08fa7a1fc0b63467f5722dd67936399ca2f.png)

![Image](DS_stm32f411ce_artifacts/image_000195_291922ce717e8effeb9e0d92be9f4440c3ef729b497e3de71696aacaff1dbc87.png)

integral heat slug. A distinguish feature is allowable on the bottom surface of the package to identify the terminal A1 corner. Exact shape of each corner is optional.

9. e represents the solder ball grid pitch.
10. N represents the total number of balls on the BGA.
11. Basic dimensions SD and SE are defined with respect to datums A and B. It defines the position of the centre ball(s) in the outer row or column of a fully populated matrix.
12. Values in inches are converted from mm and rounded to 4 decimal digits.
13. Drawing is not to scale.

Figure 56. UFBGA100 - Footprint example

![Image](DS_stm32f411ce_artifacts/image_000196_c233e830cf50fa8de92f365e89641e69c2aab2b387b391b835a805dddbe79ba3.png)

Table 85. UFBGA100 - Example of PCB design rules (0.5 mm pitch BGA)

| Dimension         | Values                                                            |
|-------------------|-------------------------------------------------------------------|
| Pitch             | 0.50 mm                                                           |
| Dpad              | 0.280 mm                                                          |
| Dsm               | 0.370 mm typ. (depends on the solder mask registration tolerance) |
| Stencil opening   | 0.280 mm                                                          |
| Stencil thickness | Between 0.100 mm and 0.125 mm                                     |

141

## 7.7 Thermal characteristics

The maximum chip junction temperature (TJmax) must never exceed the values given in Table 14: General operating conditions on page 59.

The maximum chip-junction temperature, TJ max., in degrees Celsius, may be calculated using the following equation:

TJ max = TA max + (PD max x ΘJA)

## Where:

- TA max is the maximum ambient temperature in °C,
- ΘJA is the package junction-to-ambient thermal resistance, in °C/W,
- PD max is the sum of PINT max and PI/O max (PD max = PINT max + PI/Omax),
- PINT max is the product of IDD and VDD, expressed in Watts. This is the maximum chip internal power.

PI/O max represents the maximum power dissipation on output pins where:

<!-- formula-not-decoded -->

taking into account the actual VOL / IOL and VOH / IOH of the I/Os at low and high level in the application.

Table 86. Package thermal characteristics

| Symbol   | Parameter                                    |   Value | Unit   |
|----------|----------------------------------------------|---------|--------|
| ΘJA      | Thermal resistance junction-ambient UFQFPN48 |      32 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient WLCSP49  |      51 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP64   |      47 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient LQFP100  |      43 | °C/W   |
| ΘJA      | Thermal resistance junction-ambient UFBGA100 |      62 | °C/W   |

## 7.7.1 Reference document

JESD51-2 Integrated Circuits Thermal Test Method Environment Conditions - Natural Convection (Still Air). Available from www.jedec.org.

![Image](DS_stm32f411ce_artifacts/image_000197_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 8 Ordering information

Table 87. Ordering information scheme

![Image](DS_stm32f411ce_artifacts/image_000198_7810a0b255cf31075416a11fecccbd456bad1dfe416991bde1d482a08fe171b0.png)

TR = tape and reel

No character = tray or tube

For a list of available options (memory, package, and so on) or for further information on any aspect of this device, contact the nearest ST sales office.

![Image](DS_stm32f411ce_artifacts/image_000199_bcd7a4d890d399890c51ebbb96271e2b96c3b7126104d146c2b1673b5faf272b.png)

141

## Appendix A Recommendations when using the internal reset OFF

When the internal reset is OFF, the following integrated features are no longer supported:

- The integrated power-on-reset (POR)/power-down reset (PDR) circuitry is disabled.
- The brownout reset (BRO) circuitry must be disabled. By default BOR is OFF.
- The embedded programmable voltage detector (PVD) is disabled.
- VBAT functionality is no more available and VBAT pin should be connected to VDD.

## A.1 Operating conditions

Table 88. Limitations depending on the operating power supply range

| Operating power supply range   | ADC operation                  | Maximum flash memory access frequency with no wait state (fFlashmax)   | Maximum flash memory access frequency with no wait states (1) (2)   | I/O operation       | Possible flash memory operations        |
|--------------------------------|--------------------------------|------------------------------------------------------------------------|---------------------------------------------------------------------|---------------------|-----------------------------------------|
| VDD = 1.7 to 2.1 V (3)         | Conversion time up to 1.2 Msps | 20 MHz (4)                                                             | 100 MHz with 6 wait states                                          | No I/O compensation | 8-bit erase and program operations only |

1. Applicable only when the code is executed from flash memory. When the code is executed from RAM, no wait state is required.

2. Thanks to the ART accelerator and the 128-bit flash memory, the number of wait states given here does not impact the execution speed from flash memory since the ART accelerator allows to achieve a performance equivalent to 0 wait state program execution.

3. VDD/VDDA minimum value of 1.7 V, with the use of an external power supply supervisor (refer to Section 3.15.1: Internal reset ON).

4. Prefetch is not available. Refer to AN3430 application note for details on how to adjust performance and power.

![Image](DS_stm32f411ce_artifacts/image_000200_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## Appendix B Application block diagrams

## B.1 USB OTG Full Speed (FS) interface solutions

Figure 57. USB controller configured as peripheral-only and used in Full-Speed mode

![Image](DS_stm32f411ce_artifacts/image_000201_412bdbe74f49130f92b2576b2416a48f3a05ff64b575aa3337dd8049950c445a.png)

1. The external voltage regulator is only needed when building a VBUS powered device.
1. The current limiter is required only if the application has to support a VBUS powered device. A basic power switch can be used if 5V are available on the application board.

Figure 58. USB controller configured as host-only and used in Full-Speed mode

![Image](DS_stm32f411ce_artifacts/image_000202_47f62722a1c23ec5494d068d27fdc95b1981681b4cbce53cd02c069cd006a9eb.png)

![Image](DS_stm32f411ce_artifacts/image_000203_bcd7a4d890d399890c51ebbb96271e2b96c3b7126104d146c2b1673b5faf272b.png)

146

Figure 59. USB controller configured in dual mode and used in Full-Speed mode

![Image](DS_stm32f411ce_artifacts/image_000204_179bdf15483534ae0d28937064451d82d68cdf23003481980481aebdca7f51a6.png)

1. The external voltage regulator is only needed when building a VBUS powered device.
2. The current limiter is required only if the application has to support a VBUS powered device. A basic power switch can be used if 5 V are available on the application board.
3. The ID pin is required in dual role only.

![Image](DS_stm32f411ce_artifacts/image_000205_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## B.2 Sensor Hub application example

Figure 60. Sensor Hub application example

![Image](DS_stm32f411ce_artifacts/image_000206_63d7a074382d7c22c57165875f7d4b92f3ad47386c5773db1dae41b0f56ccfdf.png)

![Image](DS_stm32f411ce_artifacts/image_000207_e39b7065d96c8ab888d6b77eef890b161ee1e42d52da16d01dd9c21828ce761b.png)

146

## B.3 Batch Acquisition Mode (BAM) example

Data is transferred through the DMA from interfaces into the internal SRAM while the rest of the MCU is set in low power mode.

- Code execution from RAM before switching off the Flash.
- Flash is set in power down and flash interface (ART™ accelerator) clock is stopped.
- The clocks are enabled only for the required interfaces.
- MCU core is set in sleep mode (core clock stopped waiting for interrupt).
- Only the needed DMA channels are enabled and running.

Figure 61. Batch Acquisition Mode (BAM) example

![Image](DS_stm32f411ce_artifacts/image_000208_4505e4b6223d8b8a1d9e80c31c4c38ae16146dc908a16bef39e11ffea2dd3722.png)

![Image](DS_stm32f411ce_artifacts/image_000209_3c2f2181b3421b2d42003c5d146a90eab0c7eaf332259baa768c22e2b8800e03.png)

## 9 Important security notice

The STMicroelectronics group of companies (ST) places a high value on product security, which is why the ST product(s) identified in this documentation may be certified by various security certification bodies and/or may implement our own security measures as set forth herein. However, no level of security certification and/or built-in security measures can guarantee that ST products are resistant to all forms of attacks. As such, it is the responsibility of each of ST's customers to determine if the level of security provided in an ST product meets the customer needs both in relation to the ST product alone, as well as when combined with other components and/or software for the customer end product or application. In particular, take note that:

- ST products may have been certified by one or more security certification bodies, such as Platform Security Architecture (www.psacertified.org) and/or Security Evaluation standard for IoT Platforms (www.trustcb.com). For details concerning whether the ST product(s) referenced herein have received security certification along with the level and current status of such certification, either visit the relevant certification standards website or go to the relevant product page on www.st.com for the most up to date information. As the status and/or level of security certification for an ST product can change from time to time, customers should re-check security certification status/level as needed. If an ST product is not shown to be certified under a particular security standard, customers should not assume it is certified.
- Certification bodies have the right to evaluate, grant and revoke security certification in relation to ST products. These certification bodies are therefore independently responsible for granting or revoking security certification for an ST product, and ST does not take any responsibility for mistakes, evaluations, assessments, testing, or other activity carried out by the certification body with respect to any ST product.
- Industry-based cryptographic algorithms (such as AES, DES, or MD5) and other open standard technologies which may be used in conjunction with an ST product are based on standards which were not developed by ST. ST does not take responsibility for any flaws in such cryptographic algorithms or open technologies or for any methods which have been or may be developed to bypass, decrypt or crack such algorithms or technologies.
- While robust security testing may be done, no level of certification can absolutely guarantee protections against all attacks, including, for example, against advanced attacks which have not been tested for, against new or unidentified forms of attack, or against any form of attack when using an ST product outside of its specification or intended use, or in conjunction with other components or software which are used by customer to create their end product or application. ST is not responsible for resistance against such attacks. As such, regardless of the incorporated security features and/or any information or support that may be provided by ST, each customer is solely responsible for determining if the level of attacks tested for meets their needs, both in relation to the ST product alone and when incorporated into a customer end product or application.
- All security features of ST products (inclusive of any hardware, software, documentation, and the like), including but not limited to any enhanced security features added by ST, are provided on an "AS IS" BASIS. AS SUCH, TO THE EXTENT PERMITTED BY APPLICABLE LAW, ST DISCLAIMS ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE, unless the applicable written and signed contract terms specifically provide otherwise.

![Image](DS_stm32f411ce_artifacts/image_000210_3519906dc165b5f2e13b767abe1be0d0739812137947f8b12e33ac00ac4cab9a.png)

147

## Revision history

Table 89. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 19-Jun-2014 |          1 | Initial release.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 10-Sep-2014 |          2 | Introduced the BAM feature in Features, Section 2: Description., and Section 3.3: Batch Acquisition mode (BAM). Updated Section 3.5: Embedded flash memory, Section 3.14: Power supply schemes and Section 3.18: Low-power modes, Section 3.20.2: General-purpose timers (TIMx) and Section 3.30: Temperature sensor. Modified Table 8: STM32F411xC/xE pin definitions, Table 9: Alternate function mapping and APB2 in Table 10: STM32F411xC/xE register boundary addresses. Modified Table 34: Low-power mode wakeup timings (1) , Table 20: Typical and maximum current consumption, code with data processing (ART accelerator disabled) running from SRAM - VDD = 1.7 V, Table 21: Typical and maximum current consumption, code with data processing (ART accelerator disabled) running from SRAM - VDD = 3.6 V, Table 25: Typical and maximum current consumption in run mode, code with data processing (ART accelerator enabled with prefetch) running from flash memory - VDD = 3.6 V, Table 26: Typical and maximum current consumption in Sleep mode - VDD = 3.6 V and Table 58: I 2 C characteristics and Figure 33: I 2 C bus AC waveforms and measurement circuit. Added Figure 21: Low-power mode wakeup, Section Appendix A: Recommendations when using the internal reset OFF and Section Appendix B: Application block diagrams. |
| 27-Nov-2014 |          3 | Changed datasheet status to Production Data. Updated Table 31: Typical and maximum current consumptions in VBAT mode. Section : On-chip peripheral current consumption: changed HCLK frequency and updated DMA1 and DMA2 current consumption in Table 33: Peripheral current consumption. Updated Table 55: I/O AC characteristics. Updated THD in Table 69: ADC dynamic accuracy at fADC = 18 MHz - limited test conditions and Table 70: ADC dynamic accuracy at fADC = 36 MHz - limited test conditions. Updated Table 55: I/O AC characteristics. Updated Figure 48: WLCSP49 - 49-ball, 2.999 x 3.185 mm, 0.4 mm pitch wafer level chip scale package outline and Figure 48: WLCSP49 marking (package top view). Added Figure 49: WLCSP49 - 49-ball, 2.999 x 3.185 mm, 0.4 mm pitch wafer level chip scale recommended footprint and Table 82: WLCSP49 recommended PCB design rules (0.4 mm pitch). Updated Figure 7.4: LQFP64 package information (5W), Figure 57: LQFP64 marking example (package top view), Figure 61: LQPF100 marking example (package top view),                                                                                                                                                                                                                                                                           |
| 04-Feb-2015 |          4 | and Figure 91: UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data. Added VPP alternate function for BOOT0 in Table 8: STM32F411xC/xE pin definitions. Added TC inputs in Table 11: Voltage characteristics, Table 12: Current characteristics, Table 14: General operating conditions, Table 53: I/O static characteristics and Figure 30: FT/TC I/O input characteristics. Updated VESD(CDM) in Table 50: ESD absolute maximum ratings. A3 minimum and maximum values removed in Table 83: UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

![Image](DS_stm32f411ce_artifacts/image_000211_cd7dfa519782ab19b6c6359ab8744ef93d2c3fd5570eb6ac548b4c4d055b254a.png)

Table 89. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 21-Nov-2016 |          5 | Updated: - Features - Figure 1: Compatible board design for LQFP100 package - Figure 2: Compatible board design for LQFP64 package - Figure 3: STM32F411xC/xE block diagram - Figure 22: High-speed external clock source AC timing diagram - Figure 23: Low-speed external clock source AC timing diagram - Figure 33: I 2 C bus AC waveforms and measurement circuit - Figure 64: UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package outline - Table 2: STM32F411xC/xE features and peripheral counts - Table 8: STM32F411xC/xE pin definitions - Table 13: Thermal characteristics - Table 14: General operating conditions - From Table 20: Typical and maximum current consumption, code with data processing (ART accelerator disabled) running from SRAM - VDD = 1.7 V to Table 31: Typical and maximum current consumptions in VBAT mode - Table 35: High-speed external user clock characteristics - Table 36: Low-speed external user clock characteristics - Table 39: HSI oscillator characteristics - Table 47: Flash memory endurance and data retention - Table 51: Electrical sensitivities - Table 53: I/O static characteristics - Table 76: Dynamic characteristics: SD / MMC characteristics - Table 87: Ordering information scheme Added: - To optimize the power consumption the flash memory can also be switched off in Run or in Sleep mode (see Section 3.18: Low-power modes). Two modes are available: Flash in Stop mode or in DeepSleep mode (trade off between power saving and startup time, see Table 34: Low-power mode wakeup timings (1) ). Before disabling the flash memory, the code must be executed from the internal RAM. One-time programmable bytes - Table 86: Package thermal characteristics |
| 05-Dec-2016 |          6 | Updated: - Table 27: Typical and maximum current consumptions in Stop mode - VDD = 1.7 V - Table 28: Typical and maximum current consumption in Stop mode - VDD=3.6 V - Table 29: Typical and maximum current consumption in Standby mode - VDD= 1.7 V - Table 30: Typical and maximum current consumption in Standby mode - VDD= 3.6 V                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

![Image](DS_stm32f411ce_artifacts/image_000212_37cc378f4dd33d6dcd497f67e0e3d658f297a8008030da82694fb27bd80a42fb.png)

150

Table 89. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14-Dec-2017 |          7 | Updated: - Table 27: Typical and maximum current consumptions in Stop mode - VDD = 1.7 V - Table 28: Typical and maximum current consumption in Stop mode - VDD=3.6 V - Table 29: Typical and maximum current consumption in Standby mode - VDD= 1.7 V - Table 30: Typical and maximum current consumption in Standby mode - VDD= 3.6 V                                                                                                                                                            |
| 29-Jan-2024 |          8 | Updated: - Features - Description - Table 9: Alternate function mapping - Table 9: STM32F411xC/xE WLCSP49 pinout - Section 7: Package information - Section 7.2: WLCSP49 package information (A0ZV) - Section 7.3: UFQFPN48 package information (A0B9) - Section 7.5: LQFP100 package information (1L) - Section 7.6: UFBGA100 package information (A0C2) Added: - Application - Section 7.1: Device marking - Section 9: Important security notice Removed all markings except the WLCSP marking. |

![Image](DS_stm32f411ce_artifacts/image_000213_69e088a11e44e2e642474cf01b4d10d670c0f8e496073724b329caf919ef8e9e.png)

## IMPORTANT NOTICE - READ CAREFULLY

STMicroelectronics NV and its subsidiaries ("ST") reserve the right to make changes, corrections, enhancements, modifications, and improvements to ST products and/or to this document at any time without notice. Purchasers should obtain the latest relevant information on ST products before placing orders. ST products are sold pursuant to ST's terms and conditions of sale in place at the time of order acknowledgment.

Purchasers are solely responsible for the choice, selection, and use of ST products and ST assumes no liability for application assistance or the design of purchasers' products.

No license, express or implied, to any intellectual property right is granted by ST herein.

Resale of ST products with provisions different from the information set forth herein shall void any warranty granted by ST for such product.

ST and the ST logo are trademarks of ST. For additional information about ST trademarks, refer to www.st.com/trademarks. All other product or service names are the property of their respective owners.

Information in this document supersedes and replaces information previously supplied in any prior versions of this document.

© 2024 STMicroelectronics - All rights reserved

![Image](DS_stm32f411ce_artifacts/image_000214_cfa1abb40427deab75be6983dabd9bbcda9a33df17c321c29a3c321ce5e73b65.png)

151
---

## Source notes
- Source: `ST/DS_stm32f411ce.pdf`
- Main text: Docling standard pipeline (layout, tables); figures in `DS_stm32f411ce_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
January 2024 DS10314 Rev 8 1/151
~~~~

### Supplement page 14

~~~~text
MSv37802V3
PB11 not available anymore
STM32F405/STM32F415 line
STM32F407/STM32F417 line
STM32F427/STM32F437 line
STM32F429/STM32F439 line
STM32F401xx
STM32F410xx
STM32F412xx
STM32F413xx
STM32F423xx
STM32F446xx
~~~~

### Supplement page 15

~~~~text
MSv37803V3
(65RUEHORZ
670)670)OLQH
53 52 51 50 4948
2930 313228
3%QRWDYDLODEOHDQ\PRUH
5HSODFHGE\9CAP_1
313228
STM32F401xx
STM32F410xx
STM32F412xx
STM32F413xx
STM32F423xx
STM32F446xx
2930
~~~~

### Supplement page 16

~~~~text
MSv34920V2
EXT IT. WKUPup to 81 AF
SP3/I2S3
smcard
SCL, SDA, SMBA as AFI2C3/SMBUS
NVICETM
USAR T 2MBpsTemperature sensor
supervision
XTAL 32 kHz
AWU
APB2CLK
VDD Power managmt
STAMP1  Backup register
AHB bus-matrix 7S4M
NJTRST, JTDI,
smcard
SP2/I2S2
CTS, RTS as AFUSART2
smcard
XTAL OSC
APB1CLK
AHB1PCLK
AHB2PCLK
SPI4/I2S4MOSI/SD, MISO, SCK/CK,   NSS/WS as AF
SPI5/I2S5MOSI/SD, MISO, SCK/CK,   NSS/WS as AF
~~~~

### Supplement page 19

~~~~text
ICODE
AHBperiph2
DMA_MEM1
DMA_MEM2
MS34921V1
M3 AHB periph1 APB1
~~~~

### Supplement page 22

~~~~text
MSv34975V1
~~~~

### Supplement page 24

~~~~text
ai18498V3
~~~~

### Supplement page 25

~~~~text
MSv31179V1
time MSv31180V1
~~~~

### Supplement page 34

~~~~text
MS34976V1
PB14VDD
234567 1
~~~~

### Supplement page 35

~~~~text
MS31150V5
~~~~

### Supplement page 36

~~~~text
17 18 19 20 21 22 23 24 29 30 31 3225 26 27 28
MS31149V3
~~~~

### Supplement page 37

~~~~text
MS31151V4
~~~~

### Supplement page 38

~~~~text
26&B287
26&B287
966$
966
1567
966
%<3$66B5(*
3'5B21
%227
966
966
~~~~

### Supplement page 40

~~~~text
66D613G1PH1 - OSC_OUT I/O FT - - OSC_OUT
~~~~

### Supplement page 54

~~~~text
MSv34706V1
512-Mbyte
512-Mbyte
512-Mbyte
512-Mbyte
0x0000 0000
0x2000 0000
0x3FFF FFFF
0x5FFF FFFF
0x6000 0000
0xC000 0000
512-Mbyte
0x2002 0001 - 0x3FFF FFFF
SRAM (128 KB aliasedby bit-banding) 0x2000 0000 - 0x2002 0000
0x4001 4C00 - 0x4001 FFFFReserved
0x0808 0000 - 0x1FFE FFFF
0x1FFF C000 - 0x1FFF C007
0x0800 0000 - 0x0807 FFFF
0x0008 0000 - 0x07FF FFFF
0x0000 0000 - 0x0007 FFFF
Aliased to Flash,
0x1FFF C008 - 0x1FFF FFFF
0x1FFF 7A10 - 0x1FFF BFFF
0x1FFF 0000 - 0x1FFF 7A0F
0xBFFF FFFF
~~~~

### Supplement page 58

~~~~text
MS19011V2
~~~~

### Supplement page 59

~~~~text
MS19010V2
~~~~

### Supplement page 60

~~~~text
%DFNXSFLUFXLWU\
:DNHXSORJLF
%DFNXSUHJLVWHUV
.HUQHOORJLF
&38GLJLWDO
$QDORJ
3RZHU
VZLWFK
287
9ROWDJH
UHJXODWRU
/HYHOVKLIWHU
/RJLF
)ODVKPHPRU\
%<3$66B5(*
3'5B21
5HVHW
FRQWUROOHU
966
966$
~~~~

### Supplement page 61

~~~~text
ai14126
~~~~

### Supplement page 63

~~~~text
MHzPower Scale2: Regulator ON, VOS[1:0] bits in PWR_CR register = 0x10 0 - 84
VVOS[1:0] bits in PWR_CR register = 0x10 Max frequency 84 MHz 1.20 (5) 1.26 1.32(5)
~~~~

### Supplement page 65

~~~~text
5/HDN
~~~~

### Supplement page 77

~~~~text
MS30490V1
0°C 25°C55°C85°C105°C
~~~~

### Supplement page 82

~~~~text
HSI restart Flash stop exit
CPU restart
HSI restart Flash Deep Pd recovery
CPU restart
HSI restart Flash stop exit
CPU restart
HSI restart
CPU restart
restart
HSI restart
CPU restart
CPU restart
MS35542V1
Flash Deep Pd recovery
Option bytes are not reloaded
Option bytes are not reloaded
Flash Deep Pd recovery Option bytes loading
Flash Deep Pd recovery
Option bytes are not reloaded
Option bytes are not reloaded
Option bytes are not reloadedRegulator
~~~~

### Supplement page 83

~~~~text
memory in Deep power down mode -105111
~~~~

### Supplement page 84

~~~~text
MSv42627V1
THSE
~~~~

### Supplement page 85

~~~~text
MSv42626V1
TLSE
~~~~

### Supplement page 86

~~~~text
ai17530
Bias
~~~~

### Supplement page 87

~~~~text
ai17531
Bias
IDD(HSI) (2) HSI oscillator power consumption -6080µA
~~~~

### Supplement page 88

~~~~text
MS30492V1
-0.06
-0.04
-0.02
0.02
0.04
0.06
~~~~

### Supplement page 89

~~~~text
MS19013V1
-45-35-25-15-5 5 152535455565758595105
Normalized deviati on (%)
fPLL_IN PLL input clock(1) 0.95(2) 12.10MHz
fPLL48_OUT 48 MHz PLL multiplier output clock -4875MHz
~~~~

### Supplement page 90

~~~~text
fPLLI2S_IN PLLI2S input clock(1) -0.95(2) 12.10
~~~~

### Supplement page 91

~~~~text
MODEPER round fPLL_IN 4fMod×()⁄[]=
MODEPER round 106 4103×()⁄[]250==
INCSTEP round 215 1–()2 240××()100 5× 250×()⁄[]126md(quantitazed)%==
mdquantized% MODEPER INCSTEP× 100× 5×()215 1–()PLLN×()⁄=
mdquantized% 250 126× 100× 5×()215 1–()240×()⁄ 2.002%(peak)==
~~~~

### Supplement page 92

~~~~text
tmode 2xtmode
ai17291
tmode 2xtmode
2xmd
ai17292b
mAWrite / Erase 16-bit mode, VDD = 2.1 V - 8 -
~~~~

### Supplement page 93

~~~~text
tprog Word programming time Program/erase parallelism (PSIZE) = x 8/16/32 -16100(2)
msProgram/erase parallelism (PSIZE) = x 16 - 300 600
msProgram/erase parallelism (PSIZE) = x 16 - 700 1400
(PSIZE) = x 8 -816
sProgram/erase parallelism (PSIZE) = x 16 -5.511
~~~~

### Supplement page 96

~~~~text
UFQFPN48 4500
LQFP100 3250
~~~~

### Supplement page 97

~~~~text
UnitNegative
~~~~

### Supplement page 99

~~~~text
(OTG_FS_ID) -71014
(OTG_FS_ID) -71014
~~~~

### Supplement page 100

~~~~text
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

### Supplement page 103

~~~~text
ai14131d
Maximum frequency is achieved if (tr + tf7DQGLIWKHGXW\F\FOHLV
ZKHQORDGHGE\&LVSHFLILHGLQWKHWDEOH³I/O AC characteristics”.
~~~~

### Supplement page 104

~~~~text
ai14132c
RPUNRST(2)
~~~~

### Supplement page 105

~~~~text
fEXT Timer external clock frequency on CH1 to CH4  fTIMxCLK = 100 MHz 0 fTIMxCLK/2 MHz 050MHz
~~~~

### Supplement page 106

~~~~text
0900(4)
050(5)
050(5) ns
~~~~

### Supplement page 107

~~~~text
ai14979d
~~~~

### Supplement page 109

~~~~text
2.7 V < VDD < 3.6 V -1113ns
1.7 V < VDD < 3.6 V -1118.5ns
MSB IN BIT1 IN LSB IN
BIT6 OUTMSB OUT LSB OUT
~~~~

### Supplement page 110

~~~~text
ai14135b
CPOL=0
CPOL=1
BIT6 OUT LSB OUT
LSB INBIT 1 IN
CPOL=0
CPOL=1
BIT1 OUT
CPOL=0
CPOL=1
MSB IN BIT6 IN
ai14136c
~~~~

### Supplement page 113

~~~~text
VVCM (3) Differential common mode range Includes VDI range 0.8 - 2.5
~~~~

### Supplement page 114

~~~~text
CL = 50 pF 420ns
ai14137b
~~~~

### Supplement page 115

~~~~text
-1.61.8mA
~~~~

### Supplement page 116

~~~~text
RAIN k0.5–()
~~~~

### Supplement page 118

~~~~text
ai14395c
1L SBIDEAL
4095
4094
4093
1 2 3 456 7 4093 4094 4095 4096
4096
4096
ai17534
STM32FVDD
AINx
~~~~

### Supplement page 119

~~~~text
ai17535b
~~~~

### Supplement page 120

~~~~text
ai17536c
~~~~

### Supplement page 122

~~~~text
ai14888
~~~~

### Supplement page 126

~~~~text
Detail A(rotated 90 °)
Front view
ZXY
~~~~

### Supplement page 127

~~~~text
MS18965V2Dsm
~~~~

### Supplement page 128

~~~~text
MSv36161V1
E411CEB
Product identification(1)
indentifier
~~~~

### Supplement page 129

~~~~text
PIN 1 idenfier
FRONT VIEW
LEADS COPLANARITY
Cddd
Cddd
LASER MAKER AREA
~~~~

### Supplement page 130

~~~~text
7.30
7.30
5.80
6.20
6.20
5.60
5.60
5.80
~~~~

### Supplement page 131

~~~~text
4x N/4 TIPS
GAUGE PLANE
WITH PLATING
~~~~

### Supplement page 133

~~~~text
3249
10.30
12.70
10.30
7.80
12.70
~~~~

### Supplement page 134

~~~~text
4x N/4 TIPS
GAUGE PLANE
WITH PLATING
~~~~

### Supplement page 136

~~~~text
5076 0.5
16.7 14.3
~~~~

### Supplement page 137

~~~~text
3245 76891110
Substrate
~~~~

### Supplement page 141

~~~~text
Device family
Device subfamily
411 = 411 family
Packing
~~~~

### Supplement page 143

~~~~text
MS35538V1
USB Std-B connector
MS35539V1
GPIO+IRQ
Overcurrent
USB Std-A connector
~~~~

### Supplement page 144

~~~~text
MS35540V1
GPIO+IRQ
Overcurrent
USBnicro-AB connector
~~~~

### Supplement page 145

~~~~text
Accelerometer
Gyroscope
Magnetometer
Pressure
Proximity
Temperature/Humidity
SLK
NSSPA 4
15x GPIO
MS35548V1
~~~~

### Supplement page 146

~~~~text
Temperature/Humidity
SLK
NSSPA 4
15x GPIO
MS35549V1
5x SPI or
5x I2S
Proximity
Magnetometer
Accelerometer
Gyroscope
PressureI2C
~~~~

### Supplement page 149

~~~~text
DS10314 Rev 8 149/151
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
This is information on a product in full production.
STM32F411xC STM32F411xE
Arm® Cortex®-M4 32b MCU+FPU, 125 DMIPS, 512KB Flash,
 128KB RAM, USB OTG FS, 11 TIMs, 1 ADC, 13 comm. interfaces
• Includes ST state-of-the-art patented
• Dynamic efficiency line with BAM (Batch
• Core: Arm® 32-bit Cortex®-M4 CPU with FPU,
adaptive real-time accelerator (ART
from flash memory, frequency up to 100 MHz,
memory protection unit,
– Up to 512 Kbytes of flash memory
– 128 Kbytes of SRAM
• Clock, reset, and supply management
– 1.7 V to 3.6 V application supply and I/Os
– POR, PDR, PVD, and BOR
– 4-to-26 MHz crystal oscillator
– Internal 16 MHz factory-trimmed RC
– 32 kHz oscillator for RTC with calibration
– Internal 32 kHz RC with calibration
– Stop (Flash in Stop mode, fast wakeup
time): 42 µA typical at 25 °C; 65 µA max at
slow wakeup time): down to 9 µA at 25 °C;
–VBAT supply for RTC: 1 µA at 25 °C
• 1×12-bit, 2.4 MSPS A/D converter: up to 16
channels
• General-purpose DMA: 16-stream DMA
IC/OC/PWM or pulse counter and quadrature
– Serial wire debug (SWD) & JTAG
–Cortex®-M4 Embedded Trace Macrocell™
• Up to 13 communication interfaces
– Up to 3 x I2C interfaces (SMBus/PMBus)
1 x 6.25 Mbit/s), ISO 7816 interface, LIN,
IrDA, modem control)
– Up to 5 SPI/I2Ss (up to 50 Mbit/s, SPI, or
I2S audio protocol), SPI2 and SPI3 with
muxed full-duplex I2S to achieve audio
– SDIO interface (SD/MMC/eMMC)
device/host/OTG controller with on-chip
PHY
• CRC calculation unit
Reference Part number
STM32F411xC STM32F411CC, STM32F411RC, STM32F411VC
STM32F411xE STM32F411CE, STM32F411RE, STM32F411VE
WLCSP49
UFBGA
UFQFPN48
(7 × 7 mm) UFBGA100
(7 × 7 mm)
(2.999x3.185 mm)
LQFP100
(14 × 14 mm)
LQFP64
(10x10 mm)
www.st.com
~~~~

### Count supplement page 2

~~~~text
STM32F411xC STM32F411xE
Application
• Motor drive and application control
• Industrial applications: PLC, inverters, circuit breakers
• Alarm systems, video intercom, and HVAC
~~~~

### Count supplement page 3

~~~~text
STM32F411xC STM32F411xE Contents
Contents
2 Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
3 Functional overview  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
3.1 Arm® Cortex®-M4 with FPU core with embedded
flash memory and SRAM . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
3.2 Adaptive real-time memory accelerator (ART Accelerator)  . . . . . . . . . . . 17
3.4 Memory protection unit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
3.7 Embedded SRAM . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
3.8 Multi-AHB bus matrix  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
3.9 DMA controller (DMA)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
3.13 Boot modes  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
3.15 Power supply supervisor  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
3.15.1 Internal reset ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
3.15.2 Internal reset OFF  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
3.16 Voltage regulator  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.16.1 Regulator ON . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.16.2 Regulator OFF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.16.3 Regulator ON/OFF and internal power supply supervisor availability . . 26
3.17 Real-time clock (RTC) and backup registers  . . . . . . . . . . . . . . . . . . . . . . 26
3.19 VBAT operation  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
~~~~

### Count supplement page 4

~~~~text
Contents STM32F411xC STM32F411xE
3.20.1 Advanced-control timers (TIM1)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28
3.21 Inter-integrated circuit interface (I2C) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
3.24 Inter-integrated sound (I2S)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
3.27 Universal serial bus on-the-go full-speed (OTG_FS) . . . . . . . . . . . . . . . . 32
3.29 Analog-to-digital converter (ADC)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
3.31 Serial wire JTAG debug port (SWJ-DP) . . . . . . . . . . . . . . . . . . . . . . . . . . 33
4 Pinouts and pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
5 Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54
6.1 Parameter conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58
6.3.2 VCAP_1/VCAP_2 external capacitors . . . . . . . . . . . . . . . . . . . . . . . . . . 65
6.3.3 Operating conditions at power-up/power-down (regulator ON) . . . . . . . 66
~~~~

### Count supplement page 5

~~~~text
STM32F411xC STM32F411xE Contents
6.3.4 Operating conditions at power-up / power-down (regulator OFF) . . . . . 66
6.3.5 Embedded reset and power control block characteristics . . . . . . . . . . . 67
6.3.7 Wakeup time from low-power modes . . . . . . . . . . . . . . . . . . . . . . . . . . . 82
6.3.9 Internal clock source characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . 87
6.3.13 EMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 94
6.3.16 I/O port characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 98
6.3.17 NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 104
6.3.20 12-bit ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114
6.3.22 VBAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 121
6.3.24 SD/SDIO MMC/eMMC card host interface (SDIO) characteristics  . . . 122
7 Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125
7.2 WLCSP49 package information (A0ZV) . . . . . . . . . . . . . . . . . . . . . . . . . 126
7.3 UFQFPN48 package information (A0B9) . . . . . . . . . . . . . . . . . . . . . . . . 129
7.4 LQFP64 package information (5W)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . 131
7.5 LQFP100 package information (1L) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134
7.6 UFBGA100 package information (A0C2) . . . . . . . . . . . . . . . . . . . . . . . . 137
8 Ordering information  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 141
Appendix A Recommendations when using the internal reset OFF . . . . . . . . 142
~~~~

### Count supplement page 6

~~~~text
Contents STM32F411xC STM32F411xE
Appendix B Application block diagrams . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143
B.1 USB OTG Full Speed (FS) interface solutions . . . . . . . . . . . . . . . . . . . . 143
B.2 Sensor Hub application example. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145
B.3 Batch Acquisition Mode (BAM) example . . . . . . . . . . . . . . . . . . . . . . . . . 146
9 Important security notice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
Revision history  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 148
~~~~

### Count supplement page 7

~~~~text
STM32F411xC STM32F411xE List of tables
List of tables
Table 2. STM32F411xC/xE features and peripheral counts. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
Table 3. Regulator ON/OFF and internal power supply supervisor availability. . . . . . . . . . . . . . . . . 26
Table 5. Comparison of I2C analog and digital filters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
Table 7. Legend/abbreviations used in the pinout table . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
Table 8. STM32F411xC/xE pin definitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
Table 9. Alternate function mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
Table 10. STM32F411xC/xE
Table 12. Current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 62
Table 15. Features depending on the operating power supply range  . . . . . . . . . . . . . . . . . . . . . . . . 64
Table 16. VCAP_1/VCAP_2 operating conditions  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 66
Table 17. Operating conditions at power-up / power-down (regulator ON)  . . . . . . . . . . . . . . . . . . . . 66
Table 19. Embedded reset and power control block characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . 67
Table 20. Typical and maximum current consumption, code with data processing (ART
accelerator disabled) running from SRAM - VDD = 1.7 V . . . . . . . . . . . . . . . . . . . . . . . . . . 69
Table 21. Typical and maximum current consumption, code with data processing (ART
accelerator disabled) running from SRAM - VDD = 3.6 V . . . . . . . . . . . . . . . . . . . . . . . . . . 70
Table 22. Typical and maximum current consumption in run mode, code with data processing
 (ART accelerator enabled except prefetch) running from flash memory- VDD = 1.7 V  . . . 71
Table 23. Typical and maximum current consumption in run mode, code with data processing
 (ART accelerator enabled except prefetch) running from flash memory - VDD = 3.6 V . . . 72
Table 24.  Typical and maximum current consumption in run mode, code with data processing
 (ART accelerator disabled) running from flash memory - VDD = 3.6 V  . . . . . . . . . . . . . . . 73
Table 26. Typical and maximum current consumption in Sleep mode - VDD = 3.6 V . . . . . . . . . . . . . 75
Table 31. Typical and maximum current consumptions in VBAT mode. . . . . . . . . . . . . . . . . . . . . . . . 77
Table 34. Low-power mode wakeup timings(1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 83
Table 37. HSE 4-26 MHz oscillator characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 85
Table 38. LSE oscillator characteristics (fLSE = 32.768 kHz) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 86
Table 41. Main PLL characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 89
~~~~

### Count supplement page 8

~~~~text
List of tables STM32F411xC STM32F411xE
Table 42. PLLI2S (audio PLL) characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
Table 43. SSCG parameter constraints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 91
Table 44. Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 92
Table 45. Flash memory programming. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93
Table 46. Flash memory programming with VPP voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93
Table 47. Flash memory endurance and data retention . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 94
Table 48. EMS characteristics for LQFP100 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 95
Table 49. EMI characteristics for LQFP100 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96
Table 51. Electrical sensitivities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 97
Table 52. I/O current injection susceptibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 97
Table 53. I/O static characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 98
Table 55. I/O AC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 102
Table 56. NRST pin characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 104
Table 58. I2C characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
Table 59. SCL frequency (fPCLK1= 50 MHz, VDD = VDD_I2C = 3.3 V) . . . . . . . . . . . . . . . . . . . . . . . . 107
Table 61. I2S dynamic characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
Table 73. VBAT monitoring characteristics  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 121
Table 77. Dynamic characteristics: eMMC characteristics VDD = 1.7 V to 1.9 V . . . . . . . . . . . . . . . 124
Table 81. UFQFPN48 – Mechanical data. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130
Table 82. LQFP64 - Mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132
Table 85. UFBGA100 - Example of PCB design rules (0.5 mm pitch BGA). . . . . . . . . . . . . . . . . . . 139
Table 86. Package thermal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 140
Table 87. Ordering information scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 141
Table 88. Limitations depending on the operating power supply range . . . . . . . . . . . . . . . . . . . . . . 142
Table 89. Document revision history  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 148
~~~~

### Count supplement page 9

~~~~text
STM32F411xC STM32F411xE List of figures
Figure 1. Compatible board design for LQFP100 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
Figure 2. Compatible board design for LQFP64 package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
Figure 3. STM32F411xC/xE block diagram      . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
 power-down reset risen after VCAP_1/VCAP_2 stabilization. . . . . . . . . . . . . . . . . . . . . . . . . 25
 power-down reset risen before VCAP_1/VCAP_2 stabilization . . . . . . . . . . . . . . . . . . . . . . . 25
Figure 9. STM32F411xC/xE WLCSP49 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
Figure 10. STM32F411xC/xE UFQFPN48 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
Figure 11. STM32F411xC/xE LQFP64 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36
Figure 12. STM32F411xC/xE LQFP100 pinout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
Figure 13. STM32F411xC/xE UFBGA100 pinout  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
Figure 21. Low-power mode wakeup. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82
Figure 32. Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 104
Figure 33. I2C bus AC waveforms and measurement circuit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107
Figure 34. SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
Figure 35. SPI timing diagram - slave mode and CPHA = 1(1)  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
Figure 37. I2S slave timing diagram (Philips protocol)(1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
Figure 38. I2S master timing diagram (Philips protocol)(1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
Figure 39. USB OTG FS timings: definition of data signal rise and fall time . . . . . . . . . . . . . . . . . . . 114
~~~~

### Count supplement page 10

~~~~text
List of figures STM32F411xC STM32F411xE
Figure 48. WLCSP49 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128
Figure 49. UFQFPN48 – Outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129
Figure 51. LQFP64 - Outline(15). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 131
Figure 52. LQFP64 - Footprint example  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
Figure 53. LQFP100 - Outline(15). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134
Figure 55. UFBGA100 - Outline(13) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 137
Figure 57. USB controller configured as peripheral-only and used in Full-Speed mode . . . . . . . . . . 143
Figure 58. USB controller configured as host-only and used in Full-Speed mode. . . . . . . . . . . . . . . 143
~~~~

### Count supplement page 11

~~~~text
STM32F411xC STM32F411xE Introduction
This document provides the ordering information and mechanical device characteristics of
the STM32F411xC/xE microcontrollers.
STMicroelectronics website www.st.com. It includes all information concerning flash
For information on the Arm®(a) Cortex®-M33 core, refer to the Cortex®-M33 Technical
~~~~

### Count supplement page 12

~~~~text
Description STM32F411xC STM32F411xE
2 Description
The STM32F411XC/XE devices are based on the high-performance Arm® Cortex® -M4 32-
The Cortex®-M4 core features a floating-point unit (FPU) single precision, which supports all
set of DSP instructions and a memory protection unit (MPU), which enhances application
The STM32F411xC/xE belongs to the STM32 Dynamic Efficiency product line (with
The STM32F411xC/xE incorporate high-speed embedded memories (up to 512 Kbytes of
peripherals connected to two APB buses, two AHB bus and a 32-bit multi-AHB bus matrix.
• Up to three I2Cs
• Five I2Ss out of which two are full duplex. To achieve audio class accuracy, the I2S
The STM32F411xC/xE operate in the - 40 to + 125 °C temperature range from a 1.7 (PDR
~~~~

### Count supplement page 13

~~~~text
STM32F411xC STM32F411xE Description
Table 2. STM32F411xC/xE features and peripheral counts
Peripherals STM32F411xC STM32F411xE
SPI/ I2S 5/5 (2 full duplex)
I2C3
Number of channels
Package WLCSP49 UFQFPN48 LQFP64 UFBGA100 LQFP100 WLCSP49 UFQFPN48 LQFP64 UFBGA100 LQFP100
~~~~

### Count supplement page 14

~~~~text
Description STM32F411xC STM32F411xE
The STM32F411xC/xE are fully software and feature compatible with the STM32F4 series
The STM32F411xC/xE can be used as a drop-in replacement of the other STM32F4
Figure 1. Compatible board design for LQFP100 package
PD11
PD10
PD9
PD8
PB15
PB14
PB13
PB12
PE10
PE11
PE12
PE13
PE14
PE15
PB10
VCAP_1
VSS
PB11 not available anymore
Replaced by VCAP_1
PD11
PD10
PD9
PD8
PB15
PB14
PB13
PB12
PE10
PE11
PE12
PE13
PE14
PE15
PB10
VCAP_1
VDDVSS
PB11
STM32F411xx
VDDVSS
~~~~

### Count supplement page 15

~~~~text
STM32F411xC STM32F411xE Description
Figure 2. Compatible board design for LQFP64 package
VCAP_1 increased to 4.7 μf
(65RUEHORZ
VSS
VSS
53 52 51 50 4948
PC12
PC11
PC10
PA15
PA14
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
5HSODFHGE\9CAP_1
53 52 51 50 49
PC12
PC11
PC10
PA15
PA14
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
VSS
VDDVSS
VSS
STM32F411xx
~~~~

### Count supplement page 16

~~~~text
Description STM32F411xC STM32F411xE
Figure 3. STM32F411xC/xE block diagram
GPIO PORT A
EXT IT. WKUPup to 81 AF
PA[15:0]
TIM1 / PWM
3 compl. channels TIM1_CH1[1:3]N,
4 channels TIM1_CH1[1:4]ETR,
BKIN as AF
USART1RX, TX, CK, CTS, RTS as AF
SPI1/I2S1
APB1 30MHz
VDDREF_ADC
MOSI/SD, MISO/SD_ext,
SCK/CK, NSS/WS,
OSC32_IN
OSC32_OUT
VDDA, VSSA
NRST
irDA
16b
DMA2
SCL, SDA, SMBA as AFI2C3/SMBUS
JTAG & SW
MPU
TRACECLK
TRACED[3:0]
DMA2
8 Streams
FIFO
ACCEL/
CACHE
USAR T 2MBpsTemperature sensor
ADC1 IF
POR/PDR
@ V DDA
Int
MAN AGT
RC L S
WDG 32K
@V DDA
P L L1&2
VSS
@V DD
AHB bus-matrix 7S4M
LS
TIM92 channels as AF
TIM2
TIM3
TIM4
TIM5
D-BUS
AHB2 100 MHz
JTCK/SWCLK
JTDO/SWD, JTDO
I-BUS
DMA1
8 Streams
FIFO
PB[15:0]
PC[15:0]
PH[1:0]
GPIO PORT B
GPIO PORT C
GPIO PORT H
16b
TIM10 16b
TIM11 16b
irDA USART6
1 channel as AF
1 channel as AF
RX, TX, CK as AF
I2C2/SMBUS
I2C1/SMBUS
SCL, SDA, SMBA as AF
SCL, SDA, SMBA as AF
MOSI/SD, MISO/SD_ext,
SCK/CK, NSS/WS,
RX, TX as AF
32b
16b
16b
4 channels
4 channels, ETR as AF
4 channels, ETR as AF
4 channels, ETR as AF
DMA1
LS
OSC_IN
OSC_OUT
HCLK
XTAL OSC
4- 16MHz
WWDG
(PDR OFF)
(PDR ON)
FIFO
CMD, CK as AF
FIFO
DP
DM
ID, VBUS, SOF
SPI4/I2S4MOSI/SD, MISO, SCK/CK,   NSS/WS as AF
PD[15:0] GPIO PORT D
PE[15:0] GPIO PORT E
MOSI/SD, MISO, SCK/CK,
NSS/WS as AF
SPI5/I2S5MOSI/SD, MISO, SCK/CK,   NSS/WS as AF
MCK as AF
MCK as AF
~~~~

### Count supplement page 17

~~~~text
STM32F411xC STM32F411xE Functional overview
3 Functional overview
MCU implementation, with a reduced pin count and low-power consumption, while
efficiency, delivering the high-performance expected from an Arm core in the memory size
The STM32F411xC/xE devices are compatible with all Arm tools and software.
Figure 3 shows the general block diagram of the STM32F411xC/xE.
Note: Cortex®-M4 with FPU is binary compatible with Cortex®-M3.
The ART Accelerator is a memory accelerator, which is optimized for STM32 industry-
advantage of the Arm® Cortex®-M4 with FPU over flash memory technologies, which
system, a smart combination of PDM audio sample acquisition and processing from the I2S
~~~~

### Count supplement page 18

~~~~text
Functional overview STM32F411xC STM32F411xE
prevent one task to accidentally corrupt the memory or resources used by any other active
task. This memory area is organized into up to eight protected areas that can in turn be
divided up into eight subareas. The protection area sizes are between 32 bytes and the
time operating system). If a program accesses a memory location that is prohibited by the
The MPU is optional and can be bypassed for applications that do not need it.
Sleep mode (see Section 3.18: Low-power modes). Two modes are available: Flash in Stop
Table 34: Low-power mode wakeup timings(1)). Before disabling the flash memory, the code
A one-time programmable area is available with 16 OTP blocks of 32 bytes. Each block can
(Additional information can be found in the product reference manual.)
storage integrity. In the scope of the EN/IEC 60335-1 standard, they offer a means of
~~~~

### Count supplement page 19

~~~~text
STM32F411xC STM32F411xE Functional overview
operation even when several high-speed peripherals work simultaneously.
3.9 DMA controller (DMA)
The devices feature two general-purpose dual-port DMAs (DMA1 and DMA2) with 8
The two DMA controllers support circular buffer management, so that no specific code is
needed when the controller reaches the end of the buffer. The two DMA controllers also
GP
GP
S0 S1 S2 S3 S4 S5
DCODE
ACCEL
SRAM1
M0
M1
M2
DMA_PI
DMA_P2
~~~~

### Count supplement page 20

~~~~text
Functional overview STM32F411xC STM32F411xE
• SPI and I2S
• I2C
This hardware block provides flexible interrupt management features with minimum interrupt
automatically switches back to the internal RC oscillator and a software interrupt is
~~~~

### Count supplement page 21

~~~~text
STM32F411xC STM32F411xE Functional overview
performance. In this case, the I2S master clock can generate all standard sampling
At startup, boot pins are used to select one out of three boot options:
using USART1(PA9/10), USART2(PD5/6), USB OTG FS in device mode (PA11/12) through
DFU (device firmware upgrade), I2C1(PB6/7), I2C2(PB10/3), I2C3(PA8/PB4),
SPI1(PA4/5/6/7), SPI2(PB12/13/14/15) or SPI3(PA15, PC10/11/12).
For more detailed information on the bootloader, refer to Application Note: AN2606, STM32
microcontroller system memory boot mode.
(POR/PDR) disabled, provided externally through VDD pins. Requires the use of an
external power supply supervisor connected to the VDD and NRST pins.
• VSSA, VDDA = 1.7 to 3.6 V: external analog power supplies for ADC, Reset blocks, RCs,
and PLL. VDDA and VSSA must be connected to VDD and VSS, respectively, with
backup registers (through power switch) when VDD is not present.
~~~~

### Count supplement page 22

~~~~text
Functional overview STM32F411xC STM32F411xE
coupled with a brownout reset (BOR) circuitry. At power-on, POR is always active, and
reached, the option byte loading process starts, either to confirm or modify default
mode when VDD is below 1.7 V. NRST should be connected to this external power supply
NRST
Ext. reset controller active when
~~~~

### Count supplement page 23

~~~~text
STM32F411xC STM32F411xE Functional overview
On packages embedding the BYPASS_REG pin, the regulator is enabled by holding
Depending on the package, one or two external ceramic capacitors should be connected on
allows to supply externally a V12 voltage source through VCAP_1 and VCAP_2 pins.
The two 2.2 µF VCAP ceramic capacitors should be replaced by two 100 nF decoupling
~~~~

### Count supplement page 24

~~~~text
Functional overview STM32F411xC STM32F411xE
When the regulator is OFF, there is no more internal monitoring on V12. An external power
supply supervisor should be used to monitor the V12 of the logic power domain. PA0 pin
• PA0 cannot be used as a GPIO pin since it allows to reset a part of the V12 logic power
domain, which is not reset by the NRST pin.
• As long as PA0 is kept low, the debug mode cannot be used under power-on reset. As
a consequence, PA0 and NRST pins must be managed separately if the debug
VDD to reach 1.7 V, then PA0 should be kept low to cover both conditions: until VCAP_1
than the time for VDD to reach 1.7 V, then PA0 could be asserted low externally (see
NRST
when VCAP_1/2  < Min V12
~~~~

### Count supplement page 25

~~~~text
STM32F411xC STM32F411xE Functional overview
Min V12
NRST
Min V12
~~~~

### Count supplement page 26

~~~~text
Functional overview STM32F411xC STM32F411xE
the second, minute, hour (in 12/24 hour), week day, date, month, year, in BCD (binary-
coded decimal) format. Correction for 28th, 29th (leap year), 30th, and 31st day of the month
It is clocked by a 32.768 kHz external crystal, resonator or oscillator, the internal low-power
A 20-bit prescaler is used for the time base clock. It is by default configured to generate a
time base of 1 second from a clock at 32.768 kHz.
or when the device wakes up from the Standby mode (see Section 3.18).
The RTC and backup registers are supplied through a switch that is powered either from the
Package Regulator ON Regulator OFF Power supply supervisor ON Power supply supervisor OFF
VSS
1. Refer to Section 3.15: Power supply supervisor
~~~~

### Count supplement page 27

~~~~text
STM32F411xC STM32F411xE Functional overview
voltage regulator is switched off so that the entire 1.2 V domain is powered off. The
the 1.2 V domain is controlled by an external power.
~~~~

### Count supplement page 28

~~~~text
Functional overview STM32F411xC STM32F411xE
~~~~

### Count supplement page 29

~~~~text
STM32F411xC STM32F411xE Functional overview
STM32F411xC/xE (see Table 4 for differences).
The STM32F411xC/xE devices are 4 full-featured general-purpose timers: TIM2, TIM5,
~~~~

### Count supplement page 30

~~~~text
Functional overview STM32F411xC STM32F411xE
3.21 Inter-integrated circuit interface (I2C)
Up to three I2C bus interfaces can operate in multimaster and slave modes. They can
support the standard (up to 100 kHz) and fast (up to 400 kHz) modes. The I2C bus
Table 5. Comparison of I2C analog and digital filters
- Analog filter Digital filter
suppressed spikes ≥ 50 ns Programmable length from 1 to 15 I2C peripheral clocks
~~~~

### Count supplement page 31

~~~~text
STM32F411xC STM32F411xE Functional overview
3.24 Inter-integrated sound (I2S)
Five standard I2S interfaces (multiplexed with SPI1 to SPI5) are available. They can be
channel. All the I2Sx audio sampling frequencies from 8 kHz up to 192 kHz are supported.
When either or both of the I2S interfaces is/are configured in master mode, the master clock
The devices feature an additional dedicated PLL for audio I2S application, making it
possible to achieve error-free I2S sampling clock accuracy without compromising on the
The PLLI2S configuration can be modified to manage an I2S sample rate change without
USART6 X N.A X X X X 6.25 12.5
~~~~

### Count supplement page 32

~~~~text
Functional overview STM32F411xC STM32F411xE
In addition to the audio PLL, a master clock input pin can be used to synchronize the I2S
• Combined Rx and Tx FIFO size of 320 × 35 bits with dynamic FIFO sizing
Each of the GPIO pins can be configured by software as output (push-pull or open-drain,
or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog
~~~~

### Count supplement page 33

~~~~text
STM32F411xC STM32F411xE Functional overview
voltage into a digital value. Refer to the reference manual for additional information.
3.31 Serial wire JTAG debug port (SWJ-DP)
The Arm SWJ-DP interface is embedded, and is a combined JTAG and serial wire debug
Debug is performed using 2 pins only instead of the five reuse as GPIO with the alternate
function): the JTAG TMS and TCK pins are shared with SWDIO and SWCLK, respectively,
STM32F411xC/xE through a small number of ETM pins to an external hardware trace port
~~~~

### Count supplement page 34

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
4 Pinouts and pin description
Figure 9. STM32F411xC/xE WLCSP49 pinout
1. The above figure shows the package bump side.
B
E
F
G
PC14-
OSC32_IN
PH0-
OSC_IN
PA1
VSS
PC15-
OSC32_OUT
VSSA
PA4
PB8
PH1-
OSC_OUT
PB0
PB4
PB5
PB6
PB3
PA13
PA15
PA14
VSS
PA12
PB2
PA9
PB12
PA10
VCAP1
PA11
VSS
PB10
PA7
PA8
PB15
PB13
PB9
PB1
PC13
PA2
PA5
PA3
PA6
PB7
~~~~

### Count supplement page 35

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
Figure 10. STM32F411xC/xE UFQFPN48 pinout
1. The above figure shows the package top view.
VSS
PB7
PB6
PB5
PB4
PB3
PA15
PA14
2 35 VSS
3 34 PA13
33 PA12
VSSA/VREF-
5 32 PA11
6 31 PA10
7 30 PA9
PA1
8 29 PA8
PA2
9 28VDD
PA3
PA4
PA5
PA6
PA7
PB0
PB1
PB2
VSS
PB10
PB15
PB14
PB13
PB12
PC13
PC14-OSC32_IN
PH0-OSC_IN
PB9
PB8
PC15-OSC32_OUT
PH1-OSC_OUT
~~~~

### Count supplement page 36

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
Figure 11. STM32F411xC/xE LQFP64 pinout
1. The above figure shows the package top view.
64 63 62 61 60 59 58 57 56 55 54 53 52 51 50 49
PC14-OSC32_IN
PH0-OSC_IN
PC0
PC1
PC2
PC3
VSSA/VREF-
PA1
PA2
PB9
PB8
PB7
PB6
PB5
PB4
PB3
PD2
PC12
PC11
PC10
PA15
PA14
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
PA3
VSS
PA4
PA5
PA6
PA7
PC4
PC5
PB0
PB1
PB2
PB10
PC13
VSS
VSS
PH1-OSC_OUT
PC15-OSC32_OUT
~~~~

### Count supplement page 37

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
Figure 12. STM32F411xC/xE LQFP100 pinout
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
VSSA/VREF-
PA1
PA2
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
PD15
PD14
PD13
PD12
PD11
PD10
PD9
PD8
PB15
PB14
PB13
PA3
VSS
PA5
PA6
PA7
PC4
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
PB10
VSS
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
PD7
PD6
PD4
PD3
PD2
PD1
PD0
PC12
PC11
PA14
PH1-OSC_OUT
~~~~

### Count supplement page 38

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
Figure 13. STM32F411xC/xE UFBGA100 pinout
1. This figure shows the package top view
069
26&B,1
$17,B7$03
95()
95()
9''$
9%$7
9''
9''
9&$3
B
9&$3
B
9''
9''
26&B,1
~~~~

### Count supplement page 39

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
B Dedicated BOOT0 pin
Table 8. STM32F411xC/xE pin definitions
SPI4_SCK/I2S4_CK,
SPI5_SCK/I2S5_CK,
- - - 2 A1 PE3 I/O FT - TRACED0, EVENTOUT -
- - - 3 B1 PE4 I/O FT -
SPI4_NSS/I2S4_WS,
SPI5_NSS/I2S5_WS,
SPI4_MISO,
SPI5_MISO,
~~~~

### Count supplement page 40

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
- - - 5 D2 PE6 I/O FT -
SPI4_MOSI/I2S4_SD,
SPI5_MOSI/I2S5_SD,
----D3VSS S-- - -
----C4VDD S-- - -
1 1 B7 6 E2 VBAT S - - - -
22D57C1PC13- ANTI_TAMP I/O FT (2)(3) - RTC_AMP1, RTC_OUT, RTC_TS
33C78D1PC14- OSC32_IN I/O FT (2)(3) (4) - OSC32_IN
44C69E1PC15- OSC32_OUT I/O FT - - OSC32_OUT
- - - 10 F2 VSS S - - - -
---11G2VDD S-- - -
5 5 D7 12 F1 PH0 - OSC_IN I/O FT - - OSC_IN
66D613G1PH1 - OSC_OUT I/O FT - - OSC_OUT
- 9 - 16 J2 PC1 I/O FT - EVENTOUT ADC1_11
SPI2_MISO,
- 11 - 18 K2 PC3 I/O FT - SPI2_MOSI/I2S2_SD, EVENTOUT ADC1_13
---21L1VREF+ S - -
Table 8. STM32F411xC/xE pin definitions (continued)
~~~~

### Count supplement page 41

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
TIM2_CH1/TIM2_ET,
SPI4_MOSI/I2S4_SD,
USART2_TX,
USART2_RX,
SPI1_NSS/I2S1_WS,
SPI1_SCK/I2S1_CK,
SPI1_MOSI/I2S1_SD,
Table 8. STM32F411xC/xE pin definitions (continued)
~~~~

### Count supplement page 42

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
SPI5_SCK/I2S5_CK,
Table 8. STM32F411xC/xE pin definitions (continued)
~~~~

### Count supplement page 43

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
21 29 E3 47 L10 PB10 I/O FT -
I2C2_SCL,
I2C2_SDA,
23 31 D3 49 F12 VSS S - - - -
25 33 E2 51 L12 PB12 I/O FT -
26 34 G1 52 K12 PB13 I/O FT -
28 36 E1 54 K10 PB15 I/O FT -
Table 8. STM32F411xC/xE pin definitions (continued)
~~~~

### Count supplement page 44

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
I2C3_SDA,
SDIO_D1,
29 41 D1 67 D11 PA8 I/O FT -
I2C3_SCL,
SDIO_D1,
USB_FS_VBUS,
OTG_FS_VBUS
Table 8. STM32F411xC/xE pin definitions (continued)
~~~~

### Count supplement page 45

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
31 43 C2 69 C12 PA10 I/O FT -
32 44 C1 70 B12 PA11 I/O FT -
USB_FS_DM,
33 45 C3 71 A12 PA12 I/O FT -
34 46 B3 72 A11 PA13 I/O FT - JTMS-SWDIO, EVENTOUT -
35 47 B1 74 F11 VSS S - - - -
37 49 A1 76 A10 PA14 I/O FT - JTCK-SWCLK, EVENTOUT -
38 50 A2 77 A9 PA15 I/O FT -
~~~~

### Count supplement page 46

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
39 55 A3 89 A8 PB3 I/O FT -
JTDO-SWO,
I2C2_SDA,
40 56 A4 90 A7 PB4 I/O FT -
I2C3_SDA, SDIO_D0,
42 58 C4 92 B5 PB6 I/O FT -
I2C1_SCL,
~~~~

### Count supplement page 47

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
43 59 D4 93 B4 PB7 I/O FT -
I2C1_SDA,
44 60 A5 94 A4 BOOT0 I B - - VPP
45 61 B5 95 A3 PB8 I/O FT -
I2C1_SCL,
I2C3_SDA, SDIO_D4,
46 62 C5 96 B3 PB9 I/O FT -
- - - 98 A2 PE1 I/O FT - EVENTOUT -
2. PC13, PC14 and PC15 are supplied through the power switch. Since the switch only sinks a limited amount of current (3
- These I/Os must not be used as a current source (e.g. to drive an LED).
~~~~

### Count supplement page 48

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
PA8 MCO_1 TIM1_CH1 - - I2C3_ SCL --USART1_ CK --USB_FS_ SOF - SDIO_ D1 --EVENT OUT
PA9 - TIM1_CH2 - - I2C3_ SMBA --USART1_ TX --USB_FS_ VBUS - SDIO_ D2 --EVENT OUT
PA11 - TIM1_CH4 - - - - SPI4_MISO USART1_ CTS USART6_ TX - USB_FS_ DM ----EVENT OUT
PA12 - TIM1_ETR - - - - SPI5_MISO USART1_ RTS USART6_ RX - USB_FS_ DP ----EVENT OUT
~~~~

### Count supplement page 49

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
Port B
PB3 JTDO- SWO TIM2_CH2 - - - SPI1_SCK/I 2S1_CK SPI3_SCK /I2S3_CK USART1_ RX -I2C2_SDA - - - --EVENT OUT
PB7 - - TIM4_CH2 - I2C1_SDA - - USART1_ RX -- --SDIO_ D0 --EVENT OUT
PB9 - - TIM4_CH4 TIM11_CH1 I2C1_SDA SPI2_NSS/I 2S2_WS ---I2C2_SDA--SDIO_ D5 --EVENT OUT
PB13 - TIM1_CH1N - - - SPI2_SCK/I 2S2_CK SPI4_SCK/ I2S4_CK --- -----EVENT OUT
PB15 RTC_50H z TIM1_CH3N - - - SPI2_MOSI /I2S2_SD ------SDIO_ CK --EVENT OUT
~~~~

### Count supplement page 50

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
PC9 MCO_2 - TIM3_CH4 - I2C3_SDA I2S2_CKIN - - - - - SDIO_ D1 --EVENT OUT
~~~~

### Count supplement page 51

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
~~~~

### Count supplement page 52

~~~~text
Pinouts and pin description STM32F411xC STM32F411xE
Port E
~~~~

### Count supplement page 53

~~~~text
STM32F411xC STM32F411xE Pinouts and pin description
Port H
~~~~

### Count supplement page 54

~~~~text
Memory mapping STM32F411xC STM32F411xE
0xE010 0000 - 0xFFFF FFFF Reserved
Cortex®-M4 0xE000 0000 - 0xE00F FFFF Cortex-M4 internal peripherals
0x5004 0000 - 0xDFFF FFFF Reserved
block 7
0x0000 0000
0x1FFF FFFF
0x2000 0000
0x3FFF FFFF
0x4000 0000
0x5FFF FFFF
0x6000 0000
0xC000 0000
0xDFFF FFFF
0xE000 0000
0xFFFF FFFF
0x2002 0001 - 0x3FFF FFFF
0x4000 0000
Reserved
0x4000 73FF
0x4000 7400 - 0x4000 FFFF
0x4001 0000
AHB2
Reserved
0x5003 FFFF
0x5000 0000
0x4001 4BFF
0x4002 6800 - 0x4FFF FFFF
0x4002 67FF
Reserved
Reserved
Reserved
0x4002 0000
Reserved 0xE010 0000 - 0xFFFF FFFF
Reserved
Reserved
~~~~

### Count supplement page 55

~~~~text
STM32F411xC STM32F411xE Memory mapping
~~~~

### Count supplement page 56

~~~~text
Memory mapping STM32F411xC STM32F411xE
~~~~

### Count supplement page 57

~~~~text
STM32F411xC STM32F411xE Memory mapping
~~~~

### Count supplement page 60

~~~~text
1. To connect PDR_ON pin, refer to Section 3.15: Power supply supervisor.
2. The 4.7 µF ceramic capacitor must be connected to one of the VDD pin.
3. VCAP_2 pad is only available on LQFP100 and UFBGA100 packages.
ceramic capacitors as shown above. These capacitors must be placed as close as possible
069
*3,2V
îQ)
WR9
Q)
9&$3B
Q)
9&$3B
~~~~

### Count supplement page 61

~~~~text
Symbol Ratings Min Max Unit
see Section 6.3.14:
~~~~

### Count supplement page 62

~~~~text
Injected current on NRST and B pins (4)
3. Negative injection disturbs the analog performance of the device. See note in Section 6.3.20: 12-bit ADC characteristics.
1. Compliant with JEDEC Std J-STD-020D (for small body, Sn-Pb or Pb assembly), the ST ECOPACK®
~~~~

### Count supplement page 63

~~~~text
Symbol Parameter  Conditions Min Typ Max Unit
VDD Standard operating voltage 1.7(1) -3.6V
(ADC limited to 1.2 M
(ADC limited to 2.4 M
VMax frequency 84 MHz 1.20 1.26 1.32
VVDD ≤  2 V –0.3 - 5.2
~~~~

### Count supplement page 64

~~~~text
1. VDD/VDDA minimum value of 1.7 V with the use of an external power supply supervisor (refer to Section 3.15.2: Internal
~~~~

### Count supplement page 66

~~~~text
1. When bypassing the voltage regulator, the two 2.2 µF VCAP capacitors are not required and should be
replaced by two 100 nF decoupling capacitors.
CEXT Capacitance of external capacitor with a single VCAP pin available 4.7 µF
~~~~

### Count supplement page 67

~~~~text
temperature and VDD supply voltage @ 3.3V.
~~~~

### Count supplement page 68

~~~~text
IRUSH = 171 mA for 31 µs --5.4µC
~~~~

### Count supplement page 69

~~~~text
UnitTA=
~~~~

### Count supplement page 70

~~~~text
UnitTA=
~~~~

### Count supplement page 71

~~~~text
UnitTA =
3. Add an additional power consumption of 1.6 mA per ADC for the analog part. In applications, this consumption occurs only
~~~~

### Count supplement page 72

~~~~text
UnitTA =
~~~~

### Count supplement page 73

~~~~text
UnitTA =
~~~~

### Count supplement page 74

~~~~text
UnitTA =
~~~~

### Count supplement page 75

~~~~text
UnitTA =
UnitTA =
~~~~

### Count supplement page 76

~~~~text
UnitTA =
UnitTA =
IDD_STBY Supply current in Standby mode Low-speed oscillator (LSE) and RTC ON 2.4 4 12 25 50 µA RTC and LSE OFF 1.8 3(3) 11 24 49(3)
UnitTA =
~~~~

### Count supplement page 77

~~~~text
UnitTA = 25 °C TA = 85 °C TA = 105 °C TA = 125 °C
µALow-speed oscillator (LSE in high-
1. Crystal used: Abracon ABS07-120-32.768 kHz-T with a CL of 6 pF for typical values.
1.65V
1.7V
1.8V
2V
2.4V
2.7V
3V
3.6V
~~~~

### Count supplement page 78

~~~~text
ISW is the current sunk by a switching I/O to charge/discharge the capacitive load
fSW is the I/O switching frequency
~~~~

### Count supplement page 79

~~~~text
1. CS is the PCB board capacitance including the pad pin. CS = 7 pF (estimated value).
90 MHz 1.67
~~~~

### Count supplement page 81

~~~~text
3. I2SMOD bit set in SPI_I2SCFGR register, and then the I2SE bit set to enable I2S peripheral.
~~~~

### Count supplement page 82

~~~~text
ramp-up
ramp-up
ramp-up
ramp-up
~~~~

### Count supplement page 83

~~~~text
fHSE_ext External user clock source frequency(1)
1-50MHz
VHSEH OSC_IN input pin high level voltage 0.7VDD -VDD
VHSEL OSC_IN input pin low level voltage VSS -0.3VDD
tw(HSEH)
tw(HSEL) OSC_IN high or low time(1) 5-- ns
IL OSC_IN Input leakage current VSS ≤ VIN ≤ VDD --±1µA
~~~~

### Count supplement page 84

~~~~text
ttr(HSE)
tw(HSEH)
tw(HSEL)
VLSEH OSC32_IN input pin high level voltage 0.7VDD -VDD V
VLSEL OSC32_IN input pin low level voltage VSS -0.3VDD
tw(LSEH)
tw(LSEL) OSC32_IN high or low time(1) 450 - - ns
~~~~

### Count supplement page 85

~~~~text
High-speed external clock generated from a crystal/ceramic resonator
resonator oscillator. All the information given in this paragraph are based on
the application, the resonator and the load capacitors have to be placed as close as
For CL1 and CL2, it is recommended to use high-quality external ceramic capacitors in the
the requirements of the crystal or resonator (see Figure 24). CL1 and CL2 are usually the
Note: For information on selecting the crystal, refer to the application note AN2867 “Oscillator
RF Feedback resistor - 200 - kΩ
tSU(HSE) (2)
2. tSU(HSE) is the startup time measured from the moment it is enabled (by software) to a stabilized 8 MHz
ttr(LSE)
tw(LSEH)
tw(LSEL)
~~~~

### Count supplement page 86

~~~~text
1. REXT value depends on the crystal characteristics.
RF Feedback resistor - - 18.4 - MΩ
tSU(LSE) (2)
2. tSU(LSE) is the startup time measured from the moment it is enabled (by software) to a stabilized
STM32F
controlled
gain
~~~~

### Count supplement page 87

~~~~text
          L
STM32F
gain
tsu(HSI) (2) HSI oscillator startup time -2.24µs
~~~~

### Count supplement page 88

~~~~text
tsu(LSI) (3)
~~~~

### Count supplement page 89

~~~~text
Te m per at ur e (°C)
avg
~~~~

### Count supplement page 90

~~~~text
MHzfPLLI2S_OUT PLLI2S multiplier output clock - - - 216
Master I2S clock jitter
~~~~

### Count supplement page 91

~~~~text
The frequency modulation period (MODEPER) is given by the equation below:
Equation 2 allows to calculate the increment step (INCSTEP):
With a modulation depth (md) = ±2 % (4 % peak to peak), and PLLN = 240 (in MHz):
md Peak modulation depth 0.25 - 2 %
MODEPER * INCSTEP (Modulation period) * (Increment Step) - - 215-1 -
MODEPER round fPLL_IN 4fMod×()⁄[]=
INCSTEP round 215 1–()md PLLN××()100 5× MODEPER×()⁄[]=
~~~~

### Count supplement page 92

~~~~text
F0 is fPLL_OUT nominal.
F0
~~~~

### Count supplement page 93

~~~~text
sProgram/erase parallelism (PSIZE) = x 16 -1.32.6
mstERASE64KB Sector (64 KB) erase time - 490 -
~~~~

### Count supplement page 95

~~~~text
When the application is exposed to a noisy environment, it is recommended to avoid pin
~~~~

### Count supplement page 96

~~~~text
dBµV30 to 130 MHz 17
~~~~

### Count supplement page 98

~~~~text
µAI/O FT/TC input leakage current
~~~~

### Count supplement page 100

~~~~text
source up to ±20 mA (with a relaxed VOL/VOH) except PC13, PC14 and PC15 which can
Tested in production  - CMOS requirement VIHmin = 0.7VDD
~~~~

### Count supplement page 102

~~~~text
3.6 V --100ns
~~~~

### Count supplement page 103

~~~~text
MHzCL = 30 pF, VDD ≥ 1.7 V - - 50(4)
Maximum frequency is achieved if (tr + tf7DQGLIWKHGXW\F\FOHLV
ZKHQORDGHGE\&LVSHFLILHGLQWKHWDEOH³I/O AC characteristics”.
~~~~

### Count supplement page 104

~~~~text
STM32F
0.1 μF
~~~~

### Count supplement page 105

~~~~text
I2C interface characteristics
The I2C interface meets the requirements of the standard I2C communication protocol with
The I2C characteristics are described in Table 58. Refer also to Section 6.3.16: I/O port
The I2C bus interface supports standard mode (up to 100 kHz) and fast mode (up to 400
kHz). The I2C bus frequency can be increased up to 1 MHz. For more details about the
TIMxCLK >= 4x PCLKx.
fTIMxCLK = 100 MHz -51.1S
~~~~

### Count supplement page 106

~~~~text
Table 58. I2C characteristics
I2C(1)(2)
Fast mode I2C(1)(2)
2. fPCLK1 must be at least 2 MHz to achieve standard mode I2C frequencies. It must be at least 4 MHz to
achieve fast mode I2C frequencies, and a multiple of 10 MHz to reach the 400 kHz maximum I2C fast mode
tw(SCLL) SCL clock low time 4.7 - 1.3 - µs
tw(SCLH) SCL clock high time 4.0 - 0.6 -
th(SDA) SDA data hold time 0 3450(3)
th(STA) Start condition hold time 4.0 - 0.6 -
tsu(STA) Repeated Start condition setup time 4.7 - 0.6 -
tsu(STO) Stop condition setup time 4.0 - 0.6 - µs
tw(STO:STA) Stop to Start condition time (bus free) 4.7 - 1.3 - µs
~~~~

### Count supplement page 107

~~~~text
Figure 33. I2C bus AC waveforms and measurement circuit
1. RS = series protection resistor.
2. RP = external pull-up resistor.
3. VDD_I2C is the I2C bus power supply.
Table 59. SCL frequency (fPCLK1= 50 MHz, VDD = VDD_I2C = 3.3 V)(1)(2)
1. RP = External pull-up resistance, fSCL = I2C speed
th(STA)
th(SDA)
RS
~~~~

### Count supplement page 108

~~~~text
• Measurement points are done at CMOS levels: 0.5VDD
tw(SCKH)
tw(SCKL)
tsu(MI)
tsu(SI) Slave mode 2.5 - - ns
th(MI)
th(SI) Slave mode 3.5 - - ns
~~~~

### Count supplement page 109

~~~~text
Figure 34. SPI timing diagram - slave mode and CPHA = 0
ta(SO) Data output access time Slave mode 7 - 21 ns
tdis(SO) Data output disable time Slave mode 5 - 12 ns
tv(SO) Data output valid time
tv(MO) Data output valid time Master mode (after enable edge) - 4 6 ns
th(MO) Data output hold time Master mode (after enable edge) 0 - - ns
(SI)
MSB IN BIT1 IN LSB IN
(SI)
~~~~

### Count supplement page 110

~~~~text
Figure 35. SPI timing diagram - slave mode and CPHA = 1(1)
CPHA=1
CPHA=1
tw(SCKH)
tw(SCKL)
MSB OUT
MSB IN
~~~~

### Count supplement page 113

~~~~text
-3.6V
Differential input sensitivity I(USB_FS_DP/DM) 0.2 - -
PA11, PA12
~~~~

### Count supplement page 114

~~~~text
VCRS Output signal crossover voltage 1.3 2.0 V
Cross over
VDDA Power supply  VDDA − VREF+ < 1.2 V 1.7(1) -3.6V VREF+ Positive reference voltage 1.7(1) -VDDA V
VAIN Conversion voltage range(3) 0 (VSSA or VREF- tied to ground) -VREF+ V
RAIN (2) External input impedance See Equation 1 for details --50kΩ
RADC (2)(4) Sampling switch resistance - - 6 kΩ
CADC (2) Internal sample and hold capacitor  -47pF
~~~~

### Count supplement page 115

~~~~text
4. RADC maximum value is given for VDD=1.7 V, and minimum value for VDD=3.3 V.
~~~~

### Count supplement page 116

~~~~text
EO Offset error ±2 ±3
EG Gain error ±1 ±3
ED Differential linearity error ±1 ±2
EL Integral linearity error ±2 ±3
fADC CADC 2
()ln××
~~~~

### Count supplement page 117

~~~~text
dBSNR Signal-to-noise ratio 64 65 -
dBSNR Signal-to noise ratio 64 68 -
~~~~

### Count supplement page 118

~~~~text
3. Ideal transfer curve.
2. Cparasitic represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (roughly 5 pF). A high Cparasitic value downgrades conversion accuracy. To remedy this, fADC should be reduced.
1L SBIDEAL
VDDAVSSA
[1LSB IDEAL =
VT
VT
~~~~

### Count supplement page 119

~~~~text
depending on whether VREF+ is connected to VDDA or not. The 10 nF capacitors should be
STM32F
1 μF // 10 nF
1 μF // 10 nF
~~~~

### Count supplement page 120

~~~~text
STM32F
~~~~

### Count supplement page 122

~~~~text
tOVD tOHD
~~~~

### Count supplement page 123

~~~~text
fPP Clock frequency in data transfer mode -0-50MHz
~~~~

### Count supplement page 124

~~~~text
fPP Clock frequency in data transfer mode -0-50MHz
~~~~

### Count supplement page 125

~~~~text
STM32F411xC STM32F411xE Package information
and microprocessors” (TN1433) available on www.st.com, for the location of pin 1 / ball A1
as well as the location and orientation of the marking areas versus pin 1 / ball A1.
Parts marked as “ES”, “E” or accompanied by an engineering sample notification letter, are
~~~~

### Count supplement page 126

~~~~text
Package information STM32F411xC STM32F411xE
This WLCSP is a 49-ball, 2.999 x 3.185 mm, 0.4 mm pitch wafer level chip scale
A1 orientation
Wafer back side
E
Detail A(rotated 90 °)
Seating plane
A1
Bump
b
Side view
A2
Detail A
G
e1
G
e
e
A1 ball location
e2 E
Bump side
 eee Z
Front view
A0ZV_ME_V1
ccc
ddd
 bbb
Z
Z
 aaa
 (4X)
~~~~

### Count supplement page 127

~~~~text
STM32F411xC STM32F411xE Package information
A1 - 0.175 - - 0.0069 -
A2 - 0.380 - - 0.0150 -
2. Back side coating
b(3)
3. Dimension is measured at the maximum bump diameter parallel to primary datum Z.
E 3.150 3.185 3.220 0.1240 0.1254 0.1268
e - 0.400 - - 0.0157 -
e1 - 2.400 - - 0.0945 -
aaa - - 0.100 - - 0.0039
bbb - - 0.100 - - 0.0039
ccc - - 0.100 - - 0.0039
ddd - - 0.050 - - 0.0020
eee - - 0.050 - - 0.0020
Dpad
~~~~

### Count supplement page 128

~~~~text
Package information STM32F411xC STM32F411xE
The following figure gives an example of topside marking orientation versus ball A1 identifier
Figure 48. WLCSP49 marking (package top view)
1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified
Dpad
Dsm 300 µm min. (for 260 µm diameter pad)
PCB pad design Non-solder mask defined via underbump allowed.
Y WW
Revision code
~~~~

### Count supplement page 129

~~~~text
STM32F411xC STM32F411xE Package information
7.3 UFQFPN48 package information (A0B9)
This UFQFPN is a 48-lead, 7 x 7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package.
E1
e
BOTTOM VIEW
L
FRONT VIEW
DETAIL A
SEATING PLANE
SEATING PLANE
A1
E
TOP VIEW
A0B9_UFQFPN48_ME_V4
~~~~

### Count supplement page 130

~~~~text
Package information STM32F411xC STM32F411xE
b 0.200 0.250 0.300 0.0079 0.0098 0.0118
2. Dimensions D and E do not include mold protrusion, not exceed 0.15 mm.
E(2) 6.900 7.000 7.100 0.2717 0.2756 0.2795
E1 5.400 5.500 5.600 0.2126 0.2165 0.2205
e - 0.500 - - 0.0197 -
L 0.300 0.400 0.500 0.0118 0.0157 0.0197
ddd - - 0.080 - - 0.0031
A0B9_UFQFPN48_FP_V3
~~~~

### Count supplement page 131

~~~~text
STM32F411xC STM32F411xE Package information
7.4 LQFP64 package information (5W)
This LQFP is 64-pin, 10 x 10 mm low-profile quad flat package.
aaa C A-B D
4x N/4 TIPS
bbb H A-B D 4x
A2 A1 (12) b ddd C A-B D ccc
(3) A B (3) (5)
AA
5W_LQFP64_ME_V1
BOTTOM VIEW
GAUGE PLANE
B
B SECTION B-B
H
R1
R2
SECTION B-B
b
BASE METAL
(L1)
~~~~

### Count supplement page 132

~~~~text
Package information STM32F411xC STM32F411xE
b(9)(11) 0.17 0.22 0.27 0.0067 0.0087 0.0106
R1 0.08 - - 0.0031 - -
R2 0.08 - 0.20 0.0031 - 0.0079
aaa(1) 0.20 0.0079
ccc(1) 0.08 0.0031
~~~~

### Count supplement page 133

~~~~text
STM32F411xC STM32F411xE Package information
2. The Top package body size may be smaller than the bottom package size by as much
3. Datums A-B and D to be determined at datum plane H.
4. To be determined at seating datum plane C.
9. Dimension “b” does not include dambar protrusion. Allowable dambar protrusion shall
10. Exact shape of each corner is optional.
5W_LQFP64_FP_V2
~~~~

### Count supplement page 134

~~~~text
Package information STM32F411xC STM32F411xE
aaa C A-BD bbb H A-B D
A2 A1 b aaa C A-BD ccc C
EE1
H
BASE METAL
BOTTOM VIEW
1L_LQFP100_ME_V3
~~~~

### Count supplement page 135

~~~~text
STM32F411xC STM32F411xE Package information
~~~~

### Count supplement page 136

~~~~text
Package information STM32F411xC STM32F411xE
10. Exact shape of each corner is optional.
1L_LQFP100_FP_V1
~~~~

### Count supplement page 137

~~~~text
STM32F411xC STM32F411xE Package information
This UFBGA is a 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package.
A0C2_UFBGA_ME_V8
Øb (N balls)
AB
eee CAB
fff
Detail A
Solder balls
Mold resin
SE
~~~~

### Count supplement page 138

~~~~text
Package information STM32F411xC STM32F411xE
~~~~

### Count supplement page 139

~~~~text
STM32F411xC STM32F411xE Package information
BGA_WLCSP_FT_V1
~~~~

### Count supplement page 140

~~~~text
Package information STM32F411xC STM32F411xE
• PD max is the sum of PINT max and PI/O max (PD max = PINT max + PI/Omax),
PI/O max = Σ (VOL × IOL) + Σ((VDD – VOH) × IOH),
~~~~

### Count supplement page 141

~~~~text
STM32F411xC STM32F411xE Ordering information
Example: STM32 F 411  C E Y 6 TR
U = UFQFPN
Y = WLCSP
6 = Industrial temperature range, - 40 to 85 °C
7 = Industrial temperature range, - 40 to 105 °C
~~~~

### Count supplement page 142

~~~~text
Recommendations when using the internal reset OFF STM32F411xC STM32F411xE
~~~~

### Count supplement page 143

~~~~text
STM32F411xC STM32F411xE Application block diagrams
Appendix B Application block diagrams
1. The current limiter is required only if the application has to support a VBUS powered device. A basic power switch can be used if 5V are available on the application board.
STM32F411xCxE
DD
STM32F411xCxE
EN
Current limiter
~~~~

### Count supplement page 144

~~~~text
Application block diagrams STM32F411xC STM32F411xE
STM32F411xCxE
~~~~

### Count supplement page 145

~~~~text
STM32F411xC STM32F411xE Application block diagrams
Ambient light
Micro
PA 5
PA 6
PA 7
PA 1/PA 3
PA 9
PA 10
UART
PC14OSC 32k
PA 14
PA 13
PDRON
10k
STM32F411xE
~~~~

### Count supplement page 146

~~~~text
Application block diagrams STM32F411xC STM32F411xE
PA 5
PA 6
PA 7
PA 1/PA 3
PA 9
PA 10
OSC 32k
PA 14
PA 13
PDRON
10k
STM32F411xE
1x 12-bit ADC
(2x full duplex)
3x I2C
Micro
Ambient light
UART
~~~~
